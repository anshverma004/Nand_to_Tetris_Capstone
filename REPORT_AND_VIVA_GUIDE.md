# Nand to Tetris – I (ETCCNT301) Capstone Project Notes & Viva Guide

**Name:** Ansh Verma  
**Roll No.:** 2501730078  
**Personal Number ($K$):** 78

---

## 1. My Values ($K = 78$)
* **$K$**: `78` (last two digits of `2501730078`)
* **Part B Extra Feature ($K \bmod 3$)**: `78 mod 3 = 0` $\rightarrow$ Save all labels and variables with their addresses in `symbols.txt`.
* **Box Start Row**: Row `78` $\rightarrow$ `16384 + (32 * 78) = 16384 + 2496 = 18880`
* **Box Height**: `20` rows (rows 78 to 97)
* **Box Width**: `16 * ((78 mod 4) + 1) = 16 * (2 + 1) = 48` pixels wide (`3` words per row from the left edge)

---

## 2. Quick Viva Changes (How to Edit `Box.asm` Live)
If the teacher asks you to make a small change during the 5-minute viva:

1. **Move the box down (e.g., by 10 rows to row 88)**:
   * In `Box.asm`, change `@2496` to `@2816` (because $10 \text{ rows} \times 32 = 320$, and $2496 + 320 = 2816$).
2. **Change the height of the box (e.g., to 30 rows)**:
   * In `Box.asm`, change `@20` to `@30`.
3. **Change the width of the box (e.g., to 64 pixels / 4 words)**:
   * In `Box.asm`, change `@3` to `@4`.
4. **Re-assemble after changing `Box.asm`**:
   ```powershell
   python capstone/assembler.py capstone/Box.asm
   ```
