from mdlint.rules import check_line_length, check_trailing_whitespace


def test_line_length_flags_long_lines():
    long_line = "x" * 200
    short_line = "hello"
    errors = check_line_length([short_line, long_line])
    assert len(errors) == 1
    assert errors[0].line == 2
    assert errors[0].rule == "line-length"


def test_trailing_whitespace_flagged():
    errors = check_trailing_whitespace(["clean", "dirty  ", "also  "])
    assert len(errors) == 2
    assert {e.line for e in errors} == {2, 3}


def test_clean_input_no_errors():
    assert check_line_length(["short"]) == []
    assert check_trailing_whitespace(["short"]) == []
