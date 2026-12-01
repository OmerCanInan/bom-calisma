program = [
    ("LOAD", "r1", 0),          # r1 <- veri[0]
    ("LOAD", "r2", 1),          # r2 <- veri[1]
    ("ADD", "r3", "r1", "r2"),  # r3 <- r1 + r2
    ("STORE", "r3", 0),         # veri[0] <- r3
    ("HALT",),
]
veri = [120, 30]                # skor, bonus
reg = {"r1": 0, "r2": 0, "r3": 0}
pc = 0

while True:
    komut = program[pc]         # GETİR
    print(f"PC={pc}  komut={komut}")
    pc += 1
    if komut[0] == "HALT":
        break