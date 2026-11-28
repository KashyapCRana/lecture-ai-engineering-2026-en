# Lecture 06 Answers

## Exercises

### Step 1 - Tool discovery

Direct agent tool: `search_materials`

MCP agent tool: `glossary_search_glossary`

Both agents provide tool names, descriptions and argument
schemas to the model. The difference is that the MCP agent
discovers its tools from a separate server.

### Step 2 - Glossary MCP server

Actual trace:

    [tool call]   glossary_search_glossary({'query': 'homework levels'})

The model correctly explained the Basic, Implementation
and Advanced homework levels using the glossary result.

### Step 3 - Fetch MCP server

Added `mcp-server-fetch==2026.11.11` to the configuration.

Actual traces:

    [tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
    [tool call]   glossary_search_glossary({'query': 'Model Context Protocol'})

The model fetched the website and also searched the course
glossary before answering.

### Step 4 - AWS Knowledge MCP server

Added the remote server:

https://knowledge-mcp.global.api.aws

Actual trace:

    [tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview', 'topics': ['general']})

The model explained S3 versioning using the AWS
documentation returned by the server.

### Results

| Exercise | Tools available | Input tokens | Output tokens | Model responses |
|---|---:|---:|---:|---:|
| Glossary | 1 | 621 | 150 | 2 |
| Fetch | 2 | 3863 | 146 | 3 |
| AWS | 7 | 6259 | 91 | 2 |

The Fetch and AWS servers were added without changing
the agent code. Fetch runs locally through stdio, while
AWS Knowledge is accessed through Streamable HTTP.

One interesting result was that the model used both Fetch
and the glossary for a single question. The AWS answer
also included a lecture number even though the question
was about external documentation.

The token counts are not directly comparable because
the questions, available tools and returned content differ.

## Homework

### Basic

Added the following registration in `app/mcp_server.py`:

```python
server.tool()(tools.get_lecture_summary)
```

The number of tools increased from 7 to 8.

Question: What will we learn in Lecture 02?

Actual trace:

    [tool call]   glossary_get_lecture_summary({'lecture': 2})
    [tool return] glossary_get_lecture_summary -> # Lecture 02 Fine-Tuning and LoRA

The model returned a summary of fine-tuning, LoRA,
QLoRA and the practical exercises.

Input: 5784 tokens
Output: 340 tokens
Model responses: 2

All 24 existing tests passed.

No changes to the agent or its configuration were needed
for the new tool to become available.

### Implementation

I extended the `make_quiz` concept from Lecture 03 and
registered it as an MCP tool.

The function generates a question and answer using a
random glossary entry from the requested lecture.
Supported lecture numbers are obtained from the glossary
rather than hardcoded.

The available lectures in the current glossary are
1, 2, 3, 4 and 6.

After registration, nine MCP tools were available.

#### Valid and invalid arguments

Question: Create a quiz for Lecture 2.

    [tool call]   glossary_make_quiz({'lecture': 2})

The tool generated a question about fine-tuning and
returned its glossary definition.

Input: 5660 tokens
Output: 178 tokens
Model responses: 2

Question: Make a quiz for Lecture 99.

    [tool call]   glossary_make_quiz({'lecture': 99})

Returned message:

    Lecture 99 is unavailable for quiz generation.
    Available lectures: 1, 2, 3, 4, 6.
    Choose a supported lecture.

Input: 5621 tokens
Output: 93 tokens
Model responses: 2

The model communicated the error instead of generating
a quiz for a nonexistent lecture.

Direct function calls also produced valid quizzes for
Lectures 2 and 3 and validation messages for 0 and -1.

#### Return vs raise

I compared normal returns and raised exceptions using
Lecture 99 and a controlled FunctionModel. The exception
was raised inside a temporary MCP server.

Normal return:

    [tool call]   glossary_make_quiz({'lecture': 99})
    [tool return] glossary_make_quiz -> Lecture 99 is unavailable for quiz generation. Available lectures: 1, 2, 3, 4, 6. Choose a supported lecture.

Raised ValueError:

    [tool call]   glossary_make_quiz({'lecture': 99})
    [tool error]  glossary_make_quiz -> Error executing tool make_quiz

Initially, the exception test failed because I expected
the detailed error message to reach the model.

With MCP SDK 2.3.0, the full exception was logged on
the server, but only a generic error reached the client
as a RetryPromptPart. A normal return preserved the
message in a ToolReturnPart.

I corrected the test to check this behavior.

The two servers expose different tool sets, so I did not
compare their token consumption.

For an expected input error, returning a useful message
is preferable in this case because the model can tell
the learner which lecture numbers are available.

#### Tests

Added six unit tests and three MCP integration tests.

The unit tests cover valid quizzes, invalid lecture
numbers and dynamic discovery of available lectures.

The integration tests check valid and invalid tool calls
through MCP, including the return vs raise experiment.

The additional automated tests do not require Gemini
API calls.

Final result: 33 passed in 13.82 seconds.

### Advanced

I chose Codex and Cursor for comparison because I use
AI coding tools and wanted to understand how the course
configuration relates to these applications.

Research date: 2026-11-28.

Official references:

- https://developers.openai.com/codex/mcp
- https://developers.openai.com/codex/config-basic
- https://cursor.com/docs/mcp

#### Configuration comparison

| Feature | Course agent | Codex | Cursor |
|---|---|---|---|
| Format | JSON | TOML | JSON |
| Root key | mcpServers | mcp_servers | mcpServers |
| Project file | app/mcp_servers.json | .codex/config.toml | .cursor/mcp.json |
| Global file | Not implemented | ~/.codex/config.toml | ~/.cursor/mcp.json |
| Local server | command, args | command, args | command, args |
| Remote server | url | url | url |
| STDIO | Yes | Yes | Yes |
| Streamable HTTP | Yes | Yes | Yes |

The course agent explicitly reads its configuration file.
Codex and Cursor also support global configurations.
Codex requires project trust for project-level settings.

#### Codex example

File: `.codex/config.toml`

```toml
[mcp_servers.glossary]
command = "uv"
args = ["run", "python", "-m", "app.mcp_server"]

[mcp_servers.fetch]
command = "uvx"
args = ["mcp-server-fetch==2026.11.11", "--no-readability-js"]

[mcp_servers.aws]
url = "https://knowledge-mcp.global.api.aws"
```

#### Cursor example

File: `.cursor/mcp.json`

```json
{
  "mcpServers": {
    "glossary": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "python", "-m", "app.mcp_server"]
    },
    "fetch": {
      "type": "stdio",
      "command": "uvx",
      "args": [
        "mcp-server-fetch==2026.11.11",
        "--no-readability-js"
      ]
    },
    "aws": {
      "url": "https://knowledge-mcp.global.api.aws"
    }
  }
}
```

Both examples require uv and uvx to be available and
the glossary server to start in the repository directory.

Cursor's configuration is particularly similar to the
course configuration. Codex uses TOML, but the command,
arguments and remote URL serve the same purposes.

#### Authentication and security

The course loader supports command, args, env and url.
It does not explicitly configure OAuth or HTTP headers.

Codex supports environment-based credentials, OAuth
and tool approval settings. Cursor also supports
environment variable interpolation, authentication
headers and OAuth.

The Fetch server documents restrictions on private IP
addresses and robots.txt handling. I kept the default
restrictions enabled during the exercise.

AWS Knowledge MCP does not require authentication,
although rate limits apply.

Remote servers receive tool inputs, so confidential
course data and credentials should not be sent to them.

Additional references:

- https://github.com/modelcontextprotocol/servers/tree/main/src/fetch
- https://github.com/modelcontextprotocol/servers/security/advisories
- https://awslabs.github.io/mcp/servers/aws-knowledge-mcp-server

The Codex and Cursor examples are based on documentation.
I did not run these configurations in either client.

## Environment and verification

- Google Cloud Shell (Codespaces quota was exhausted)
- Python 3.12.3
- Pydantic AI 2.57.0
- MCP SDK 2.3.0
- gemini-3.5-flash-lite
- Final test result: 33 passed

I verified the tool calls, returned messages, invalid
arguments and automated test results in Cloud Shell.

AI assistance was used for implementation, testing,
research and documentation.
