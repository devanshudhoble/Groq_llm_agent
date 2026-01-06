from google.adk.agents import LlmAgent

# Root agent (required name)
root_agent = LlmAgent(
    name="hello_groq_agent",
    model="groq/llama-3.1-8b-instant",
    instruction="""
You are a helpful assistant.

Tasks:
- Greet the user politely
- Answer simple general questions
- Keep responses short and clear
"""
)
