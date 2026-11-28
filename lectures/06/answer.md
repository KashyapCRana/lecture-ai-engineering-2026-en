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

Pending.

### Advanced

Pending.
