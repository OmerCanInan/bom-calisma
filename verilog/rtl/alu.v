// ALU: iki 32-bit girişten sonucu üretir. Taşma kendiliğinden sarılır (Python'daki sar32).
`include "tanimlar.vh"

module alu #(
    parameter DOT4_VAR = 1
) (
    input  wire [3:0]  islem,
    input  wire [31:0] a, b,
    output reg  [31:0] sonuc
);
    wire [31:0] carpim = a * b;              // alt 32 bit
    wire [31:0] dot4_sonuc;
    generate
        if (DOT4_VAR) dot4 u_dot4 (.a(a), .b(b), .y(dot4_sonuc));
        else          assign dot4_sonuc = 32'd0;
    endgenerate

    always @(*) case (islem)
        `ALU_ADD:  sonuc = a + b;
        `ALU_SUB:  sonuc = a - b;
        `ALU_AND:  sonuc = a & b;
        `ALU_OR:   sonuc = a | b;
        `ALU_XOR:  sonuc = a ^ b;
        `ALU_SLL:  sonuc = a << b[4:0];
        `ALU_SRL:  sonuc = a >> b[4:0];
        `ALU_SRA:  sonuc = $signed(a) >>> b[4:0];
        `ALU_SLT:  sonuc = {31'd0, $signed(a) < $signed(b)};
        `ALU_SLTU: sonuc = {31'd0, a < b};
        `ALU_B:    sonuc = b;
        `ALU_MUL:  sonuc = carpim;
        default:   sonuc = dot4_sonuc;
    endcase
endmodule
