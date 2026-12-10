; 01 · Toplama — skor = skor + bonus            (x86 32-bit · SASM / NASM)
; Register-memory mimarisi: add doğrudan bellekteki değere işlem yapar.

%include "io.inc"

section .data
skor    dd 120
bonus   dd 30

section .text
global CMAIN
CMAIN:
    mov  ebp, esp            ; SASM'de doğru hata ayıklama için
    mov  eax, [bonus]        ; eax <- bonus
    add  [skor], eax         ; skor <- skor + eax : oku + topla + yaz TEK komut

    mov  eax, [skor]
    PRINT_DEC 4, eax         ; 150
    xor  eax, eax
    ret
