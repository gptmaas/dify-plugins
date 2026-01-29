# Dify RAGFlow Agent Plugin

This plugin integrates [RAGFlow](https://github.com/infiniflow/ragflow)'s Agent capabilities into Dify, allowing you to converse with a RAGFlow Agent directly from Dify applications.

## Features

- **Agent Integration**: Seamlessly connect to a RAGFlow Agent.
- **Conversation Support**: Supports continuous conversation with `session_id`.
- **Streaming**: Supports streaming responses from RAGFlow.

## Configuration

To use this plugin, you need to configure the following credentials in the Dify Plugin settings:

| Parameter    | Description                                            | Example                   |
| :----------- | :----------------------------------------------------- | :------------------------ |
| **Base URL** | The API base URL of your RAGFlow instance.             | `https://demo.ragflow.io` |
| **API Key**  | Your RAGFlow API Key.                                  | `ragflow-xxxxxxxx`        |
| **Agent ID** | The ID of the RAGFlow Agent you want to interact with. | `123456`                  |

## Tools

### ragflow-agent-api

Calls the RAGFlow Agent API to retrieve answers based on the RAGFlow knowledge base/graph.

**Parameters:**

- **question** (Required): The user's question.
- **session_id** (Optional): Session ID to maintain conversation context. If not provided, a new session may be started or treated as a single turn.

## Usage

1.  **Install**: Install this plugin in your Dify instance.
2.  **Configure**: Go to **Plugins** > **ragflow-agent** > **Settings** (gear icon) and enter your RAGFlow `Base URL`, `API Key`, and `Agent ID`.
3.  **Add Tool**: In your Dify App (Agent or Chatflow), add the `ragflow-agent-api` tool.
4.  **Run**: Send questions to the tool. The plugin will forward them to RAGFlow and return the agent's response.
