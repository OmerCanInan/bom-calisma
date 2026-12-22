// 5 aşamalı boru hattı: IF → ID → EX → MEM → WB.  boru_hatti.py'nin donanım karşılığı.
//
//   sinyal öneki = aşama:  f_ (IF)   d_ (ID)   e_ (EX)   m_ (MEM)   w_ (WB)
//   d_*, e_*, m_*, w_* yazmaçları aşamalar arası kayıtlardır (IF/ID, ID/EX, EX/MEM, MEM/WB).
//   *_gecerli = 0 → o aşama boş (kabarcık).
//
// Python'da aşamalar elle sondan başa işleniyordu. Burada sıra yok: hepsi aynı anda çalışır,
// kayıtlar saat kenarında birlikte ilerler.
//
// Bellek adresleri saat kenarından ÖNCE verilir (blok RAM): komut için bir sonraki pc, veri için
// EX'teki ALU sonucu. Böylece okunan değer tam IF ve MEM çevriminde hazırdır.
`include "tanimlar.vh"

module islemci #(
    parameter YONLENDIRME    = 1,            // 0: sonuç yazmaca yazılana kadar bekle
    parameter TAHMIN         = 1,            // 0: yok, 1: 2-bit sayaç, 2: perceptron
    parameter DOT4_VAR       = 1,
    parameter VDOTM_VAR      = 1,
    parameter VDOTM_YAZMAC   = 0,            // 1: vdotm uzunluğu rd'den okunur
    parameter VDOTM_N        = 128,
    parameter PROGRAM        = ""            // komut belleğinin içeriği (.hex)
) (
    input  wire clk, rst,
    output reg  bitti,                       // ecall tamamlandı
    output reg  hata,                        // istisna (geçersiz komut, bellek dışı / hizasız erişim)
    // ölçüm: bu çevrimde ne oldu (testbench sayar)
    output wire olay_tamam, olay_bekleme, olay_bosaltma, olay_ek_cevrim, olay_kosullu, olay_yanlis
);
    // ------------------------------------------------------------ kontrol sinyalleri (aşağıda üretilir)
    wire duzelt;                             // yanlış tahmin: IF ve ID'dekiler çöpe
    wire [31:0] e_gercek;                    // gidilmesi gereken adres
    wire bekle;                              // veri çakışması: ID ve IF yerinde kalır
    wire mesgul;                             // vdotm EX'i tutuyor
    wire hata_simdi, son;
    wire calis = !bitti && !hata;

    // ============================================================ IF
    reg  [31:0] pc;
    reg  getirme_durdu;                      // ecall görüldü: yeni komut getirme
    wire [31:0] f_komut;
    wire f_gecersiz = (pc[1:0] != 0) || (pc[31:14] != 0);
    wire btb_var, btb_atlama, yon;
    wire [31:0] btb_hedef;
    wire [31:0] f_tahmin = (!f_gecersiz && btb_var && (btb_atlama || yon)) ? btb_hedef : pc + 32'd4;
    wire d_ecall_gecti;

    reg [31:0] pc_sonraki;
    always @(*) begin
        if      (rst)                                      pc_sonraki = 32'd0;
        else if (mesgul)                                   pc_sonraki = pc;
        else if (duzelt)                                   pc_sonraki = e_gercek;
        else if (bekle || getirme_durdu || d_ecall_gecti)  pc_sonraki = pc;
        else                                               pc_sonraki = f_tahmin;
    end
    always @(posedge clk) pc <= pc_sonraki;

    komut_bellegi #(.DOSYA(PROGRAM)) u_komut (.clk(clk), .adres(pc_sonraki[13:2]), .komut(f_komut));

    // ============================================================ IF/ID kaydı
    reg         d_gecerli, d_pc_hatali;
    reg  [31:0] d_pc, d_komut, d_tahmin;
    always @(posedge clk) begin
        if (rst || son) begin
            d_gecerli <= 1'b0;
            getirme_durdu <= 1'b0;
        end else if (!mesgul) begin
            if (duzelt) begin
                d_gecerli <= 1'b0;
                getirme_durdu <= 1'b0;
            end else if (!bekle) begin
                d_gecerli <= calis && !getirme_durdu && !d_ecall_gecti;
                if (d_ecall_gecti) getirme_durdu <= 1'b1;
                d_pc <= pc;  d_komut <= f_komut;  d_tahmin <= f_tahmin;  d_pc_hatali <= f_gecersiz;
            end
        end
    end

    // ============================================================ ID
    wire [31:0] d_imm, d_r1, d_r2;
    wire [3:0]  d_alu;
    wire d_yaz, d_b_imm, d_a_pc, d_oku, d_yazb, d_dal, d_jal, d_jalr, d_ecall, d_vdotm, d_okur1, d_okur2, d_gecersiz;
    cozucu #(.DOT4_VAR(DOT4_VAR), .VDOTM_VAR(VDOTM_VAR)) u_cozucu (
        .komut(d_komut), .imm(d_imm), .alu_islem(d_alu), .yaz(d_yaz), .b_imm(d_b_imm), .a_pc(d_a_pc),
        .oku(d_oku), .yazb(d_yazb), .dal(d_dal), .jal(d_jal), .jalr(d_jalr), .ecall(d_ecall),
        .vdotm(d_vdotm), .okur1(d_okur1), .okur2(d_okur2), .gecersiz(d_gecersiz));

    wire [4:0] d_rs1 = d_komut[19:15], d_rs2 = d_komut[24:20], d_rd = d_komut[11:7];
    wire d_hatali = d_pc_hatali || d_gecersiz;

    wire uzunluk_oku;                        // vdotm yazmaç kipi: ID beklerken okuma kapısını ödünç alır
    reg  [4:0]  e_rd;
    reg         w_gecerli, w_yaz, w_ecall;
    reg  [4:0]  w_rd;
    reg  [31:0] w_deger;
    yazmac_dosyasi u_yazmac (
        .clk(clk), .oku1(uzunluk_oku ? e_rd : d_rs1), .oku2(d_rs2), .deger1(d_r1), .deger2(d_r2),
        .yaz(w_gecerli && w_yaz), .rd(w_rd), .yazilan(w_deger));

    // ============================================================ ID/EX kaydı
    reg         e_gecerli, e_hatali;
    reg  [31:0] e_pc, e_tahmin, e_imm, e_r1, e_r2;
    reg  [4:0]  e_rs1, e_rs2;
    reg  [3:0]  e_alu;
    reg  [2:0]  e_f3;
    reg  e_yaz, e_b_imm, e_a_pc, e_oku, e_yazb, e_dal, e_jal, e_jalr, e_ecall, e_vdotm;
    always @(posedge clk) begin
        if (rst || son) e_gecerli <= 1'b0;
        else if (!mesgul) begin
            e_gecerli <= d_gecerli && !duzelt && !bekle;
            e_hatali <= d_hatali;
            e_pc <= d_pc;  e_tahmin <= d_tahmin;  e_imm <= d_imm;  e_r1 <= d_r1;  e_r2 <= d_r2;
            e_rs1 <= d_rs1;  e_rs2 <= d_rs2;  e_rd <= d_rd;  e_alu <= d_alu;  e_f3 <= d_komut[14:12];
            e_yaz <= d_yaz;  e_b_imm <= d_b_imm;  e_a_pc <= d_a_pc;  e_oku <= d_oku;  e_yazb <= d_yazb;
            e_dal <= d_dal;  e_jal <= d_jal;  e_jalr <= d_jalr;  e_ecall <= d_ecall;  e_vdotm <= d_vdotm;
        end
    end

    // ============================================================ EX
    reg         m_gecerli, m_yaz, m_oku, m_ecall, m_hatali;
    reg  [4:0]  m_rd;
    reg  [31:0] m_deger;
    reg  [2:0]  m_f3;
    reg  [1:0]  m_bayt;
    wire m_istisna = m_gecerli && m_hatali;  // bellek dışı / hizasız erişim

    // Yönlendirme: en yeni sonuç önce (MEM), sonra WB, yoksa ID'de okunan.
    // MEM'deki komut yükleme ise buraya gelinmez: load-use beklemesi araya bir çevrim koyar.
    wire m_verir = YONLENDIRME && m_gecerli && m_yaz && m_rd != 0;
    wire w_verir = YONLENDIRME && w_gecerli && w_yaz && w_rd != 0;
    wire [31:0] e_a = (m_verir && m_rd == e_rs1) ? m_deger : (w_verir && w_rd == e_rs1) ? w_deger : e_r1;
    wire [31:0] e_b = (m_verir && m_rd == e_rs2) ? m_deger : (w_verir && w_rd == e_rs2) ? w_deger : e_r2;

    wire [31:0] e_alu_sonuc;
    alu #(.DOT4_VAR(DOT4_VAR)) u_alu (
        .islem(e_alu), .a(e_a_pc ? e_pc : e_a), .b(e_b_imm ? e_imm : e_b), .sonuc(e_alu_sonuc));

    wire e_kosul;
    dallanma_kosulu u_kosul (.f3(e_f3), .a(e_a), .b(e_b), .tuttu(e_kosul));

    wire [31:0] e_pc4    = e_pc + 32'd4;
    wire [31:0] e_adres  = e_a + e_imm;                                   // lw/sw adresi ve jalr hedefi
    wire        e_gitti  = (e_dal && e_kosul) || e_jal || e_jalr;
    assign      e_gercek = e_jalr ? {e_adres[31:1], 1'b0} : e_gitti ? e_pc + e_imm : e_pc4;

    // EX'teki komut gerçekten çalışıyor mu (hatalı değil, önündeki komut istisna vermedi)
    wire e_isler = e_gecerli && !e_hatali && !m_istisna;
    assign duzelt = e_isler && !e_ecall && !e_vdotm && (e_gercek != e_tahmin);

    // ---- vdotm
    wire [31:0] v_sonuc, v_adres, v_kelime;
    wire v_hata;
    generate
        if (VDOTM_VAR) begin : g_vdotm
            vdotm #(.UZUNLUK_YAZMAC(VDOTM_YAZMAC), .SABIT_N(VDOTM_N)) u_vdotm (
                .clk(clk), .rst(rst || son), .istek(e_isler && e_vdotm), .adres1(e_a), .adres2(e_b),
                .uzunluk_oku(uzunluk_oku), .uzunluk(d_r1), .mesgul(mesgul), .sonuc(v_sonuc), .hata(v_hata),
                .bellek_adres(v_adres), .bellek_kelime(v_kelime));
        end else begin : g_vdotm_yok
            assign {uzunluk_oku, mesgul, v_hata} = 3'b000;
            assign v_sonuc = 32'd0;
            assign v_adres = 32'd0;
        end
    endgenerate

    wire [31:0] e_deger = (e_jal || e_jalr) ? e_pc4 : e_vdotm ? v_sonuc : e_alu_sonuc;

    // ---- veri belleği: adres EX'in sonunda verilir, okunan değer MEM'de hazırdır
    wire e_hizasiz = (e_f3[1:0] == 2'b01 && e_adres[0]) || (e_f3[1:0] == 2'b10 && e_adres[1:0] != 0);
    wire e_erisim_hatasi = (e_oku || e_yazb) && (e_hizasiz || e_adres[31:16] != 0);
    wire [3:0] e_bayt_maske = (e_f3[1:0] == 2'b00) ? 4'b0001 << e_adres[1:0]
                            : (e_f3[1:0] == 2'b01) ? 4'b0011 << e_adres[1:0] : 4'b1111;
    wire [3:0] e_bellek_yaz = (e_isler && e_yazb && !e_erisim_hatasi && !rst) ? e_bayt_maske : 4'b0000;
    wire [31:0] e_yazilan = (e_f3[1:0] == 2'b00) ? {4{e_b[7:0]}} : (e_f3[1:0] == 2'b01) ? {2{e_b[15:0]}} : e_b;
    wire [15:2] bellek_adres = (VDOTM_VAR && e_vdotm) ? v_adres[15:2] : e_adres[15:2];
    veri_bellegi u_veri (.clk(clk), .adres(bellek_adres), .yaz(e_bellek_yaz), .yazilan(e_yazilan), .okunan(v_kelime));

    // ============================================================ EX/MEM kaydı
    always @(posedge clk) begin
        if (rst || son) m_gecerli <= 1'b0;
        else m_gecerli <= e_isler && !mesgul;
        m_hatali <= e_erisim_hatasi;
        m_yaz <= e_yaz;  m_oku <= e_oku;  m_ecall <= e_ecall;  m_rd <= e_rd;  m_deger <= e_deger;
        m_f3 <= e_f3;  m_bayt <= e_adres[1:0];
    end

    // ============================================================ MEM
    wire [31:0] m_kaymis = v_kelime >> {m_bayt, 3'b000};
    wire [31:0] m_yuklenen = (m_f3[1:0] == 2'b00) ? {{24{!m_f3[2] && m_kaymis[7]}},  m_kaymis[7:0]}
                           : (m_f3[1:0] == 2'b01) ? {{16{!m_f3[2] && m_kaymis[15]}}, m_kaymis[15:0]}
                           : v_kelime;

    // ============================================================ MEM/WB kaydı ve WB
    always @(posedge clk) begin
        if (rst || son) w_gecerli <= 1'b0;
        else w_gecerli <= m_gecerli;
        w_yaz <= m_yaz;  w_rd <= m_rd;  w_ecall <= m_ecall;
        w_deger <= m_oku ? m_yuklenen : m_deger;
    end

    // ============================================================ çakışma denetimi (ID)
    // ID'deki komut r'ye yazacak bir komutun sonucunu istiyor mu?
    wire e_cakisir = e_gecerli && e_yaz && e_rd != 0 &&
        ((d_okur1 && d_rs1 == e_rd) || (d_okur2 && d_rs2 == e_rd) || (VDOTM_YAZMAC && d_vdotm && d_rd == e_rd));
    wire m_cakisir = m_gecerli && m_yaz && m_rd != 0 &&
        ((d_okur1 && d_rs1 == m_rd) || (d_okur2 && d_rs2 == m_rd) || (VDOTM_YAZMAC && d_vdotm && d_rd == m_rd));
    assign bekle = d_gecerli && !d_hatali && (YONLENDIRME ? (e_cakisir && e_oku) : (e_cakisir || m_cakisir));
    assign d_ecall_gecti = d_gecerli && !d_hatali && d_ecall && !bekle;

    // ============================================================ dallanma tahmini
    wire tahmin_guncelle = e_isler && e_dal;
    generate
        if (TAHMIN == 0) begin : g_tahmin_yok
            assign {btb_var, btb_atlama, yon} = 3'b000;
            assign btb_hedef = 32'd0;
        end else begin : g_tahmin
            hedef_tamponu u_btb (
                .clk(clk), .rst(rst), .pc(pc[13:2]), .bulundu(btb_var), .atlama(btb_atlama), .hedef(btb_hedef),
                .yaz(e_isler && e_gitti), .yaz_pc(e_pc[13:2]), .yaz_atlama(!e_dal), .yaz_hedef(e_gercek));
            if (TAHMIN == 1)
                tahminci_2bit u_yon (.clk(clk), .rst(rst), .pc(pc[7:2]), .alinacak(yon),
                                     .guncelle(tahmin_guncelle), .gun_pc(e_pc[7:2]), .alindi(e_kosul));
            else
                tahminci_perceptron u_yon (.clk(clk), .rst(rst), .pc(pc[7:2]), .alinacak(yon),
                                           .guncelle(tahmin_guncelle), .gun_pc(e_pc[7:2]), .alindi(e_kosul));
        end
    endgenerate

    // ============================================================ bitiş ve istisna
    assign hata_simdi = m_istisna || (e_gecerli && e_hatali) || (mesgul && v_hata);
    assign son = hata_simdi || (w_gecerli && w_ecall);
    always @(posedge clk) begin
        if (rst) {bitti, hata} <= 2'b00;
        else begin
            if (hata_simdi) hata <= 1'b1;
            else if (w_gecerli && w_ecall) bitti <= 1'b1;
        end
    end

    assign olay_tamam     = w_gecerli;
    assign olay_ek_cevrim = mesgul && !hata_simdi;
    assign olay_bosaltma  = duzelt && !hata_simdi;                        // her biri 2 çevrim
    assign olay_bekleme   = bekle && !duzelt && !mesgul && !hata_simdi;
    assign olay_kosullu   = tahmin_guncelle && !hata_simdi;
    assign olay_yanlis    = duzelt && e_dal && !hata_simdi;
endmodule
