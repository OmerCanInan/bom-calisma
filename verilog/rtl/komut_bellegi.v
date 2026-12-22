// Komut belleği (Harvard): 16 KB, yalnızca okunur, saatli okuma (FPGA blok RAM'i).
// Adres saat kenarından önce verilir, komut kenardan sonra hazırdır. Bu yüzden islemci.v buraya pc'yi
// değil, bir SONRAKİ pc'yi verir: komut IF çevriminin başında elde olur, fazladan çevrim harcanmaz.
module komut_bellegi #(
    parameter DOSYA = ""                     // sentezde programın .hex dosyası; testte testbench yükler
) (
    input  wire        clk,
    input  wire [11:0] adres,                // kelime adresi (bayt adresi / 4)
    output reg  [31:0] komut
);
    reg [31:0] bellek [0:4095];

    generate
        if (DOSYA != "") initial $readmemh(DOSYA, bellek);
    endgenerate

    always @(posedge clk) komut <= bellek[adres];
endmodule
