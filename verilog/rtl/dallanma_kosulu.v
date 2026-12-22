// Dallanma koşulu: beq, bne, blt, bge, bltu, bgeu (funct3 seçer; funct3[0] sonucu ters çevirir).
module dallanma_kosulu (
    input  wire [2:0]  f3,
    input  wire [31:0] a, b,
    output wire        tuttu
);
    wire esit   = (a == b);
    wire kucuk  = ($signed(a) < $signed(b));
    wire kucuku = (a < b);
    wire temel  = !f3[2] ? esit : f3[1] ? kucuku : kucuk;
    assign tuttu = temel ^ f3[0];
endmodule
