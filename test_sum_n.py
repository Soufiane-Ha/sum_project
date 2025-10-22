from sum_n import sum_n

def test_sum_n() :
    assert sum_n([1, 2, 3]) == 6
    assert sum_n([1, -2, 9])  == 10
    