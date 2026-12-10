; 05 · Fonksiyon çağrısı — kare(7)              (x86 32-bit · SASM / NASM)
; Dönüş adresi STACK'te (bellekte) tutulur; ra gibi bir register yok.

%include "io.inc"

section .text
global CMAIN
CMAIN:
    mov  ebp, esp
    mov  eax, 7                      ; argüman
    call kare                        ; dönüş adresini stack'e iter, atlar
    PRINT_DEC 4, eax                 ; 49
    xor  eax, eax
    ret

kare:
    imul eax, eax                    ; sonuç eax'te döner
    ret                              ; dönüş adresini stack'ten çeker
