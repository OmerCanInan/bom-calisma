; 06 · Nokta çarpım — benzerlik = Σ v[i] × w[i]   (x86 32-bit · SASM / NASM)
; Eleman başına 7 komut: cmp, jge, mov, imul, add, inc, jmp
; imul doğrudan bellekteki değerle çarpabiliyor.

%include "io.inc"

section .data
v       dd 3, 1, 4, 2                ; çağrının vektörü
w       dd 10, 20, 5, 15             ; olay örneğinin vektörü

section .text
global CMAIN
CMAIN:
    mov  ebp, esp
    xor  ebx, ebx                    ; toplam = 0
    xor  esi, esi                    ; i = 0
dongu:
    cmp  esi, 4
    jge  bitti
    mov  eax, [v + esi*4]            ; eax <- v[i]
    imul eax, [w + esi*4]            ; eax <- v[i] × w[i] : bellekten okuyup çarp
    add  ebx, eax                    ; toplam += ...
    inc  esi
    jmp  dongu
bitti:
    PRINT_DEC 4, ebx                 ; 100
    xor  eax, eax
    ret
