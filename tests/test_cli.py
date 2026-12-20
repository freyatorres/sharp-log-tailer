from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_2c0d8d():
    raw = [" beacon ", "orbit\n", "  ", "vertex"]
    assert process_data(raw) == ["beacon", "orbit", "vertex"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
