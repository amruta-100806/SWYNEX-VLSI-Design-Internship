
import csv

# Function to validate one test case
def validate_case(case_id, reset, enable, a, b, expected_output=None):

    # Check for missing inputs
    inputs = [reset, enable, a, b]

    if any(value is None or str(value).strip() == "" for value in inputs):
        print(case_id, "| MISSING INPUT")
        return

    # Convert inputs to integers and check for invalid values
    try:
        reset = int(reset)
        enable = int(enable)
        a = int(a)
        b = int(b)
    except ValueError:
        print(case_id, "| INVALID INPUT")
        return

    if any(value not in [0, 1] for value in [reset, enable, a, b]):
        print(case_id, "| INVALID INPUT")
        return

    # Calculate output using Boolean logic
    calculated_output = 0

    if reset == 0 and enable == 1 and a == 1 and b == 1:
        calculated_output = 1

    # Compare with expected output, if provided
    if expected_output is not None and str(expected_output).strip() != "":
        expected_output = int(expected_output)

        if expected_output not in [0, 1]:
            print(case_id, "| INVALID EXPECTED OUTPUT")
            return

        if calculated_output == expected_output:
            status = "PASS"
        else:
            status = "FAIL"

        print(case_id, "| Expected:", expected_output,
              "| Calculated:", calculated_output,
              "| Status:", status)

    else:
        print(case_id, "| Calculated Output:", calculated_output)


# Read original CSV dataset
print("========== ORIGINAL DATASET VALIDATION ==========")

with open("practice-data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        validate_case(
            row["case_id"],
            row["reset"],
            row["enable"],
            row["input_a"],
            row["input_b"],
            row["expected_output"]
        )


# Additional validation test cases
print("\n========== EDGE CASE TESTING ==========")

# Normal test
validate_case("TEST_NORMAL", 0, 1, 1, 1, 1)

# Missing input test
validate_case("TEST_MISSING", 0, 1, "", 1, 0)

# Invalid input test
validate_case("TEST_INVALID", 0, 2, 1, 1, 0)

print("\n========== VALIDATION COMPLETED ==========")
