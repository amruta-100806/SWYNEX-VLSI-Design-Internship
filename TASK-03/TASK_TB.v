
`timescale 1ns / 1ps

module TASK3_TB;

    reg clk;
    reg rst;
    reg enable;
    reg a;
    reg b;

    wire y;

    // Instantiate the Task 02 digital controller
    TASK2 uut (
        .clk(clk),
        .rst(rst),
        .enable(enable),
        .a(a),
        .b(b),
        .y(y)
    );

    // Generate clock
    initial begin
        clk = 0;
        forever #5 clk = ~clk;
    end

    // Apply inputs and compare expected output
    task check_output;
        input test_rst;
        input test_enable;
        input test_a;
        input test_b;
        input expected_y;

        begin
            @(negedge clk);

            rst = test_rst;
            enable = test_enable;
            a = test_a;
            b = test_b;

            @(posedge clk);
            #1;

            if (y !== expected_y)
                $display("FAIL: rst=%b enable=%b a=%b b=%b Expected=%b Observed=%b",
                         rst, enable, a, b, expected_y, y);
            else
                $display("PASS: rst=%b enable=%b a=%b b=%b Expected=%b Observed=%b",
                         rst, enable, a, b, expected_y, y);
        end
    endtask

    initial begin

        $display("Starting TASK 03 Testbench");

        // Test 1: Normal operation
        check_output(0, 1, 1, 1, 1);

        // Test 2: Reset operation
        check_output(1, 1, 1, 1, 0);

        // Test 3: Controller disabled
        check_output(0, 0, 1, 1, 0);

        // Test 4: Input A is zero
        check_output(0, 1, 0, 1, 0);

        // Test 5: Input B is zero
        check_output(0, 1, 1, 0, 0);

        // Test 6: Missing/unknown input (synthetic X case)
        check_output(0, 1, 1'bx, 1, 1'bx);

        $display("TASK 03 Simulation Completed");

        $finish;
    end

endmodule
