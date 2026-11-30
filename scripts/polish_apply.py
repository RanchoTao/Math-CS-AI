# 用法：python3 scripts/polish_apply.py batch.json —— 只允许改说明性字段（见 docs/content-research/POLISH.md），其余字段逐字不变；改完对每页跑检查清单
import json,sys,subprocess,copy
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED={'summary','why','lesson.intuition','lesson.derivation.conclusion','lesson.example.check','lesson.misconceptions'}
batch=json.load(open(sys.argv[1]))
for slug,edits in batch.items():
    p=f'{R}/content/pages/{slug}.json'; d=json.load(open(p)); before=copy.deepcopy(d)
    for k,v in edits.items():
        assert k in ALLOWED, (slug,k)
        if k=='lesson.misconceptions':
            old=d['lesson']['misconceptions']; assert len(v)==len(old), slug
            for o,n in zip(old,v):
                o['wrong'],o['right']=n['wrong'],n['right']   # cite 保留原样
        else:
            t=d; ks=k.split('.')
            for x in ks[:-1]: t=t[x]
            t[ks[-1]]=v
    # 不变量：除允许字段外全部相同
    a,b=copy.deepcopy(before),copy.deepcopy(d)
    for x in (a,b):
        x.pop('summary');x.pop('why');L=x['lesson'];L.pop('intuition');L['derivation'].pop('conclusion');L['example'].pop('check')
        for m in L['misconceptions']: m.pop('wrong');m.pop('right')
    assert a==b, slug
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    if 'summary' in edits:  # 图谱摘要跟随页面摘要
        c=json.load(open(f'{R}/data/catalog.json'))
        for n in c['nodes']:
            if n['title']==d['title']: n['summary']=d['summary']
        json.dump(c,open(f'{R}/data/catalog.json','w'),ensure_ascii=False,indent=1)
    r=subprocess.run(['node','scripts/checklist.mjs',slug],cwd=R,capture_output=True,text=True).stdout.splitlines()[0]
    print(r)
