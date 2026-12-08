"""Step 1 check: is the environment set up correctly?  Run: uv run check_setup.py"""
import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv() # reads .env in the current folder into environment variables

key_is_set = bool(os.getenv("ANTHROPIC_API_KEY"))
print("ANTHROPIC_API_KEY set:", key_is_set)

llm = Anthropic()
print("Anthropic client created OK")

# reply = llm.messages.create(
#     model="claude-haiku-5-5", max_tokens=20,
#     messages=[
#         {
#             "role": "user",
#             "content": "Say hi in 3 words."
#         }
#     ]
# )

# for block in reply.content:
#     if block.type == "text":
#         print(block.text)