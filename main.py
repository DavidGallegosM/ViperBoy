from cpu import CPU
from memory import Memory
from rom import ROM

# ---------------------------
# Elegir qué ROM usar
# ---------------------------

use_mini_rom = True  # Cambia a False para cargar ROM real



if use_mini_rom:
    # Mini ROM de prueba
    mini_rom_bytes = [
        0x3E, 0xFF,  # LD A, 0xFF:255
        0x06, 0x0F,  # LD B, 0x0F:15
        0x80,  # ADD A, B
        0x3C,  # INC A
        0x04,  # INC B
        0x00,  # NOP
        0x05,  # DEC B
        0x01, 0x4F2A # LD DC, 0x4F2A:20266
    ]
    start_addr = 0x0100
    rom_data = [0x00] * 0x8000  # rellenar 32KB
    for i, byte in enumerate(mini_rom_bytes):
        rom_data[start_addr + i] = byte

    rom = ROM.__new__(ROM)
    rom.data = rom_data
    rom.title = "MINI_TEST"

else:
    # Cargar ROM real .gb
    rom_file = "roms/Tetris.gb"  # Cambia por la ruta de tu ROM
    rom = ROM(rom_file)

# ---------------------------
# Inicializar memoria y CPU
# ---------------------------

memory = Memory(rom)
cpu = CPU(memory)
cpu.PC = 0x0100  # inicio de ROM

# ---------------------------
# Ejecutar ROM paso a paso
# ---------------------------

rom_length = len(mini_rom_bytes) if use_mini_rom else 100  # ejecutar 100 instrucciones para ROM real
for _ in range(rom_length):
    cpu.step()
    cpu.print_state()
    input("Presiona Enter para siguiente instrucción...")

