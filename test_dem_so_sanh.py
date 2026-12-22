from dem_so_sanh import bubble_sort_dem, insertion_sort_dem, selection_sort_dem


def test_empty_list():
    for fn in (selection_sort_dem, bubble_sort_dem, insertion_sort_dem):
        data = []
        assert fn(data) == 0
        assert data == []


def test_single_element():
    for fn in (selection_sort_dem, bubble_sort_dem, insertion_sort_dem):
        data = [7]
        assert fn(data) == 0
        assert data == [7]


def test_100_sorted():
    base = list(range(100))
    a, b, c = base[:], base[:], base[:]
    assert selection_sort_dem(a) == 4950
    assert bubble_sort_dem(b) == 99
    assert insertion_sort_dem(c) == 99
    assert a == base and b == base and c == base


def test_100_reverse():
    base = list(range(99, -1, -1))
    expected = list(range(100))
    a, b, c = base[:], base[:], base[:]
    assert selection_sort_dem(a) == 4950
    assert bubble_sort_dem(b) == 4950
    assert insertion_sort_dem(c) == 4950
    assert a == expected and b == expected and c == expected


def test_four_sample_cases_and_sorted_result():
    cases = [
        ([12, 18, 25, 31, 40], 10, 4, 4),
        ([12, 25, 18, 31, 40], 10, 7, 5),
        ([31, 12, 40, 18, 25], 10, 9, 8),
        ([40, 31, 25, 18, 12], 10, 10, 10),
    ]
    for data, exp_sel, exp_bub, exp_ins in cases:
        expected = sorted(data)
        a, b, c = data[:], data[:], data[:]
        assert selection_sort_dem(a) == exp_sel
        assert bubble_sort_dem(b) == exp_bub
        assert insertion_sort_dem(c) == exp_ins
        assert a == expected and b == expected and c == expected
