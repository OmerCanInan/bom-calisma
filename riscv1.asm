.text
    li   t0, -1            # t0'ın hex değerine bak
    li   t0, 2147483647    # en büyük pozitif sayı
    addi t0, t0, 1         # 1 ekle: ne oldu?
    li   a7, 10
    ecall
   
