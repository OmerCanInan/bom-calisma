// Hedef tamponu (BTB): "bu adreste daha önce dallanan bir komut vardı, hedefi şuydu". 64 satır.
// IF'te komut henüz çözülmediği için yalnızca adresine bakılır.
// EX aynı çevrimde aynı satırı yazıyorsa IF eski değeri okur; bu sonucu değiştirmez: satır zaten aynıysa
// yazılan da aynıdır, değilse EX'teki komut yanlış tahmin edilmiştir ve IF'teki komut nasılsa atılır.
module hedef_tamponu (
    input  wire        clk, rst,
    input  wire [13:2] pc,                   // IF: aranan adres
    output wire        bulundu,
    output wire        atlama,               // 1: koşulsuz (jal/jalr), 0: koşullu dallanma
    output wire [31:0] hedef,
    input  wire        yaz,                  // EX: alınan dallanma/atlama
    input  wire [13:2] yaz_pc,
    input  wire        yaz_atlama,
    input  wire [31:0] yaz_hedef
);
    reg [63:0] dolu;
    reg [38:0] tablo [0:63];                 // {etiket[5:0], atlama, hedef[31:0]}

    wire [38:0] satir = tablo[pc[7:2]];
    assign bulundu = dolu[pc[7:2]] && (satir[38:33] == pc[13:8]);
    assign atlama  = satir[32];
    assign hedef   = satir[31:0];

    always @(posedge clk) begin
        if (rst) dolu <= 64'd0;
        else if (yaz) dolu[yaz_pc[7:2]] <= 1'b1;
        if (yaz) tablo[yaz_pc[7:2]] <= {yaz_pc[13:8], yaz_atlama, yaz_hedef};
    end
endmodule
