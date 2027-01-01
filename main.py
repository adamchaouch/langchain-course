from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_core.messages import HumanMessage

import os

load_dotenv()


def main():
    model = ChatAnthropic(model=os.environ.get("CLAUDE_MODEL"), temperature=0)
    tools = [TavilySearch(max_results=5)]
    agent = create_agent(model=model, tools=tools)

    print("Hello from langchain-course!")
    print(os.environ.get("CLAUDE_MODEL"))

    result = agent.invoke({
        "messages": [HumanMessage(content="search 3 jobs of a langchain engineer in france or swiss and return the results in a table  with the following fields: title, company, location, description, url and salary")],
    })
    print(result)


if __name__ == "__main__":
    main()
