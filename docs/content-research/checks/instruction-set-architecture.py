"""Recompute the RV32I lesson and synthetic example-machine state."""

mask32 = (1 << 32) - 1


def fields(word):
    return {
        'opcode': word & 0x7f,
        'rd': word >> 7 & 0x1f,
        'funct3': word >> 12 & 7,
        'rs1': word >> 15 & 0x1f,
        'rs2': word >> 20 & 0x1f,
        'funct7': word >> 25 & 0x7f,
        'imm12': word >> 20 & 0xfff,
    }


def signed(raw, bits):
    sign = raw >> (bits - 1) & 1
    return raw - (sign << bits)


def sign_extend(raw, short, wider):
    upper_bits = ((1 << wider) - (1 << short)) if raw & (1 << (short - 1)) else 0
    return upper_bits | raw


def addi_word(rd, rs1, immediate):
    return (immediate & 0xfff) << 20 | rs1 << 15 | rd << 7 | 0x13


def register_word(rd, rs1, rs2, funct7):
    return funct7 << 25 | rs2 << 20 | rs1 << 15 | rd << 7 | 0x33


class Machine:
    def __init__(self, pc=0):
        self.pc = pc
        self.registers = [0] * 32
        self.memory = {}

    def write(self, register, value):
        if register:
            self.registers[register] = value & mask32

    def integer(self, word):
        info = fields(word)
        left = self.registers[info['rs1']]
        if info['opcode'] == 0x13 and info['funct3'] == 0:
            result = left + signed(info['imm12'], 12)
        elif info['opcode'] == 0x33 and info['funct3'] == 0:
            right = self.registers[info['rs2']]
            mode = info['funct7']
            if mode not in {0, 0x20}:
                raise ValueError('unsupported narrow ALU operation')
            result = left + right if mode == 0 else left - right
        else:
            raise ValueError('unsupported instruction')
        self.write(info['rd'], result)
        self.pc = (self.pc + 4) & mask32
        return result & mask32

    def load_word(self, dst, base, immediate):
        address = (self.registers[base] + immediate) & mask32
        data = bytes(self.memory[address + index] for index in range(4))
        self.write(dst, int.from_bytes(data, 'little'))
        self.pc = (self.pc + 4) & mask32
        return address, data

    def store_word(self, src, base, immediate):
        address = (self.registers[base] + immediate) & mask32
        bits = self.registers[src].to_bytes(4, 'little')
        for index, byte in enumerate(bits):
            self.memory[address + index] = byte
        self.pc = (self.pc + 4) & mask32
        return address, bits

    def beq(self, first, second, offset):
        delta = offset if self.registers[first] == self.registers[second] else 4
        self.pc = (self.pc + delta) & mask32

    def jal(self, register, offset):
        self.write(register, self.pc + 4)
        self.pc = (self.pc + offset) & mask32


