from typing import Dict, Any
from openai import OpenAI
from config import Config

client = OpenAI(api_key=Config.OPENAI_API_KEY)


class Tool:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def execute(self, **kwargs) -> Dict[str, Any]:
        raise NotImplementedError


class LearningPathTool(Tool):
    def __init__(self):
        super().__init__("generate_learning_path", "Generate art learning path")

    def execute(self, art_form, skill_level, goal):
        prompt = f"Create a learning path for {skill_level} in {art_form}. Goal: {goal}"

        res = client.chat.completions.create(
            model=Config.MODEL_NAME,
            messages=[
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=Config.MAX_TOKENS
        )

        return {"success": True, "content": res.choices[0].message.content, "tool_used": self.name}


class TutorialTool(Tool):
    def __init__(self):
        super().__init__("generate_tutorial", "Generate tutorial")

    def execute(self, technique, context=""):
        prompt = f"Teach {technique}. Context: {context}"

        res = client.chat.completions.create(
            model=Config.MODEL_NAME,
            messages=[
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=Config.MAX_TOKENS
        )

        return {"success": True, "content": res.choices[0].message.content, "tool_used": self.name}


class ToolRegistry:
    def __init__(self):
        self.tools = {}
        self.register(LearningPathTool())
        self.register(TutorialTool())

    def register(self, tool):
        self.tools[tool.name] = tool

    def get_tool(self, name):
        return self.tools.get(name)


tool_registry = ToolRegistry()