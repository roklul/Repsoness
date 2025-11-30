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

question = """
如何成為一個優秀的生成式AI應用開發工程師?
"""

response = client.responses.create(
    model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT4o_Mini"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT41_Nano"),
    #model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT5_Nano"),
    input=question,
    # max_output_tokens=1000,
)

print(response.model_dump_json(indent=2))
print(f"Q: {question}")
# print(f"A: {response.output[0].content[0].text}")
# print(f"A:{response.output[1].content[0].text}")
print(f"A: {response.output_text}")


second_question = """
好的，我是一個工廠中的硬體工程師，對軟體開發還不太熟悉。
目標是能夠將生成式AI應用開發的知識和技能應用到工廠的生產流程中。
"""
second_response = client.responses.create(
    model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT4o_Mini"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT41_Nano"),
    #model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT5_Nano"),
    previous_response_id=response.id,
    input=[{"role": "user", "content": second_question}],
)

# print(second_response.model_dump_json(indent=2))
print(f"Q: {second_question}")
# print(f"A: {second_response.output[0].content[0].text}")
# print(f"A: {second_response.output[1].content[0].text}")
print(f"A: {second_response.output_text}")