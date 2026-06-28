"""
Desktop Control Module - Open apps, files, websites, control system
"""

import os
import sys
import subprocess
import platform
import webbrowser
from pathlib import Path


class DesktopController:
    def __init__(self):
        self.os_type = platform.system().lower()  # 'windows', 'linux', 'darwin'
        
    def open_application(self, app_name: str) -> tuple[bool, str]:
        """Open an application by name"""
        app_name_lower = app_name.lower().strip()
        
        # Common app mappings
        app_map = {
            # Windows
            "notepad": ("notepad.exe", None, None),
            "calculator": ("calc.exe", None, "gnome-calculator"),
            "explorer": ("explorer.exe", None, "nautilus"),
            "chrome": ("chrome", "google-chrome", "google-chrome"),
            "firefox": ("firefox", "firefox", "firefox"),
            "vs code": ("code", "code", "code"),
            "vscode": ("code", "code", "code"),
            "terminal": ("cmd.exe", "gnome-terminal", "Terminal"),
            "cmd": ("cmd.exe", "gnome-terminal", "Terminal"),
            "spotify": ("spotify", "spotify", "Spotify"),
            "discord": ("discord", "discord", "Discord"),
            "telegram": ("telegram", "telegram-desktop", "Telegram"),
            "vlc": ("vlc", "vlc", "vlc"),
            "paint": ("mspaint.exe", "gimp", "Paintbrush"),
            "word": ("winword.exe", "libreoffice --writer", None),
            "excel": ("excel.exe", "libreoffice --calc", None),
            "powerpoint": ("powerpnt.exe", "libreoffice --impress", None),
            "whatsapp": ("WhatsApp.exe", None, None),
            "task manager": ("taskmgr.exe", "gnome-system-monitor", "Activity Monitor"),
        }
        
        try:
            if app_name_lower in app_map:
                win_cmd, linux_cmd, mac_cmd = app_map[app_name_lower]
                
                if self.os_type == "windows" and win_cmd:
                    subprocess.Popen(win_cmd, shell=True)
                    return True, f"Opening {app_name} on Windows, Sir."
                elif self.os_type == "linux" and linux_cmd:
                    subprocess.Popen(linux_cmd.split(), stderr=subprocess.DEVNULL)
                    return True, f"Launching {app_name} on Linux, Sir."
                elif self.os_type == "darwin" and mac_cmd:
                    subprocess.Popen(["open", "-a", mac_cmd])
                    return True, f"Opening {app_name} on macOS, Sir."
                else:
                    # Try generic open
                    return self._generic_open(app_name)
            else:
                return self._generic_open(app_name)
                
        except Exception as e:
            return False, f"I was unable to open {app_name}. Error: {str(e)}"

    def _generic_open(self, app_name: str) -> tuple[bool, str]:
        """Try to open app generically"""
        try:
            if self.os_type == "windows":
                subprocess.Popen(app_name, shell=True)
            elif self.os_type == "linux":
                subprocess.Popen([app_name], stderr=subprocess.DEVNULL)
            elif self.os_type == "darwin":
                subprocess.Popen(["open", "-a", app_name])
            return True, f"Attempting to launch {app_name}, Sir."
        except Exception as e:
            return False, f"Could not find application: {app_name}"

    def open_file(self, file_path: str) -> tuple[bool, str]:
        """Open a file with default application"""
        path = Path(file_path.strip('"').strip("'"))
        
        if not path.exists():
            # Search common locations
            search_paths = [
                Path.home() / "Desktop" / path,
                Path.home() / "Documents" / path,
                Path.home() / "Downloads" / path,
                Path.cwd() / path,
            ]
            for search_path in search_paths:
                if search_path.exists():
                    path = search_path
                    break
            else:
                return False, f"File not found: {file_path}"
        
        try:
            if self.os_type == "windows":
                os.startfile(str(path))
            elif self.os_type == "linux":
                subprocess.Popen(["xdg-open", str(path)])
            elif self.os_type == "darwin":
                subprocess.Popen(["open", str(path)])
            return True, f"Opening {path.name}, Sir."
        except Exception as e:
            return False, f"Could not open file: {str(e)}"

    def open_website(self, url: str) -> tuple[bool, str]:
        """Open a website in the default browser"""
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        
        try:
            webbrowser.open(url)
            return True, f"Opening {url} in your browser, Sir."
        except Exception as e:
            return False, f"Could not open website: {str(e)}"

    def open_folder(self, folder_path: str) -> tuple[bool, str]:
        """Open a folder in file explorer"""
        path = Path(folder_path.strip())
        
        # Handle special folder names
        folder_map = {
            "desktop": Path.home() / "Desktop",
            "documents": Path.home() / "Documents",
            "downloads": Path.home() / "Downloads",
            "pictures": Path.home() / "Pictures",
            "music": Path.home() / "Music",
            "videos": Path.home() / "Videos",
            "home": Path.home(),
        }
        
        if folder_path.lower() in folder_map:
            path = folder_map[folder_path.lower()]
        
        try:
            if self.os_type == "windows":
                subprocess.Popen(["explorer", str(path)])
            elif self.os_type == "linux":
                subprocess.Popen(["xdg-open", str(path)])
            elif self.os_type == "darwin":
                subprocess.Popen(["open", str(path)])
            return True, f"Opening {path} in file explorer, Sir."
        except Exception as e:
            return False, f"Could not open folder: {str(e)}"

    def take_screenshot(self, save_path: str = None) -> tuple[bool, str]:
        """Take a screenshot"""
        try:
            import pyautogui
            from datetime import datetime
            
            if not save_path:
                save_path = str(Path.home() / "Desktop" / 
                               f"jarvis_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
            
            screenshot = pyautogui.screenshot()
            screenshot.save(save_path)
            return True, f"Screenshot saved to {save_path}, Sir."
        except ImportError:
            return False, "pyautogui not installed. Run: pip install pyautogui"
        except Exception as e:
            return False, f"Screenshot failed: {str(e)}"

    def get_system_info(self) -> dict:
        """Get system information"""
        import platform
        
        info = {
            "os": platform.system(),
            "os_version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "python_version": platform.python_version(),
        }
        
        try:
            import psutil
            info["cpu_percent"] = psutil.cpu_percent(interval=1)
            info["ram_total"] = round(psutil.virtual_memory().total / (1024**3), 2)
            info["ram_used"] = round(psutil.virtual_memory().used / (1024**3), 2)
            info["disk_free"] = round(psutil.disk_usage('/').free / (1024**3), 2)
        except ImportError:
            pass
        
        return info

    def parse_and_execute(self, command: str) -> tuple[bool, str]:
        """Parse natural language command and execute"""
        cmd_lower = command.lower()
        
        # Open application
        if any(word in cmd_lower for word in ["open", "launch", "start", "run"]):
            for app in ["chrome", "firefox", "notepad", "calculator", "spotify", 
                       "discord", "telegram", "vlc", "vs code", "vscode", 
                       "terminal", "cmd", "explorer", "whatsapp", "paint"]:
                if app in cmd_lower:
                    return self.open_application(app)
        
        # Open website
        if "website" in cmd_lower or "open" in cmd_lower:
            for word in cmd_lower.split():
                if "." in word and not word.startswith("."):
                    return self.open_website(word)
        
        # Open folder
        for folder in ["desktop", "documents", "downloads", "pictures", "music", "videos"]:
            if folder in cmd_lower and ("open" in cmd_lower or "show" in cmd_lower):
                return self.open_folder(folder)
        
        # Screenshot
        if "screenshot" in cmd_lower:
            return self.take_screenshot()
        
        return False, "I could not parse that command, Sir. Please be more specific."
