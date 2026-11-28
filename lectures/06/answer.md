# Lecture 06 answers

## Exercises

### Step 1 - Tool discovery

- Direct agent tool: search_materials
- MCP agent tool: glossary_search_glossary
- Both approaches expose tool names, descriptions and
  argument schemas to the model.
- The MCP agent discovers its tools from a separate server.

### Step 2 - Own MCP server

- Tool name: glossary_search_glossary
- Actual trace:

    [tool call]   glossary_search_glossary({'query': 'homework levels'})

- The server returned the course glossary entry describing
  the three homework levels.
- Input tokens: 621
- Output tokens: 150
- Model responses: 2

### Step 3 - Published Fetch MCP server

- Package: mcp-server-fetch==2026.11.11
- Transport: stdio
- Available tools: 2
- Actual traces:

    [tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
    [tool call]   glossary_search_glossary({'query': 'Model Context Protocol'})

- The website was successfully retrieved and summarized.
- The agent additionally consulted the course glossary.
- Input tokens: 3863
- Output tokens: 146
- Model responses: 3

### Step 4 - Remote AWS Knowledge MCP server

- Endpoint: https://knowledge-mcp.global.api.aws
- Transport: Streamable HTTP
- Available tools across all servers: 7
- AWS tools discovered: 5
- Actual trace:

    [tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview', 'topics': ['general']})

- The server returned AWS documentation about S3 versioning.
- The model explained version preservation and delete markers.
- Input tokens: 6259
- Output tokens: 91
- Model responses: 2

### Observations

- MCP separates tool implementation from agent implementation.
- Servers can be added through configuration without modifying
  the agent's source code.
- Server-name prefixes distinguish tools from different servers.
- The agent can combine tools from multiple MCP servers.
- Input token consumption increased across these exercises,
  although differences in questions, tool schemas and returned
  content prevent a controlled comparison.
- External MCP servers should be trusted and their permissions
  and data-handling risks should be reviewed.
- The AWS answer included a course lecture marker even though
  the question concerned external documentation.

### Environment

- Google Cloud Shell
- Python 3.12.3
- Pydantic AI 2.57.0
- MCP SDK 2.3.0
- Model: gemini-3.5-flash-lite
- Baseline tests: 24 passed

Google Cloud Shell was used because the GitHub Codespaces
usage allowance was exhausted.

## Homework

### Basic

#### What I implemented

- Published the existing get_lecture_summary function
  through app/mcp_server.py.
- Kept the agent code and MCP configuration unchanged
  from the completed exercise.

#### Results

- The number of available MCP tools increased from 7 to 8.
- The agent automatically discovered glossary_get_lecture_summary.
- Asked: What will we learn in Lecture 02?

Actual trace:

    [tool call]   glossary_get_lecture_summary({'lecture': 2})
    [tool return] glossary_get_lecture_summary -> # Lecture 02 Fine-Tuning and LoRA

- Input tokens: 5784
- Output tokens: 340
- Model responses: 2
- Test results: 24 passed in 5.64 seconds.

#### Observations

The agent discovered the newly published tool without
requiring changes to the client implementation.

This demonstrates the separation between MCP server-side
tool registration and client-side tool discovery.

### Implementation

#### What I implemented

I reused the Lecture 03 make_quiz concept and published
an improved version as an MCP tool.

- Generates questions and answers from actual glossary entries.
- Discovers supported lectures dynamically.
- Handles unavailable, zero and negative lecture numbers.
- Returns actionable validation messages instead of inventing content.
- Requires no changes to the MCP client or its configuration.

The available glossary lectures were 1, 2, 3, 4 and 6.
The total number of discovered MCP tools increased from 8 to 9.

#### Valid argument experiment

Question: Create a quiz for Lecture 2.

Actual trace:

    [tool call]   glossary_make_quiz({'lecture': 2})

The tool returned a grounded question about fine-tuning
and its definition.

- Input tokens: 5660
- Output tokens: 178
- Model responses: 2

#### Invalid argument experiment

Question: Make a quiz for Lecture 99.

Actual trace:

    [tool call]   glossary_make_quiz({'lecture': 99})

The tool returned:

    Lecture 99 is unavailable for quiz generation.
    Available lectures: 1, 2, 3, 4, 6.
    Choose a supported lecture.

The model communicated the validation message without
inventing a quiz.

- Input tokens: 5621
- Output tokens: 93
- Model responses: 2

Direct function calls also confirmed valid results for
Lectures 2 and 3 and actionable errors for 0 and -1.

#### Normal return versus raised exception

I used a controlled FunctionModel and a temporary MCP
server to compare both approaches using lecture=99.

Normal return:

    [tool call]   glossary_make_quiz({'lecture': 99})
    [tool return] glossary_make_quiz -> Lecture 99 is unavailable for quiz generation. Available lectures: 1, 2, 3, 4, 6. Choose a supported lecture.

Raised ValueError:

    [tool call]   glossary_make_quiz({'lecture': 99})
    [tool error]  glossary_make_quiz -> Error executing tool make_quiz

With MCP SDK 2.3.0, the detailed unexpected exception
remained in the server logs. The client received a generic
error through RetryPromptPart.

A normal return preserved the actionable message through
ToolReturnPart.

The initial experimental assertion incorrectly expected
the exception details to reach the client. I corrected
the assertion to reflect the observed SDK behavior and
verified both message types and their contents.

The two experimental servers expose different tool sets,
so their token counts are not directly comparable.

The production implementation retains normal returns
for expected invalid inputs.

#### Automated verification

- Original course tests: 24 passed.
- Additional quiz unit tests: 6 passed.
- Additional MCP integration tests: 3 passed.
- Complete test suite: 33 passed in 11.06 seconds.

The additional tests use a local MCP server and controlled
model without requiring external model API calls.

#### Observations

MCP allows reusable Python functions to be exposed to
different clients without changing the agent implementation.

Expected validation errors should provide useful recovery
instructions. Unexpected internal exceptions should not
unnecessarily expose implementation details.

I verified tool discovery, real Gemini execution, boundary
conditions, MCP message types and the automated test results
in Google Cloud Shell.

### Advanced

#### Research objective

Compare the MCP configuration of OpenAI Codex and Cursor
with the AIE2026 course agent.

Research date: 2026-11-28.

#### Official documentation

- Codex MCP:
  https://developers.openai.com/codex/mcp
- Codex configuration:
  https://developers.openai.com/codex/config-basic
- Cursor MCP:
  https://cursor.com/docs/mcp

#### Configuration comparison

| Feature | Course agent | Codex | Cursor |
|---|---|---|---|
| Format | JSON | TOML | JSON |
| Root key | mcpServers | mcp_servers | mcpServers |
| Project file | app/mcp_servers.json | .codex/config.toml | .cursor/mcp.json |
| Global file | Not implemented | ~/.codex/config.toml | ~/.cursor/mcp.json |
| Local server | command and args | command and args | command and args |
| Remote server | url | url | url |
| STDIO | Supported | Supported | Supported |
| Streamable HTTP | Supported | Supported | Supported |

The course agent explicitly loads its configuration file.
Codex and Cursor support both project-level and user-level
configuration.

Codex loads project-level configuration for trusted projects.
Cursor supports project and global configuration for its
editor and CLI. Hosted Cloud Agents have separate settings.

#### Equivalent Codex configuration

Example project file: .codex/config.toml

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

#### Equivalent Cursor configuration

Example project file: .cursor/mcp.json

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

These examples assume that uv and uvx are installed
and the glossary subprocess starts from the course
repository directory.

#### Authentication and tool management

The course loader supports command, args, env and url.
Its current implementation does not explicitly configure
OAuth or HTTP authentication headers.

Codex supports environment-based credential forwarding,
bearer-token environment variables, OAuth, tool selection
and tool approval settings.

Cursor supports environment variable interpolation,
authentication headers and OAuth.

These clients provide more configuration and permission
management options than the minimal course implementation.

#### External server provenance and security

The Fetch server is distributed through the MCP
reference servers repository:

https://github.com/modelcontextprotocol/servers/tree/main/src/fetch

Its documented defaults restrict private network access
and enforce robots.txt rules for autonomous retrieval.

The course pins the package to version 2026.11.11
for reproducibility. The security restrictions were not
disabled during the exercise.

However, version pinning does not guarantee security.
Published security advisories should be checked before
using the server in production.

https://github.com/modelcontextprotocol/servers/security/advisories

The AWS Knowledge MCP server is provided by AWS:

https://awslabs.github.io/mcp/servers/aws-knowledge-mcp-server

The service does not require authentication, although
rate limits apply.

Remote tool inputs are transmitted to the provider.
Confidential course datasets and personal credentials
should not be sent to external MCP servers.

API keys must not be committed to configuration files.
Server provenance, permissions and data-handling risks
should be reviewed before enabling external tools.

#### Observations

MCP standardizes communication between clients and servers
without requiring identical configuration file formats.

A single MCP server implementation can be reused by
different clients with suitable configuration.

The course agent provides a minimal implementation for
understanding tool discovery, transport and execution.

Codex and Cursor demonstrate how these concepts can be
integrated into general-purpose AI coding environments.

#### Verification and limitations

The course MCP configuration was experimentally verified
in Google Cloud Shell using Gemini 3.5 Flash Lite.

All three servers were successfully connected.
The completed implementation exposed nine tools.

The Codex and Cursor examples are documentation-based.
They were not installed or executed during this assignment.

AI assistance was used for research, implementation
guidance, test design and documentation.
