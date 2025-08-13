import os
import asyncio
from agents import Agent, OpenAIChatCompletionsModel, trace, Runner
from agents.run import RunConfig
from openai import AsyncOpenAI
from agents.mcp import MCPServerStdio
from dotenv import load_dotenv


load_dotenv(override=True)




gemini_api_key = os.getenv("GOOGLE_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_API_KEY"] = openai_api_key

client = AsyncOpenAI(api_key=gemini_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

model = OpenAIChatCompletionsModel(model="gemini-2.0-flash", openai_client=client)

config = RunConfig(model=model, model_provider=client)

# url = "http://127.0.0.1:8000"

# params = MCPServerStdio()

async def main():

    params = {"command": "uv", "args": ["run", "mcp_server.py"]}
    async with MCPServerStdio(params=params, client_session_timeout_seconds=30, cache_tools_list=True) as server:
        agent = Agent(name="find_currret_date",instructions="You are a helpful assistant that can find the current date.", mcp_servers=[server])
        with trace("find_current_date"):
            response = await Runner.run(agent, "What is the current date?", run_config=config)
            print(response.final_output)
        

if __name__ == "__main__":
    asyncio.run(main())
