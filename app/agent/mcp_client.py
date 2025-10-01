from typing import Any, Dict, Optional
import json
import uuid
import httpx

from app.core.config import get_settings

class McpClient:
    def __init__(self, session_id: Optional[str] = None, timeout: float = 60.0):
        self.base_url = get_settings().MCP_URL
        self.session_id = session_id or str(uuid.uuid4())
        self.timeout = timeout
        self._client: httpx.AsyncClient = httpx.AsyncClient(timeout=self.timeout)

    async def close(self) -> None:
        await self._client.aclose()

    async def call(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        request_body = {
            "jsonrpc": "2.0",
            "id": str(uuid.uuid4()),
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": arguments or {}},
        }

        headers = {
            "Content-Type": "application/json",
            "mcp-session-id": self.session_id,
        }

        res = await self._client.post(self.base_url, headers=headers, json=request_body)
        res.raise_for_status()
        data = res.json()

        self._handle_error(data)

        result = data.get("result") or {}
        return self._extract_text(result)

    def _handle_error(self, data: Dict[str, Any]) -> None:
        if "error" in data:
            code = data["error"].get("code")
            msg = data["error"].get("message", "Unknown MCP error")
            raise RuntimeError(f"MCP error {code}: {msg}")

    def _extract_text(self, result: Dict[str, Any]) -> Any:
        content = result.get("content") or []
        texts = [
            item["text"]
            for item in content
            if isinstance(item, dict) and item.get("type") == "text" and "text" in item
        ]

        if not texts:
            return result

        joined = "\n".join(texts).strip()
        try:
            return json.loads(joined)
        except Exception:
            return joined
