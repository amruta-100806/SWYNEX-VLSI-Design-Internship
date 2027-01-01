
# Digital Logic Controller – Logic Validation

## 1. Project Overview

This project implements and validates a digital logic controller using Python.

The objective is to understand the relationship between digital inputs and outputs, implement Boolean logic, and verify the correctness of the logic using a supplied practice dataset.

## 2. Tools Used

- Python 3.12.10
- Visual Studio Code
- CSV files
- Microsoft Excel

## 3. Input Dataset

The project uses the following supplied files:

- practice-data.csv – Contains the input records and expected outputs.
- data-dictionary.csv – Describes the dataset fields.
- validation-template.csv – Records validation test results.

## 4. Input Signals

| Signal | Description |
|---|---|
| Reset | Resets the controller |
| Enable | Enables controller operation |
| Input A | First digital input |
| Input B | Second digital input |
| Expected Output | Reference output provided in the dataset |

## 5. Boolean Logic

The implemented logic is:

Y = NOT(Reset) AND Enable AND A AND B

The output becomes 1 only when Reset = 0, Enable = 1, Input A = 1, and Input B = 1.

For all other valid input combinations, the output is 0.

## 6. Clock and Reset Assumptions

- Clock signal name: clk
- Triggering edge: Positive edge (rising edge)
- Reset polarity: Active-high
- Reset type: Synchronous
- Reset output: 0
- Reset has priority over Enable

These are proposed design assumptions, not properties established by the supplied CSV dataset.

## 7. Validation Method

Python was used to:

1. Read the CSV dataset.
2. Extract input values.
3. Calculate the output using Boolean logic.
4. Compare calculated output with expected output.
5. Identify missing inputs.
6. Identify invalid inputs.

## 8. Validation Results

- Original dataset records tested: 16
- Original dataset records passed: 16
- Original dataset records failed: 0
- Additional tests: Normal input, missing input, and constraint violation.

Detailed results are recorded in validation-template.csv.

## 9. How to Run

1. Install Python 3.12 or later.
2. Keep practice-data.csv and validate_logic.py in the same folder.
3. Open the folder in VS Code.
4. Run:

   python validate_logic.py

## 10. Limitations

- The project uses a synthetic practice dataset.
- The implementation is a software-based logic simulation.
- Clock and reset behavior are documented as assumptions; physical timing behavior has not been implemented or tested.
- The logic is based on the observed pattern in the supplied dataset.

## 11. Conclusion

The project successfully implements a Boolean logic function and validates it against 16 supplied records. Additional tests demonstrate the handling of missing and invalid inputs.


## 12. Original-to-Output Workflow

1. Original CSV files were preserved in the original_files folder.
2. The practice dataset was read using Python in read mode.
3. The Boolean logic was applied to each valid input record.
4. Calculated outputs were compared with the expected outputs.
5. Missing and invalid inputs were tested separately.
6. Validation results were saved in the output folder.
7. Evidence screenshots and validation documentation were maintained separately.

The original dataset was not modified during validation.
