# Intelligent Visual Arts Learning Agent
## IFSC 72503 Spring 2026 Final Project

### Team Members
- [Team Member 1 Name]
- [Team Member 2 Name]

---

## Project Overview

This project implements an intelligent agentic AI system for personalized visual arts education. The system combines tool-augmented large language models with persistent session management to deliver structured learning paths, detailed tutorials, and engaging multi-turn educational conversations.

**Key Features:**
- Tool-based architecture for generating structured curricula
- Multi-turn conversational capabilities with memory
- Session management for persistent conversation history
- Three-mode interface: Learning Paths, Tutorials, and Chat
- Comprehensive evaluation framework

---

## System Architecture

The system follows a modular agentic architecture with four core components:

1. **Agent Orchestrator** (`agent.py`) - Coordinates tool selection and manages conversations
2. **Tool Registry** (`tools.py`) - Maintains specialized educational tools
3. **Session Manager** (`chat_manager.py`) - Provides persistent storage for conversations
4. **User Interface** (`app.py`) - Gradio-based web application

---

## Prerequisites

### Required Software
- Python 3.8 or higher
- pip (Python package manager)
- Internet connection (for OpenAI API access)

### Required API Keys
- OpenAI API key (for GPT-4o-mini access)

---

## Installation Instructions

### Step 1: Clone/Extract the Project

If you received this as a ZIP file, extract it to your desired location.
If from GitHub:
```bash
git clone [repository-url]
cd visual-arts-agent
```

### Step 2: Create Virtual Environment (Recommended)

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not provided, install manually:
```bash
pip install openai==1.3.0
pip install gradio==4.7.1
pip install python-dotenv==1.0.0
```

### Step 4: Configure API Key

Create a `.env` file in the project root directory:
```bash
touch .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

**Important:** Never commit your `.env` file to version control!

### Step 5: Verify Installation

Run the quick test:
```bash
python test.py --quick
```

This should display:
```
====================================================
QUICK FUNCTIONALITY TEST
====================================================

Testing Learning Path Generation...
✓ Learning path generation: WORKING
  Response length: [number] characters

Testing Conversational Ability...
✓ Conversation: WORKING
  Response length: [number] characters
```

---

## Running the Application

### Start the Web Interface

```bash
python app.py
```

This will start the Gradio server. You should see output like:
```
Running on local URL:  http://127.0.0.1:7860
Running on public URL: https://[random-id].gradio.live
```

Open the local URL in your web browser to access the application.

### Application Features

**Learning Path Tab:**
1. Enter an art form (e.g., "Painting", "Drawing", "Sculpture")
2. Specify skill level (e.g., "Beginner", "Intermediate", "Advanced")
3. Define learning goal (e.g., "Learn realistic portrait drawing")
4. Click "Generate Learning Path"

**Tutorial Tab:**
1. Enter a technique name (e.g., "perspective drawing", "watercolor wet-on-wet")
2. Click "Generate Tutorial"

**Chat Tab:**
1. Type questions or requests in the message box
2. Click "Send" or press Enter
3. Use "New Chat" button to start fresh conversation
4. Select from "Previous Chats" dropdown to load past conversations
5. All conversations are automatically saved

---

## Running Tests and Evaluation

### Quick Functionality Test
```bash
python test.py --quick
```

### Comprehensive Evaluation Suite
```bash
python test.py
```

This runs six test categories:
1. Tool Availability
2. Learning Path Generation
3. Tutorial Generation
4. Conversation Memory
5. Response Quality
6. Error Handling

Results are saved to `evaluation_results_[timestamp].json`

### Understanding Test Output

Each test shows:
- ✓ PASSED - Test succeeded
- ✗ FAILED - Test failed
- Coverage scores (percentage of expected elements)
- Execution times
- Quality metrics

---

## Project Structure

```
visual-arts-agent/
│
├── agent.py                    # Agent orchestrator class
├── app.py                      # Gradio web interface
├── chat_manager.py             # Session management
├── config.py                   # Configuration and settings
├── tools.py                    # Educational tool implementations
├── test.py                     # Evaluation framework
│
├── .env                        # API keys (DO NOT COMMIT)
├── requirements.txt            # Python dependencies
├── chat_sessions.json          # Persistent conversation storage
│
└── README.md                   # This file
```

---

## File Descriptions

### Core System Files

**`agent.py`**
- Implements `VisualArtsAgent` class
- Coordinates tool execution and conversations
- Manages conversation history buffer
- Interfaces with OpenAI API

**`tools.py`**
- Base `Tool` class definition
- `LearningPathTool` - Generates structured curricula
- `TutorialTool` - Creates step-by-step instructions
- `ToolRegistry` - Manages tool collection

**`chat_manager.py`**
- `ChatHistoryManager` class
- Persistent JSON storage for sessions
- Session CRUD operations
- Title management and metadata

**`config.py`**
- Centralized configuration
- API key loading from .env
- Model selection (gpt-4o-mini)
- System prompt definition
- Configuration validation

**`app.py`**
- Gradio web interface
- Three-tab layout implementation
- Session management UI
- Event handlers for user interactions

**`test.py`**
- Comprehensive evaluation framework
- Six test categories with metrics
- Automated testing and logging
- JSON result output

---

## Configuration Options

You can modify settings in `config.py`:

```python
MODEL_NAME = "gpt-4o-mini"          # LLM model to use
MAX_TOKENS = 2000                    # Maximum response length
TEMPERATURE = 0.7                    # Response creativity (0.0-1.0)
CONVERSATION_HISTORY_LIMIT = 10      # Max conversation turns to maintain
```

---

## Troubleshooting

### Problem: "Missing OPENAI_API_KEY in .env file"
**Solution:** 
- Create `.env` file in project root
- Add `OPENAI_API_KEY=your_actual_key`
- Verify no extra spaces or quotes

### Problem: Import errors or module not found
**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: API rate limit errors
**Solution:**
- Wait a few minutes between requests
- Check your OpenAI account quota
- Consider upgrading OpenAI plan for higher limits

### Problem: Gradio won't start or shows port conflict
**Solution:**
```bash
# Kill any existing Gradio processes
pkill -f gradio

