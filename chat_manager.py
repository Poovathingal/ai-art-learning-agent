import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class ChatHistoryManager:
    """Manages multiple chat sessions with persistent storage"""
    
    def __init__(self, storage_file="chat_sessions.json"):
        self.storage_file = storage_file
        self.sessions = self.load_sessions()
        self.current_session_id = None
    
    def load_sessions(self) -> Dict:
        """Load all chat sessions from file"""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_sessions(self):
        """Save all sessions to file"""
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(self.sessions, f, indent=2, ensure_ascii=False)
    
    def create_new_session(self) -> str:
        """Create a new chat session"""
        session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.sessions[session_id] = {
            "id": session_id,
            "title": "New Chat",
            "created_at": datetime.now().isoformat(),
            "messages": []
        }
        self.current_session_id = session_id
        self.save_sessions()
        return session_id
    
    def update_session_title(self, session_id: str, first_message: str):
        """Update session title based on first message"""
        if session_id in self.sessions and self.sessions[session_id]["title"] == "New Chat":
            # Use first 50 chars of first message as title
            title = first_message[:50] + "..." if len(first_message) > 50 else first_message
            self.sessions[session_id]["title"] = title
            self.save_sessions()
    
    def add_message(self, session_id: str, role: str, content: str):
        """Add a message to a session"""
        if session_id in self.sessions:
            self.sessions[session_id]["messages"].append({
                "role": role,
                "content": content
            })
            self.save_sessions()
    
    def get_session_messages(self, session_id: str) -> List[Dict]:
        """Get all messages from a session"""
        if session_id in self.sessions:
            return self.sessions[session_id]["messages"]
        return []
    
    def get_sessions_list(self) -> List[Dict]:
        """Get list of all sessions sorted by date (newest first)"""
        sessions_list = []
        for session_id, session_data in self.sessions.items():
            sessions_list.append({
                "id": session_id,
                "title": session_data["title"],
                "created_at": session_data["created_at"],
                "message_count": len(session_data["messages"])
            })
        
        # Sort by created_at descending (newest first)
        sessions_list.sort(key=lambda x: x["created_at"], reverse=True)
        return sessions_list
    
    def delete_session(self, session_id: str):
        """Delete a session"""
        if session_id in self.sessions:
            del self.sessions[session_id]
            self.save_sessions()
            if self.current_session_id == session_id:
                self.current_session_id = None
    
    def clear_current_session(self):
        """Clear messages in current session"""
        if self.current_session_id and self.current_session_id in self.sessions:
            self.sessions[self.current_session_id]["messages"] = []
            self.save_sessions()


# Global instance
chat_manager = ChatHistoryManager()