import json

from app.agent.models import AgentTaskMemory
from buddy_contracts.tools import ToolCall, ToolDefinition


class GroqAdapter:
    def to_buddy_tool_call(self, call) -> ToolCall:
        if not call.function.name:
            raise ValueError("Groq returned a tool call without name")

        if not call.id:
            raise ValueError("Groq returned a tool without ID")

        args = json.loads(call.function.arguments or "{}")

        if not isinstance(args, dict):
            raise TypeError("Groq tool arguments must be a JSON object")

        return ToolCall(
            id=call.id,
            name=call.function.name,
            args=args,
        )

    def to_groq_tool_definition(self, tool_definition: ToolDefinition):
        return {
            "type": "function",
            "function": {
                "name": tool_definition.name,
                "description": tool_definition.description,
                "parameters": tool_definition.parameters,
            },
        }

    def to_groq_context(self, memory: AgentTaskMemory):
        messages = []

        # 1. append the users request
        messages.append(
            {
                "role": "user",
                "content": memory.request,
            }
        )

        # callid -> call_name mapping
        for entry in memory.entries:
            # 2. add groq response
            messages.append(entry.response.provider_data)

            call_names = {call.id: call.name for call in entry.response.tool_calls}

            for result in entry.tool_results:
                tool_name = call_names.get(result.call_id)

                if tool_name is None:
                    raise ValueError(
                        f"No matching tool call for result: {result.call_id}"
                    )

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": result.call_id,
                        "name": tool_name,
                        "content": json.dumps(
                            {
                                "success": result.success,
                                "data": result.data,
                                "message": result.message,
                            }
                        ),
                    }
                )

        return messages


adapter = GroqAdapter()
