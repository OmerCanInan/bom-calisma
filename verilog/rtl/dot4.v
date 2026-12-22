// dot4: iki yazmacın 4'er işaretli baytını karşılıklı çarpıp toplar (tek çevrim).
// Python'da 4 turluk döngüydü; burada yan yana duran 4 çarpıcı, hepsi aynı anda çalışır.
module dot4 (
    input  wire [31:0] a, b,
    output wire [31:0] y
);
    wire signed [15:0] p0 = $signed(a[7:0])   * $signed(b[7:0]);
    wire signed [15:0] p1 = $signed(a[15:8])  * $signed(b[15:8]);
    wire signed [15:0] p2 = $signed(a[23:16]) * $signed(b[23:16]);
    wire signed [15:0] p3 = $signed(a[31:24]) * $signed(b[31:24]);
    wire signed [17:0] toplam = p0 + p1 + p2 + p3;
    assign y = {{14{toplam[17]}}, toplam};
endmodule
