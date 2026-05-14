import asyncio
import os

from dotenv import load_dotenv

from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from google.genai.types import Content, Part

load_dotenv()

# -----------------------------------
# AGENT
# -----------------------------------

agent = LlmAgent(
    name="KnowledgeBot",
    model="gemini-flash-latest",
    instruction="You are a helpful assistant."
)

# -----------------------------------
# SESSION SERVICE
# -----------------------------------

session_service = InMemorySessionService()

APP_NAME = "rag_app"
USER_ID = "manorma"

# -----------------------------------
# RUNNER
# -----------------------------------

runner = Runner(
    agent=agent,
    app_name=APP_NAME,
    session_service=session_service
)

# -----------------------------------
# MAIN
# -----------------------------------

async def main():

    # CREATE SESSION
    session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID
    )

    print("Session Created:", session.id)

    # USER QUERY
    query = "What is Artificial Intelligence?"

    message = Content(
        role="user",
        parts=[Part(text=query)]
    )

    # RUN AGENT
    events = runner.run_async(
        user_id=USER_ID,
        session_id=session.id,
        new_message=message
    )

    # STREAM RESPONSE
    async for event in events:

        if event.content and event.content.parts:

            for part in event.content.parts:

                if hasattr(part, "text") and part.text:
                    print(part.text)
print(os.getenv("GOOGLE_API_KEY"))
# RUN
asyncio.run(main())