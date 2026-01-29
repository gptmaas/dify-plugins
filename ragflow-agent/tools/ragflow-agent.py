from collections.abc import Generator
import logging
import requests
from requests.adapters import HTTPAdapter
from requests.exceptions import RequestException, JSONDecodeError
from urllib3.util.retry import Retry
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

logger = logging.getLogger(__name__)


class RagflowAgentTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        """
        调用 RAGFlow Agent API

        参考: https://ragflow.io/docs/dev/http_api_reference
        端点: POST /api/v1/agents/{agent_id}/completions
        """
        try:
            # 配置会话级别的超时和重试
            session = requests.Session()

            # 配置重试策略
            retry_strategy = Retry(
                total=3,  # 总重试次数
                status_forcelist=[429, 500, 502, 503, 504],
                allowed_methods=["POST"],
                backoff_factor=1,  # 退避因子
            )

            adapter = HTTPAdapter(max_retries=retry_strategy)
            session.mount("http://", adapter)
            session.mount("https://", adapter)

            # 获取参数
            base_url = self.runtime.credentials.get("base_url", "").rstrip("/")
            api_key = self.runtime.credentials.get("api_key", "")
            agent_id = self.runtime.credentials.get("agent_id", "")
            question = tool_parameters.get("question", "")
            session_id = tool_parameters.get("session_id")

            # 验证必需参数
            if not all([base_url, api_key, agent_id, question]):
                yield ToolInvokeMessage(
                    type=ToolInvokeMessage.MessageType.TEXT,
                    message=ToolInvokeMessage.TextMessage(
                        text=f"Missing required parameters: base_url={bool(base_url)}, api_key={bool(api_key)}, agent_id={bool(agent_id)}, question={bool(question)}"
                    ),
                )
                return

            # 正确的API端点: /api/v1/agents/{agent_id}/completions
            url = f"{base_url}/api/v1/agents/{agent_id}/completions"

            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }

            # 正确的请求体格式 (agent_id 在 URL 中，不在 body 中)
            payload = {"question": question, "stream": False}

            # session_id 是可选的，只在提供时添加
            if session_id:
                payload["session_id"] = session_id

            logger.info(f"Calling RAGFlow API: {url}")
            logger.debug(f"Request payload: {payload}")

            # 显式设置超时
            response = session.post(
                url,
                json=payload,
                headers=headers,
                timeout=(30, 600),  # 连接超时30秒，读取超时300秒
            )

            # 检查HTTP状态码
            if response.status_code != 200:
                logger.error(
                    f"RAGFlow API returned status {response.status_code}: {response.text}"
                )
                yield ToolInvokeMessage(
                    type=ToolInvokeMessage.MessageType.TEXT,
                    message=ToolInvokeMessage.TextMessage(
                        text=f"API returned status code {response.status_code}: {response.text}"
                    ),
                )
                return

            # 解析响应
            try:
                result = response.json()
                logger.info(f"RAGFlow API response: {result}")
                yield ToolInvokeMessage(
                    type=ToolInvokeMessage.MessageType.JSON,
                    message=ToolInvokeMessage.JsonMessage(json_object=result),
                )
            except JSONDecodeError as e:
                logger.error(f"Failed to parse JSON response: {e}")
                yield ToolInvokeMessage(
                    type=ToolInvokeMessage.MessageType.TEXT,
                    message=ToolInvokeMessage.TextMessage(
                        text=f"Invalid JSON response from API: {response.text}"
                    ),
                )

        except RequestException as e:
            logger.error(f"Network error calling RAGFlow API: {e}")
            yield ToolInvokeMessage(
                type=ToolInvokeMessage.MessageType.TEXT,
                message=ToolInvokeMessage.TextMessage(text=f"Network error: {str(e)}"),
            )
        except Exception as e:
            logger.error(f"Unexpected error calling RAGFlow API: {e}")
            yield ToolInvokeMessage(
                type=ToolInvokeMessage.MessageType.TEXT,
                message=ToolInvokeMessage.TextMessage(
                    text=f"Unexpected error: {str(e)}"
                ),
            )
