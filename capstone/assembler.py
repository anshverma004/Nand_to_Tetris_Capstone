# assembler.py
# Ansh Verma - Roll No: 2501730078 (K = 78)
# K mod 3 = 78 mod 3 = 0 -> Save all labels and variables in symbols.txt

import sys
import os

# Built-in Hack symbols
symbols = {
    "R0": 0, "R1": 1, "R2": 2, "R3": 3,
    "R4": 4, "R5": 5, "R6": 6, "R7": 7,
    "R8": 8, "R9": 9, "R10": 10, "R11": 11,
    "R12": 12, "R13": 13, "R14": 14, "R15": 15,
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

comp_table = {
    "0":   "0101010", "1":   "0111111", "-1":  "0111010",
    "D":   "0001100", "A":   "0110000", "!D":  "0001101",
    "!A":  "0110001", "-D":  "0001111", "-A":  "0110011",
    "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M":   "1110000", "!M":  "1110001", "-M":  "1110011",
    "M+1": "1110111", "M-1": "1110010", "D+M": "1000010",
    "D-M": "1010011", "M-D": "1000111", "D&M": "1000000",
    "D|M": "1010101"
}

dest_table = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

jump_table = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}


def assemble(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    # First reading: remove comments and blank lines, find labels
    clean_lines = []
    user_labels = {}
    rom_addr = 0

    for line in lines:
        if "//" in line:
            line = line[:line.index("//")]
        line = line.strip()

        if line == "":
            continue

        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            symbols[label] = rom_addr
            user_labels[label] = rom_addr
        else:
            clean_lines.append(line)
            rom_addr += 1

    # Second reading: convert instructions to 16-bit binary
    hack_lines = []
    user_vars = {}
    next_ram = 16

    for line in clean_lines:
        # A-instruction
        if line.startswith("@"):
            val = line[1:]
            if val.isdigit():
                addr = int(val)
            else:
                if val not in symbols:
                    symbols[val] = next_ram
                    user_vars[val] = next_ram
                    next_ram += 1
                addr = symbols[val]

            binary = format(addr, "016b")
            hack_lines.append(binary)

        # C-instruction
        else:
            dest = ""
            jump = ""
            comp = line

            if "=" in comp:
                parts = comp.split("=")
                dest = parts[0].strip()
                comp = parts[1].strip()

            if ";" in comp:
                parts = comp.split(";")
                comp = parts[0].strip()
                jump = parts[1].strip()

            binary = "111" + comp_table[comp] + dest_table[dest] + jump_table[jump]
            hack_lines.append(binary)

    # Save .hack output file
    out_file = filename.replace(".asm", ".hack")
    with open(out_file, "w") as f:
        for b in hack_lines:
            f.write(b + "\n")

    # Extra feature for K = 78 (78 mod 3 = 0): save labels and variables in symbols.txt
    folder = os.path.dirname(filename)
    sym_file = os.path.join(folder, "symbols.txt") if folder else "symbols.txt"

    with open(sym_file, "w") as f:
        f.write("Labels:\n")
        for k, v in user_labels.items():
            f.write(f"{k}: {v}\n")
        f.write("\nVariables:\n")
        for k, v in user_vars.items():
            f.write(f"{k}: {v}\n")

    print("Done! Created", out_file, "and", sym_file)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <file.asm>")
    else:
        assemble(sys.argv[1])
