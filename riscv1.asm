.data
can:   .word 120


.text
main:
   la t0, can
   li a7, 5
   ecall
   lw t1, 0(t0)
   lw t2, 0(a0)
   sub t3, t1, t2
   addi t3, t3, 15
   
   mv t0, t3
   li a7, 1
   ecall
   