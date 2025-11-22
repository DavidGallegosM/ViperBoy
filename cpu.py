# cpu.py
from constants import *

class CPU:
    def __init__(self, memory):
        self.memory = memory
        self.reset()

    def reset(self):
        """Inicializa todos los registros y estado de la CPU."""
        # 8-bit registers
        self.A = 0x00
        self.F = 0x00
        self.B = 0x00
        self.C = 0x00
        self.D = 0x00
        self.E = 0x00
        self.H = 0x00
        self.L = 0x00





        # 16-bit special registers
        self.PC = 0x0100  # punto de inicio típico de los juegos GB
        self.SP = 0xFFFE  # stack pointer

        # Estado interno
        self.halted = False
        self.cycles = 0  # cuenta de ciclos (para timing futuro)

    # ---- Banderas (Flags) ----
    def get_flag(self, bit):
        return (self.F >> bit) & 1

    def set_flag(self, bit, value):
        if value:
            self.F |= (1 << bit)
        else:
            self.F &= ~(1 << bit)

    def set_flag_z(self, value):  # Zero
        self.set_flag(7, value)

    def set_flag_n(self, value):  # Subtract
        self.set_flag(6, value)

    def set_flag_h(self, value):  # Half carry
        self.set_flag(5, value)

    def set_flag_c(self, value):  # Carry
        self.set_flag(4, value)


    # ---- Pares de registros de 16 bits ----
    @property
    def AF(self):
        return (self.A << 8) | self.F

    @AF.setter
    def AF(self, value):
        self.A = (value >> 8) & 0xFF
        self.F = value & 0xF0  # los 4 bits inferiores de F siempre son 0

    @property
    def BC(self):
        return (self.B << 8) | self.C

    @BC.setter
    def BC(self, value):
        self.B = (value >> 8) & 0xFF
        self.C = value & 0xFF

    @property
    def DE(self):
        return (self.D << 8) | self.E

    @DE.setter
    def DE(self, value):
        self.D = (value >> 8) & 0xFF
        self.E = value & 0xFF

    @property
    def HL(self):
        return (self.H << 8) | self.L

    @HL.setter
    def HL(self, value):
        self.H = (value >> 8) & 0xFF
        self.L = value & 0xFF

    # ---- Ciclo de instrucción ----
    def step(self):
        """Lee, decodifica y ejecuta una instrucción."""
        opcode = self.memory.read_byte(self.PC)
        print(f"[FETCH] {opcode:02X} @ {self.PC:04X}")
        self.PC += 1  # avanzamos el contador temporalmente

        self.execute_opcode(opcode)

    def execute_opcode(self, opcode):
        """Ejecuta la instrucción según su opcode."""
        if opcode == 0x00:
            # NOP
            print("NOP")
            self.cycles += 4

        elif opcode == 0x01:
            #LD BC, n
            value = self.memory.read_byte(self.PC)
            self.PC += 1
            self.BC = value
            print(f"LD DC, {self.BC:02x}")
            self.cycles += 12


        elif opcode == 0x04:
            # INC B
            old = self.B
            self.B = (self.B + 1) & 0xFF
            self.set_flag_z(self.B == 0)
            self.set_flag_n(False)
            self.set_flag_h((old & 0xF) + 1 > 0xF)
            print(f"INC B -> {self.B:02X}")
            self.cycles += 4

        elif opcode == 0x05:
            # DEC B
            old = self.B
            self.B = (self.B - 1) & 0xFF
            self.set_flag_z(self.B == 0)
            self.set_flag_n(True)
            self.set_flag_h((old & 0x0F) == 0)
            print(f"DEC B -> {self.B:02X}")
            self.cycles += 4

        elif opcode == 0x0C:
            # INC C
            old = self.C
            self.C = (self.C + 1) & 0xFF
            self.set_flag_z(self.C == 0)
            self.set_flag_n(False)
            self.set_flag_h((old & 0xF) + 1 > 0xF)
            print(f"INC C -> {self.C:02X}")
            print(f"INC C -> {self.C:02X}")
            self.cycles += 4

        elif opcode == 0x0D:
            # DEC C
            old = self.D
            self.D = (self.D + 1) & 0xFF
            self.set_flag_z(self.D == 0)
            self.set_flag_n(False)
            self.set_flag_h((old & 0xF0) == 0)
            print(f"INC D -> {self.D:02X}")
            self.cycles += 4

        elif opcode == 0x3E:
            # LD A, n (carga inmediato en A)
            value = self.memory.read_byte(self.PC)
            self.PC += 1
            self.A = value
            print(f"LD A, {value:02X}")
            self.cycles += 8

        elif opcode == 0x06:
            # LD B, n
            value = self.memory.read_byte(self.PC)
            self.PC += 1
            self.B = value
            print(f"LD B, {value:02X}")
            self.cycles += 8

        elif opcode == 0x0E:
            # LD C, n
            value = self.memory.read_byte(self.PC)
            self.PC += 1
            self.C = value
            print(f"LD C, {value:02X}")
            self.cycles += 8

        elif opcode == 0x80:
            # ADD A, B
            result = self.A + self.B
            self.set_flag_z((result & 0xFF) == 0)
            self.set_flag_n(False)
            self.set_flag_h(((self.A & 0xF) + (self.B & 0xF)) > 0xF)
            self.set_flag_c(result > 0xFF)
            self.A = result & 0xFF
            print(f"ADD A, B -> {self.A:02X}")
            self.cycles += 4

        elif opcode == 0x3C:
            # INC A
            old = self.A
            self.A = (self.A + 1) & 0xFF
            self.set_flag_z(self.A == 0)
            self.set_flag_n(False)
            self.set_flag_h((old & 0xF) + 1 > 0xF)
            print(f"INC A -> {self.A:02X}")
            self.cycles += 4


    def print_state(self):
        """Muestra los registros y flags actuales."""
        flags = f"Z={self.get_flag(7)} N={self.get_flag(6)} H={self.get_flag(5)} C={self.get_flag(4)}"
        regs = f"A={self.A:02X} F={self.F:02X} B={self.B:02X} C={self.C:02X} D={self.D:02X} E={self.E:02X} H={self.H:02X} L={self.L:02X}"
        print(f"{regs} | PC={self.PC:04X} SP={self.SP:04X} | {flags}")