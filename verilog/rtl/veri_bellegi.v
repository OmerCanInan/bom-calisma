// Veri belleği (Harvard): 64 KB, saatli okuma, bayt bayt yazılabilir (sb / sh / sw).
// Little-endian: kelimenin en sağdaki baytı en küçük adrestedir.
module veri_bellegi (
    input  wire        clk,
    input  wire [13:0] adres,                // kelime adresi
    input  wire [3:0]  yaz,                  // hangi baytlar yazılacak
    input  wire [31:0] yazilan,
    output reg  [31:0] okunan
);
    reg [31:0] bellek [0:16383];

    always @(posedge clk) begin
        if (yaz[0]) bellek[adres][7:0]   <= yazilan[7:0];
        if (yaz[1]) bellek[adres][15:8]  <= yazilan[15:8];
        if (yaz[2]) bellek[adres][23:16] <= yazilan[23:16];
        if (yaz[3]) bellek[adres][31:24] <= yazilan[31:24];
        okunan <= bellek[adres];
    end
endmodule
