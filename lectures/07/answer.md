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
- Cognito sign-in succeeded.
- A fresh private browser window displayed the login page.

Lambda logs:

```text
2026-12-06T11:02:06.342000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d Using model: us.amazon.nova-lite-v1:0
2026-12-06T11:02:09.220000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock
2026-12-06T11:02:11.564000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d Bedrock response: {"output": {"message": {"content": [{"text": "- **Accessibility**: Cloud computing allows users to access data and applications from any location with an internet connection, enabling remote work and collaboration.\n  \n- **Scalability**: Users can easily scale resources up or down based on their needs, without significant upfront investment in hardware.\n\n- **Cost Efficiency**: It typically operates on a pay-as-you-go model, reducing the need for large capital expenditures on IT infrastructure.\n\n- **Reliability**: Cloud providers offer robust backup and disaster recovery options, ensuring data safety and availability.\n\n- **Maintenance-Free**: Cloud services are managed by the provider, so users don't have to worry about hardware maintenance or software updates.\n\n**Practical Example**: A small business using Google Workspace for their email, document creation, and storage benefits from accessibility, as employees can work from anywhere; scalability, as they can add more storage or users as needed; cost efficiency, as they only pay for what they use; reliability, with automatic backups and 99.9% uptime; and maintenance-free operations, as Google handles all updates and maintenance."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 14, "outputTokens": 220, "totalTokens": 234, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T11:02:11.582000+00:00 2026/12/06/[$LATEST]822cf5a903d143359a6b0fa8db1a3a2d REPORT RequestId: acce523f-4a89-4775-987e-3a4d496ffe7f	Duration: 6954.27 ms	Billed Duration: 7296 ms	Memory Size: 128 MB	Max Memory Used: 92 MB	Init Duration: 341.61 ms
```

### Observations and questions

The initial direct Bedrock request failed with ThrottlingException
because of the daily token allowance. The deployed Lambda successfully
switched to the temporary shared Bedrock role and returned an answer.

## Homework

- Progress: Exercise, Basic, Implementation, Advanced 1, and both Advanced 2 technical exercises completed. Advanced 2-1 batch 2 was AI-assisted. Submission and cleanup are pending.
- Development environment: Google Cloud Shell.
- Terraform: 1.17.2.
- AWS CLI: 2.43.3.
- Deployment region: us-east-1.
- Managed Terraform resources: 36.

### Basic results

Architecture:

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

Terraform state is stored separately in a private, encrypted,
versioned S3 bucket with state locking enabled.

Access scope:

- The website entry point is publicly reachable.
- Public self-registration is disabled.
- Only the configured user is authorized to sign in.
- The chat API requires Cognito authentication.
- An unauthenticated POST request returned HTTP 401.
- A fresh private browser window displayed the login page.

Test question:

Explain cloud computing in five simple bullet points, with one practical example.

Observed results on 2026-12-06 at 11:02 UTC:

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

Monthly cost estimate:

Assumptions: 100 users, 10 questions per user per day,
20 active days per month, giving 20,000 monthly questions.

