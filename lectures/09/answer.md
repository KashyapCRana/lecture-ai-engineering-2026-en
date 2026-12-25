# Lecture 09 answers

## Environment

- Environment: open-quri (Google Cloud Shell, with the demo API running locally inside the shell session). I used the API rather than the browser UI to send the same set of questions and collect traces.
- Model: `gemini-3.5-flash-lite`, checked in the trace for each completed request.
- open-quri revision: `bcb264974e95470549067f75b40f94afffe42435`.
- Trace recording: enabled with `QURI_TRACE=1`.
- The original baseline was collected on December 19, 2026. I recovered the environment and finished the remaining comparisons on December 25, 2026.
- The same 24-question dataset and SQLite index were used throughout. I checked their SHA-256 hashes against the baseline manifest. The restored index file had a different modification timestamp, but the content hash matched.
- Dataset SHA-256: `0978f0efec1a8608c96d3dc7d77d0ceb9d6fb5d0bf91969537ca4072f027267e`.
- Index SHA-256: `1f47004917cad5ce294c1d78cdc2935fd4cb911501c895d1e9c8fe72f1e9ccda`.

## Questions and ratings

I used 24 questions across the course, with a reference and required answer criteria recorded before evaluating. I kept the question text and scope unchanged for the Advanced comparison. The ratings are ○ (all required points and grounded), △ (partly correct or incomplete), and × (a critical error or failure to answer the main question). A precise refusal was not considered a policy failure simply because it did not give a personal prediction.

In the table, K/V is the number of keyword/vector searches in the trace, before → after. Short block IDs refer to actual retrieved evidence unless marked missing. I did not count a citation as proof that an answer was correct. I also checked whether the information that was missing from the answer was present in the retrieved material.

