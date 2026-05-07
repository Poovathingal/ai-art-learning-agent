from datetime import datetime
from typing import List
from openai import OpenAI
from config import Config
from tools import tool_registry

client = OpenAI(api_key=Config.OPENAI_API_KEY)


class VisualArtsAgent:
    def __init__(self):
        self.history = []

    def execute_task(self, user_input, mode, **params):
        if mode == "learn":
            tool = tool_registry.get_tool("generate_learning_path")
        elif mode == "tutorial":
            tool = tool_registry.get_tool("generate_tutorial")
        else:
            return {"success": False, "error": "Invalid mode"}

        result = tool.execute(**params)

        return {
            "success": True,
            "content": result["content"],
            "tool_used": result["tool_used"],
            "timestamp": datetime.now().isoformat()
        }

    def multi_turn_conversation(self, message):
        messages = [{"role": "system", "content": Config.SYSTEM_PROMPT}]

        for m in self.history:
            messages.append(m)

        messages.append({"role": "user", "content": message})

        res = client.chat.completions.create(
            model=Config.MODEL_NAME,
            messages=messages
        )

        reply = res.choices[0].message.content

        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": reply})

        return reply

    def clear_history(self):
        self.history = []


agent = VisualArtsAgent()