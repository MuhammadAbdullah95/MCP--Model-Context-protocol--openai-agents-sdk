import os
import asyncio
from agents import Agent, OpenAIChatCompletionsModel, trace, Runner
from agents.run import RunConfig
from openai import AsyncOpenAI
from dotenv import load_dotenv
from mcp_client import list_date_time_tools, get_datetime_tools_openai

load_dotenv(override=True)




gemini_api_key = os.getenv("GOOGLE_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_API_KEY"] = openai_api_key

client = AsyncOpenAI(api_key=gemini_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

model = OpenAIChatCompletionsModel(model="gemini-2.0-flash", openai_client=client)

config = RunConfig(model=model, model_provider=client)


async def main():
    list_tools = await list_date_time_tools()
    print(f"Available tools: {list_tools}")

    openai_tools = await get_datetime_tools_openai()

    print(openai_tools)

    agent = Agent(name="find_currret_date",instructions="You are a helpful assistant that can find the current date.", tools=openai_tools)
    with trace("find_current_date"):
        response = await Runner.run(agent, "What is the current date?", run_config=config)
        print(response.final_output)

if __name__ == "__main__":
    asyncio.run(main())