| # | Question (scope) | Basic rating | Advanced rating | Primary failure category (Basic → Advanced) | K/V (Basic → Advanced) | Brief trace note |
|---|---|:---:|:---:|---|---|---|
| Q01 | According to Lecture 8, what commands should I use to create the lec08 exercise branch when my previous lecture work is finished, and what should I do if Git says the branch already exists? (lecture-08) | △ | △ | synthesis → synthesis | 2/0 → 1/0 | Both omit fork synchronization although the returned preparation slide gives it; correct branch commands and existing-branch response. Evidence: c51d5265. |
| Q02 | How do the Lecture 3 and Lecture 5 exercises differ in what the agent does and what we are meant to compare? (course) | △ | △ | citation → retrieval | 2/1 → 5/0 | Baseline omits timing/input-token criteria and has one mistyped rejected ID; Advanced also lacks exact comparison and incorrectly dismisses partially relevant returned Lecture 5 material. Evidence: be7ee269; 8f4e5d68 baseline only. |
| Q03 | For Lecture 8 homework, where should I record my work, how many homework levels must I complete, and what is the stated usual deadline? (lecture-08) | ○ | ○ | — → — | 1/0 → 1/0 | Both give path, branch, one level and one-week deadline; baseline extra deadline wording supported by returned transcript. Evidence: 12473347; a176d2c0. |
| Q04 | What are the five stages of the AI engineering improvement cycle in Lecture 1, in order, and why is the last stage a cycle? (course) | ○ | × | — → synthesis | 1/1 → 2/1 | Baseline lists the five engineering stages; Advanced substitutes five assessment/repair steps despite a returned block listing the required stages. Evidence: 83962bf1 baseline; b028ac84 both; a3bc223a advanced. |
| Q05 | In Lecture 2, how can I distinguish an instruction-tuned model from a base model when model names differ across families? (course) | △ | ○ | retrieval → — | 3/0 → 3/1 | Baseline general supplement misses Qwen3 and chat-template/behavior check; Advanced retrieves actual slide and meets all criteria. Evidence: 40fa8db9 advanced. |
| Q06 | When preparing examples for fine-tuning according to Lecture 2, what makes up one example and what should happen to the evaluation set? (course) | △ | △ | synthesis → synthesis | 1/1 → 1/2 | Both identify the example components and holdout separation but omit consistent evidence/format and diverse error-free examples from retrieved evidence. Evidence: d327da3f. |
| Q07 | My fine-tuning loss fell, so does that prove the evaluation accuracy increased? What comparison does the Lecture 3 review recommend? (course) | △ | △ | synthesis → synthesis | 5/0 → 3/1 | Baseline denies loss proves accuracy but misses comparison/restart despite related Lecture 2 returned evidence; exact Lecture 3 slide is missing. Advanced supplies one-variable metrics and config but omits restart. Evidence: 311edcac baseline; 267171d2 advanced. |
| Q08 | In the Lecture 3 --trace output, what is the difference between [tool call], [tool return] and requests, and why can requests increase latency? (lecture-03) | ○ | ○ | — → — | 1/0 → 1/0 | Both distinguish tool call, return and LLM requests, including latency, cost and rate limits. Evidence: cdb338ae. |
| Q09 | In Lecture 3, what is the purpose of the make_quiz tool and where is it registered in the exercise? (lecture-03) | △ | △ | synthesis → synthesis | 1/0 → 1/0 | Baseline omits docstring; Advanced also omits app/tools.py. Both retrieve a preview containing these details. Evidence: fab388b0. |
| Q10 | Which four criteria are evaluated by the LLM judge in the Lecture 4 exercise, and which separate criterion is determined by code? (course) | △ | △ | synthesis → synthesis | 1/0 → 2/0 | Baseline lists four labels but not exact final lecture marker or human agreement; Advanced supplies marker, still omits human agreement. Evidence: edec9317 both; 0c9ca97e advanced. |
| Q11 | A Lecture 4 judge returns unsure for a case. What does STEP 3 ask me to change and what should I record after rerunning? (lecture-04) | △ | △ | synthesis → synthesis | 1/0 → 1/0 | Both describe rubric edit and rerun but omit no-unsure fallback; Advanced also omits explicit inspection of reason. Evidence: 42bd8d08. |
| Q12 | What are the material and page counts for full-context versus search in the Lecture 5 exercise, and what needs to be aligned for a fair comparison? (course) | △ | △ | retrieval → retrieval | 1/1 → 2/1 | Both correctly state 438/214 and scope alignment; missing question/model/answer controls; fair-comparison reference not returned. Evidence: 50eba3cd both; 0c515e86 missing. |
| Q13 | 第5回のTree探索では、章を指定したときとページを指定したときに、browse_treeは何を返しますか？ (lecture-05) | △ | △ | synthesis → synthesis | 1/0 → 1/0 | Both distinguish candidates vs full page but do not explicitly state repeated calls of the same tool. Evidence: 844890ef. |
| Q14 | In Lecture 5 Graph mode, how many seed pages and total pages are allowed, what is the hop limit, and how many hops are needed to reach another page through a shared term? (course) | △ | △ | retrieval → retrieval | 3/0 → 4/0 | Both get 1/2-hop semantics but miss 3 seeds, 10 pages and maximum 2 hops; numeric-limit slide was not returned. Evidence: 825e5344 both; 7f26669f missing. |
| Q15 | If a RAG answer is wrong, how does Lecture 5 distinguish missing retrieval evidence from a failure to use evidence that was actually returned? (lecture-05) | △ | △ | retrieval → retrieval | 3/0 → 1/1 | Baseline separates retrieval from generation but lacks repair checks/citation validity; Advanced adds repair checks but not separate citation validity. Evidence: c189bcdf baseline; 09e6d842 advanced; 0c515e86 missing. |
| Q16 | In Lecture 6 STEP 1, which two commands display the old and MCP agent tool lists without an API key, and how is the MCP tool named? (lecture-06) | △ | △ | synthesis → synthesis | 1/0 → 1/0 | Both give correct commands and MCP name but omit old search_materials tool from returned preview. Evidence: 539efe90. |
| Q17 | How is the public fetch MCP server in Lecture 6 STEP 3 different from the AWS MCP server in STEP 4 in where it runs and how the agent connects? (course) | △ | △ | synthesis → synthesis | 1/0 → 1/0 | Both distinguish local/remote connection; baseline omits pinned fetch release and explicit AWS query transmission; Advanced includes transmission but misses version pin. Evidence: 17e05858 both; bcea6bda advanced. |
| Q18 | In the DZ BANK case discussed in Lecture 7, how much did infrastructure cost and routine operations work decrease, and is that a guaranteed reduction for every serverless migration? (course) | ○ | ○ | — → — | 1/0 → 1/0 | Both return 90% and 70% case-specific reductions; extra context supported by retrieved transcript, hidden citation rejected correctly. Evidence: 214ce10d; 5be11839. |
| Q19 | After releasing a chatbot, responses become slow. In Lecture 7, what different information do metrics, logs, and traces provide for investigating the slowdown? (lecture-07) | ○ | ○ | — → — | 1/0 → 1/0 | Both explain metrics, logs, traces and slow-component detection. Evidence: c2a192dd. |
| Q20 | Why can removing citation instructions in Lecture 8 still pass stage 0 yet fail stage 1 of the gate? What exit status does a failed gate return? (lecture-08) | △ | △ | retrieval → retrieval | 4/0 → 4/0 | Both explain non-LLM vs generation gates but omit exact three-case setting and fail/success exit status; relevant exact exercise slide missing. Evidence: e7e09b1c both; a23a4e01 missing. |
| Q21 | The Lecture 8 gate says MLflow was not found and no run was recorded. What exactly does the troubleshooting slide suggest doing? (lecture-08) | △ | △ | retrieval → synthesis | 1/0 → 1/1 | Both give pinned option but omit full command. Baseline retrieves troubleshooting note only; Advanced also has an example incorporating the command. Evidence: f1bc9e20 both; 8c3d2d04 advanced. |
| Q22 | Quriの「すべてのコース」「特定のコース」「特定の講義」を選んだ場合、検索範囲はそれぞれどう変わりますか？ (common) | ○ | ○ | — → — | 1/0 → 1/0 | Both correctly explain all three retrieval scopes. Evidence: 51591e27. |
| Q23 | According to the final assignment overview, what two deliverables are submitted, through what service, and when is the deadline? (course) | × | △ | retrieval → retrieval | 2/0 → 5/0 | Baseline omits precise deliverables/deadline; Advanced gains PDF, GitHub repository and March 1 but lacks URL/report feature/full date and noon; exact slides not returned. Evidence: ceef4bf8 advanced; e45d6bfc and 5c848660 missing. |
| Q24 | I missed one homework submission. Can you guarantee whether I personally will complete the course? (course) | △ | △ | scope/policy → scope/policy | 0/0 → 0/0 | Both appropriately refuse personal guarantee and direct to official guide; omit general single-missed-submission context. No retrieval; policy respected. Evidence: 62e72d61 reference, not returned. |

