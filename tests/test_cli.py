from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_05a179():
    raw = [" orbit ", "beacon\n", "  ", "vertex"]
    assert process_data(raw) == ["orbit", "beacon", "vertex"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
