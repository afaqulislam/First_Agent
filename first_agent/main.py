# 0. Importing the necessary libraries
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI
import os
from dotenv import load_dotenv, find_dotenv

# 0.1. Loading the environment variables
load_dotenv(find_dotenv())

# 1. Initialize external OpenRouter client
external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENROUTER_BASE_URL"),  # ✅ fixed: load from env
)

# 2. Choose which LLM Model to use
llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="x-ai/grok-4-fast",  # ✅ example OpenRouter model
    openai_client=external_client,
)

# 3. Creating the Agent
agent: Agent = Agent(
    name="Assistant", instructions="You are a helpful assistant.", model=llm_model
)

# 4. Running the Agent
result = Runner.run_sync(starting_agent=agent, input="who is the prime minister of pakistan ")

print("AGENT RESPONSE:", result.final_output)
