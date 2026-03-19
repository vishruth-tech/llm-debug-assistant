from openai import OpenAI

# -----------------------------
# CONFIG
# -----------------------------
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are an expert programming assistant. "
        "You debug code and explain errors clearly for beginners. "
        "Always follow the requested output format strictly."
    )
}

messages = [SYSTEM_PROMPT]

# -----------------------------
# HELPERS
# -----------------------------
def get_multiline_input():
    print("Paste your code (type END to finish):")
    code = ""
    while True:
        line = input()
        if line.strip() == "END":
            break
        code += line + "\n"
    return code


def create_debug_prompt(code):
    return f"""
You are a professional code debugging assistant.

Analyze the given code and respond STRICTLY in the following format:

Error Type:
<mention exact error name>

What Went Wrong:
<short explanation>

Why It Happened (Beginner Explanation):
<explain in simple terms>

Fixed Code:
<corrected version>

Rules:
- Be concise
- Do NOT add extra sections
- Keep formatting clean

Code:
{code}
"""


def call_model(messages):
    response = client.chat.completions.create(
        model="llama3.2",
        messages=messages
    )
    return response.choices[0].message.content


# -----------------------------
# MAIN LOOP
# -----------------------------
print("🤖 AI Debug Assistant Started!")
print("Commands: debug | clear | history | exit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if user_input.lower() == "clear":
        messages = [SYSTEM_PROMPT]
        print("Memory cleared!\n")
        continue

    if user_input.lower() == "history":
        print("\nConversation History:")
        for msg in messages:
            print(f"{msg['role']}: {msg['content']}\n")
        continue

    if user_input.lower() == "debug":
        code_input = get_multiline_input()
        prompt = create_debug_prompt(code_input)
        messages.append({"role": "user", "content": prompt})

    else:
        messages.append({"role": "user", "content": user_input})

    # Call model
    output = call_model(messages)

    print("\n🧠 Assistant:\n")
    print(output)
    print("\n" + "-" * 50 + "\n")

    messages.append({"role": "assistant", "content": output})