# Lecture 07 answers

## Exercise

### STEP 3: Terraform plan

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "yr8KS91rKOG5qhpSU52R/WVXcLel5qjRTdAml51NOro="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
Plan: 36 to add, 0 to change, 0 to destroy.
```

### STEP 4: Deployment

- Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- CloudFront distribution ID: E2T949PA5FUHWK
- CloudFront creation time: 2 minutes 49 seconds.
- Lambda creation time: 17 seconds.

### STEP 5: Verification

- Unauthenticated API result: HTTP/2 401
- I signed in through Cognito.
- I opened a private browser window and saw the login page.

Lambda logs:

```text
2026-12-06T11:02:06.342000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d Using model: us.amazon.nova-lite-v1:0
2026-12-06T11:02:09.220000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock
2026-12-06T11:02:11.564000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d Bedrock response: {"output": {"message": {"content": [{"text": "- **Accessibility**: Cloud computing allows users to access data and applications from any location with an internet connection, enabling remote work and collaboration.\n  \n- **Scalability**: Users can easily scale resources up or down based on their needs, without significant upfront investment in hardware.\n\n- **Cost Efficiency**: It typically operates on a pay-as-you-go model, reducing the need for large capital expenditures on IT infrastructure.\n\n- **Reliability**: Cloud providers offer robust backup and disaster recovery options, ensuring data safety and availability.\n\n- **Maintenance-Free**: Cloud services are managed by the provider, so users don't have to worry about hardware maintenance or software updates.\n\n**Practical Example**: A small business using Google Workspace for their email, document creation, and storage benefits from accessibility, as employees can work from anywhere; scalability, as they can add more storage or users as needed; cost efficiency, as they only pay for what they use; reliability, with automatic backups and 99.9% uptime; and maintenance-free operations, as Google handles all updates and maintenance."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 14, "outputTokens": 220, "totalTokens": 234, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T11:02:11.582000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d REPORT RequestId: acce523f-4a89-4775-987e-3a4d496ffe7f	Duration: 6954.27 ms	Billed Duration: 7296 ms	Memory Size: 128 MB	Max Memory Used: 92 MB	Init Duration: 341.61 ms
```

### Observations and questions

My first direct Bedrock request hit the daily token limit and returned
`ThrottlingException`. The deployed Lambda switched to the temporary
shared Bedrock role and returned an answer.

## Homework

I completed the exercise and all four homework levels. I submitted
the write-up on `lec07`, and PR #8 is open in my fork. I finished
AWS cleanup on December 6, 2026.

I worked in Google Cloud Shell with Terraform 1.17.2 and AWS CLI
2.43.3. The original deployment in `us-east-1` had 36 managed resources.

### Basic results

#### Architecture and access

| Role | AWS service | Terraform resource |
|---|---|---|
| UI delivery | CloudFront | aws_cloudfront_distribution.website |
| Static files | S3 | aws_s3_bucket.website |
| Authentication | Cognito | aws_cognito_user_pool.chatbot |
| API entry | API Gateway | aws_api_gateway_rest_api.chatbot |
| Processing | Lambda | aws_lambda_function.chat |
| Inference | Bedrock | MODEL_ID environment variable |
| Monitoring | CloudWatch | aws_cloudwatch_log_group.chat_lambda |
| Permissions | IAM | aws_iam_role.chat_lambda |

Terraform keeps state in a separate private, encrypted, versioned
S3 bucket with locking enabled.

- Anyone can reach the login page. Self-registration is disabled.
- Only the configured user can sign in, and the chat API requires Cognito authentication.
- My unauthenticated POST returned HTTP 401.

I asked the following question.

Explain cloud computing in five simple bullet points, with one practical example.

I recorded these results on 2026-12-06 at 11:02 UTC.

- Model: us.amazon.nova-lite-v1:0.
- Shared Bedrock fallback: activated successfully.
- Input tokens: 14.
- Output tokens: 220.
- Total tokens: 234.
- Stop reason: end_turn.
- Lambda duration: 6954.27 ms.
- Billed duration: 7296 ms.
- Initialization duration: 341.61 ms.
- Memory usage: 92 MB out of 128 MB.
- Response contained five bullet points and a practical example.

#### Monthly cost estimate

I assumed 100 users would each ask 10 questions a day for 20 days
a month, for 20,000 requests. I used the Amazon Nova Lite on-demand
rates published by AWS. [AWS Nova pricing reference](https://aws.amazon.com/blogs/machine-learning/prompting-for-the-best-price-performance/)

- Input: 280,000 tokens x USD 0.06 / 1M = USD 0.0168.
- Output: 4,400,000 tokens x USD 0.24 / 1M = USD 1.056.
- Estimated monthly inference cost: USD 1.0728.

The estimate covers inference before free-tier discounts. Lambda,
API Gateway, CloudFront, S3, Cognito, and CloudWatch can add costs.
Conversation history and longer replies can raise the inference cost.

### AI assistance and personal verification

ChatGPT helped interpret the course requirements, prepare commands,
review the Terraform plan, troubleshoot Bedrock and calculate costs.

I authenticated with AWS, ran the commands, reviewed the deployment
output, signed into the app, asked the test question, and checked
the CloudWatch logs.

### Implementation

#### Change and reason

I lowered `maxTokens` from 512 to 64 in `simplechat/lambda/index.py`
to see how the limit affected completeness, token use, latency, and
inference cost. I kept the other generation settings the same.

#### Terraform plan and deployment

- Plan: 0 to add, 1 to change, 0 to destroy.
- Changed resource: aws_lambda_function.chat.
- The source_code_hash changed with the Lambda package.
- Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

The redacted saved plan shows the package change.

```text
# aws_lambda_function.chat will be updated in-place
~ source_code_hash = "<BASELINE_PACKAGE_HASH>" -> "<MODIFIED_PACKAGE_HASH>"
Plan: 0 to add, 1 to change, 0 to destroy.
```

#### Before and after results

I used the same question as in Basic.

Explain cloud computing in five simple bullet points, with one practical example.

| Metric | Original | First test | Controlled retest | Restored |
|---|---:|---:|---:|---:|
| maxTokens | 512 | 64 | 64 | 512 |
| Input tokens | 14 | 252 | 14 | 14 |
| Output tokens | 220 | 64 | 64 | 249 |
| Total tokens | 234 | 316 | 78 | 263 |
| Duration (ms) | 6954.27 | 5529.11 | 573.67 | 5323.29 |
| Billed duration (ms) | 7296 | 5817 | 574 | 5650 |
| Memory used (MB) | 92 | 92 | 92 | 92 |
| Stop reason | end_turn | max_tokens | max_tokens | end_turn |
| Complete response | Yes | No | No | Yes |

My first test with the lower limit included previous messages, so
input rose from 14 to 252 tokens. I opened a fresh private browser
session and asked the same question with an empty history.

The retest produced 64 output tokens, a 70.91 percent decrease,
and stopped with `max_tokens`. The reply ended midway through the
third bullet and omitted the example. Latency also fell. Cold
starts and shared-role setup may have contributed to the difference.

#### Estimated inference cost

I used the Basic workload of 20,000 monthly requests.

- Original: USD 1.0728 per month.
- Modified: USD 0.3240 per month.
- Estimated reduction: 69.80 percent.

The estimate covers inference before free-tier discounts.

#### Rollback procedure and result

I used `git restore` on `simplechat/lambda/index.py` and confirmed
that `maxTokens` was back to 512. Python syntax and Terraform
validation passed. I checked that the saved rollback plan restored
the original source code hash, then applied it.

- Rollback plan: `Plan: 0 to add, 1 to change, 0 to destroy.`
- Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
- Lambda modification took 8 seconds.

I tested a fresh chat and checked CloudWatch on 2026-12-06 at 11:30 UTC.

- Using model: us.amazon.nova-lite-v1:0
- Shared Bedrock fallback activated successfully.
- Input tokens: 14.
- Output tokens: 249.
- Total tokens: 263.
- Stop reason: end_turn.
- Duration: 5323.29 ms.
- Complete answer with five bullet points and a practical example.

The final Terraform plan reported `No changes. Your infrastructure matches the configuration.`

#### AI assistance and personal verification

ChatGPT helped me design the test, edit the code, review Terraform
plans, troubleshoot, and write up the results. I ran the commands,
reviewed the plans, approved both applies, and tested the browser
and CloudWatch results myself.

### Advanced 1

#### Provider and model

I switched from Amazon Bedrock Nova Lite to Google Gemini
(`gemini-3.5-flash-lite`). I kept the same frontend, Cognito
authentication, and API Gateway.

#### API details

Bedrock used `invoke_model` with an IAM role. For Gemini, I called
`generateContent` over HTTPS with `x-goog-api-key` using Python's
`urllib.request`, so I needed no extra dependencies. I mapped
`messages` to `contents`, `content` to `parts`, `assistant` to
`model`, and `maxTokens` to `maxOutputTokens`. I kept the frontend's
`conversationHistory` format and mapped the response text, finish
reason, and token usage back to the app's format.

#### Initial API test

From Google Cloud Shell, I asked Gemini to tell the story of
Momotaro in three lines.

- HTTP status: 200.
- Input tokens: 13.
- Output tokens: 94.
- Total tokens: 107.
- Response was complete and relevant.

#### Secure API key management

I created the `simplechat/gemini-api-key` secret with the AWS CLI.
I entered the key at a hidden terminal prompt and used a temporary
private file, which I deleted afterward.

Terraform read only the secret metadata and passed the ARN in a
Lambda environment variable. I scoped `secretsmanager:GetSecretValue`
to that one secret. Lambda fetched and cached the key at runtime,
keeping the value out of source, Git, Terraform variables and state,
and the Lambda environment.

#### Deployment

Plan: 1 to add, 1 to change, 0 to destroy.

I created `aws_iam_role_policy.chat_lambda_gemini` and updated
`aws_lambda_function.chat`.

Apply complete! Resources: 1 added, 1 changed, 0 destroyed.

IAM policy creation took 2 seconds.
Lambda modification took 13 seconds.

#### Results

I repeated the question from the earlier tests.

Explain cloud computing in five simple bullet points, with one practical example.

| Metric | Original Nova Lite | Gemini | Restored Nova Lite |
|---|---:|---:|---:|
| Input tokens | 14 | 15 | 14 |
| Output tokens | 220 | 249 | 341 |
| Total tokens | 234 | 264 | 355 |
| Duration (ms) | 6954.27 | 3670.34 | 7709.15 |
| Billed duration (ms) | 7296 | 3968 | 8066 |
| Cold start (ms) | 341.61 | 297.64 | 356.27 |
| Memory used (MB) | 92 | 91 | 92 |
| Complete response | Yes | Yes | Yes |

I recorded this Gemini result from CloudWatch on 2026-12-06 at 12:31 UTC.

- Using model: gemini-3.5-flash-lite
- finishReason: STOP
- stopReason: end_turn
- inputTokens: 15
- outputTokens: 249
- totalTokens: 264
- thoughtsTokens: 0
- Duration: 3670.34 ms

Gemini produced all five bullet points and a practical example.

I estimate the Gemini Lambda call would cost USD 0.000627 for
inference at Google's Standard paid-tier rates of USD 0.30 per
million input tokens and USD 2.50 per million output tokens.
[Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing/#gemini-3.5-flash-lite)

Gemini's project-level request and token limits vary by model and
tier. I made successful calls and left the quota unmeasured.
[Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)

Gemini was faster in these individual calls. Output lengths and
provider setup times differed, so the comparison is limited.

#### Observed failures and troubleshooting

I saw no Gemini authentication, HTTP, quota, or parsing errors in
the API and Lambda tests. The course's shared Bedrock role handled
the earlier Bedrock quota error.

During restoration, the Lambda archive hash differed from the
original deployment hash even though the source diff was clean.
I checked that `index.py` and `requirements.txt` in the ZIP matched
the original Git files byte for byte. The exact metadata difference
in the archive remains unknown.

#### Restoration before Advanced 2

I kept a private patch of the Gemini changes, restored the original
Lambda source and Terraform settings, and set `model_id` back to
`us.amazon.nova-lite-v1:0`. The apply removed the dedicated Gemini
IAM policy and updated the Lambda in 14 seconds.

- Restoration plan: `Plan: 0 to add, 1 to change, 1 to destroy.`
- Apply complete! Resources: 0 added, 1 changed, 1 destroyed.

I recorded the restored Bedrock result on 2026-12-06 at 12:36 UTC.

- Using model: us.amazon.nova-lite-v1:0
- Shared Bedrock fallback activated successfully.
- Input tokens: 14.
- Output tokens: 341.
- Total tokens: 355.
- Stop reason: end_turn.
- Duration: 7709.15 ms.
- Complete answer generated successfully.

The final Terraform plan reported `No changes. Your infrastructure matches the configuration.`
At this point, Terraform managed 36 resources and my source diff
under `simplechat/` was clean.

#### AI assistance and personal verification

ChatGPT helped me with the API integration, credential handling,
code, plan review, and analysis. I ran the commands, tested the
API and browser, created the secret, reviewed the plans, and
checked the CloudWatch logs and restored ZIP.

### Advanced 2

<!-- Redact IDs and emails. Use the redacted STEP 3 command for plan excerpts. -->

#### 2-1 Blue, Green, and acceptance criteria

I published Nova Lite as Blue v1 and pointed API Gateway at the
`live` alias. My first browser test returned HTTP 500. Retrying in
the browser worked without an infrastructure change. I did not
find the cause.

For Green v2, I changed only the model to Nova Micro and sent it 10%
of traffic, with 90% going to Blue. Before deployment, I required at
least three Green requests, zero Lambda or application errors, and
relevant, complete replies with no `max_tokens` stops. I excluded
cold starts, required warm samples from both versions, and set
Green's warm mean limit at twice Blue's. I allowed up to three
batches of 30 requests.

| Stage | Final Terraform plan summary |
|---|---|
| Publish Blue and configure the alias | Plan: 3 to add, 3 to change, 2 to destroy. |
| Publish Green and enable the canary | Plan: 0 to add, 2 to change, 0 to destroy. |
| Promote Green | Plan: 0 to add, 1 to change, 0 to destroy. |
| Roll back to Blue | Plan: 0 to add, 1 to change, 0 to destroy. |
| Reconcile drift | Plan: 0 to add, 1 to change, 0 to destroy. |

#### 2-1 canary results and promotion decision

I ran batch 1 myself. I asked Codex to run batch 2 and approved it,
which departed from the manual execution requirement for 2-1.
I reviewed both batches, approved promotion to Green v2, and ran
the promotion, rollback, and drift exercise myself.

| Version | Requests | Errors | Cold starts | Warm samples | Mean warm latency (ms) |
|---|---:|---:|---:|---:|---:|
| Blue v1 (Nova Lite) | 57 | 0 | 2 | 55 | 653.65 |
| Green v2 (Nova Micro) | 3 | 0 | 2 | 1 | 379.35 |

All 60 replies to `Hello` were relevant and complete and ended with
`end_turn`. After two batches, Green met the three-request minimum
and stayed below the warm latency limit of 1307.30 ms. The comparison
rests on one warm Green sample.

Batch 1 split 28 Blue to 2 Green. Batch 2 split 29 Blue to 1 Green.

#### 2-1 promotion, timed rollback, and drift

I applied the alias-only promotion plan to make v2 primary and
remove weighted routing. All five verification calls reached v2.

I rolled the alias back to v1. The Terraform apply took 15,411 ms.
Terraform reported that the AWS alias update took about one second.
All five verification calls reached v1.

I set the AWS alias directly to v2 to introduce drift. Terraform
proposed one in-place update back to v1. I kept Terraform as the
source of truth and applied that plan. The alias returned to v1
with no weighted routing, and the final plan reported
`No changes. Your infrastructure matches the configuration.`

#### 2-2 AI-assisted experiment setup

- I used Codex with GPT-6.2-Sol high.
- Prompt excerpt: “Reduce maxTokens from 512 to 16. Keep the same
  Nova Lite model as the live Blue version so that the only
  experimental difference is the output token limit.”
- I also asked Codex to use the same test question for both
  versions, follow the criteria below, save the evidence separately,
  and wait for me at each approval checkpoint.
- In 2-1 I compared Nova Lite and Nova Micro. In 2-2 both versions
  used Nova Lite, and I tested a lower output limit with Codex
  running the approved steps.

I used the same question and an empty conversation history for both versions.

> Explain the three main stages of the water cycle (evaporation,
> condensation, and precipitation) in three numbered points.
> Give one everyday example for each stage.

Before deployment, I required zero Lambda function and application
errors, at least three Green requests, and relevant, complete
answers with no truncation or `max_tokens` stops. A complete answer
had to explain all three stages and give an everyday example for
each. I excluded cold starts, required warm samples from both
versions, and set Green's warm mean limit at twice Blue's. I asked
for 30 requests first and additional batches of 30 only as needed,
up to 90 requests.

#### 2-2 Checkpoint 1 — Green deployment plan

Codex checked `simplechat-chat:live` in `us-east-1` (account
`<ACCOUNT_ID>`). The alias sent 100% to Nova Lite v1, while the
latest function configuration still used Nova Micro from 2-1.
The plan restored Nova Lite for the new version, set the 16-token
cap, and sent 10% of traffic to that version. The cap could cut off
replies for users routed to Green.

I reviewed the two in-place updates to `aws_lambda_function.chat`
and `aws_lambda_alias.live` and approved only
`advanced2-2-green.asm_24qo/day7.tfplan`.
The summary was `Plan: 0 to add, 2 to change, 0 to destroy.`

Codex checked both the plan and package checksums before applying
the approved plan. Terraform reported
`Apply complete! Resources: 0 added, 2 changed, 0 destroyed.`
AWS confirmed that Green v3 was active, used Nova Lite, and matched
the reviewed package. The alias sent 90% to Blue v1 and 10% to Green v3.

#### 2-2 Checkpoint 2 — Canary report and recommendation

Codex sent 30 requests through the live alias using the test question
and an empty history. The logs showed Nova Lite on both versions.
One batch met the Green and warm sample minimums.

| Version | Requests | Lambda errors | Application errors | Cold starts | Warm samples | Mean warm latency (ms) | Stop reasons |
|---|---:|---:|---:|---:|---:|---:|---|
| Blue v1 | 27 | 0 | 0 | 1 | 26 | 1813.39 | 27 `end_turn` |
| Green v3 | 3 | 0 | 0 | 1 | 2 | 448.47 | 3 `max_tokens` |

All 27 Blue replies explained all three stages and gave examples
such as a drying puddle, dew forming on grass, and rain during a
storm. Blue's reply to request 10 incorrectly listed mist and dew
as forms of precipitation.

All three Green replies stopped in their introductions:

- Request 13: “Certainly! Here are the three main stages of the water cycle, each with an”
- Request 18: “Certainly! Here are the three main stages of the water cycle with everyday examples:”
- Request 25: “Certainly! Here are the three main stages of the water cycle, along with an”

Green met the request count, error, and latency criteria. Its warm
mean was below the 3626.77 ms limit, based on two warm samples.
All three Green replies were on topic and returned HTTP 200, yet
`max_tokens` cut them off before any explanations or examples.
I rejected Green v3 and agreed with Codex's recommendation to roll
back to 100% Blue v1. AWS still showed 90% v1 and 10% v3 after the
canary. I reviewed the rollback plan separately before approving it.

#### 2-2 Checkpoint 3 — Saved rollback plan

Codex set `canary_weight = 0` and kept `stable_version = "1"`.
The plan removed Green's 10% weight from `aws_lambda_alias.live`,
so Blue v1 would receive 100% of traffic. The Lambda source and
published versions stayed the same. I approved only
`advanced2-2-rollback.n4pvy3m4/day7.tfplan`, with the summary
`Plan: 0 to add, 1 to change, 0 to destroy.`

Codex checked the plan checksum and applied the file in 15,071 ms.
Terraform reported `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`
AWS confirmed that `live` routed 100% to v1 with no weighted
routing. All five requests reached v1, returned HTTP 200 without
Lambda or application errors, and ended with `end_turn`. Codex
checked the replies and found an explanation and an everyday
example for each stage in all five. The final plan reported
`No changes. Your infrastructure matches the configuration.`

I made the decisions at all three 2-2 checkpoints. Codex ran the
canary and applied the two plans I approved. I saw no skipped
approval checkpoints. The factual error in Blue request 10 came
from the model's reply.

## Cleanup

<!-- Complete and push when done with AWS. If continuing beyond the deadline, record the planned cleanup date and update this section afterward. -->

I approved the saved destroy plan for the 37 course resources.
On December 6, 2026, at 14:27 UTC, Terraform reported
`Apply complete! Resources: 0 added, 0 changed, 37 destroyed.`
Codex confirmed that Terraform listed no remaining resources and
checked that the app's API Gateway, S3 bucket, Lambda, Cognito pool,
CloudFront distribution, CloudWatch log group, and IAM role were gone.

I approved the remaining cleanup on December 6, 2026. Codex checked
that Terraform state was empty again, then ran the course's state
bucket deletion script with its safety checks enabled. The script
reported `Deleted bucket <STATE_BUCKET>.` and S3 confirmed the bucket
was gone.

At 14:31 UTC, AWS Secrets Manager accepted permanent deletion of
`simplechat/gemini-api-key` in `us-east-1` with no recovery window.
