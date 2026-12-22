// Ortak sabitler. Kodlamalar ayarlar/komut_seti.json ile aynıdır (RV32I + mul + dot4 + vdotm).
`ifndef TANIMLAR_VH
`define TANIMLAR_VH

// opcode (komutun en sağdaki 7 biti)
`define OP_R      7'b0110011
`define OP_I_ALU  7'b0010011
`define OP_YUKLE  7'b0000011
`define OP_SAKLA  7'b0100011
`define OP_DALLAN 7'b1100011
`define OP_JAL    7'b1101111
`define OP_JALR   7'b1100111
`define OP_LUI    7'b0110111
`define OP_AUIPC  7'b0010111
`define OP_ECALL  7'b1110011
`define OP_OZEL   7'b0001011     // custom-0: dot4 (funct3 = 0), vdotm (funct3 = 1)

// ALU işlemi
`define ALU_ADD   4'd0
`define ALU_SUB   4'd1
`define ALU_AND   4'd2
`define ALU_OR    4'd3
`define ALU_XOR   4'd4
`define ALU_SLL   4'd5
`define ALU_SRL   4'd6
`define ALU_SRA   4'd7
`define ALU_SLT   4'd8
`define ALU_SLTU  4'd9
`define ALU_B     4'd10          // lui: ikinci girişi olduğu gibi geçir
`define ALU_MUL   4'd11
`define ALU_DOT4  4'd12

`endif
