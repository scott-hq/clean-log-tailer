from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_c34c6a():
    raw = [" foxtrot ", "vertex\n", "  ", "amber"]
    assert process_data(raw) == ["foxtrot", "vertex", "amber"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
