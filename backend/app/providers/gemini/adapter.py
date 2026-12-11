from uuid import uuid4

from app.agent.models import AgentTaskMemory
from buddy_contracts.tools import ToolCall, ToolDefinition
from google.genai import types


class GeminiAdapter:
    def to_buddy_tool_call(self, function_call) -> ToolCall:
        if not function_call.name:
            raise ValueError("Gemini retunred a tool call without a name")

        return ToolCall(
            id=function_call.id or str(uuid4()),
            name=function_call.name,
            args=function_call.args or {},
        )

    def to_gemini_tool_definition(self, tool_definition: ToolDefinition):
        return types.FunctionDeclaration(
            name=tool_definition.name,
            description=tool_definition.description,
            parameters_json_schema=tool_definition.parameters,
        )

    def to_gemini_contents(
        self,
        memory: AgentTaskMemory,
    ) -> list[types.Content]:
        """
        expected context:
        (user message,
        model_response_1, tool_results_1,
        model_response_2, tool_results_2,
         ...
        )
        """

        # 1. append users request
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=memory.request)],
            )
        ]

        for entry in memory.entries:
            # 2. append model response (reuse gemini's original response)
            contents.append(entry.response.provider_data)

            # convert buddy tool results into Gemin function respones

            if entry.tool_results:
                call_names = {call.id: call.name for call in entry.response.tool_calls}

            # build tool results
            parts = []

            for result in entry.tool_results:
                function_name = call_names.get(result.call_id)

                if function_name is None:
                    raise ValueError(
                        f"No matching tool call for result: {result.call_id}"
                    )
                parts.append(
                    types.Part.from_function_response(
                        name=function_name,
                        response={
                            "success": result.success,
                            "data": result.data,
                            "message": result.message,
                        },
                    )
                )

            # 3. append tool results
            contents.append(types.Content(role="user", parts=parts))

        return contents


adapter = GeminiAdapter()
