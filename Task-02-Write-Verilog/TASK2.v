
module TASK2(
    input rst,
    input enable,
    input clk,
    input a,
    input b,
    output reg y
);

    always @(posedge clk)
    begin
        if (rst == 1)
            y <= 1'b0;
        else
            y <= a & b & enable;
    end

endmodule
