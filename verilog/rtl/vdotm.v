// vdotm sıralayıcısı (CISC): rd = Σ bellek[adres1+i] · bellek[adres2+i], i = 0..n−1 (işaretli bayt).
//
//   HAZIRLIK → (UZUNLUK) → [ OKU1 → OKU2 → CARP ] × n → SON_TOPLA → BITTI
//       1           +1              3n                       1          1       = 3 + 3n (yazmaç kipi +1)
//
// Tek veri belleği kapısı olduğu için iki sayı iki ayrı çevrimde okunur. Çarpım ara kayda yazılır,
// bir sonraki çevrimde toplanır (SON_TOPLA bunun için). mesgul = 1 iken boru hattı bekler.
module vdotm #(
    parameter UZUNLUK_YAZMAC = 0,            // 0: uzunluk hep SABIT_N, 1: rd'nin eski değeri
    parameter SABIT_N = 128
) (
    input  wire        clk, rst,
    input  wire        istek,                // EX'te vdotm var
    input  wire [31:0] adres1, adres2,
    output wire        uzunluk_oku,          // yazmaç kipi: bu çevrimde rd okunuyor
    input  wire [31:0] uzunluk,
    output wire        mesgul,
    output wire [31:0] sonuc,
    output wire        hata,                 // geçersiz uzunluk ya da bellek dışı adres
    output wire [31:0] bellek_adres,
    input  wire [31:0] bellek_kelime
);
    localparam HAZIRLIK = 3'd0, UZUNLUK = 3'd1, OKU1 = 3'd2, OKU2 = 3'd3, CARP = 3'd4,
               SON_TOPLA = 3'd5, BITTI = 3'd6;

    reg [2:0]         durum;
    reg [31:0]        g1, g2, toplam;        // göstergeler, toplam
    reg [12:0]        kalan;
    reg signed [7:0]  sayi1;
    reg signed [15:0] carpim;
    reg [1:0]         secim;                 // okunan kelimenin hangi baytı

    wire signed [7:0]  bayt = bellek_kelime[8*secim +: 8];
    wire signed [31:0] carpim_u = {{16{carpim[15]}}, carpim};

    assign uzunluk_oku  = (durum == UZUNLUK);
    assign mesgul       = istek && durum != BITTI;
    assign sonuc        = toplam;
    assign bellek_adres = (durum == OKU2) ? g2 : g1;
    assign hata = (durum == UZUNLUK && uzunluk > 32'd4096)
               || ((durum == OKU1 || durum == OKU2) && bellek_adres[31:16] != 0);

    always @(posedge clk) begin
        if (rst) durum <= HAZIRLIK;
        else case (durum)
            HAZIRLIK: if (istek) begin
                g1 <= adres1;  g2 <= adres2;  toplam <= 32'd0;  carpim <= 16'd0;
                kalan <= SABIT_N;
                durum <= UZUNLUK_YAZMAC ? UZUNLUK : (SABIT_N == 0 ? SON_TOPLA : OKU1);
            end
            UZUNLUK: begin
                kalan <= uzunluk[12:0];
                durum <= (uzunluk == 0) ? SON_TOPLA : OKU1;
            end
            OKU1: begin                      // 1. sayının adresi verildi; önceki çarpım toplanıyor
                secim  <= g1[1:0];
                toplam <= toplam + carpim_u;
                durum  <= OKU2;
            end
            OKU2: begin                      // 1. sayı geldi; 2. sayının adresi verildi
                sayi1 <= bayt;
                secim <= g2[1:0];
                durum <= CARP;
            end
            CARP: begin                      // 2. sayı geldi
                carpim <= sayi1 * bayt;
                g1 <= g1 + 1;  g2 <= g2 + 1;  kalan <= kalan - 1;
                durum <= (kalan == 1) ? SON_TOPLA : OKU1;
            end
            SON_TOPLA: begin
                toplam <= toplam + carpim_u;
                durum  <= BITTI;
            end
            default: durum <= HAZIRLIK;      // BITTI: sonuç EX/MEM kaydına geçti
        endcase
    end
endmodule
