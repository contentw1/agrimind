from typing import Dict, Any
from pydantic import BaseModel


class ToolCallRequest(BaseModel):
    tool_name: str
    parameters: Dict[str, Any]


class ToolCallResponse(BaseModel):
    tool_name: str
    success: bool
    data: Dict[str, Any] = None
    error: str = None


class Protocol:
    @staticmethod
    def create_request(tool_name: str, parameters: Dict[str, Any]) -> ToolCallRequest:
        return ToolCallRequest(tool_name=tool_name, parameters=parameters)

    @staticmethod
    def create_response(success: bool, data: Dict[str, Any] = None, error: str = None) -> ToolCallResponse:
        return ToolCallResponse(success=success, data=data, error=error)
