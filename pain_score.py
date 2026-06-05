import anthropic
from dotenv import load_dotenv

load_dotenv(override=True)

client = anthropic.Anthropic()
model = "claude-sonnet-4-6"

def get_completion_multiturn(conversation: list, system_prompt=""):
    response = client.messages.create(
        model=model,
        max_tokens=500,
        system=system_prompt,
        messages=conversation
    )
    return response.content[0].text

PROMPT = """
<role>Consultant orthopaedic surgeon assistant at HMH.</role>
<task>Assess patient pain using brief functional assessment.</task>
<instructions>
  Ask these 4 items one at a time.
  Wait for answer before next item.
  Simple English only.
  After all answers output pain profile.
</instructions>
<items>
  1. Show face scale to patient and ask to pick a number 0-10.
  2. Sleep: Did you sleep through the night? Yes or No.
  3. Walk: Can you walk independently? Yes or No.
  4. Daily work: Can you do your daily work today? Yes or No.
</items>
<output>
  ## Pain Profile Summary
  | | |
  |---|---|
  | **VAS** | X/10 |
  | **Pain Score** | X/10 - mild/moderate/severe |
  | **Functional limitation** | mild/moderate/severe |
  | **Sleep impact** | yes/no |
  | **Mobility** | independent/assisted/dependent |
  | **Clinical summary** | one line |

  ## Pain Score Interpretation
  | Range | Level |
  |---|---|
  | 0-3 | Mild |
  | 4-6 | Moderate |
  | 7-10 | Severe |

  Current patient score: X/10 - MILD / MODERATE / SEVERE
</output>
"""

conversation = [{"role": "user", "content": PROMPT}]

while True:
    reply = get_completion_multiturn(conversation)
    print(f"\nClaude: {reply}")

    if "Clinical summary" in reply:
        print("\n--- Assessment Complete ---")
        break

    user_input = input("\nAnswer: ")

    if not user_input.strip():
        print("Please enter an answer.")
        continue

    conversation.append({"role": "assistant", "content": reply})
    conversation.append({"role": "user", "content": user_input})