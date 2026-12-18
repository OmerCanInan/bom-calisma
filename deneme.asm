.text
basla:
  li   t0, 128        # sayaç
don:
  addi t0, t0, -1
  bnez t0, don        # sıfır değilse geri dön
  ecall