
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

class RagAgent:
	def __init__(self, app_name="rag_app", user_id="manorma"):
		self.agent = LlmAgent(
			name="RAGBot",
			model="gemini-flash-latest",
			instruction="""
			You are a resume analysis assistant.

            Carefully analyze ALL provided context before answering.

            If information exists across multiple chunks,
            combine the information intelligently.

            Do not give partial company names.

            Answer clearly and completely.

            If information is missing, say:
            'Information not found.'
			"""
		)
		self.session_service = InMemorySessionService()
		self.app_name = app_name
		self.user_id = user_id
		self.runner = Runner(
			agent=self.agent,
			app_name=self.app_name,
			session_service=self.session_service
		)

	async def answer(self, prompt):
		session = await self.session_service.create_session(
			app_name=self.app_name,
			user_id=self.user_id
		)
		message = Content(
			role="user",
			parts=[Part(text=prompt)]
		)
		events = self.runner.run_async(
			user_id=self.user_id,
			session_id=session.id,
			new_message=message
		)
		print("\nAI Answer:\n")
		async for event in events:
			if event.content and event.content.parts:
				for part in event.content.parts:
					if hasattr(part, "text") and part.text:
						print(part.text)