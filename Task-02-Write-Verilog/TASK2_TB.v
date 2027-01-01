
`timescale 1ns / 1ps

module TASK2_TB;

reg clk, rst, enable, a, b;
wire y;

TASK2 dut(
    .clk(clk),
    .rst(rst),
    .enable(enable),
    .a(a),
    .b(b),
    .y(y)
);

initial begin
    clk = 0;
end

always #5 clk = ~clk;

initial begin
    rst = 0;
    enable = 1;
    a = 1;
    b = 1;

    #10;

    if (y == 1'b1)
        $display("NORMAL CASE: PASS, y = %b", y);
    else
        $display("NORMAL CASE: FAIL, y = %b", y);

    #5;
    $finish;
end

endmodule
