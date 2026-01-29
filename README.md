# Dify Enterprise Agent Plugins

本项目旨在提供一系列用于构建企业级 Agent 的 Dify 插件，通过扩展 Dify 的核心能力，满足复杂的企业业务需求。

## 🔌 包含插件

### [RAGFlow Agent](./ragflow-agent)

这是一个将 **RAGFlow** 深度集成到 Dify 的插件工具。

- **核心功能**：打通 Dify 与 RAGFlow 的连接，使 Dify Agent 能够直接调用 RAGFlow 定义好的 Agent 服务。
- **应用场景**：适用于需要依赖 RAGFlow 强大的文档解析（OCR/Layout分析）和支持知识图谱的混合检索能力的企业级知识库问答场景。
- **主要特性**：
    - 支持流式（Streaming）响应，提升用户体验。
    - 支持会话管理（Session ID），保持多轮对话上下文。
    - 简单的配置流程（Base URL, API Key, Agent ID）。

## 🚀 如何使用

请进入具体的插件目录查看详细的安装和配置文档。
