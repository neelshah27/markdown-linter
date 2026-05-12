from mdlint.rules import check_heading_style


def test_setext_heading_flagged():
    errors = check_heading_style(["Title", "====="])
    assert len(errors) == 1
    assert errors[0].rule == "heading-style"


def test_atx_heading_passes():
    assert check_heading_style(["# Title", "body"]) == []
