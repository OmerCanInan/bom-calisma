; 04 · if / else — skor >= 75 ise KIRMIZI (2), değilse 1   (x86 32-bit · SASM / NASM)
; Karşılaştırma ve dallanma iki ayrı komut: cmp → FLAGS, jl → FLAGS'e bakar.

%include "io.inc"

section .data
skor    dd 81

section .text
global CMAIN
CMAIN:
    mov  ebp, esp
    mov  eax, [skor]
    cmp  eax, 75                     ; karşılaştır → FLAGS
    jl   degil                       ; küçükse else'e atla
    mov  ebx, 2                      ; then: KIRMIZI
    jmp  son
degil:
    mov  ebx, 1                      ; else
son:
    PRINT_DEC 4, ebx                 ; 2
    xor  eax, eax
    ret
