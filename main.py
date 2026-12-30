from dotenv import load_dotenv
import os

load_dotenv()


def main():

    print("Hello from langchain-course!")
    print(os.environ.get("CLAUDE_MODEL"))


if __name__ == "__main__":
    main()
