// Perceptron tahmincisi: y = w0 + Σ w_i · h_i ; y ≥ 0 → "alınacak". 64 satır × 13 ağırlık × 8 bit.
// h_i: son 12 dallanmanın sonucu (1 alındı = +1, 0 alınmadı = −1). ±1 ile çarpma = topla / çıkar.
// Öğrenme: yanıldıysa ya da |y| ≤ 37 ise her ağırlık sonuç yönünde 1 adım (−128..127'de doyar).
module tahminci_perceptron (
    input  wire        clk, rst,
    input  wire [7:2]  pc,
    output wire        alinacak,
    input  wire        guncelle,
    input  wire [7:2]  gun_pc,
    input  wire        alindi
);
    localparam G = 12;
    localparam signed [11:0] ESIK = 12'sd37;     // int(1,93 × 12 + 14)

    reg [8*(G+1)-1:0] w [0:63];
    reg [G-1:0]       gecmis;                    // bit 0 = en yeni

    function signed [11:0] skor(input [8*(G+1)-1:0] satir, input [G-1:0] h);
        integer k;
        reg signed [7:0] ag;
        begin
            ag = satir[7:0];
            skor = ag;
            for (k = 1; k <= G; k = k + 1) begin
                ag = satir[8*k +: 8];
                skor = h[k-1] ? skor + ag : skor - ag;
            end
        end
    endfunction

    function [7:0] adim(input signed [7:0] ag, input arti);
        adim = arti ? (ag == 8'sd127 ? ag : ag + 8'sd1) : (ag == -8'sd128 ? ag : ag - 8'sd1);
    endfunction

    wire [8*(G+1)-1:0] eski = w[gun_pc];
    wire signed [11:0] y    = skor(eski, gecmis);
    wire ogren = (y[11] == alindi) || (y <= ESIK && y >= -ESIK);   // y[11] = 1: y < 0, "alınmaz" demişti

    reg [8*(G+1)-1:0] yeni;
    integer j;
    always @(*) begin
        yeni = eski;
        if (ogren) begin
            yeni[7:0] = adim(eski[7:0], alindi);
            for (j = 1; j <= G; j = j + 1)
                yeni[8*j +: 8] = adim(eski[8*j +: 8], alindi == gecmis[j-1]);
        end
    end

    wire [G-1:0]       h_simdi = guncelle ? {gecmis[G-2:0], alindi} : gecmis;
    wire [8*(G+1)-1:0] w_simdi = (guncelle && gun_pc == pc) ? yeni : w[pc];
    wire signed [11:0] y_if    = skor(w_simdi, h_simdi);
    assign alinacak = !y_if[11];

    integer i;
    always @(posedge clk) begin
        if (rst) begin
            gecmis <= {G{1'b0}};
            for (i = 0; i < 64; i = i + 1) w[i] <= {8*(G+1){1'b0}};
        end else if (guncelle) begin
            gecmis <= {gecmis[G-2:0], alindi};
            w[gun_pc] <= yeni;
        end
    end
endmodule
