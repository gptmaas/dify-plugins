from dotenv import load_dotenv
from dify_plugin import Plugin, DifyPluginEnv

# load_dotenv()

plugin = Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=120))

if __name__ == "__main__":
    plugin.run()
