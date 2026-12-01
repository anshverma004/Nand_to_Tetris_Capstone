// Box.asm
// Ansh Verma - Roll No: 2501730078 (K = 78)
// Starts at row 78 -> 16384 + (32 * 78) = 16384 + 2496 = 18880
// Height = 20 rows, Width = 16 * ((78 mod 4) + 1) = 48 pixels (3 words)

(MAIN_LOOP)
    @KBD
    D=M
    @KEY_PRESSED
    D;JNE

    @color
    M=0
    @INIT_BOX
    0;JMP

(KEY_PRESSED)
    @color
    M=-1

(INIT_BOX)
    // Start address = SCREEN + 2496 (row 78)
    @SCREEN
    D=A
    @2496
    D=D+A
    @row_addr
    M=D

    // 20 rows tall
    @20
    D=A
    @rows
    M=D

(ROW_LOOP)
    @rows
    D=M
    @MAIN_LOOP
    D;JEQ

    @row_addr
    D=M
    @ptr
    M=D

    // 3 words wide (48 pixels)
    @3
    D=A
    @cols
    M=D

(COL_LOOP)
    @cols
    D=M
    @NEXT_ROW
    D;JEQ

    @color
    D=M
    @ptr
    A=M
    M=D

    @ptr
    M=M+1
    @cols
    M=M-1
    @COL_LOOP
    0;JMP

(NEXT_ROW)
    @32
    D=A
    @row_addr
    M=D+M
    @rows
    M=M-1
    @ROW_LOOP
    0;JMP
