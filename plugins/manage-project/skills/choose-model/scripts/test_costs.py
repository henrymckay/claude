# /// script
# requires-python = ">=3.12"
# dependencies = ["pytest"]
# ///
"""Tests for costs.py, run with ``uv run --script test_costs.py``."""

import json
import pathlib
import re
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import costs


def _response(
    identity: str,
    *,
    effort: str = "medium",
    model: str,
    output: int,
    stamp: str,
    speed: str = "standard",
) -> dict[str, object]:
    return {
        "effort": effort,
        "message": {
            "id": identity,
            "model": model,
            "usage": {
                "cache_creation": {
                    "ephemeral_1h_input_tokens": 0,
                    "ephemeral_5m_input_tokens": 1_000_000,
                },
                "cache_creation_input_tokens": 1_000_000,
                "cache_read_input_tokens": 1_000_000,
                "input_tokens": 1_000_000,
                "output_tokens": output,
                "speed": speed,
            },
        },
        "timestamp": stamp,
        "type": "assistant",
    }


def _write(path: pathlib.Path, records: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(record) + "\n" for record in records))


@pytest.fixture
def session(tmp_path: pathlib.Path) -> pathlib.Path:
    main = tmp_path / "s1.jsonl"
    opus = "claude-opus-5-5"
    sonnet = "claude-sonnet-5-5"
    _write(
        main,
        [
            _response("r1", model=opus, output=0, stamp="2026-11-19T10:00:00Z"),
            _response("r1", model=opus, output=0, stamp="2026-11-19T10:00:01Z"),
        ],
    )
    folder = tmp_path / "s1" / "subagents"
    _write(
        folder / "agent-m2.jsonl",
        [_response("r2", model=sonnet, output=0, stamp="2026-11-19T10:01:00Z")],
    )
    (folder / "agent-m2.meta.json").write_text(json.dumps({"description": "Build M2"}))
    _write(
        folder / "agent-ev.jsonl",
        [
            _response(
                "r3",
                model=sonnet,
                output=1_000_000,
                stamp="2026-11-19T10:31:00Z",
                speed="fast",
            )
        ],
    )
    (folder / "agent-ev.meta.json").write_text(
        json.dumps({"description": "Evaluate M2", "parentAgentId": "m2"})
    )
    return main


def test_when_session_totalled_then_repeated_response_counted_once(
    session: pathlib.Path,
) -> None:
    rows = costs.total_session(session, agent="session")
    assert [(row["input"], row["dollars"]) for row in rows] == [("1000000", "9.20")]


def test_when_stage_totalled_then_nested_subagent_counted_in_it(
    session: pathlib.Path,
) -> None:
    rows = costs.total_session(session, agent="m2", stage="M2")
    assert [
        (row["stage"], row["agents"], row["dollars"], row["wall_minutes"])
        for row in rows
    ] == [("M2", "2", "33.80", "30.0")]


def test_when_nested_subagent_selected_then_only_it_totalled(
    session: pathlib.Path,
) -> None:
    rows = costs.total_session(session, agent="agent-ev")
    assert [(row["stage"], row["dollars"]) for row in rows] == [
        ("Evaluate M2", "29.20")
    ]


def test_when_stage_ran_at_two_efforts_then_each_shown(tmp_path: pathlib.Path) -> None:
    main = tmp_path / "s2.jsonl"
    opus = "claude-opus-5-5"
    _write(
        main,
        [
            _response(
                "r1", effort="high", model=opus, output=0, stamp="2026-11-19T10:00:00Z"
            ),
            _response("r2", model=opus, output=0, stamp="2026-11-19T10:01:00Z"),
            _response("r3", model=opus, output=0, stamp="2026-11-19T10:02:00Z"),
        ],
    )
    rows = costs.total_session(main, agent="session")
    assert [row["effort"] for row in rows] == ["medium:2/high:1"]


def test_when_spend_below_limit_then_within_it(session: pathlib.Path) -> None:
    rows = costs.total_session(session)
    assert costs.check_limit(rows, limit=costs.decimal.Decimal(50)) == (
        "within the limit: spent $43.00 of $50.00",
        False,
    )


def test_when_spend_equals_limit_then_reached(session: pathlib.Path) -> None:
    rows = costs.total_session(session)
    assert costs.check_limit(rows, limit=costs.decimal.Decimal(43)) == (
        "limit reached: spent $43.00 of $43.00",
        True,
    )


def test_when_model_has_no_price_then_limit_line_names_it(
    tmp_path: pathlib.Path,
) -> None:
    main = tmp_path / "s3.jsonl"
    _write(
        main,
        [_response("r1", model="other-1", output=0, stamp="2026-11-19T10:00:00Z")],
    )
    rows = costs.total_session(main)
    assert costs.check_limit(rows, limit=costs.decimal.Decimal(5)) == (
        "within the limit: spent $0.00 of $5.00, not counting other-1 (no list price)",
        False,
    )


@pytest.fixture
def projects(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> pathlib.Path:
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path))
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.chdir(tmp_path)
    here = re.sub(r"[^A-Za-z0-9]", "-", str(pathlib.Path.cwd()))
    for folder, session in ((here, "newest-here"), ("-elsewhere", "running")):
        _write(
            tmp_path / "projects" / folder / f"{session}.jsonl",
            [
                _response(
                    "r1", model="claude-opus-5-5", output=0, stamp="2026-11-19T10:00Z"
                )
            ],
        )
    return tmp_path / "projects"


def _run(monkeypatch: pytest.MonkeyPatch, *arguments: str) -> int:
    monkeypatch.setattr(sys, "argv", ["costs.py", *arguments])
    with pytest.raises(SystemExit) as stopped:
        costs.main()
    assert isinstance(stopped.value.code, int)
    return stopped.value.code


@pytest.mark.usefixtures("projects")
def test_when_session_id_set_then_its_transcript_read_from_any_folder(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "running")
    assert _run(monkeypatch, "--limit", "50") == 0
    assert "running.jsonl" in capsys.readouterr().err


@pytest.mark.usefixtures("projects")
def test_when_session_id_unset_then_newest_for_directory_read(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    assert _run(monkeypatch, "--limit", "1") == 1
    assert "newest-here.jsonl" in capsys.readouterr().err


@pytest.mark.usefixtures("projects")
def test_when_session_id_has_no_transcript_then_other_session_never_read(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "gone")
    assert _run(monkeypatch, "--limit", "50") == 3
    assert "within the limit" not in capsys.readouterr().out


def test_when_named_transcript_missing_then_not_found_code(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    assert _run(monkeypatch, str(tmp_path / "none.jsonl"), "--limit", "50") == 3


def test_when_transcript_empty_then_limit_check_never_passes(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    _write(tmp_path / "empty.jsonl", [])
    assert _run(monkeypatch, str(tmp_path / "empty.jsonl"), "--limit", "50") == 3


def test_when_unknown_agent_selected_then_no_rows(session: pathlib.Path) -> None:
    assert costs.total_session(session, agent="missing") == []


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
