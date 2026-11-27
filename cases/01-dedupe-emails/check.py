from casebook.checklib import expect, run


def keeps_original_order(m):
    # Ten addresses: a set returns them in the same order only by luck (1 in 3.6 million).
    emails = [f"user{n}@x.com" for n in (7, 3, 9, 1, 8, 2, 6, 0, 5, 4)]
    expect(m.dedupe_emails(emails), emails, "ten unique addresses")


def keeps_first_occurrence_as_typed(m):
    expect(m.dedupe_emails(["Ana@Mail.com", "ana@mail.com"]), ["Ana@Mail.com"], "case duplicates")


def ignores_surrounding_whitespace(m):
    expect(m.dedupe_emails(["bia@mail.com", "  bia@mail.com\n"]), ["bia@mail.com"], "whitespace duplicates")


def returns_trimmed_addresses(m):
    expect(m.dedupe_emails(["  carlos@mail.com "]), ["carlos@mail.com"], "single padded address")


def handles_empty_list(m):
    expect(m.dedupe_emails([]), [], "empty list")


def example_from_response_b(m):
    got = m.dedupe_emails(["Ana@Mail.com", " bia@mail.com", "ana@mail.com ", "BIA@MAIL.COM"])
    expect(got, ["Ana@Mail.com", "bia@mail.com"], "mixed example")


run({
    "keeps original order": keeps_original_order,
    "keeps first occurrence as typed": keeps_first_occurrence_as_typed,
    "ignores surrounding whitespace": ignores_surrounding_whitespace,
    "returns trimmed addresses": returns_trimmed_addresses,
    "handles empty list": handles_empty_list,
    "mixed example": example_from_response_b,
})