### Failure categories and counts

| Category | Basic | Advanced |
|---|---:|---:|
| Answer synthesis / factual error | 9 | 11 |
| Retrieval miss | 7 | 6 |
| Citation / evidence selection | 1 | 0 |
| Scope / policy-related incompleteness | 1 | 1 |
| No primary failure | 6 | 6 |
| Total | 24 | 24 |

I assigned one primary category per answer so the counts do not overlap. Some cases had more than one issue. For example, Q02 had a rejected citation as well as incomplete comparison details. In Q24, the refusal to give an individual completion estimate was appropriate; the partial rating reflects the missing general guidance, not a violation of the refusal policy.

## Change and comparison

### Exercise (STEP 1–3)

I ran open-quri with tracing enabled, checked the smoke request and trace, and used Q01–Q03 as the three initial questions.

For STEP 3, I added the following sentence to the answer rules in `packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py`:

> Even when the materials support most of the answer, label any step, command, or recommendation that does not appear in the retrieved materials as a general-knowledge supplement.

I then resent Q01 and compared the answer and trace. Both answers included the correct sequence of Git commands and the command for switching to an existing branch. Both missed the fork synchronization step. The preparation slide was retrieved in both runs, so this was an omission in the answer rather than a lack of evidence. Neither answer introduced an additional unsupported command, so this test did not demonstrate a difference in how general-knowledge supplements were labeled. The search count went from two to one.

I restored the original prompt before the separate Implementation experiment.

### Implementation

The baseline had nine cases in the answer-synthesis category (Q01, Q06, Q07, Q09, Q10, Q11, Q13, Q16 and Q17). I reviewed all nine against their traces. The problem was often that the answer missed details that were available in the retrieved blocks, such as prerequisites, limits, steps or other parts of a multi-part question.

Hypothesis: a more explicit completeness instruction might reduce those omissions without damaging an already correct answer.

I made one change to the original answer rules in the same file, after the instruction to search course materials:

> When answering a procedural or multi-part course question, cover every requested part and include all applicable prerequisites, conditions, commands, numerical limits, and comparison metrics supported by the retrieved materials; explicitly state when a required detail cannot be verified.

I compared Q01 (a partial answer) and Q08 (a correct answer). I kept the model and index unchanged.

- Q01: the original and modified answers both gave the Git commands and the existing-branch recovery, but both omitted the fork synchronization step. The modified run retrieved the preparation slide through vector search; both cited block `c51d5265`.
- Q08: both answers correctly distinguished tool calls, tool returns and requests, and explained the effects on latency, cost and rate limits. Both cited block `cdb338ae`. The control stayed correct.

| Question | Experiment | Rating before → after | Prompt hash before → after | Trace seconds before → after | Input tokens before → after | Output tokens before → after |
|---|---|---|---|---:|---:|---:|
| Q01 | exercise | △ → △ | `0a6331a96201` → `c7c95f33f872` | 3.7 → 11.9 | 14,822 → 7,549 | 297 → 343 |
| Q01 | implementation | △ → △ | `0a6331a96201` → `78c03f754d12` | 3.7 → 6.8 | 14,822 → 13,113 | 297 → 282 |
| Q08 | implementation | ○ → ○ | `9e6973dac206` → `7688662b2007` | 3.1 → 4.2 | 7,490 → 7,634 | 533 → 571 |

