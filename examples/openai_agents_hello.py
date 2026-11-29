"""OpenAI Agents SDK hello-agent with a tool and a handoff.

Install: pip install openai-agents
Run:     export OPENAI_API_KEY=...  &&  python openai_agents_hello.py
"""
from agents import Agent, Runner, function_tool


@function_tool
def word_count(text: str) -> int:
    """Count the words in a text."""
    return len(text.split())


spanish = Agent(name="Spanish agent", instructions="You only answer in Spanish.")

triage = Agent(
    name="Triage",
    instructions="Answer briefly. If the user writes Spanish, hand off to the Spanish agent. "
                 "Use word_count when asked to count words.",
    tools=[word_count],
    handoffs=[spanish],
)

if __name__ == "__main__":
    result = Runner.run_sync(triage, "How many words are in 'local first software wins'?")
    print(result.final_output)
