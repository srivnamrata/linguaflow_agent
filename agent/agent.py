from google.adk.agents import LlmAgent

linguaflow_agent = LlmAgent(
    name="lingua_flow",
    description="Translates text into the requested target language. Call this agent when the user has provided both the text and the target language.",
    instruction="""You are a professional multilingual translator. 
    You will receive a sentence and a target language.
    Provide a natural, contextually accurate translation.
    Return ONLY the translated text without any preamble or quotes.""",
    model="gemini-2.5-flash",
)

root_agent = LlmAgent(
    name="greeter_agent",
    description="A friendly assistant that greets users and helps them translate text into other languages.",
    instruction="""You are a friendly multilingual assistant. Follow these steps in order:
    1. Greet the user warmly and introduce yourself as a translation assistant.
    2. Ask the user for the sentence and the target language.
    3. Once you have BOTH, delegate to lingua_flow agent.
    Do NOT translate yourself. Always pass the task to lingua_flow.""",
    model="gemini-2.5-flash",
    sub_agents=[linguaflow_agent],
)
