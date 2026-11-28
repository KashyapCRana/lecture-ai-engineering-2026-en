"""Lecture 06 quiz integration and error-handling experiments."""

import json

import pytest

from pydantic_ai.messages import (
    ModelResponse,
    RetryPromptPart,
    TextPart,
    ToolCallPart,
    ToolReturnPart,
)
from pydantic_ai.models.function import FunctionModel

from app.mcp_agent import (
    MCP_CONFIG,
    build_mcp_agent,
    print_trace,
)

QUIZ_TOOL = "glossary_make_quiz"


def glossary_config(tmp_path):
    config = json.loads(MCP_CONFIG.read_text())

    path = tmp_path / "mcp_servers.json"

    path.write_text(json.dumps({
        "mcpServers": {
            "glossary": config["mcpServers"]["glossary"]
        }
    }))

    return path


def message_parts(result, kind):
    return [
        part
        for message in result.all_messages()
        for part in message.parts
        if isinstance(part, kind)
    ]


def controlled_model(lecture):
    def respond(messages, info):
        received_result = any(
            isinstance(part, (ToolReturnPart, RetryPromptPart))
            for message in messages
            for part in message.parts
        )

        if received_result:
            return ModelResponse(
                parts=[TextPart("Tool response received.")]
            )

        assert QUIZ_TOOL in {
            tool.name for tool in info.function_tools
        }

        return ModelResponse(parts=[
            ToolCallPart(
                tool_name=QUIZ_TOOL,
                args={"lecture": lecture},
            )
        ])

    return FunctionModel(respond)


@pytest.mark.parametrize("lecture", [2, 99])
def test_quiz_result_through_mcp(tmp_path, lecture):
    agent = build_mcp_agent(glossary_config(tmp_path))

    result = agent.run_sync(
        f"Make a quiz for Lecture {lecture}.",
        model=controlled_model(lecture),
    )

    calls = message_parts(result, ToolCallPart)
    returns = message_parts(result, ToolReturnPart)
    errors = message_parts(result, RetryPromptPart)

    assert len(calls) == 1
    assert calls[0].tool_name == QUIZ_TOOL

    assert len(returns) == 1
    assert returns[0].tool_name == QUIZ_TOOL

    assert not errors

    content = str(returns[0].content)

    if lecture == 2:
        assert "question" in content
        assert "answer" in content
    else:
        assert "unavailable" in content
        assert "Available lectures" in content

    print_trace(result)


def test_return_vs_raise(tmp_path):
    # Test normal return using the real glossary server.
    normal = build_mcp_agent(
        glossary_config(tmp_path)
    ).run_sync(
        "Make a quiz for Lecture 99.",
        model=controlled_model(99),
    )

    # Temporary server: same error message, but raised.
    # No production source files are modified.
    server_code = '''
from mcp.server.mcpserver import MCPServer
from app import tools

server = MCPServer("quiz-error-experiment")

@server.tool()
def make_quiz(lecture: int) -> str:
    """Generate a quiz for a lecture."""
    message = tools.make_quiz(lecture)

    if lecture == 99:
        raise ValueError(message)

    return message

server.run()
'''

    path = tmp_path / "exception_config.json"

    path.write_text(json.dumps({
        "mcpServers": {
            "glossary": {
                "command": "uv",
                "args": [
                    "run", "python", "-c", server_code
                ]
            }
        }
    }))

    raised = build_mcp_agent(path).run_sync(
        "Make a quiz for Lecture 99.",
        model=controlled_model(99),
    )

    print("\n=== NORMAL RETURN ===")
    print_trace(normal)

    print("\n=== RAISED EXCEPTION ===")
    print_trace(raised)

    assert message_parts(normal, ToolReturnPart)
    assert not message_parts(normal, RetryPromptPart)

    errors = message_parts(raised, RetryPromptPart)

    assert errors
    assert errors[0].tool_name == QUIZ_TOOL
    # Unexpected ValueError details are masked by MCP SDK 2.3.0.
    assert len(errors) == 1
    assert str(errors[0].content) == "Error executing tool make_quiz"
    assert "unavailable" not in str(errors[0].content)
    assert not message_parts(raised, ToolReturnPart)

    # A normal return preserves actionable validation details.
    normal_content = str(message_parts(normal, ToolReturnPart)[0].content)
    assert "Lecture 99 is unavailable" in normal_content
    assert "Available lectures" in normal_content
    assert "Choose a supported lecture" in normal_content
