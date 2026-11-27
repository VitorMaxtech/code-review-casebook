from casebook.checklib import expect, run


def even_split(m):
    expect(m.split_bill(9000, 3), [3000, 3000, 3000], "R$ 90,00 / 3")


def rounding_down_case(m):
    shares = m.split_bill(10000, 3)
    expect(sum(shares), 10000, "R$ 100,00 / 3, sum of shares")
    expect(shares, [3334, 3333, 3333], "R$ 100,00 / 3")


def rounding_up_case(m):
    shares = m.split_bill(20000, 3)
    expect(sum(shares), 20000, "R$ 200,00 / 3, sum of shares")


def sums_match_for_many_inputs(m):
    for total in range(0, 1001, 7):
        for people in range(1, 13):
            shares = m.split_bill(total, people)
            expect(sum(shares), total, f"split_bill({total}, {people}) sum")
            assert max(shares) - min(shares) <= 1, f"split_bill({total}, {people}) is uneven: {shares}"


def first_people_pay_more(m):
    shares = m.split_bill(1001, 4)
    expect(shares, [251, 250, 250, 250], "R$ 10,01 / 4")


def rejects_zero_people(m):
    try:
        m.split_bill(1000, 0)
    except ValueError:
        return
    raise AssertionError("split_bill(1000, 0) did not raise ValueError")


def rejects_negative_total(m):
    try:
        result = m.split_bill(-100, 3)
    except ValueError:
        return
    raise AssertionError(f"split_bill(-100, 3) returned {result!r} instead of raising ValueError")


run({
    "even split": even_split,
    "R$ 100 / 3 (rounds down)": rounding_down_case,
    "R$ 200 / 3 (rounds up)": rounding_up_case,
    "sums match for 1,716 inputs": sums_match_for_many_inputs,
    "first people pay more": first_people_pay_more,
    "rejects zero people": rejects_zero_people,
    "rejects negative total": rejects_negative_total,
})
