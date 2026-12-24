// Çözücü (ID): 32-bit komuttan sabit sayıyı ve kontrol sinyallerini çıkarır.
// Ders kitabındaki Control + ALU control + Imm Gen kutularının birleşimi; tek_cevrimli_islemci.py'deki
// KONTROL tablosu + cozumle() fonksiyonunun karşılığı.
`include "tanimlar.vh"

module cozucu #(
    parameter DOT4_VAR = 1, VDOTM_VAR = 1    // 0: komut yok sayılır (geçersiz), donanımı da üretilmez
) (
    input  wire [31:0] komut,
    output reg  [31:0] imm,
    output reg  [3:0]  alu_islem,
    output reg         yaz,                  // RegWrite
    output reg         b_imm,                // ALUSrc: ikinci giriş imm mi
    output reg         a_pc,                 // ilk giriş pc mi (auipc)
    output reg         oku,                  // MemRead
    output reg         yazb,                 // MemWrite
    output reg         dal,                  // koşullu dallanma
    output reg         jal, jalr,
    output reg         ecall,
    output reg         vdotm,
    output reg         okur1, okur2,         // rs1 / rs2 gerçekten okunuyor mu (çakışma denetimi)
    output reg         gecersiz
);
    wire [6:0] op = komut[6:0];
    wire [2:0] f3 = komut[14:12];
    wire [6:0] f7 = komut[31:25];

    wire [31:0] imm_i = {{20{komut[31]}}, komut[31:20]};
    wire [31:0] imm_s = {{20{komut[31]}}, komut[31:25], komut[11:7]};
    wire [31:0] imm_b = {{19{komut[31]}}, komut[31], komut[7], komut[30:25], komut[11:8], 1'b0};
    wire [31:0] imm_u = {komut[31:12], 12'd0};
    wire [31:0] imm_j = {{11{komut[31]}}, komut[31], komut[19:12], komut[20], komut[30:21], 1'b0};

    // R ve I biçimlerinde ortak: funct3 → işlem
    reg [3:0] f3_islem;
    always @(*) case (f3)
        3'b000: f3_islem = `ALU_ADD;
        3'b001: f3_islem = `ALU_SLL;
        3'b010: f3_islem = `ALU_SLT;
        3'b011: f3_islem = `ALU_SLTU;
        3'b100: f3_islem = `ALU_XOR;
        3'b101: f3_islem = `ALU_SRL;
        3'b110: f3_islem = `ALU_OR;
        3'b111: f3_islem = `ALU_AND;
    endcase

    always @(*) begin
        imm = imm_i;  alu_islem = `ALU_ADD;
        {yaz, b_imm, a_pc, oku, yazb, dal, jal, jalr, ecall, vdotm, okur1, okur2, gecersiz} = 13'd0;
        case (op)
            `OP_R: begin
                {yaz, okur1, okur2} = 3'b111;
                alu_islem = f3_islem;
                if      (f7 == 7'b0100000 && f3 == 3'b000) alu_islem = `ALU_SUB;
                else if (f7 == 7'b0100000 && f3 == 3'b101) alu_islem = `ALU_SRA;
                else if (f7 == 7'b0000001 && f3 == 3'b000) alu_islem = `ALU_MUL;
                else if (f7 != 7'b0000000)                 gecersiz  = 1'b1;
            end
            `OP_I_ALU: begin
                {yaz, b_imm, okur1} = 3'b111;
                alu_islem = f3_islem;
                if (f3 == 3'b001 && f7 != 7'b0000000) gecersiz = 1'b1;
                if (f3 == 3'b101) begin
                    if      (f7 == 7'b0100000) alu_islem = `ALU_SRA;
                    else if (f7 != 7'b0000000) gecersiz  = 1'b1;
                end
            end
            `OP_YUKLE: begin
                {yaz, b_imm, oku, okur1} = 4'b1111;
                gecersiz = (f3 == 3'b011) || (f3[2:1] == 2'b11);
            end
            `OP_SAKLA: begin
                {b_imm, yazb, okur1, okur2} = 4'b1111;
                imm = imm_s;
                gecersiz = (f3 > 3'b010);
            end
            `OP_DALLAN: begin
                {dal, okur1, okur2} = 3'b111;
                imm = imm_b;
                gecersiz = (f3[2:1] == 2'b01);
            end
            `OP_JAL:   begin {yaz, jal} = 2'b11;                imm = imm_j; end
            `OP_JALR:  begin {yaz, b_imm, jalr, okur1} = 4'b1111; gecersiz = (f3 != 0); end
            `OP_LUI:   begin {yaz, b_imm} = 2'b11;              imm = imm_u; alu_islem = `ALU_B; end
            `OP_AUIPC: begin {yaz, b_imm, a_pc} = 3'b111;       imm = imm_u; end
            `OP_ECALL: begin ecall = 1'b1;                      gecersiz = (komut != 32'h00000073); end
            `OP_OZEL: begin
                {yaz, okur1, okur2} = 3'b111;
                alu_islem = `ALU_DOT4;
                vdotm     = (VDOTM_VAR != 0) && (f3 == 3'b001);
                gecersiz  = (f7 != 0) || !((DOT4_VAR != 0 && f3 == 3'b000) || (VDOTM_VAR != 0 && f3 == 3'b001));
            end
            default: gecersiz = 1'b1;
        endcase
    end
endmodule
