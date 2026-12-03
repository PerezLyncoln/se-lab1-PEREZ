def average(grades):
    if not grades:
        return 0
    # if grades is None or len(grades) == 0:
        # return 0
    return sum(grades) / len(grades)

def test_normal_list():
    assert average([80, 90, 100]) == 90

def test_single_grade():
    assert average([75]) == 75

def test_empty_list():
    # Rule for this lab: an empty list returns 0
    assert average([]) == 0

    