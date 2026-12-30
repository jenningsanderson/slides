"""Which port and browser setting `slides serve` ends up using."""

import pytest

from slides_builder import cli, serve


@pytest.fixture
def served(tmp_path, monkeypatch):
    """Run `slides serve` with a config and flags; return what run_server was given."""
    def run(config: str, *flags: str) -> dict:
        (tmp_path / "config.yaml").write_text(config)
        seen: dict = {}
        monkeypatch.setattr(serve, "run_server", lambda **kw: seen.update(kw))
        monkeypatch.setattr("sys.argv", ["slides", "serve", "--slides-dir", str(tmp_path), *flags])
        cli.main()
        return seen
    return run


def test_defaults(served):
    got = served("title: Deck\n")
    assert (got["port"], got["no_open"]) == (3000, False)


def test_config_is_used(served):
    got = served("serve:\n  port: 4321\n  no_open: true\n")
    assert (got["port"], got["no_open"]) == (4321, True)


def test_flags_override_config(served):
    got = served("serve:\n  port: 4321\n  no_open: false\n", "--port", "5555", "--no-open")
    assert (got["port"], got["no_open"]) == (5555, True)