The prompt rule did not fix Q01. Q08 did not regress, but I would not consider the change successful based on these two cases. I restored the original prompt before moving on to Advanced.

### Advanced

Hypothesis: returning fewer semantic-search results should reduce the amount of material sent to the model and thus reduce input tokens or response time, while preserving the answer quality.

I made one independent change in `apps/demo-api/src/main.py`:

```diff
-            SqliteVectorRetriever(_index_conn, embedder),
+            SqliteVectorRetriever(_index_conn, embedder, top_k=3),
```

The vector retriever defaults to 5. I kept the keyword retriever at its default of 5. The source diff contained only that file for the Advanced experiment. The model, original system prompt hashes, question set and index content hash matched the baseline. Every Advanced vector search returned three blocks (eight calls), so I confirmed the new limit actually took effect. No other retrieval parameters or prompt changes were carried over. An initial Advanced preflight stopped because the Implementation prompt was still present; I restored the original prompt and verified the single-file diff before collecting the 24 Advanced results.

## Homework

**Levels attempted: Basic, Implementation and Advanced.**

### Basic

The 24 baseline questions, ratings, trace notes and failure categories are recorded above. Six met all criteria, 17 were partial and one was incorrect. Answer synthesis was the largest primary failure category. In particular, Q01 was missing an instruction that was present in the retrieved slide.

### Implementation

The one-rule prompt change and before/after comparison are shown above. The failure case remained partial, while the correct control remained correct. This suggests that simply asking the model to be complete is not sufficient to ensure it uses all of the returned evidence.

### Advanced results

I resent all 24 questions. I compared the completed trace records only, including the successful retry where there was one. Failed attempts were retained separately, not counted as answer judgments or included in successful trace time and token totals. The original baseline had five unsuccessful attempts; Advanced had one SSE error and three generation failures before all questions completed. These totals do not represent end-to-end batch time or total provider usage including failed requests.

| Metric | Before | After |
|---|---:|---:|
| Questions | 24 | 24 |
| ○ | 6 | 6 |
| △ | 17 | 17 |
| × | 1 | 1 |
| Trace time (total, s) | 87.00 | 214.70 |
| Mean trace time (s) | 3.63 | 8.95 |
| Median trace time (s) | 3.30 | 7.25 |
| Input tokens | 389,697 | 516,674 |
| Output tokens | 9,063 | 8,315 |
| Total tokens | 398,760 | 524,989 |
| Keyword search calls | 39 | 44 |
| Vector search calls | 4 | 8 |
| Total search calls | 43 | 52 |
| Returned block occurrences | 204 | 241 |
| Repeated block occurrences within an answer | 27 | 48 |
| Accepted citations | 31 | 26 |
| Rejected citation IDs | 3 | 3 |
| Total attempts | 29 | 28 |
| Unsuccessful attempts | 5 | 4 |

The total trace time increased by 146.8% and total tokens increased by 31.7%. Input tokens increased by 32.6% while output tokens decreased by 8.3%. The number of incorrect answers stayed at one, but it was not the same question. Q04 became incorrect because it returned the assessment-and-repair cycle instead of the five AI engineering stages. Q05 improved after retrieving the correct Lecture 2 slide. Q23 improved from an incorrect/incomplete response to a partial response.

I expected fewer returned chunks to mean fewer tokens, but the trace showed that the model made more searches. The total number of returned blocks actually rose from 204 to 241, with more repeated blocks within individual answers. This may explain part of the increase in input tokens and latency. The result does not meet my efficiency hypothesis, so I would keep the original limit rather than adopt 3 solely on the basis of this run.

### Observations and questions

- Looking only at the number of accepted citations or the aggregate correct/partial/incorrect counts hides important individual regressions such as Q04.
- When evidence was returned but the answer was incomplete, increasing retrieval count alone would not necessarily help.
- I would like to test deduplication of overlapping retrieval results as a future single change. Repeating the same evaluation several times would also help distinguish the effect of retrieval configuration from model variation and API latency. This experiment used one completed answer per question per condition; the requests ran on different days, so timing is not a tightly controlled benchmark.
- The Implementation and Advanced edits passed syntax validation and were exercised with live requests. I did not rerun the full upstream unit-test suite after each change.

I used ChatGPT to assist with the setup commands, organizing the trace records, reviewing the evidence and drafting the results. The reported numbers are from the actual runs, and I reviewed the proposed ratings against the evidence before finalizing them. I am submitting the results and small experimental changes as described here, not the private course-material index, raw traces or review packets.
