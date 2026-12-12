"""Deterministic tests for verification of cited lecture/page pairs."""

import pytest

from app.gate import check_answer


@pytest.mark.parametrize(
    ("answer", "retrieved", "expected"),
    [
        pytest.param("Lecture 2 · translated PDF, p. 52", {(2, 52)}, True, id="single-page"),
        pytest.param("Lecture 2 · translated PDF, p. 99", {(2, 52)}, False, id="invalid-page"),
        pytest.param("Lecture 2 p.52", set(), False, id="empty-retrieval"),
        pytest.param("Lecture 2 · PDF p.51, p.52", {(2, 51), (2, 52)}, True, id="page-list"),
        pytest.param("Lecture 2 · PDF p.51, p.52", {(2, 51)}, False, id="missing-continuation"),
        pytest.param("Lecture 2 · PDF p.51, p.52", {(2, 52)}, False, id="missing-first-page"),
        pytest.param(
            "Lecture 2 · PDF p.50, Page 51, and p.52", {(2, 50), (2, 51), (2, 52)}, True,
            id="three-pages-with-conjunction",
        ),
        pytest.param(
            "Lecture 2 · PDF p.51 and p.52", {(2, 51)}, False, id="missing-page-after-conjunction",
        ),
        pytest.param(
            "Lecture 2 · PDF p.51 and Lecture 3 · PDF p.12, p.13", {(2, 51), (3, 12), (3, 13)}, True,
            id="multiple-lectures",
        ),
        pytest.param(
            "Lecture 2 · PDF p.52; Lecture 3 · PDF p.12", {(2, 52), (2, 12)}, False,
            id="page-missing-from-second-lecture",
        ),
        pytest.param(
            "Lecture 2 · Japanese source p.52 · translated PDF p.75", {(2, 52)}, True,
            id="linked-translation",
        ),
        pytest.param(
            "Lecture 2 · Japanese source p.52 · translated PDF p.75", {(2, 75)}, False,
            id="linked-translation-without-primary-page",
        ),
        pytest.param(
            "Lecture 2 · Japanese source p.51, p.52 · translated PDF p.74, p.75", {(2, 51), (2, 52)}, True,
            id="primary-and-translated-page-lists",
        ),
        pytest.param(
            "Lecture 2 · Japanese source p.52 · translated PDF p.75; Lecture 2 · PDF p.75", {(2, 52)}, False,
            id="independent-translation-page-missing",
        ),
        pytest.param(
            "Lecture 2 · PDF p.75; Lecture 2 · Japanese source p.52 · translated PDF p.75", {(2, 52), (2, 75)}, True,
            id="independent-translation-page-retrieved",
        ),
        pytest.param("Lecture 3 · PDF p.52", {(2, 52)}, False, id="wrong-lecture-for-page"),
        pytest.param(
            "Lecture 2 · PDF p.52, p.52; Lecture 2 · PDF p.52", {(2, 52)}, True, id="duplicate-page",
        ),
        pytest.param("See PDF p.52 for details.", {(2, 52)}, False, id="no-lecture-citation"),
    ],
)
def test_cited_pages_retrieved(answer, retrieved, expected):
    checks = check_answer(answer, ["search_materials"], [], 2, retrieved)

    assert checks["cited_pages_retrieved"] is expected


def test_retrieved_citation_to_unexpected_lecture():
    checks = check_answer("Lecture 3 · PDF p.52", ["search_materials"], [], 2, {(3, 52)})

    assert checks["citation"] is True
    assert checks["cited_pages_retrieved"] is True
    assert checks["expected_lecture"] is False
