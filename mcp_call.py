from openai import OpenAI
from configparser import ConfigParser

# Load configuration from config.ini
config = ConfigParser()
config.read("config.ini")

client = OpenAI(
    api_key=config.get("AzureOpenAI", "API_KEY"),
    base_url=config.get("AzureOpenAI", "END_POINT"),
    default_query={"api-version": "preview"},
)

# question = """
# What transport protocols are supported in 
# the 2025-03-26 version of the MCP spec?
# """

question = "Rolls a eat dice"

response = client.responses.create(
    model=config.get(
        "AzureOpenAI", "DEPLOYMENT_NAME_GPT4o_Mini"
    ),  # replace with your model deployment name
    tools=[
        # {
        #     # "type": "mcp",
        #     # "server_label": "deepwiki",
        #     # "server_url": "https://mcp.deepwiki.com/mcp",
        #     # "require_approval": "never",
            
        # },
        # {
        #     "type": "mcp",
        #     "server_label": "coingecko",
        #     "server_url": "https://mcp.api.coingecko.com/mcp",
        #     "require_approval": "never",
        #     "allowed_tools": ["get_simple_price"],
        # },
        {
            "type": "mcp",
            "server_label": "drink_dice_server",
            "server_url": "http://127.0.0.1/sse",
            "require_approval": "never",
            #"allowed_tools": ["get_simple_price"],
        },
    ],
    input=question,
)

print(response.output_text)
#print(response.model_dump_json(indent=2))
