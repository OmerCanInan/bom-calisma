; 03 · Dizi toplamı — for döngüsü               (x86 32-bit · SASM / NASM)
; Her turda 5 komut: cmp, jge, add, inc, jmp

%include "io.inc"

section .data
dizi    dd 50, 20, 80, 10, 65

section .text
global CMAIN
CMAIN:
    mov  ebp, esp
    xor  eax, eax                    ; toplam = 0
    xor  esi, esi                    ; i = 0
dongu:
    cmp  esi, 5                      ; i ile 5'i karşılaştır → FLAGS
    jge  bitti                       ; i >= 5 ise çık
    add  eax, [dizi + esi*4]         ; bellekten oku + topla : TEK komut
    inc  esi                         ; i++
    jmp  dongu
bitti:
    PRINT_DEC 4, eax                 ; 225
    xor  eax, eax
    ret
