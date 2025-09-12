from decouple import config
from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, Runner



key = config("GEMINI_API_KEY")
base_url = config("BASE_URL")


gemini_client = AsyncOpenAI(api_key=key, base_url=base_url)

MODEL = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=gemini_client)


agent = Agent(
    name="Aliya",
    instructions="you are helpfull assistant.",
    model=MODEL
)

res = Runner.run_sync(starting_agent=agent,input="nashte me kyakhaon i am from pakistan" )

print(res.final_output)