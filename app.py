import gradio as gr
from agent import agent
from chat_manager import chat_manager


# Global variable to track current session
current_session = None


def learning_path(art_form, level, goal):
    result = agent.execute_task(
        user_input="generate learning path",
        mode="learn",
        art_form=art_form,
        skill_level=level,
        goal=goal
    )
    return result.get("content", str(result))


def tutorial(technique):
    result = agent.execute_task(
        user_input="tutorial",
        mode="tutorial",
        technique=technique
    )
    return result.get("content", str(result))


def start_new_chat():
    """Start a new chat session"""
    global current_session
    
    # Clear agent history
    agent.clear_history()
    
    # Create new session
    session_id = chat_manager.create_new_session()
    current_session = session_id
    
    # Return empty chatbot and updated sessions
    new_choices = get_session_list()
    return [], gr.update(choices=new_choices, value="Select a chat..."), f"📝 New chat started"


def chat(message, history):
    """Handle chat messages with session storage"""
    global current_session
    
    if not message.strip():
        return "", history, gr.update(), ""
    
    # Create new session if none exists
    if not current_session:
        current_session = chat_manager.create_new_session()
    
    history = history or []
    
    # Get response from agent
    response = agent.multi_turn_conversation(message)
    
    # Update session title with first message
    if len(history) == 0:
        chat_manager.update_session_title(current_session, message)
    
    # Add messages to session
    chat_manager.add_message(current_session, "user", message)
    chat_manager.add_message(current_session, "assistant", response)
    
    # Update history display
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": response})
    
    # Get updated session list and current value
    new_choices = get_session_list()
    current_value = get_current_session_display()
    
    return "", history, gr.update(choices=new_choices, value=current_value), f"✅ Message sent"


def load_selected_chat(selected_value):
    """Load a chat when selected from dropdown"""
    global current_session
    
    if not selected_value or selected_value == "Select a chat...":
        return gr.update(), ""
    
    # Extract session ID from the display value
    sessions = chat_manager.get_sessions_list()
    
    for session in sessions:
        display_text = format_session_for_dropdown(session)
        if display_text == selected_value:
            session_id = session["id"]
            
            # Load messages
            messages = chat_manager.get_session_messages(session_id)
            
            # Update current session
            current_session = session_id
            
            # Rebuild agent history
            agent.clear_history()
            for msg in messages:
                agent.history.append({"role": msg["role"], "content": msg["content"]})
            
            # Format for chatbot display
            history = [{"role": msg["role"], "content": msg["content"]} for msg in messages]
            
            return history, f"📂 Loaded: {session['title']}"
    
    return gr.update(), "❌ Session not found"


def format_session_for_dropdown(session):
    """Format session for dropdown display"""
    created_date = session["created_at"][:10]
    created_time = session["created_at"][11:16]
    msg_count = session["message_count"]
    title = session['title'][:40] + "..." if len(session['title']) > 40 else session['title']
    return f"💬 {title} | {created_date} {created_time} ({msg_count} msgs)"


def get_session_list():
    """Get list of sessions for dropdown"""
    sessions = chat_manager.get_sessions_list()
    
    if not sessions:
        return ["Select a chat..."]
    
    session_list = [format_session_for_dropdown(session) for session in sessions]
    return ["Select a chat..."] + session_list


def get_current_session_display():
    """Get the current session for dropdown value"""
    if not current_session:
        return "Select a chat..."
    
    sessions = chat_manager.get_sessions_list()
    for session in sessions:
        if session["id"] == current_session:
            return format_session_for_dropdown(session)
    
    return "Select a chat..."


# Custom CSS
custom_css = """
.chatbot-container {
    border-radius: 12px;

    .gradio-container {
    max-width: 1000px !important;
    margin: auto;
}
}

/* Hide entire settings panel (cleanest professional look) */
div[data-testid="settings"] {
    display: none !important;
}

/* Hide settings button (gear icon) */
button[aria-label="Settings"] {
    display: none !important;
}

/* Hide footer */
footer {
    display: none !important;
}
"""
with gr.Blocks(
    css=custom_css,
    theme=gr.themes.Soft()
) as app:
    gr.Markdown("# 🎨 AI Art Learning Agent")

    with gr.Tab("Learning Path"):
        art = gr.Textbox(label="Art Form", placeholder="e.g., Painting, Drawing, Sculpture")
        level = gr.Textbox(label="Skill Level", placeholder="e.g., Beginner, Intermediate, Advanced")
        goal = gr.Textbox(label="Learning Goal", placeholder="e.g., Learn realistic portraits")
        out = gr.Markdown()
        gr.Button("Generate Learning Path", variant="primary").click(
            learning_path, [art, level, goal], out
        )

    with gr.Tab("Tutorial"):
        tech = gr.Textbox(label="Technique", placeholder="e.g., perspective drawing, watercolor wet-on-wet")
        out2 = gr.Markdown()
        gr.Button("Generate Tutorial", variant="primary").click(tutorial, tech, out2)

    with gr.Tab("Chat"):
        with gr.Row():
            # LEFT SIDEBAR - Chat History
            with gr.Column(scale=1, min_width=300):
                gr.Markdown("### 📚 Recents")
                
                new_chat_btn = gr.Button("➕ New Chat", variant="primary", size="lg")
                
                gr.Markdown("---")
                gr.Markdown("**Previous Chats:**")
                
                # Dropdown for chat selection
                session_dropdown = gr.Dropdown(
                    choices=get_session_list(),
                    value="Select a chat...",
                    label="",
                    show_label=False,
                    interactive=True,
                    container=True
                )
                
                status_msg = gr.Markdown("")
            
            # RIGHT SIDE - Chat Interface
            with gr.Column(scale=3):
                chatbot = gr.Chatbot(
                    height=500,
                    show_label=False,
                    avatar_images=(None, None),
                    elem_classes="chatbot-container"
                )
                
                # Input area with Send button
                with gr.Row():
                    msg = gr.Textbox(
                        placeholder="Ask me about art techniques, history, or get advice...",
                        show_label=False,
                        scale=9,
                        container=False
                    )
                    send_btn = gr.Button("↵ Send", variant="primary", scale=1, size="lg")
        
        # Connect functions
        
        # Submit on Enter key
        msg.submit(
            chat, 
            [msg, chatbot], 
            [msg, chatbot, session_dropdown, status_msg]
        )
        
        # Submit on button click
        send_btn.click(
            chat,
            [msg, chatbot],
            [msg, chatbot, session_dropdown, status_msg]
        )
        
        # Start new chat
        new_chat_btn.click(
            start_new_chat,
            None,
            [chatbot, session_dropdown, status_msg]
        )
        
        # Load chat when dropdown changes
        session_dropdown.change(
            load_selected_chat,
            [session_dropdown],
            [chatbot, status_msg]
        )

app.launch(share=True, debug=True)