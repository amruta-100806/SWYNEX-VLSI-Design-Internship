# SWYNEX VLSI Design Internship – Task 02
## Verilog-Based Digital Logic Implementation and Validation

### 1. Project Overview

This task involves designing and implementing a small synthesizable digital logic module using Verilog HDL. The module accepts four inputs: reset, enable, input A, and input B, and generates a single output based on the specified logic conditions.

The design was implemented and simulated using Xilinx Vivado. Python was additionally used to validate normal, missing, and invalid input data.

### 2. Objective

- Implement the specified digital logic using synthesizable Verilog.
- Verify the functionality through Vivado behavioral simulation.
- Validate missing and constraint-violating input data.
- Document expected and observed results for the validation cases.

### 3. Tools and Technologies Used

| Tool | Purpose |
|---|---|
| Verilog HDL | Digital logic implementation |
| Xilinx Vivado | RTL design and behavioral simulation |
| Python 3 | Input validation |
| CSV | Input data and validation reports |
| Visual Studio Code / Text Editor | Source code editing |

### 4. Logic Description

The module has four input signals:

- `rst` – Reset signal
- `enable` – Enable signal
- `a` – Input A
- `b` – Input B
- `clk` – Clock signal

The output is generated according to the following Boolean expression:

**Y = NOT(rst) AND enable AND a AND b**

The output becomes HIGH only when:
- Reset = 0
- Enable = 1
- Input A = 1
- Input B = 1

For all other valid binary input combinations, the output is LOW.

The design uses positive-edge-triggered sequential logic and a synchronous active-high reset.

### 5. Implementation

The logic was implemented in Verilog using an `always @(posedge clk)` block.

The design uses:
- An active-high synchronous reset.
- Non-blocking assignment (`<=`) for sequential logic.
- AND logic to generate the output.

The synthesizable source file is `TASK2.v`.

### 6. Verification and Validation

The design and input validation were checked using three test scenarios.

| Test ID | Test Scenario | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | ACCEPT, output = 1 | ACCEPT, output = 1 | PASS |
| T02 | Missing or empty input | REJECT: Missing input | REJECT: Missing input | PASS |
| T03 | Constraint violation | REJECT: Invalid input | REJECT: Invalid input | PASS |

#### T01 – Normal Input

The inputs were applied in Vivado behavioral simulation:

- rst = 0
- enable = 1
- a = 1
- b = 1

The observed output was `y = 1`, matching the expected result.

#### T02 – Missing or Empty Input

An empty input value was provided for input A.

The Python validation script detected the missing value and rejected the record before it could be passed to the RTL module.

#### T03 – Constraint Violation

An invalid value (`2`) was provided for input A.

Since the input signals are defined as single-bit binary signals, only 0 and 1 are permitted. The Python validation script detected the invalid value and rejected the record.

### 7. Input Validation Methodology

A Python script named `input_validation.py` was developed using the built-in CSV library.

The script performs the following checks:

1. Checks whether required inputs are missing.
2. Checks whether input values belong to the permitted binary range (0 or 1).
3. Accepts valid inputs.
4. Rejects missing or invalid inputs.
5. Calculates the expected output for valid inputs.
6. Generates a validation report named `validation_results.csv`.

### 8. Execution Steps

**Verilog Simulation:**

1. Open the Vivado project.
2. Add `TASK2.v` as the design source.
3. Add `TASK2_TB.v` as the simulation source.
4. Set the testbench as the simulation top.
5. Run Behavioral Simulation.
6. Verify the output in the waveform and Tcl Console.

**Python Validation:**

1. Open the terminal in the folder containing `input_validation.py`.
2. Execute:

   `python input_validation.py`

3. Observe the validation results in the terminal.
4. Open the generated `validation_results.csv` report.

### 9. Assumptions and Limitations

**Assumptions:**
- All four input signals are single-bit binary values.
- Valid input values are restricted to 0 and 1.
- Reset is active HIGH and synchronous.
- Output updates on the rising edge of the clock.
- The Python validation stage checks input data before it reaches the RTL module.

**Limitations:**
- The RTL module does not independently detect missing or out-of-range CSV values.
- Input validation is performed separately using Python.
- The Python validation script currently uses predefined test records rather than directly reading the original practice-data.csv file.
- The design was verified through behavioral simulation and does not include physical FPGA hardware testing.

### 10. Deliverables

- `TASK2.v` – Synthesizable Verilog source.
- `TASK2_TB.v` – Simulation testbench.
- `input_validation.py` – Python input validation script.
- `validation_results.csv` – Generated validation report.
- `validation-template.csv` – Completed task validation template.
- `Evidence/` – Simulation and validation screenshots.
- `README.md` – Project documentation.

### 11. Conclusion

A synthesizable digital logic module was successfully implemented using Verilog HDL and verified through Vivado behavioral simulation. The normal operating condition produced the expected output. Additional Python-based validation successfully identified and rejected missing and constraint-violating input records. The task demonstrates RTL implementation, simulation-based verification, and basic input-data validation.