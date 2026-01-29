# Dify RAGFlow Agent 插件

本插件将 [RAGFlow](https://github.com/infiniflow/ragflow) 的 Agent 能力集成到 Dify 中，允许您直接从 Dify 应用与 RAGFlow Agent 进行对话。

## 功能特性

- **Agent 集成**：无缝连接到 RAGFlow Agent。
- **对话支持**：支持通过 `session_id` 维持连续对话。
- **流式响应**：支持 RAGFlow 的流式输出。

## 配置说明

要使用此插件，您需要在 Dify 插件设置中配置以下授权信息：

| 参数 | 说明 | 示例 |
| :--- | :--- | :--- |
| **基础 URL (Base URL)** | 您的 RAGFlow 实例的 API 基础地址。 | `https://demo.ragflow.io` |
| **API 密钥 (API Key)** | 您的 RAGFlow API Key。 | `ragflow-xxxxxxxx` |
| **Agent ID** | 您希望交互的 RAGFlow Agent 的 ID。 | `123456` |

## 工具列表

### ragflow-agent-api

调用 RAGFlow Agent API，基于 RAGFlow 知识库/知识图谱实现问答检索。

**参数：**

- **question** (必填)：用户提出的问题。
- **session_id** (选填)：用于维持会话上下文的 Session ID。如果不提供，可能会开始新会话或作为单轮对话处理。

## 使用方法

1.  **安装**：在您的 Dify 实例中安装此插件。
2.  **配置**：进入 **插件 (Plugins)** > **ragflow-agent** > **设置 (Settings)**，输入您的 RAGFlow `Base URL`、`API Key` 和 `Agent ID`。
3.  **添加工具**：在您的 Dify 应用（Agent 或 Chatflow）中，添加 `ragflow-agent-api` 工具。
4.  **运行**：向工具发送问题。插件会将问题转发给 RAGFlow 并返回 Agent 的回答。
