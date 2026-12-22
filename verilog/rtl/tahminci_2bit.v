// 2-bit doygun sayaç: 0 güçlü alınmaz … 3 güçlü alınır; ≥ 2 ise "alınacak". 64 sayaç, başlangıç 1.
module tahminci_2bit (
    input  wire        clk, rst,
    input  wire [7:2]  pc,                   // IF: hangi dallanma
    output wire        alinacak,
    input  wire        guncelle,             // EX: dallanma çözüldü
    input  wire [7:2]  gun_pc,
    input  wire        alindi
);
    reg [1:0] sayac [0:63];

    wire [1:0] eski = sayac[gun_pc];
    wire [1:0] yeni = alindi ? (eski == 2'd3 ? 2'd3 : eski + 2'd1)
                             : (eski == 2'd0 ? 2'd0 : eski - 2'd1);
    assign alinacak = sayac[pc][1];

    integer i;
    always @(posedge clk) begin
        if (rst) for (i = 0; i < 64; i = i + 1) sayac[i] <= 2'd1;
        else if (guncelle) sayac[gun_pc] <= yeni;
    end
endmodule
