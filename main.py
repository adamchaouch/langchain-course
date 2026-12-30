import os

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    skills = "Langchain"

    summary_template = """
    Given the following skills: {skills}, write a summary
    of the different functions in 50 words or less.
    """

    # 1. Le prompt
    summary_prompt_template = PromptTemplate(
        input_variables=["skills"],
        template=summary_template,
    )

    # 2. Le modèle
    #model = ChatAnthropic(model=os.environ["CLAUDE_MODEL"], temperature=0)
    model = ChatOllama(model="llama3.2:3b", temperature=0)
    # 3. La chaîne
    chain = summary_prompt_template | model

    # 4. L'exécution
    response = chain.invoke({"skills": skills})
    print(response.content)


if __name__ == "__main__":
    main()