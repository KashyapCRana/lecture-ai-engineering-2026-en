# Lecture 08 answers

## Exercise

I ran the quality gate three times using Gemini 3.5 Flash Lite.

| Run | Unit tests | Pass rate | Citation rate | Exit code |
|---|---|---|---|---|
| Original | 30/30 | 100% | 100% | 0 |
| No citations | 30/30 | 0% | 0% | 1 |
| Restored | 30/30 | 100% | 100% | 0 |

After removing the citation instruction, all unit tests
still passed, but all three regression cases failed.

The MLflow trace analysis showed that the search tool
was working correctly. It returned 5, 5 and 8 distinct
pages from the respective expected lectures without
any search errors. However, the model did not include
valid citations in its answers.

The instructions SHA changed from 28311a20723b to
189ff346c6ad. After restoring the instruction, the
original SHA and the 100% pass rate were recovered.

This exercise helped me understand why ordinary unit
tests alone are not sufficient for evaluating LLM
applications. Changes to the system prompt can affect
answer quality even when the application code works.

## Homework

Level: Implementation and Advanced

### Implementation

I added the cited_pages_retrieved check in app/gate.py
to verify that the pages cited in an answer were
actually returned by the search tool.

The implementation extracts lecture and page pairs
from the answer and checks whether they are present
in the retrieved evidence.

I also handled multiple page references, citations
from different lectures and differences between
primary and translated page numbering.

I added 19 unit tests in tests/test_cited_pages.py
without changing the existing tests.

Results:

- All 49 unit tests passed.
- The positive example with page 52 returned True.
- The negative example with page 99 returned False.
- All three live regression cases passed with the
  new rule.
- Pass rate: 100%.
- Citation rate: 100%.
- Search error rate: 0%.
- Mean latency: 2.5 seconds.
- Gate exit code: 0.

The new check is deterministic and does not require
additional LLM calls. It verifies whether cited pages
were retrieved, but not whether their content
actually supports the answer.

### Advanced

I copied the official quality gate workflow into
.github/workflows/gate.yml and configured the Gemini
API key as a GitHub Actions repository secret.

I created a separate branch, lec08-gate-test, removed
the citation instruction and opened PR #9 against
the lec08 branch.

The results were:

| Check | Before restoration | After restoration |
|---|---|---|
| Stage 0 | 49 tests passed | 49 tests passed |
| Stage 1 | Failed | Passed |
| Regression pass rate | 0% | 100% |
| Citation rate | 0% | 100% |
| Search error rate | 0% | 0% |

The first workflow failed because the answers did
not contain valid citations, even though the search
tool was working and all unit tests passed.

I reverted the change using git revert. The workflow
ran again, and all three regression cases passed
all five quality checks.

Evidence:

- Trial PR: https://github.com/KashyapCRana/lecture-ai-engineering-2026-en/pull/9
- Failure: https://github.com/KashyapCRana/lecture-ai-engineering-2026-en/actions/runs/49007416557
- Recovery: https://github.com/KashyapCRana/lecture-ai-engineering-2026-en/actions/runs/49008141431

The trial PR was closed without merging.

I think branch protection is useful because it can
require the quality gate to pass before merging.
CODEOWNERS can also require appropriate reviewers
for changes to the gate, workflow and evaluation
data. This would help prevent someone from weakening
the checks just to make a failing PR pass.

I did not change the repository protection settings.

## Environment and AI usage

I used Google Cloud Shell instead of GitHub Codespaces
with Python 3.12.3 and MLflow 3.18.0.

I used ChatGPT and Codex for implementation assistance,
debugging, test development and reviewing the results.
I executed the live evaluations, reviewed the code
changes and checked the test results.
