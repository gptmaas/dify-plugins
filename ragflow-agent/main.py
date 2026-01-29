from dotenv import load_dotenv
import logging
import sys
from dify_plugin import Plugin, DifyPluginEnv

load_dotenv()


# 配置日志
def setup_logging():
    # 获取 root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # 设置日志格式
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # 1. 文件 Handler (ragflow-agent.log)
    file_handler = logging.FileHandler("ragflow-agent.log", encoding="utf-8")
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)

    # 2. 控制台 Handler (输出到 stderr，避免干扰 stdout 的协议通信)
    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)


# 初始化日志配置
setup_logging()

plugin = Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=120))

if __name__ == "__main__":
    plugin.run()
