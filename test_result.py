from result import calculate_total, calculate_percentage, check_result, check_eligibility

# Total marks tests
def test_total_marks():
    assert calculate_total([80, 70, 60, 90, 85]) == 385

# Percentage tests
def test_percentage():
    assert calculate_percentage([80, 70, 60, 90, 85]) == 77

# Result tests
def test_pass_result():
    assert check_result([80, 70, 60, 90, 85]) == "Pass"

def test_fail_result():
    assert check_result([80, 70, 30, 90, 85]) == "Fail"

def test_minimum_pass_marks():
    assert check_result([35, 35, 35, 35, 35]) == "Pass"