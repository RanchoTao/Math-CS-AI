"""Independently recompute resource, timing, and output examples."""
from collections import Counter
from fractions import Fraction as Q
from statistics import median


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def offload(n, common, setup, baseline, kernel, transport):
    return common+n*baseline,common+setup+n*(kernel+transport)


def schedule(stage_times, n):
    ends = [0]*len(stage_times)
    for _ in range(n):
        carried = 0
        for j,duration in enumerate(stage_times):
            carried = max(carried,ends[j])+duration
            ends[j] = carried
    return ends[-1]


def buffer_run(events):
    permitted = []
    state = 'cpu'
    for event in events:
        if event == 'give' and state == 'cpu':
            state = 'device'
        elif event == 'done' and state == 'device':
            state = 'sync-needed'
        elif event == 'sync' and state == 'sync-needed':
            state = 'readable'
        elif event == 'read':
            permitted.append(state == 'readable')
    return state,permitted


def main():
    def run(n):
        return offload(n,80,600,21,4,2)

    switch = next(n for n in range(1,100) if run(n)[1] < run(n)[0])
    original, changed = run(64)
    check('主例 临界批量、两次耗时和加速比', (switch,original,changed,Q(original,changed)), (41,1424,1064,Q(178,133)))
    check('主例 等时条件', run(40), (920,920))
    before, hotspot, factor, overhead = 100,75,5,8
    whole = before-hotspot+Q(hotspot,factor)+overhead
    check('HW-E01 整体耗时与加速比', (whole,Q(before,whole)), (48,Q(25,12)))
    deltas = [b-a for a,b in (offload(n,0,40,10,5,7) for n in (1,2,100))]
    check('HW-E02 两条路径的时差示例', deltas, [42,44,240])
    latency, interval, items, mhz = 9,3,8,250
    cycles = latency+(items-1)*interval
    check('HW-E03 周期、纳秒及每秒百万项', (cycles,Q(cycles*1000,mhz),Q(mhz,interval)),
          (30,120,Q(250,3)))
    batches = [(0,2,4,6),(0,1,2,3)]
    check('HW-E04 单端口存储体读周期', [max(Counter(i%2 for i in ns).values()) for ns in batches], [4,2])
    payload = 160
    durations = []
    for max_size in (32,64):
        chunks = [min(max_size,payload-i) for i in range(0,payload,max_size)]
        durations.append((len(chunks),sum(12+Q(x,8) for x in chunks)))
    check('HW-E05 突发数和传输时间', durations, [(5,80),(3,56)])
    peak, bandwidth = 64,16
    check('HW-E06 两界与转折', ([min(peak,i*bandwidth) for i in (2,6)],Q(peak,bandwidth)), ([32,64],4))
    stages, n = [3,5,2],5
    check('HW-E07 流水与串行总时间', (schedule(stages,n),sum(stages)*n), (30,50))
    exact = sum((110,30))
    saturated = max(-128,min(exact,127))
    wrapped = (exact+128)%256-128
    check('HW-E08 精确和、饱和值与回绕', (exact,saturated,wrapped), (140,127,-116))
    check('HW-E09 正常及缺同步时的状态与读权限',
          (buffer_run(['give','done','sync','read']),buffer_run(['give','done','read'])),
          (('readable',[True]),('sync-needed',[False])))
    cpu, accelerator = (6,5),(3,7)
    energies = [power*ms for power,ms in (cpu,accelerator)]
    check('HW-E10 能量、节省与时限',
          (energies,energies[0]-energies[1],[ms<=6 for _,ms in (cpu,accelerator)]),
          ([30,21],9,[True,False]))
    inputs = dict(zip('ABCD',((4,8,24),(5,6,18),(6,7,20),(8,5,17))))
    def dominates(x,y):
        return x != y and all(a<=b for a,b in zip(x,y))
    front = [label for label,m in inputs.items() if not any(dominates(other,m) for other in inputs.values())]
    check('HW-E11 非支配集及硬限制',
          (front,[label for label in front if inputs[label][0]<=6 and inputs[label][1]<=6]),
          (['A','B','D'],['B']))
    ratios = [Q(a,b) for a,b in zip((10,12,11),(8,11,8))]
    check('HW-E12 配对加速和中位数', (ratios,median(ratios)), ([Q(5,4),Q(12,11),Q(11,8)],Q(5,4)))


if __name__ == '__main__':
    main()
