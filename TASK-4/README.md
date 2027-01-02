# TASK 04 – Document Timing and Results

## VLSI Design Internship – Swynex

### 1. Project Overview
This task documents the timing behaviour and simulation results of a synchronous digital controller using Verilog HDL.

The controller generates an output based on reset, enable, input A and input B.

### 2. Tools Used
- Xilinx Vivado
- Vivado XSim Behavioral Simulator
- Verilog HDL
- CSV files for validation and result documentation

### 3. Input Files
- `practice-data.csv` – Original synthetic practice dataset.
- `data-dictionary.csv` – Description of input fields.
- `validation-template.csv` – Supplied validation format.

### 4. Controller Logic
The controller operates on the positive edge of the clock.

Logic:
- If reset = 1, output Y = 0.
- If reset = 0, output Y = A AND B AND Enable.
- Output updates at the positive clock edge.

### 5. Timing Assumptions

| Parameter | Value |
|---|---|
| Clock period | 10 ns |
| Clock frequency | 100 MHz |
| Clock toggle interval | 5 ns |
| Trigger edge | Positive edge |
| Reset | Active-high synchronous |
| Simulation type | Behavioral |

The clock is generated using:

`always #5 clk = ~clk;`

### 6. Validation Scenarios

Three validation scenarios were documented:

| Test | Scenario | Expected | Observed |
|---|---|---|---|
| TC01 | Normal operation | 1 | 1 |
| TC02 | Unknown input A (X) | X | X |
| TC03 | Reset active | 0 | 0 |

All three cases passed according to the observed simulation console.

Three additional functional cases were also verified in the Task 03 simulation.

### 7. Results
The behavioral simulation completed successfully.

The waveform was used to observe:
- Clock transitions.
- Reset operation.
- Enable behaviour.
- Input A and B transitions.
- Registered output Y.

The simulation console displayed six passing validation checks.

### 8. Limitations
- This project uses behavioral simulation only.
- No physical FPGA hardware testing was performed.
- Propagation delay was not measured.
- Setup and hold timing were not physically verified.
- No physical timing signoff was performed.

### 9. Reproducibility
To reproduce the results:

1. Open the Vivado project.
2. Add or verify the Verilog design source.
3. Add or verify the testbench.
4. Run Behavioral Simulation.
5. Observe the waveform signals.
6. Compare expected and observed results.
7. Refer to the validation-results.csv file.

### 10. Conclusion
The digital controller was successfully simulated using Vivado.

The waveform and simulation console demonstrate the expected functional behaviour under normal operation, reset conditions, disabled enable and unknown input conditions.

Timing assumptions and validation results have been documented as part of Task 04.