def main():
    main_word = addi_word(5, 6, -13)
    machine = Machine()
    machine.write(6, 20)
    assert main_word == 0xff330293 and machine.integer(main_word) == 7
    assert fields(main_word)['imm12'] == 4083 and machine.registers[5] == 7
    i_names = ('opcode', 'rd', 'funct3', 'rs1', 'imm12')
    print('Lesson example:', f'{main_word:08X}', {name: fields(main_word)[name] for name in i_names},
          'x5', machine.registers[5])

    for raw in range(4096):
        extended = sign_extend(raw, 12, 32)
        assert signed(extended, 32) == signed(raw, 12)
    print('Lesson derivation:', 4096, 'encodings preserve their integer value')

    cycles = [100, 80]
    assert cycles[0] - cycles[1] == 20
    print('IS-E01:', cycles, 'cycle difference', 20)

    word = 0x01100493
    info = fields(word)
    assert (info['opcode'], info['rd'], info['rs1'], info['funct3'], signed(info['imm12'], 12)) == (0x13, 9, 0, 0, 17)
    assert machine.integer(word) == 17 and machine.registers[9] == 17
    print('IS-E02:', {name: info[name] for name in i_names}, machine.registers[9])

    codes = [0x800, 0x7ff]
    words = [sign_extend(code, 12, 32) for code in codes]
    integers = [signed(word, 32) for word in words]
    assert words == [0xfffff800, 0x000007ff] and integers == [-2048, 2047]
    print('IS-E03:', [f'{word:08X}' for word in words], integers)

    pair = [register_word(5, 6, 7, mode) for mode in (0, 0x20)]
    assert pair == [0x007302b3, 0x407302b3]
    assert all(fields(word)['rs2'] == 7 and fields(word)['opcode'] == 0x33 for word in pair)
    machine.write(6, 20)
    machine.write(7, 3)
    assert [machine.integer(word) for word in pair] == [23, 17]
    print('IS-E04:', [f'{word:08X}' for word in pair])

    machine.write(2, 0x2000)
    for i, byte in enumerate(bytes.fromhex('80 ff ff ff')):
        machine.memory[0x200c + i] = byte
    address, data = machine.load_word(10, 2, 12)
    assert address == 0x200c and machine.registers[10] == 0xffffff80
    assert signed(machine.registers[10], 32) == -128
    print('IS-E05:', hex(address), data.hex(' '), hex(machine.registers[10]), -128)

    machine.write(8, 0x1010)
    machine.write(7, 0x12345678)
    address, data = machine.store_word(7, 8, -8)
    assert address == 0x1008 and data == bytes.fromhex('78 56 34 12')
    assert machine.registers[7] == 0x12345678
    print('IS-E06:', hex(address), data.hex(' '))

    branches = []
    for registers in ((4, 4), (4, 3)):
        cpu = Machine(pc=0x100)
        for register, value in enumerate(registers, 1):
            cpu.write(register, value)
        cpu.beq(1, 2, -12)
        branches.append(cpu.pc)
    assert branches == [0xf4, 0x104]
    print('IS-E07:', list(map(hex, branches)))

    jumps = []
    for link in (1, 0):
        cpu = Machine(pc=0x200)
        cpu.jal(link, 16)
        jumps.append((cpu.pc, cpu.registers[link]))
    assert jumps == [(0x210, 0x204), (0x210, 0)]
    print('IS-E08:', [tuple(map(hex, jump)) for jump in jumps])

    original_pc = 0x440
    trap = {'target': 'M', 'mepc': original_pc, 'interrupt': False}
    assert trap['mepc'] == 0x440 and trap['mepc'] != original_pc + 4
    print('IS-E09:', hex(trap['mepc']), 'ECALL synchronous; timer asynchronous')

    csr_requirement = {'mstatus': 'M'}
    accesses = [mode == csr_requirement['mstatus'] for mode in ('U', 'M')]
    assert accesses == [False, True]
    print('IS-E10:', accesses, '(not enough privilege for U)')

    cpu = Machine(pc=0x30)
    cpu.write(3, 4)
    value = cpu.integer(addi_word(0, 3, 7))
    assert (value, cpu.registers[0], cpu.registers[3], cpu.pc) == (11, 0, 4, 0x34)
    print('IS-E11:', value, cpu.registers[0], cpu.registers[3], hex(cpu.pc))

    wrap = [(0, 1), (0xffffffff, 2), (0x80000000, -1)]
    outputs = []
    for left, right in wrap:
        cpu = Machine()
        cpu.write(2, left)
        cpu.write(3, right)
        cpu.integer(register_word(4, 2, 3, 0))
        assert cpu.pc == 4 and cpu.registers[2] == left and cpu.registers[3] == right & mask32
        wrapped = cpu.registers[4]
        assert wrapped == divmod(left + right, 1 << 32)[1]
        outputs.append(wrapped)
    assert outputs == [1, 1, 0x7fffffff]
    print('IS-E12:', [f'{word:08X}' for word in outputs])

    project = Machine()
    for instruction in (addi_word(7, 0, 42), addi_word(2, 0, 128)):
        project.integer(instruction)
    address, data = project.store_word(7, 2, 4)
    assert project.load_word(10, 2, 4) == (address, data)
    project.beq(7, 10, 8)
    assert (project.registers[10], address, project.pc) == (42, 132, 24)
    print('Project:', project.registers[10], hex(address), data.hex(' '), hex(project.pc))


if __name__ == '__main__':
    main()
