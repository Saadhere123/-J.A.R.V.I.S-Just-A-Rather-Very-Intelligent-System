"""
WhatsApp Automation Module
Uses pywhatkit for WhatsApp Web automation
"""

import threading
import time
from datetime import datetime, timedelta


class WhatsAppController:
    def __init__(self):
        self._available = self._check_availability()

    def _check_availability(self) -> bool:
        """Check if pywhatkit is installed"""
        try:
            import pywhatkit
            return True
        except ImportError:
            return False

    def send_message(self, phone: str, message: str, 
                     delay_minutes: int = 1) -> tuple[bool, str]:
        """Send WhatsApp message"""
        if not self._available:
            return False, ("pywhatkit not installed.\n"
                          "Install with: pip install pywhatkit\n"
                          "Then restart Jarvis.")
        
        try:
            import pywhatkit
            
            # Ensure phone has country code
            phone = phone.strip()
            if not phone.startswith("+"):
                return False, ("Please include country code (e.g., +1234567890), Sir.")
            
            # Schedule message
            now = datetime.now() + timedelta(minutes=delay_minutes)
            hour, minute = now.hour, now.minute
            
            # Run in thread to not block GUI
            def send():
                pywhatkit.sendwhatmsg(
                    phone_no=phone,
                    message=message,
                    time_hour=hour,
                    time_min=minute,
                    wait_time=15,
                    tab_close=True,
                    close_time=3
                )
            
            thread = threading.Thread(target=send, daemon=True)
            thread.start()
            
            return True, (f"Message scheduled for {now.strftime('%H:%M')}, Sir.\n"
                         f"WhatsApp Web will open automatically.")
            
        except Exception as e:
            return False, f"WhatsApp error: {str(e)}"

    def send_to_group(self, group_name: str, message: str,
                      delay_minutes: int = 1) -> tuple[bool, str]:
        """Send message to WhatsApp group"""
        if not self._available:
            return False, "pywhatkit not installed."
        
        try:
            import pywhatkit
            now = datetime.now() + timedelta(minutes=delay_minutes)
            
            def send():
                pywhatkit.sendwhatmsg_to_group(
                    group_id=group_name,
                    message=message,
                    time_hour=now.hour,
                    time_min=now.minute,
                    wait_time=15,
                    tab_close=True
                )
            
            thread = threading.Thread(target=send, daemon=True)
            thread.start()
            
            return True, (f"Group message scheduled for {now.strftime('%H:%M')}, Sir.")
            
        except Exception as e:
            return False, f"WhatsApp group error: {str(e)}"

    def send_image(self, phone: str, image_path: str, 
                   caption: str = "") -> tuple[bool, str]:
        """Send image via WhatsApp"""
        if not self._available:
            return False, "pywhatkit not installed."
        
        try:
            import pywhatkit
            now = datetime.now() + timedelta(minutes=1)
            
            def send():
                pywhatkit.sendwhats_image(
                    receiver=phone,
                    img_path=image_path,
                    caption=caption,
                    wait_time=15,
                    tab_close=True
                )
            
            thread = threading.Thread(target=send, daemon=True)
            thread.start()
            
            return True, f"Image message queued, Sir."
            
        except Exception as e:
            return False, f"Image send error: {str(e)}"

    def parse_whatsapp_command(self, command: str) -> tuple[bool, str]:
        """Parse natural language WhatsApp commands"""
        cmd_lower = command.lower()
        
        # Extract phone number
        import re
        phone_pattern = r'\+?\d[\d\s\-]{9,14}\d'
        phones = re.findall(phone_pattern, command)
        
        if "whatsapp" in cmd_lower or "message" in cmd_lower or "send" in cmd_lower:
            if phones:
                phone = phones[0].replace(" ", "").replace("-", "")
                # Extract message - everything after "saying" or "message" or quotes
                message_patterns = [
                    r'saying[:\s]+"([^"]+)"',
                    r"saying[:\s]+'([^']+)'",
                    r'message[:\s]+"([^"]+)"',
                    r"message[:\s]+'([^']+)'",
                    r'"([^"]+)"$',
                    r"'([^']+)'$",
                ]
                
                message = None
                for pattern in message_patterns:
                    match = re.search(pattern, command, re.IGNORECASE)
                    if match:
                        message = match.group(1)
                        break
                
                if not message:
                    # Take everything after the phone number
                    after_phone = command[command.find(phones[0]) + len(phones[0]):]
                    message = after_phone.strip().lstrip(",.:- ")
                
                if message:
                    return self.send_message(phone, message)
                else:
                    return False, ("Please specify the message content, Sir. "
                                  'Example: "Send WhatsApp to +1234567890 saying Hello!"')
            else:
                return False, ("Please provide a phone number with country code, Sir. "
                              'Example: "Send WhatsApp to +1234567890 saying Hello!"')
        
        return False, "I didn't understand that WhatsApp command, Sir."
