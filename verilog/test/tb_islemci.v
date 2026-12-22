// Testbench: programı ve veriyi .hex dosyasından yükler, işlemciyi çalıştırır, sonucu dosyaya yazar.
//   vvp islemci.vvp +komut=k.hex +veri=v.hex +cikti=c.txt +bellek=b.hex [+dalga=d.vcd]
// Karşılaştırmayı dogrula.py yapar.
`timescale 1ns/1ps
module tb_islemci;
    parameter YONLENDIRME = 1, TAHMIN = 1, VDOTM_YAZMAC = 0;

    reg clk = 0, rst = 1;
    always #5 clk = ~clk;

    wire bitti, hata, o_tamam, o_bekleme, o_bosaltma, o_ek, o_kosullu, o_yanlis;
    islemci #(.YONLENDIRME(YONLENDIRME), .TAHMIN(TAHMIN), .VDOTM_YAZMAC(VDOTM_YAZMAC)) dut (
        .clk(clk), .rst(rst), .bitti(bitti), .hata(hata), .olay_tamam(o_tamam), .olay_bekleme(o_bekleme),
        .olay_bosaltma(o_bosaltma), .olay_ek_cevrim(o_ek), .olay_kosullu(o_kosullu), .olay_yanlis(o_yanlis));

    reg [1023:0] ad;
    integer cevrim = 0, komut = 0, bekleme = 0, bosaltma = 0, ek = 0, kosullu = 0, yanlis = 0, f, i;

    initial begin
        #1;                                                   // bellek ilklemelerinden sonra yükle
        if ($value$plusargs("komut=%s", ad)) $readmemh(ad, dut.u_komut.bellek);
        if ($value$plusargs("veri=%s", ad))  $readmemh(ad, dut.u_veri.bellek);
        if ($value$plusargs("dalga=%s", ad)) begin $dumpfile(ad); $dumpvars(0, tb_islemci); end
        repeat (2) @(posedge clk);
        #1 rst = 0;
    end

    // Çevrimin ortasında (sinyaller oturmuşken) say
    always @(negedge clk) if (!rst) begin
        if (!bitti && !hata) begin
            cevrim   = cevrim + 1;       komut   = komut + o_tamam;
            bekleme  = bekleme + o_bekleme;  bosaltma = bosaltma + 2 * o_bosaltma;
            ek       = ek + o_ek;            kosullu  = kosullu + o_kosullu;   yanlis = yanlis + o_yanlis;
        end
        if (bitti || hata || cevrim > 2000000) begin
            if ($value$plusargs("cikti=%s", ad)) begin
                f = $fopen(ad, "w");
                $fdisplay(f, "%0d %0d %0d %0d %0d %0d %0d %0d %0d", bitti, hata, cevrim, komut, bekleme, bosaltma, ek, kosullu, yanlis);
                for (i = 0; i < 32; i = i + 1) $fdisplay(f, "%0d", $signed(dut.u_yazmac.x[i]));
                $fclose(f);
            end
            if ($value$plusargs("bellek=%s", ad)) $writememh(ad, dut.u_veri.bellek);
            $finish;
        end
    end
endmodule