# Or specify different port in app.py:
app.launch(server_port=7861)
```

### Problem: Sessions not saving
**Solution:**
- Check write permissions in project directory
- Verify `chat_sessions.json` is not corrupted
- Delete `chat_sessions.json` to reset (conversations will be lost)

### Problem: Slow response times
**Solution:**
- This is normal - API calls take 2-4 seconds
- Check your internet connection
- Consider using a different OpenAI model tier

---

## Usage Examples

### Example 1: Generate Learning Path

```python
from agent import agent

result = agent.execute_task(
    user_input="generate learning path",
    mode="learn",
    art_form="Drawing",
    skill_level="Beginner",
    goal="Learn to sketch people"
)

print(result["content"])
```

### Example 2: Generate Tutorial

```python
from agent import agent

result = agent.execute_task(
    user_input="tutorial",
    mode="tutorial",
    technique="watercolor wet-on-wet technique"
)

print(result["content"])
```

### Example 3: Multi-Turn Conversation

```python
from agent import agent

# First turn
response1 = agent.multi_turn_conversation("What is the golden ratio in art?")
print(response1)

# Second turn - agent remembers context
response2 = agent.multi_turn_conversation("Can you give me examples from Renaissance painting?")
print(response2)

# Clear history when done
agent.clear_history()
```

---

## API Cost Considerations

This system uses the OpenAI API, which incurs costs:

- GPT-4o-mini is cost-effective: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- Average learning path generation: ~$0.001 per request
- Average conversation turn: ~$0.0005 per turn
- Estimated cost for 100 interactions: ~$0.10-0.20

**Tips to minimize costs:**
- Use the free tier for development/testing
- Set up billing alerts in your OpenAI account
- Consider caching responses for common queries
- Monitor usage in OpenAI dashboard

---

## Extending the System

### Adding a New Tool

1. Create new tool class in `tools.py`:

```python
class NewTool(Tool):
    def __init__(self):
        super().__init__("tool_name", "Description")
    
    def execute(self, **kwargs):
        # Implementation here
        prompt = f"Your prompt with {kwargs['param']}"
        
        res = client.chat.completions.create(
            model=Config.MODEL_NAME,
            messages=[
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=Config.MAX_TOKENS
        )
        
        return {
            "success": True,
            "content": res.choices[0].message.content,
            "tool_used": self.name
        }
```

2. Register the tool in `ToolRegistry.__init__()`:

```python
self.register(NewTool())
```

3. Add mode handling in `agent.py`:

```python
if mode == "new_mode":
    tool = tool_registry.get_tool("tool_name")
```

### Adding UI Components

Modify `app.py` to add new tabs or features:

```python
with gr.Tab("New Feature"):
    input_field = gr.Textbox(label="Input")
    output_field = gr.Markdown()
    gr.Button("Execute").click(your_function, input_field, output_field)
```

---

## Known Limitations

1. **API Dependency:** Requires internet connection and OpenAI API access
2. **Context Window:** Limited by model's 128K token context window
3. **No Visual Output:** Cannot generate images of artwork or techniques
4. **No Assessment:** Cannot evaluate actual student artwork
5. **Knowledge Cutoff:** LLM knowledge ends at training cutoff date
6. **Latency:** 2-4 second response time for API calls
7. **Cost:** Accumulates API usage costs over time

---

## Future Enhancements

Planned improvements:
- Image generation and analysis integration
- Progress tracking and adaptive learning
- Retrieval-Augmented Generation (RAG)
- Video tutorial integration
- Collaborative learning features
- Offline mode with cached responses

---

## Academic Integrity Statement

This project was completed as part of IFSC 72503 coursework. All code and documentation were created by the team members listed above. We used:

- OpenAI GPT-4o-mini API for language model capabilities
- Gradio framework for UI development
- Python standard libraries and listed dependencies

External resources consulted:
- OpenAI API documentation
- Gradio documentation
- Python official documentation
- Research papers cited in technical report

---

## License

This project is submitted as coursework for IFSC 72503 Spring 2026.
All rights reserved by the team members.

---

## Contact

For questions about this project:
- [Team Member 1]: [email@example.com]
- [Team Member 2]: [email@example.com]

Course: IFSC 72503 - Spring 2026
Instructor: [Professor Name]
Submission Date: May 10, 2026

---

## Acknowledgments

- Professor [Name] for guidance and feedback throughout the project
- IFSC 72503 classmates for valuable suggestions and peer review
- OpenAI for API access and documentation
- Gradio team for excellent UI framework
- Research community for foundational work in agentic AI systems

---

## Changelog

**Version 1.0 (May 2026):**
- Initial release with core functionality
- Learning Path and Tutorial generation
- Multi-turn chat with session management
- Comprehensive evaluation framework
- Gradio web interface

---

## Additional Resources

**Related Papers:**
1. Yao et al. (2023) - ReAct: Synergizing Reasoning and Acting in Language Models
2. Schick et al. (2023) - Toolformer: Language Models Can Teach Themselves to Use Tools
3. Wang et al. (2024) - A Survey on Large Language Model-Based Autonomous Agents

**Documentation:**
- OpenAI API: https://platform.openai.com/docs
- Gradio: https://www.gradio.app/docs
- Python: https://docs.python.org/3/

---

**Last Updated:** May 2026
**Version:** 1.0
