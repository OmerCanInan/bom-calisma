// 32 × 32 bit yazmaç dosyası: 2 okuma, 1 yazma kapısı. x0 her zaman 0.
// "Önce yaz, sonra oku": WB'nin yazdığı değer aynı çevrimde ID'den okunabilir. Python'da bu,
// aşamaları sondan başa işleyerek bedavaya geliyordu; burada karşılaştırıcı + seçici gerekir.
module yazmac_dosyasi (
    input  wire        clk,
    input  wire [4:0]  oku1, oku2,
    output wire [31:0] deger1, deger2,
    input  wire        yaz,
    input  wire [4:0]  rd,
    input  wire [31:0] yazilan
);
    reg [31:0] x [0:31];

    integer i;
    initial for (i = 0; i < 32; i = i + 1) x[i] = 32'd0;

    always @(posedge clk) if (yaz && rd != 0) x[rd] <= yazilan;

    assign deger1 = (oku1 == 0) ? 32'd0 : (yaz && rd == oku1) ? yazilan : x[oku1];
    assign deger2 = (oku2 == 0) ? 32'd0 : (yaz && rd == oku2) ? yazilan : x[oku2];
endmodule
