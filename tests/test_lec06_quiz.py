"""Lecture 06 custom quiz tool tests."""

import json

import pytest

from app import tools


@pytest.mark.parametrize("lecture", [2, 3])
def test_valid_quiz_is_grounded_in_glossary(lecture):
    result = json.loads(tools.make_quiz(lecture))

    entries = [
        entry for entry in tools.load_glossary()
        if entry["lecture"] == lecture
    ]

    assert result["lecture"] == lecture
    assert result["question"]
    assert result["answer"]

    assert any(
        result["question"] == f"What does {entry['term']} mean?"
        and result["answer"] == entry["definition"]
        for entry in entries
    )


@pytest.mark.parametrize("lecture", [99, 0, -1])
def test_invalid_lecture_returns_actionable_message(lecture):
    result = tools.make_quiz(lecture)

    supported = sorted({
        entry["lecture"]
        for entry in tools.load_glossary()
    })

    available = ", ".join(str(n) for n in supported)

    assert str(lecture) in result
    assert f"Available lectures: {available}" in result

    if lecture < 1:
        assert "positive lecture number" in result
    else:
        assert "unavailable" in result
        assert "Choose a supported lecture" in result


def test_supported_lectures_are_discovered_dynamically(monkeypatch):
    monkeypatch.setattr(
        tools,
        "load_glossary",
        lambda: [
            {
                "lecture": 8,
                "term": "Example",
                "definition": "An example definition."
            }
        ],
    )

    result = json.loads(tools.make_quiz(8))

    assert result["lecture"] == 8
    assert result["answer"] == "An example definition."

    error = tools.make_quiz(99)

    assert "Available lectures: 8." in error
