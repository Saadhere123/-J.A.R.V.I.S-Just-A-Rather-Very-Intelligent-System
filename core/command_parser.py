"""
Command Parser - Routes commands to appropriate modules
"""

import re
from typing import Tuple, Optional


class CommandParser:
    """Parses user input and routes to appropriate handler"""
    
    # Command categories and their keywords
    DESKTOP_KEYWORDS = {
        "open": ["open", "launch", "start", "run", "execute"],
        "file": ["file", "folder", "directory", "document"],
        "website": ["website", "web", "browser", "url", "http", "www", ".com", ".net", ".org"],
        "screenshot": ["screenshot", "screen capture", "capture screen"],
        "system": ["system info", "cpu", "ram", "memory", "disk"],
    }
    
    WHATSAPP_KEYWORDS = ["whatsapp", "send message", "text to", "message to", "wapp"]
    
    CONVERSATION_STARTERS = ["hello", "hi", "hey", "good morning", "good afternoon", 
                              "good evening", "how are you", "what's up"]

    def parse(self, text: str) -> Tuple[str, Optional[str]]:
        """
        Parse command and return (command_type, extracted_data)
        
        Returns:
            ('desktop', app_name) - for app/file operations
            ('whatsapp', raw_command) - for WhatsApp
            ('ai', text) - for AI conversation
            ('system', 'info') - for system info
        """
        text_lower = text.lower().strip()
        
        # Check for system info
        if any(kw in text_lower for kw in ["system info", "system status", "how's the system"]):
            return ('system', 'info')
        
        # Check for WhatsApp
        if any(kw in text_lower for kw in self.WHATSAPP_KEYWORDS):
            return ('whatsapp', text)
        
        # Check for screenshot
        if "screenshot" in text_lower or "screen capture" in text_lower:
            return ('desktop', 'screenshot')
        
        # Check for website
        web_patterns = [
            r'open\s+(?:website\s+)?(?:https?://)?([a-zA-Z0-9\-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?)',
            r'go to\s+(?:https?://)?([a-zA-Z0-9\-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?)',
            r'visit\s+(?:https?://)?([a-zA-Z0-9\-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?)',
            r'browse\s+(?:to\s+)?(?:https?://)?([a-zA-Z0-9\-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?)',
        ]
        for pattern in web_patterns:
            match = re.search(pattern, text_lower)
            if match:
                return ('website', match.group(1))
        
        # Check for specific app opens
        app_pattern = r'(?:open|launch|start|run)\s+(?:the\s+)?(.+?)(?:\s+app(?:lication)?)?$'
        app_match = re.search(app_pattern, text_lower)
        if app_match:
            app_name = app_match.group(1).strip()
            # Make sure it's not a website or file
            if '.' not in app_name and len(app_name) < 30:
                return ('desktop', f'open:{app_name}')
        
        # Check for folder opens
        folder_pattern = r'(?:open|show)\s+(?:my\s+)?(?:the\s+)?(desktop|documents|downloads|pictures|music|videos|home)\s+(?:folder)?'
        folder_match = re.search(folder_pattern, text_lower)
        if folder_match:
            return ('folder', folder_match.group(1))
        
        # Check for file opens
        file_patterns = [
            r'open\s+(?:file\s+)?["\']([^"\']+)["\']',
            r'open\s+(.+\.[a-zA-Z]{2,4})$',
        ]
        for pattern in file_patterns:
            match = re.search(pattern, text_lower)
            if match:
                return ('file', match.group(1))
        
        # Default: send to AI
        return ('ai', text)

    def extract_whatsapp_details(self, text: str) -> dict:
        """Extract WhatsApp send details"""
        result = {
            "phone": None,
            "group": None,
            "message": None,
            "is_group": False,
        }
        
        # Find phone number
        phone_match = re.search(r'(\+?\d{10,15})', text.replace(" ", ""))
        if phone_match:
            result["phone"] = phone_match.group(1)
            if not result["phone"].startswith("+"):
                result["phone"] = "+" + result["phone"]
        
        # Find message content
        msg_patterns = [
            r'(?:saying|message|with message|text)[:\s]+["\']([^"\']+)["\']',
            r'(?:saying|message|with message|text)[:\s]+(.+?)(?:\s+to\s+|\s+at\s+|$)',
            r'"([^"]+)"',
            r"'([^']+)'",
        ]
        for pattern in msg_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match and match.group(1) != result["phone"]:
                result["message"] = match.group(1)
                break
        
        return result
