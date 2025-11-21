class Memory:
    def __init__(self, rom):
        self.rom = rom.data
        #Usualmente los cartuchos alamacenan 64KB
        self.ram = [0x00] * 0x10000  # 64KB de memoria total
        # High RAM (FF80-FFFE)
        self.high_ram_start = 0xFF80
        # Inicializar I/O simulados (FF00-FF7F)
        self.io_start = 0xFF00

    def read_byte(self, addr):
        addr = addr & 0xFFFF  # asegurar 16 bits
        if 0x0000 <= addr <= 0x7FFF:
            # ROM (solo lectura)
            return self.rom[addr]
        elif 0xC000 <= addr <= 0xDFFF:
            # RAM interna
            return self.ram[addr]
        elif 0xE000 <= addr <= 0xFDFF:
            # RAM espejo
            return self.ram[addr - 0x2000]
        elif 0xFF80 <= addr <= 0xFFFE:
            # High RAM
            return self.ram[addr]
        elif 0xFF00 <= addr <= 0xFF7F:
            # I/O simulado (inputs, timers, etc.)
            return self.ram[addr]
        else:
            # RAM general o VRAM
            return self.ram[addr]

    def write_byte(self, addr, value):
        addr = addr & 0xFFFF
        value = value & 0xFF  # asegurar 8 bits
        if 0x0000 <= addr <= 0x7FFF:
            # ROM es de solo lectura
            print(f"Advertencia: intentando escribir ROM en {addr:04X}")
        elif 0xC000 <= addr <= 0xDFFF:
            self.ram[addr] = value
        elif 0xE000 <= addr <= 0xFDFF:
            # RAM espejo
            self.ram[addr - 0x2000] = value
        elif 0xFF80 <= addr <= 0xFFFE:
            # High RAM
            self.ram[addr] = value
        elif 0xFF00 <= addr <= 0xFF7F:
            # I/O simulado
            self.ram[addr] = value
        else:
            self.ram[addr] = value
