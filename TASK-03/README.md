# TASK 03 – SIMULATE TESTBENCH

## 1. Project Overview
**Project Name:** Digital Controller Simulation

**Task:** Simulate Testbench

**Internship:** SWYNEX VLSI Design Internship

The objective of this task is to simulate a Verilog testbench for a digital controller, verify its functionality under different input conditions, and compare expected outputs with observed simulation outputs.

## 2. Tools and Technologies Used
- Xilinx Vivado
- Verilog HDL
- Vivado Behavioral Simulator

## 3. Design Description
The digital controller takes four inputs:
- `rst` – Reset signal
- `enable` – Enable signal
- `a` – Input A
- `b` – Input B

It produces one output:
- `y` – Controller output

The controller follows the logic:

`y = a AND b AND enable`

When reset is HIGH, the output is forced to LOW.

The design uses positive-edge-triggered synchronous operation.

## 4. Testbench Implementation
A Verilog testbench named `TASK3_TB.v` was created to verify the Task 02 digital controller.

A clock signal with a 10 ns period was generated. Different input combinations were applied at the negative edge of the clock, and the output was checked after the positive edge.

The testbench compares expected and observed outputs using case inequality (`!==`) and displays PASS or FAIL messages in the simulation console.

## 5. Validation Scenarios

The following scenarios are included:

1. **Normal Input:** Checks whether the controller produces HIGH output when reset is inactive and enable, A and B are HIGH.
2. **Missing or Unknown Input:** Applies an unknown value (`X`) to input A to observe the simulator's handling of an undefined input.
3. **Constraint Violation:** Disables the controller while both inputs A and B are HIGH and checks whether the output remains LOW.

Additional test cases include reset operation and individual input conditions.

## 6. Assumptions and Decisions
- Reset is active HIGH.
- Reset is synchronous and operates on the positive edge of the clock.
- All controller inputs and outputs are single-bit digital signals.
- The clock period is 10 ns.
- Unknown input (`X`) is used as a synthetic simulation case.
- The original Task 02 Verilog design is retained.
- Expected outputs are determined using the defined digital controller logic.
- No external hardware or real-world client data is used.

## 7. Validation and Evidence
The testbench checks the controller output against the expected output for each test case.

Validation results are recorded using the supplied validation template with the following fields:
- Test ID
- Test case
- Expected output
- Observed output
- Pass/Fail status
- Evidence

Simulation console output and waveform screenshots are maintained as supporting evidence.

## 8. Limitations
- The project is limited to RTL-level functional simulation.
- No physical FPGA implementation or hardware testing is performed.
- Unknown input testing represents simulation behaviour and does not establish real hardware behaviour.
- Power consumption, propagation delay and physical timing performance are not evaluated.

## 9. Conclusion
The Verilog testbench provides a method to verify the functionality of the digital controller under normal operating conditions, reset conditions, disabled operation and unknown input conditions.

Expected and observed outputs are compared to identify any functional mismatches. The simulation and validation evidence support the functional verification of the digital controller.

## 10. Project Files
- `TASK2.v` – Digital controller RTL design.
- `TASK3_TB.v` – Verilog simulation testbench.
- `validation-results.csv` – Validation results.
- `README.md` – Project explanation and documentation.
- `Evidence/` – Simulation screenshots and validation evidence.
