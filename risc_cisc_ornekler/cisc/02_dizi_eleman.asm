; 02 · Dizinin i'nci elemanı — skorlar[2]       (x86 32-bit · SASM / NASM)
; [taban + indeks*4] adresleme modu: adres hesabı komutun içinde.

%include "io.inc"

section .data
skorlar dd 50, 20, 80, 10, 65

section .text
global CMAIN
CMAIN:
    mov  ebp, esp
    mov  esi, 2                      ; indeks
    mov  eax, [skorlar + esi*4]      ; eax <- skorlar[2] = 80 : TEK komut

    PRINT_DEC 4, eax                 ; 80
    xor  eax, eax
    ret
