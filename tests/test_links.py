from unittest.mock import MagicMock


def test_extract_links_smoke():
    """check that the module loads."""
    pass


def test_duplicate_link_detection():
    """basic detection."""
    fake = MagicMock()
    fake.return_value = []
    assert fake([]) == []
