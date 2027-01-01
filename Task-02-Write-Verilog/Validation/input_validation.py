
import csv

# Required input fields
required_fields = ["rst", "enable", "a", "b"]

# Validate input data
def validate_input(row):

    # Check for missing inputs
    for field in required_fields:
        if row[field] is None or row[field].strip() == "":
            return "REJECT: Missing input", None

    # Check whether inputs are binary
    for field in required_fields:
        if row[field].strip() not in ["0", "1"]:
            return "REJECT: Invalid input", None

    # Convert valid inputs into integers
    rst = int(row["rst"])
    enable = int(row["enable"])
    a = int(row["a"])
    b = int(row["b"])

    # Calculate expected output
    expected_output = (1 - rst) & enable & a & b

    return "ACCEPT: Valid input", expected_output


# Three validation test cases
test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "rst": "0",
        "enable": "1",
        "a": "1",
        "b": "1"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "rst": "0",
        "enable": "1",
        "a": "",
        "b": "1"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "rst": "0",
        "enable": "1",
        "a": "2",
        "b": "1"
    }
]

# Store validation results
results = []

for case in test_cases:

    status, output = validate_input(case)

    if case["test_id"] == "T01":
        expected = "ACCEPT, output = 1"
        observed = f"{status}, output = {output}"
        pass_fail = "PASS" if status.startswith("ACCEPT") and output == 1 else "FAIL"

    elif case["test_id"] == "T02":
        expected = "REJECT: Missing input"
        observed = status
        pass_fail = "PASS" if status == expected else "FAIL"

    else:
        expected = "REJECT: Invalid input"
        observed = status
        pass_fail = "PASS" if status == expected else "FAIL"

    results.append({
        "test_id": case["test_id"],
        "test_case": case["test_case"],
        "expected": expected,
        "observed": observed,
        "pass_fail": pass_fail,
        "evidence": "input_validation.py output"
    })

    print("--------------------------------")
    print("Test ID:", case["test_id"])
    print("Test Case:", case["test_case"])
    print("Expected:", expected)
    print("Observed:", observed)
    print("Result:", pass_fail)


# Generate validation report
with open("validation_results.csv", "w", newline="") as file:

    fieldnames = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print("--------------------------------")
print("Validation completed.")
print("Report saved as validation_results.csv")