Using the Amazon Nova Lite on-demand rates published by AWS.
[AWS Nova pricing reference](https://aws.amazon.com/blogs/machine-learning/prompting-for-the-best-price-performance/)

- Input: 280,000 tokens x USD 0.06 / 1M = USD 0.0168.
- Output: 4,400,000 tokens x USD 0.24 / 1M = USD 1.056.
- Estimated monthly inference cost: USD 1.0728.

This estimate excludes free-tier discounts and additional charges
from Lambda, API Gateway, CloudFront, S3, Cognito and CloudWatch.
Conversation history and longer responses may increase costs.

### AI assistance and personal verification

ChatGPT helped interpret the course requirements, prepare commands,
review the Terraform plan, troubleshoot Bedrock and calculate costs.

I personally authenticated with AWS, executed the commands,
reviewed the deployment output, signed into the deployed application,
submitted the test question and inspected the CloudWatch logs.

### Implementation

#### Change and reason

Changed maxTokens from 512 to 64 in simplechat/lambda/index.py
to investigate response completeness, token consumption,
execution latency and inference costs.

All other generation parameters remained unchanged.

#### Terraform plan and deployment

- Plan: 0 to add, 1 to change, 0 to destroy.
- Changed resource: aws_lambda_function.chat.
- The source_code_hash changed with the Lambda package.
- Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

Redacted excerpt from the saved deployment plan:

```text
# aws_lambda_function.chat will be updated in-place
~ source_code_hash = "<BASELINE_PACKAGE_HASH>" -> "<MODIFIED_PACKAGE_HASH>"
Plan: 0 to add, 1 to change, 0 to destroy.
```

#### Before and after results

Test question:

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

The first modified test included previous conversation history,
increasing input consumption from 14 to 252 tokens.

I corrected this by opening a fresh private browser session
and repeating the same question with empty conversation history.

The controlled retest generated exactly 64 output tokens and
stopped with max_tokens. The response ended midway through
the third bullet point and omitted the practical example.

Output token consumption decreased by 70.91 percent.

Observed latency also decreased, but differences in cold starts
and shared Bedrock role initialization prevent attributing
the entire improvement to the token limit alone.

#### Estimated inference cost

Using the Basic workload of 20,000 requests per month:

- Original: USD 1.0728 per month.
- Modified: USD 0.3240 per month.
- Estimated reduction: 69.80 percent.

The reduction came at the expense of response completeness.
The estimate excludes other AWS services and free-tier discounts.

#### Rollback procedure and result

1. Restored simplechat/lambda/index.py using git restore.
2. Verified maxTokens returned to 512.
3. Passed Python syntax and Terraform validation.
4. Generated and reviewed the saved rollback plan.
5. Confirmed restoration of the original source code hash.
6. Applied the reviewed rollback plan.
7. Tested the chatbot in a fresh conversation.
8. Verified CloudWatch logs and the final Terraform plan.

Rollback plan:
Plan: 0 to add, 1 to change, 0 to destroy.

Rollback deployment:
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

Lambda modification completed after 8 seconds.

Rollback verification on 2026-12-06 at 11:30 UTC:

- Using model: us.amazon.nova-lite-v1:0
- Shared Bedrock fallback activated successfully.
- Input tokens: 14.
- Output tokens: 249.
- Total tokens: 263.
- Stop reason: end_turn.
- Duration: 5323.29 ms.
- Complete answer with five bullet points and a practical example.

Final Terraform plan:
No changes. Your infrastructure matches the configuration.

The original application configuration was fully restored.

#### AI assistance and personal verification

ChatGPT assisted with experimental design, code changes,
Terraform plan review, troubleshooting and documentation.

I personally executed the commands, reviewed the plans,
approved deployment and rollback, tested the browser application,
corrected the conversation-history issue and verified CloudWatch logs.

### Advanced 1

#### Provider and model

Replaced Amazon Bedrock Nova Lite with Google Gemini
(gemini-3.5-flash-lite) while preserving the frontend,
Cognito authentication and API Gateway.

#### API details

- Bedrock: invoke_model with IAM role authentication.
- Gemini: generateContent over HTTPS with x-goog-api-key.
- Converted messages to contents and content to parts.
- Converted assistant roles to model roles for Gemini.
- Mapped maxTokens to maxOutputTokens.
- Normalized response text, finish reason and token usage.
- Preserved the existing conversationHistory contract.
- Used Python urllib.request without additional dependencies.

#### Initial API test

Sent a minimal request from Google Cloud Shell asking Gemini
to tell the story of Momotaro in three lines.

- HTTP status: 200.
- Input tokens: 13.
- Output tokens: 94.
- Total tokens: 107.
- Response was complete and relevant.

#### Secure API key management

Created the simplechat/gemini-api-key secret using AWS CLI.
Entered the key through a hidden terminal prompt and used
a temporary private file that was deleted afterward.

Terraform retrieved only the secret metadata.
Lambda received the secret ARN as an environment variable.
A dedicated IAM policy granted secretsmanager:GetSecretValue
for this specific secret only.

The Lambda retrieved and cached the API key at runtime.
The key was not placed in source code, Git, Terraform variables,
Lambda environment variables or Terraform-managed secret values.

#### Deployment

Plan: 1 to add, 1 to change, 0 to destroy.

Created aws_iam_role_policy.chat_lambda_gemini and updated
aws_lambda_function.chat.

Apply complete! Resources: 1 added, 1 changed, 0 destroyed.

IAM policy creation took 2 seconds.
Lambda modification took 13 seconds.

#### Results

Test question:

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

Gemini CloudWatch evidence on 2026-12-06 at 12:31 UTC:

- Using model: gemini-3.5-flash-lite
- finishReason: STOP
- stopReason: end_turn
- inputTokens: 15
- outputTokens: 249
- totalTokens: 264
- thoughtsTokens: 0
- Duration: 3670.34 ms

Gemini produced all five bullet points and a practical example.

At Google's Standard paid-tier rates of USD 0.30 per million input
tokens and USD 2.50 per million output tokens, the observed Gemini
Lambda call would cost about USD 0.000627 for inference. This is a
rate-based estimate. [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing/#gemini-3.5-flash-lite)

Gemini applies project-level request and token limits that vary by
model and usage tier. The experiment recorded successful responses
and did not measure the project's quota. [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)

Gemini had lower observed latency, but the experiment used
individual requests with different output lengths and provider
initialization overheads. It is not a definitive performance benchmark.

#### Observed failures and troubleshooting

No Gemini authentication, HTTP, quota or response parsing
failure was observed during the successful API and Lambda tests.

The earlier Bedrock account quota issue was handled by the
course-provided shared Bedrock fallback.

During restoration, the Lambda archive hash differed from the
original deployment hash despite a clean source diff.

I inspected the ZIP archive and confirmed that index.py and
requirements.txt both matched the original Git source byte for byte.
The precise archive metadata difference was not established.

#### Restoration before Advanced 2

Preserved a private patch of the Gemini implementation.

Restored the original Lambda source and Terraform configuration
and changed model_id back to us.amazon.nova-lite-v1:0.

Restoration plan:
Plan: 0 to add, 1 to change, 1 to destroy.

The only destroyed resource was the dedicated Gemini IAM policy.

Apply complete! Resources: 0 added, 1 changed, 1 destroyed.

Lambda modification completed after 14 seconds.

Restoration evidence on 2026-12-06 at 12:36 UTC:

- Using model: us.amazon.nova-lite-v1:0
- Shared Bedrock fallback activated successfully.
- Input tokens: 14.
- Output tokens: 341.
- Total tokens: 355.
- Stop reason: end_turn.
- Duration: 7709.15 ms.
- Complete answer generated successfully.

Final Terraform plan:
No changes. Your infrastructure matches the configuration.

Managed Terraform resource count: 36.
No remaining source modifications under simplechat/.

The Gemini secret will be deleted during final cleanup.

#### AI assistance and personal verification

ChatGPT assisted with API integration, secure credential
management, code generation, plan review and analysis.

I personally executed the commands, tested the API, created
the secret, reviewed Terraform plans, tested the browser,
verified CloudWatch logs and checked the restored ZIP contents.

### Advanced 2

<!-- Redact IDs and emails. Use the redacted STEP 3 command for plan excerpts. -->

#### 2-1 Blue, Green, and acceptance criteria

Published Nova Lite as Blue v1 and routed API Gateway through the
`live` alias. The first browser test returned HTTP 500. A browser
retry succeeded without an infrastructure change. The cause was
undetermined.

Green v2 changed only the model to Nova Micro. The canary sent 90%
of traffic to Blue and 10% to Green. Before deploying Green, I
required at least three Green invocations, zero Lambda or application
errors, relevant and complete answers, and no `max_tokens` stop.
Green's warm mean had to be at most twice Blue's. I excluded cold
starts and required warm samples for both versions. I allowed up to
three batches of 30 requests if the evidence was insufficient.

| Stage | Final Terraform plan summary |
|---|---|
| Publish Blue and configure the alias | Plan: 3 to add, 3 to change, 2 to destroy. |
| Publish Green and enable the canary | Plan: 0 to add, 2 to change, 0 to destroy. |
| Promote Green | Plan: 0 to add, 1 to change, 0 to destroy. |
| Roll back to Blue | Plan: 0 to add, 1 to change, 0 to destroy. |
| Reconcile drift | Plan: 0 to add, 1 to change, 0 to destroy. |

#### 2-1 canary results and promotion decision

I ran batch 1 manually. Codex ran batch 2 at my request and with my
approval. This deviated from the manual execution requirement for
2-1. I reviewed the combined results and approved the decision to
promote Green version 2. I performed the promotion, rollback, and
drift exercise manually.

| Version | Requests | Errors | Cold starts | Warm samples | Mean warm latency (ms) |
|---|---:|---:|---:|---:|---:|
| Blue v1 (Nova Lite) | 57 | 0 | 2 | 55 | 653.65 |
| Green v2 (Nova Micro) | 3 | 0 | 2 | 1 | 379.35 |

All 60 `Hello` responses were relevant and complete and ended with
`end_turn`. Green reached the predefined minimum of three requests,
and its mean warm latency was below the limit of twice Blue's mean
(1307.30 ms). Green had one warm sample, which limits the latency
comparison. The criteria were met after two batches.

Batch 1 split 28 Blue to 2 Green. Batch 2 split 29 Blue to 1 Green.

#### 2-1 promotion, timed rollback, and drift

The promotion plan updated only `aws_lambda_alias.live`, set the
primary version to 2, and removed weighted routing. After applying
it, five of five verification invocations reached v2.

The rollback plan updated only the alias and returned it to v1.
The Terraform apply took 15,411 ms in total, and Terraform reported
the AWS alias modification completed after about one second. Five of
five verification invocations reached v1.

I deliberately introduced drift by setting the AWS alias directly
to v2. Terraform detected the difference and proposed one in-place
update, from v2 back to v1. I treated the reviewed Terraform
configuration as authoritative and applied the reconciliation plan.
The final alias had primary version 1 with no weighted routing.
The final plan reported `No changes. Your infrastructure matches the configuration.`

#### 2-2 AI-assisted experiment setup

- AI agent and model: Codex (GPT-6).
- Prompt excerpt: “Reduce maxTokens from 512 to 16. Keep the same
  Nova Lite model as the live Blue version so that the only
  experimental difference is the output token limit.”
- The prompt also required a substantive shared test question,
  the acceptance criteria below, separate evidence, and explicit
  human approval at deployment, canary decision, and final switch
  or rollback.
- Experimental difference from 2-1: 2-1 compared Nova Lite with
  Nova Micro. 2-2 holds the model fixed and changes the output
  token limit. Codex prepares and executes approved steps in 2-2.

Test question for both versions, with empty conversation history:

> Explain the three main stages of the water cycle (evaporation,
> condensation, and precipitation) in three numbered points.
> Give one everyday example for each stage.

Before deployment I set these criteria: zero Lambda function
errors and zero application-level errors, at least three Green
requests, relevant and complete answers, and no truncation or
`max_tokens` stops. A complete answer must explain all three stages
and give an everyday example for each. Green's mean warm Lambda
duration must be at most twice Blue's. Exclude cold starts and
require warm samples from both versions. Begin with 30 requests and
add 30-request batches only if more evidence is needed, up to 90.

#### 2-2 Checkpoint 1 — Green deployment plan

Codex verified the target `simplechat-chat:live` in `us-east-1`
(account `<ACCOUNT_ID>`). The live alias routed 100% to Nova Lite v1.
The latest function configuration still used Nova Micro from 2-1.
The saved plan restores Nova Lite for the new published version and
deploys the package with the 16-token cap. The alias keeps Blue v1
as primary and gives the newly published version 10% of requests.
The new version number will be available after apply.

The saved plan contains two in-place updates, to
`aws_lambda_function.chat` and `aws_lambda_alias.live`. The plan
summary is `Plan: 0 to add, 2 to change, 0 to destroy.` The cap can
truncate replies for users routed to Green while the canary runs.
I reviewed Checkpoint 1 and explicitly approved only the saved
Green deployment plan at `advanced2-2-green.asm_24qo/day7.tfplan`.

Codex verified the saved plan and Lambda package checksums and
applied the approved plan. Terraform reported
`Apply complete! Resources: 0 added, 2 changed, 0 destroyed.`
AWS confirmed that Green v3 was active, used Nova Lite, and matched
the reviewed package. The live alias routed 90% to Blue v1 and 10%
to Green v3.

#### 2-2 Checkpoint 2 — Canary report and recommendation

Codex invoked the live alias 30 times with the recorded question
and an empty conversation history. The invocation logs identified
Nova Lite on both versions. The first batch reached the Green and
warm sample minimums.

| Version | Requests | Lambda errors | Application errors | Cold starts | Warm samples | Mean warm latency (ms) | Stop reasons |
|---|---:|---:|---:|---:|---:|---:|---|
| Blue v1 | 27 | 0 | 0 | 1 | 26 | 1813.39 | 27 `end_turn` |
| Green v3 | 3 | 0 | 0 | 1 | 2 | 448.47 | 3 `max_tokens` |

All 27 Blue replies supplied explanations and everyday examples
for all three stages. The Blue reply to request 10 incorrectly
listed mist and dew among the forms of precipitation. Typical
examples in other Blue replies included a drying puddle, dew
forming on grass, and rain during a storm.

All three Green replies stopped in their introductions:

- Request 13: “Certainly! Here are the three main stages of the water cycle, each with an”
- Request 18: “Certainly! Here are the three main stages of the water cycle with everyday examples:”
- Request 25: “Certainly! Here are the three main stages of the water cycle, along with an”

Green met the request count, error, and warm latency criteria.
Its warm mean was below the 3626.77 ms limit, based on two warm
Green samples. All three Green replies were on topic but
incomplete, with no stage explanations or examples. The visible
truncation and `max_tokens` stops failed the quality criteria.
Codex recommended rollback to 100% Blue v1.

After the batch, AWS still reported 90% v1 and 10% v3. I reviewed
the canary and rejected Green v3 because all three replies were
truncated and ended with `max_tokens`, despite successful HTTP
responses and acceptable latency. I approved the decision to roll
back to 100% Blue v1. Approval to apply the saved rollback plan is
a separate checkpoint.

#### 2-2 Checkpoint 3 — Saved rollback plan

Codex set `canary_weight = 0` and kept `stable_version = "1"`.
The saved plan at `advanced2-2-rollback.n4pvy3m4/day7.tfplan`
contains one in-place change to `aws_lambda_alias.live`. It removes
the 10% weight on v3 and leaves v1 as primary, so the expected
routing is 100% Blue v1. The plan summary is
`Plan: 0 to add, 1 to change, 0 to destroy.` The Lambda source
and published versions are unchanged by the rollback plan.
I reviewed Checkpoint 3 and explicitly approved applying only
`advanced2-2-rollback.n4pvy3m4/day7.tfplan`.

Codex verified the plan checksum and applied that file. Terraform
reported `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`
The apply took 15,071 ms. AWS confirmed that `live` had primary
version 1 and no weighted routing. Five of five requests reached
v1, returned HTTP 200 without Lambda or application errors, and
ended with `end_turn`. Codex checked the actual answers. Each
explained all three water-cycle stages and gave one everyday
example per stage. The final Terraform plan reported
`No changes. Your infrastructure matches the configuration.`

No approval checkpoint was bypassed in 2-2. The Blue factual error
recorded at Checkpoint 2 was a model output error. The 2-2 Green
version failed the completeness criterion even though it was
faster and returned successful HTTP responses. In 2-1 the model
change met the predefined criteria for the greeting prompt and
was promoted before the timed rollback and drift demonstration.
In 2-2 I reviewed and decided at all three checkpoints, and Codex
executed the approved deployment and rollback and ran the canary.

## Cleanup

<!-- Complete and push when done with AWS. If continuing beyond the deadline, record the planned cleanup date and update this section afterward. -->

- Cleanup status: Planned for December 6, 2026, after submission and approval.
- After approved cleanup, record the final Terraform destroy and redacted state bucket deletion results. The separately managed Gemini secret also remains pending deletion.
