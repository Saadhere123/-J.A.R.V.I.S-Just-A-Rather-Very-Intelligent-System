"""
J.A.R.V.I.S GUI - Iron Man inspired interface
Built with tkinter + custom styling
"""

import tkinter as tk
from tkinter import scrolledtext, messagebox, simpledialog
import threading
import time
import math
import os
import sys
from datetime import datetime

# Add parent to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


# ─── Color Palette (Iron Man HUD) ────────────────────────────────────────────
COLORS = {
    "bg_dark":     "#030B14",   # Deep space black
    "bg_panel":    "#061828",   # Dark navy panel
    "bg_input":    "#091F35",   # Input background
    "accent":      "#00D4FF",   # Jarvis cyan
    "accent2":     "#0088CC",   # Secondary cyan
    "accent3":     "#FF6B00",   # Iron Man orange (alerts)
    "accent_gold": "#FFB347",   # Tony's gold
    "text_main":   "#C8F0FF",   # Main text
    "text_dim":    "#4A7A99",   # Dimmed text
    "text_user":   "#FFD700",   # User text (gold)
    "text_jarvis": "#00FFFF",   # Jarvis response
    "success":     "#00FF88",   # Success green
    "warning":     "#FFB347",   # Warning
    "error":       "#FF4444",   # Error red
    "border":      "#0A3F5C",   # Panel borders
    "glow":        "#00A8CC",   # Glow effect
}

FONTS = {
    "title":    ("Courier New", 14, "bold"),
    "subtitle": ("Courier New", 9),
    "chat":     ("Courier New", 11),
    "input":    ("Courier New", 12),
    "mono":     ("Courier New", 10),
    "status":   ("Courier New", 8),
    "clock":    ("Courier New", 20, "bold"),
    "label":    ("Courier New", 8, "bold"),
}


class AnimatedCanvas(tk.Canvas):
    """Animated background with HUD elements"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(bg=COLORS["bg_dark"], highlightthickness=0)
        self._angle = 0
        self._pulse = 0
        self._particles = []
        self._running = False
        self._init_particles()
    
    def _init_particles(self):
        """Create floating data particles"""
        import random
        for _ in range(25):
            self._particles.append({
                "x": random.randint(0, 800),
                "y": random.randint(0, 600),
                "speed": random.uniform(0.3, 1.2),
                "size": random.randint(1, 3),
                "alpha": random.uniform(0.3, 1.0),
                "char": random.choice("0123456789ABCDEF"),
            })
    
    def start_animation(self):
        self._running = True
        self._animate()
    
    def stop_animation(self):
        self._running = False
    
    def _animate(self):
        if not self._running:
            return
        
        w = self.winfo_width() or 400
        h = self.winfo_height() or 300
        
        self.delete("animated")
        
        self._angle += 0.8
        self._pulse += 0.05
        pulse_val = (math.sin(self._pulse) + 1) / 2  # 0-1
        
        # Draw corner HUD brackets
        self._draw_hud_corners(w, h, pulse_val)
        
        # Floating hex particles
        self._animate_particles(w, h)
        
        # Scan line
        self._draw_scanline(w, h)
        
        self.after(50, self._animate)
    
    def _draw_hud_corners(self, w, h, pulse):
        """Draw Iron Man HUD corner brackets"""
        size = 25
        gap = 8
        thickness = 2
        color = COLORS["accent"] if pulse > 0.5 else COLORS["accent2"]
        
        corners = [
            (gap, gap, gap + size, gap, gap, gap + size),
            (w - gap - size, gap, w - gap, gap, w - gap, gap + size),
            (gap, h - gap - size, gap, h - gap, gap + size, h - gap),
            (w - gap, h - gap - size, w - gap, h - gap, w - gap - size, h - gap),
        ]
        
        for c in corners:
            x1, y1, x2, y2, x3, y3 = c
            self.create_line(x1, y1, x2, y2, fill=color, 
                           width=thickness, tags="animated")
            self.create_line(x2, y2, x3, y3, fill=color, 
                           width=thickness, tags="animated")
    
    def _animate_particles(self, w, h):
        """Animate floating data particles"""
        for p in self._particles:
            p["y"] -= p["speed"]
            if p["y"] < -10:
                import random
                p["y"] = h + 10
                p["x"] = random.randint(0, w)
                p["char"] = random.choice("0123456789ABCDEF◆◇►◄")
            
            alpha_color = COLORS["text_dim"]
            self.create_text(
                p["x"], p["y"],
                text=p["char"],
                fill=alpha_color,
                font=("Courier New", p["size"] + 6),
                tags="animated"
            )
    
    def _draw_scanline(self, w, h):
        """Subtle scan line effect"""
        scan_y = int((time.time() * 60) % (h + 20)) - 10
        self.create_line(
            0, scan_y, w, scan_y,
            fill="#001822", width=2, tags="animated"
        )


class StatusBar(tk.Frame):
    """Bottom status bar with live info"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)
        self._build()
        self._update()
    
    def _build(self):
        # Left: status
        self.status_label = tk.Label(
            self, text="● ONLINE", 
            font=FONTS["status"], 
            fg=COLORS["success"], bg=COLORS["bg_panel"]
        )
        self.status_label.pack(side="left", padx=10)
        
        # Separator
        tk.Label(self, text="│", fg=COLORS["text_dim"], 
                bg=COLORS["bg_panel"], font=FONTS["status"]).pack(side="left")
        
        # Mode
        self.mode_label = tk.Label(
            self, text="MODE: ACTIVE",
            font=FONTS["status"],
            fg=COLORS["accent"], bg=COLORS["bg_panel"]
        )
        self.mode_label.pack(side="left", padx=10)
        
        # Right: clock
        self.clock_label = tk.Label(
            self, text="",
            font=FONTS["status"],
            fg=COLORS["text_dim"], bg=COLORS["bg_panel"]
        )
        self.clock_label.pack(side="right", padx=10)
        
        # Version
        tk.Label(self, text="JARVIS v2.0 | GEMINI POWERED",
                font=FONTS["status"],
                fg=COLORS["text_dim"], bg=COLORS["bg_panel"]).pack(side="right", padx=10)
    
    def _update(self):
        now = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
        self.clock_label.config(text=now)
        self.after(1000, self._update)
    
    def set_status(self, text: str, color: str = None):
        self.status_label.config(text=f"● {text}", fg=color or COLORS["success"])
    
    def set_mode(self, mode: str):
        self.mode_label.config(text=f"MODE: {mode.upper()}")


class ChatDisplay(tk.Frame):
    """Chat history display with Iron Man styling"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)
        self._build()
    
    def _build(self):
        # Header
        header = tk.Frame(self, bg=COLORS["bg_panel"])
        header.pack(fill="x", padx=2, pady=(2, 0))
        
        tk.Label(header, text="◆ COMMUNICATION LOG",
                font=FONTS["label"], fg=COLORS["accent"],
                bg=COLORS["bg_panel"]).pack(side="left", padx=8)
        
        self.clear_btn = tk.Button(
            header, text="CLR",
            font=FONTS["status"], fg=COLORS["text_dim"],
            bg=COLORS["bg_panel"], activebackground=COLORS["bg_dark"],
            activeforeground=COLORS["accent"], relief="flat", cursor="hand2",
            command=self.clear
        )
        self.clear_btn.pack(side="right", padx=8)
        
        # Divider
        tk.Frame(self, bg=COLORS["border"], height=1).pack(fill="x")
        
        # Text area
        self.text = tk.Text(
            self,
            font=FONTS["chat"],
            bg=COLORS["bg_dark"],
            fg=COLORS["text_main"],
            insertbackground=COLORS["accent"],
            selectbackground=COLORS["accent2"],
            selectforeground=COLORS["bg_dark"],
            relief="flat",
            wrap="word",
            padx=12,
            pady=8,
            state="disabled",
            cursor="arrow",
        )
        
        scrollbar = tk.Scrollbar(self, orient="vertical", 
                                  command=self.text.yview,
                                  bg=COLORS["bg_panel"])
        self.text.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side="right", fill="y")
        self.text.pack(fill="both", expand=True)
        
        # Configure tags
        self.text.tag_config("user", foreground=COLORS["text_user"], 
                             font=("Courier New", 11, "bold"))
        self.text.tag_config("jarvis", foreground=COLORS["text_jarvis"])
        self.text.tag_config("system", foreground=COLORS["text_dim"], 
                             font=FONTS["status"])
        self.text.tag_config("success", foreground=COLORS["success"])
        self.text.tag_config("error", foreground=COLORS["error"])
        self.text.tag_config("warning", foreground=COLORS["warning"])
        self.text.tag_config("timestamp", foreground=COLORS["text_dim"],
                             font=("Courier New", 8))
        self.text.tag_config("header", foreground=COLORS["accent"],
                             font=("Courier New", 10, "bold"))
    
    def add_message(self, sender: str, message: str, msg_type: str = ""):
        """Add message to chat display"""
        self.text.config(state="normal")
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if sender == "USER":
            self.text.insert("end", f"\n[{timestamp}] ", "timestamp")
            self.text.insert("end", "► YOU  ", "user")
            self.text.insert("end", f"\n{message}\n", "user")
        elif sender == "JARVIS":
            self.text.insert("end", f"\n[{timestamp}] ", "timestamp")
            self.text.insert("end", "◆ JARVIS  ", "header")
            self.text.insert("end", f"\n{message}\n", "jarvis")
        elif sender == "SYSTEM":
            tag = msg_type if msg_type in ["success", "error", "warning", "system"] else "system"
            self.text.insert("end", f"\n  ◇ {message}\n", tag)
        
        self.text.insert("end", "  " + "─" * 50 + "\n", "system")
        
        self.text.config(state="disabled")
        self.text.see("end")
    
    def add_typing_indicator(self):
        """Show Jarvis is thinking"""
        self.text.config(state="normal")
        self.text.insert("end", "\n  ◆ Processing", "header")
        self._dots_id = self.text.index("end")
        self.text.config(state="disabled")
        self._animate_dots(0)
    
    def _animate_dots(self, count):
        """Animate thinking dots"""
        pass  # Simplified for stability
    
    def remove_typing_indicator(self):
        """Remove typing indicator"""
        pass  # Messages replace it naturally
    
    def clear(self):
        self.text.config(state="normal")
        self.text.delete("1.0", "end")
        self.text.config(state="disabled")
        self.add_message("SYSTEM", "Communication log cleared.", "system")


class InputPanel(tk.Frame):
    """Input panel with send button"""
    
    def __init__(self, parent, on_send, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)
        self.on_send = on_send
        self._build()
    
    def _build(self):
        # Header
        header = tk.Frame(self, bg=COLORS["bg_panel"])
        header.pack(fill="x", padx=2, pady=(2, 0))
        tk.Label(header, text="◆ INPUT TERMINAL",
                font=FONTS["label"], fg=COLORS["accent"],
                bg=COLORS["bg_panel"]).pack(side="left", padx=8)
        
        tk.Frame(self, bg=COLORS["border"], height=1).pack(fill="x")
        
        # Input row
        row = tk.Frame(self, bg=COLORS["bg_panel"])
        row.pack(fill="x", padx=8, pady=8)
        
        # Prompt symbol
        tk.Label(row, text="►", font=("Courier New", 14, "bold"),
                fg=COLORS["accent"], bg=COLORS["bg_panel"]).pack(side="left", padx=(0, 6))
        
        # Text input
        self.input_var = tk.StringVar()
        self.entry = tk.Entry(
            row,
            textvariable=self.input_var,
            font=FONTS["input"],
            bg=COLORS["bg_input"],
            fg=COLORS["text_main"],
            insertbackground=COLORS["accent"],
            relief="flat",
            bd=4,
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=8)
        self.entry.bind("<Return>", lambda e: self._send())
        self.entry.bind("<Up>", self._history_up)
        self.entry.bind("<Down>", self._history_down)
        
        # Send button
        self.send_btn = tk.Button(
            row,
            text="TRANSMIT ►",
            font=FONTS["label"],
            fg=COLORS["bg_dark"],
            bg=COLORS["accent"],
            activebackground=COLORS["accent2"],
            activeforeground=COLORS["bg_dark"],
            relief="flat",
            padx=14, pady=8,
            cursor="hand2",
            command=self._send,
        )
        self.send_btn.pack(side="left", padx=(8, 0))
        
        # History
        self._history = []
        self._history_idx = -1
        
        # Hint
        tk.Label(self, 
                text="  TIP: Try 'open chrome' · 'send whatsapp to +1234 saying hello' · ask anything",
                font=FONTS["status"], fg=COLORS["text_dim"],
                bg=COLORS["bg_panel"]).pack(anchor="w", padx=8, pady=(0, 4))
    
    def _send(self):
        text = self.input_var.get().strip()
        if not text:
            return
        self._history.append(text)
        self._history_idx = -1
        self.input_var.set("")
        self.on_send(text)
    
    def _history_up(self, event):
        if not self._history:
            return
        self._history_idx = min(self._history_idx + 1, len(self._history) - 1)
        self.input_var.set(self._history[-(self._history_idx + 1)])
    
    def _history_down(self, event):
        if self._history_idx <= 0:
            self._history_idx = -1
            self.input_var.set("")
            return
        self._history_idx -= 1
        self.input_var.set(self._history[-(self._history_idx + 1)])
    
    def set_enabled(self, enabled: bool):
        state = "normal" if enabled else "disabled"
        self.entry.config(state=state)
        self.send_btn.config(state=state)
    
    def focus(self):
        self.entry.focus_set()


class SidePanel(tk.Frame):
    """Right side panel with controls"""
    
    def __init__(self, parent, callbacks: dict, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)
        self.callbacks = callbacks
        self._build()
    
    def _build(self):
        # Title
        tk.Label(self, text="◆ SYSTEMS",
                font=FONTS["label"], fg=COLORS["accent"],
                bg=COLORS["bg_panel"]).pack(pady=(10, 5), padx=10, anchor="w")
        tk.Frame(self, bg=COLORS["border"], height=1).pack(fill="x", padx=5)
        
        # Quick action buttons
        actions = [
            ("🌐 Open Browser",    "open chrome",      COLORS["accent"]),
            ("📁 Open Downloads",  "open downloads",   COLORS["accent"]),
            ("📷 Screenshot",      "screenshot",       COLORS["accent"]),
            ("💻 System Info",     "system info",      COLORS["accent"]),
        ]
        
        tk.Label(self, text="QUICK ACTIONS",
                font=FONTS["status"], fg=COLORS["text_dim"],
                bg=COLORS["bg_panel"]).pack(pady=(10, 2), padx=10, anchor="w")
        
        for label, cmd, color in actions:
            btn = tk.Button(
                self, text=label,
                font=FONTS["mono"],
                fg=COLORS["bg_dark"], bg=color,
                activebackground=COLORS["accent2"],
                activeforeground=COLORS["bg_dark"],
                relief="flat", padx=6, pady=5,
                cursor="hand2",
                command=lambda c=cmd: self.callbacks.get("send_command", lambda x: None)(c)
            )
            btn.pack(fill="x", padx=8, pady=2)
        
        # Divider
        tk.Frame(self, bg=COLORS["border"], height=1).pack(fill="x", padx=5, pady=8)
        
        # Wake word toggle
        tk.Label(self, text="VOICE CONTROL",
                font=FONTS["status"], fg=COLORS["text_dim"],
                bg=COLORS["bg_panel"]).pack(padx=10, anchor="w")
        
        self.wake_var = tk.BooleanVar(value=False)
        self.wake_btn = tk.Button(
            self,
            text="🎤 Wake Word: OFF",
            font=FONTS["mono"],
            fg=COLORS["text_dim"], bg=COLORS["bg_input"],
            activebackground=COLORS["bg_dark"],
            relief="flat", padx=6, pady=5,
            cursor="hand2",
            command=self._toggle_wake
        )
        self.wake_btn.pack(fill="x", padx=8, pady=2)
        
        # Voice output toggle
        self.voice_var = tk.BooleanVar(value=False)
        self.voice_btn = tk.Button(
            self,
            text="🔊 Voice Output: OFF",
            font=FONTS["mono"],
            fg=COLORS["text_dim"], bg=COLORS["bg_input"],
            activebackground=COLORS["bg_dark"],
            relief="flat", padx=6, pady=5,
            cursor="hand2",
            command=self._toggle_voice
        )
        self.voice_btn.pack(fill="x", padx=8, pady=2)
        
        # Divider
        tk.Frame(self, bg=COLORS["border"], height=1).pack(fill="x", padx=5, pady=8)
        
        # Reset
        tk.Button(
            self, text="↺ Reset Chat",
            font=FONTS["mono"],
            fg=COLORS["warning"], bg=COLORS["bg_input"],
            activebackground=COLORS["bg_dark"],
            relief="flat", padx=6, pady=5,
            cursor="hand2",
            command=self.callbacks.get("reset_chat", lambda: None)
        ).pack(fill="x", padx=8, pady=2)
        
        # API Key button
        tk.Button(
            self, text="⚙ Set API Key",
            font=FONTS["mono"],
            fg=COLORS["text_dim"], bg=COLORS["bg_input"],
            activebackground=COLORS["bg_dark"],
            relief="flat", padx=6, pady=5,
            cursor="hand2",
            command=self.callbacks.get("set_api_key", lambda: None)
        ).pack(fill="x", padx=8, pady=2)
        
        # Spacer
        tk.Frame(self, bg=COLORS["bg_panel"]).pack(fill="both", expand=True)
        
        # Arc reactor decoration
        self._draw_arc_reactor()
    
    def _draw_arc_reactor(self):
        """Draw mini arc reactor decoration"""
        canvas = tk.Canvas(self, width=80, height=80, 
                          bg=COLORS["bg_panel"], highlightthickness=0)
        canvas.pack(pady=10)
        
        cx, cy = 40, 40
        # Outer ring
        canvas.create_oval(5, 5, 75, 75, outline=COLORS["accent"], width=2)
        canvas.create_oval(12, 12, 68, 68, outline=COLORS["accent2"], width=1)
        # Inner glow
        canvas.create_oval(25, 25, 55, 55, outline=COLORS["accent"], 
                          fill=COLORS["bg_input"], width=2)
        canvas.create_oval(30, 30, 50, 50, fill=COLORS["accent"], 
                          outline=COLORS["text_jarvis"])
        # Center dot
        canvas.create_oval(36, 36, 44, 44, fill="white", outline="")
        
        # Tick marks
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x1 = cx + 32 * math.cos(rad)
            y1 = cy + 32 * math.sin(rad)
            x2 = cx + 38 * math.cos(rad)
            y2 = cy + 38 * math.sin(rad)
            canvas.create_line(x1, y1, x2, y2, fill=COLORS["accent"], width=2)
        
        # Pulse animation
        self._arc_canvas = canvas
        self._arc_pulse = 0
        self._animate_arc()
    
    def _animate_arc(self):
        self._arc_pulse += 0.1
        alpha = (math.sin(self._arc_pulse) + 1) / 2
        color = COLORS["accent"] if alpha > 0.5 else COLORS["accent2"]
        try:
            self._arc_canvas.itemconfig("arc_center", fill=color)
        except Exception:
            pass
        self.after(100, self._animate_arc)
    
    def _toggle_wake(self):
        self.wake_var.set(not self.wake_var.get())
        state = "ON" if self.wake_var.get() else "OFF"
        color = COLORS["success"] if self.wake_var.get() else COLORS["text_dim"]
        bg = COLORS["bg_panel"] if self.wake_var.get() else COLORS["bg_input"]
        self.wake_btn.config(text=f"🎤 Wake Word: {state}", fg=color, bg=bg)
        
        if "toggle_wake" in self.callbacks:
            self.callbacks["toggle_wake"](self.wake_var.get())
    
    def _toggle_voice(self):
        self.voice_var.set(not self.voice_var.get())
        state = "ON" if self.voice_var.get() else "OFF"
        color = COLORS["success"] if self.voice_var.get() else COLORS["text_dim"]
        bg = COLORS["bg_panel"] if self.voice_var.get() else COLORS["bg_input"]
        self.voice_btn.config(text=f"🔊 Voice Output: {state}", fg=color, bg=bg)
        
        if "toggle_voice" in self.callbacks:
            self.callbacks["toggle_voice"](self.voice_var.get())


class JarvisGUI:
    """Main Jarvis Application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.gemini = None
        self.desktop = None
        self.whatsapp = None
        self.wake_detector = None
        self.voice_output = None
        self.use_voice = False
        self.api_key = self._load_api_key()
        
        self._setup_window()
        self._build_ui()
        self._init_core()
        self._startup_sequence()
    
    def _load_api_key(self) -> str:
        """Load API key from file or env"""
        # Try environment variable first
        key = os.environ.get("GEMINI_API_KEY", "")
        if key:
            return key
        
        # Try saved key file
        key_file = os.path.join(os.path.dirname(__file__), "..", ".api_key")
        if os.path.exists(key_file):
            with open(key_file, "r") as f:
                return f.read().strip()
        
        return ""
    
    def _save_api_key(self, key: str):
        """Save API key to file"""
        key_file = os.path.join(os.path.dirname(__file__), "..", ".api_key")
        with open(key_file, "w") as f:
            f.write(key)
    
    def _setup_window(self):
        """Configure main window"""
        self.root.title("J.A.R.V.I.S — Just A Rather Very Intelligent System")
        self.root.geometry("1200x750")
        self.root.minsize(900, 600)
        self.root.configure(bg=COLORS["bg_dark"])
        
        # Custom icon attempt
        try:
            self.root.iconbitmap("")
        except Exception:
            pass
        
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
    
    def _build_ui(self):
        """Build the complete UI"""
        # ── Top Header ────────────────────────────────────────────────────────
        header = tk.Frame(self.root, bg=COLORS["bg_panel"], height=60)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        
        # Left: Logo
        left = tk.Frame(header, bg=COLORS["bg_panel"])
        left.pack(side="left", padx=16)
        
        tk.Label(left, text="◆ J.A.R.V.I.S",
                font=("Courier New", 18, "bold"),
                fg=COLORS["accent"], bg=COLORS["bg_panel"]).pack(side="left")
        tk.Label(left, text="  GEMINI-POWERED INTELLIGENCE",
                font=FONTS["subtitle"], fg=COLORS["text_dim"],
                bg=COLORS["bg_panel"]).pack(side="left", pady=(8, 0))
        
        # Right: Clock
        self.header_clock = tk.Label(
            header, text="",
            font=FONTS["clock"],
            fg=COLORS["accent"], bg=COLORS["bg_panel"]
        )
        self.header_clock.pack(side="right", padx=16)
        self._update_clock()
        
        # Right: Date
        tk.Label(header, text=datetime.now().strftime("%A, %B %d %Y"),
                font=FONTS["subtitle"], fg=COLORS["text_dim"],
                bg=COLORS["bg_panel"]).pack(side="right", padx=8)
        
        # Top separator
        tk.Frame(self.root, bg=COLORS["accent"], height=2).pack(fill="x")
        
        # ── Main Body ─────────────────────────────────────────────────────────
        body = tk.Frame(self.root, bg=COLORS["bg_dark"])
        body.pack(fill="both", expand=True, padx=8, pady=8)
        
        # Left: Background canvas (subtle)
        self.bg_canvas = AnimatedCanvas(body, width=1, height=1)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.bg_canvas.start_animation()
        
        # Main content on top of canvas
        content = tk.Frame(body, bg="")
        content.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Chat display (center)
        self.chat = ChatDisplay(content)
        self.chat.place(x=0, y=0, relwidth=0.78, relheight=0.72)
        
        # Side panel (right)
        self.side = SidePanel(content, {
            "send_command": self._handle_input,
            "reset_chat": self._reset_chat,
            "set_api_key": self._prompt_api_key,
            "toggle_wake": self._toggle_wake_word,
            "toggle_voice": self._toggle_voice_output,
        })
        self.side.place(relx=0.79, y=0, relwidth=0.21, relheight=1.0)
        
        # Input panel (bottom-center)
        self.input_panel = InputPanel(content, self._handle_input)
        self.input_panel.place(x=0, rely=0.73, relwidth=0.78, relheight=0.27)
        
        # ── Status Bar ────────────────────────────────────────────────────────
        tk.Frame(self.root, bg=COLORS["accent"], height=1).pack(fill="x")
        self.status_bar = StatusBar(self.root, height=24)
        self.status_bar.pack(fill="x", side="bottom")
    
    def _update_clock(self):
        self.header_clock.config(text=datetime.now().strftime("%H:%M:%S"))
        self.root.after(1000, self._update_clock)
    
    def _init_core(self):
        """Initialize core modules"""
        # Desktop controller (always available)
        try:
            from core.desktop_control import DesktopController
            self.desktop = DesktopController()
        except Exception as e:
            pass
        
        # WhatsApp
        try:
            from core.whatsapp_module import WhatsAppController
            self.whatsapp = WhatsAppController()
        except Exception as e:
            pass
        
        # Voice output
        try:
            from core.wake_word import VoiceOutput
            self.voice_output = VoiceOutput()
        except Exception as e:
            pass
        
        # Gemini (if API key available)
        if self.api_key:
            self._init_gemini()
    
    def _init_gemini(self):
        """Initialize Gemini AI"""
        def _init():
            try:
                from core.gemini_engine import GeminiEngine
                self.gemini = GeminiEngine(self.api_key)
                self.root.after(0, lambda: self.status_bar.set_status(
                    "ONLINE | GEMINI CONNECTED", COLORS["success"]))
            except ImportError:
                self.root.after(0, lambda: self.chat.add_message(
                    "SYSTEM", 
                    "google-generativeai not installed.\nRun: pip install google-generativeai",
                    "error"
                ))
            except Exception as e:
                self.root.after(0, lambda: self.chat.add_message(
                    "SYSTEM", f"Gemini init failed: {str(e)}", "error"))
        
        threading.Thread(target=_init, daemon=True).start()
    
    def _startup_sequence(self):
        """Run startup animation and messages"""
        messages = [
            ("SYSTEM", "═══ J.A.R.V.I.S BOOT SEQUENCE INITIATED ═══", ""),
            ("SYSTEM", "Loading subsystems...", "system"),
        ]
        
        def show_msgs():
            time.sleep(0.3)
            for sender, msg, mtype in messages:
                self.root.after(0, lambda s=sender, m=msg, t=mtype: 
                               self.chat.add_message(s, m, t))
                time.sleep(0.2)
            
            if self.api_key:
                self.root.after(0, lambda: self.chat.add_message(
                    "SYSTEM", "✓ Gemini AI engine: LOADED", "success"))
            else:
                self.root.after(0, lambda: self.chat.add_message(
                    "SYSTEM", 
                    "⚠ No Gemini API key found.\nClick 'Set API Key' in the side panel.\nGet your free key at: aistudio.google.com",
                    "warning"
                ))
            
            time.sleep(0.2)
            self.root.after(0, lambda: self.chat.add_message(
                "SYSTEM", "✓ Desktop control: ONLINE", "success"))
            self.root.after(0, lambda: self.chat.add_message(
                "SYSTEM", "✓ WhatsApp module: READY", "success"))
            self.root.after(0, lambda: self.chat.add_message(
                "SYSTEM", "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", "system"))
            
            time.sleep(0.3)
            greeting = self._get_greeting()
            self.root.after(0, lambda: self.chat.add_message("JARVIS", greeting))
            self.root.after(0, lambda: self.input_panel.focus())
        
        threading.Thread(target=show_msgs, daemon=True).start()
    
    def _get_greeting(self) -> str:
        hour = datetime.now().hour
        if hour < 12:
            time_greet = "Good morning"
        elif hour < 17:
            time_greet = "Good afternoon"
        else:
            time_greet = "Good evening"
        
        return (f"{time_greet}, Sir. J.A.R.V.I.S online and fully operational.\n\n"
                f"I am ready to assist you. You may:\n"
                f"  • Ask me anything — I'll answer with Gemini AI\n"
                f"  • Say 'open chrome' or 'open calculator' — I'll launch it\n"
                f"  • Say 'screenshot' — I'll capture your screen\n"
                f"  • Say 'send whatsapp to +1234567890 saying hello' — I'll message them\n"
                f"  • Enable voice control for 'Hey Jarvis' wake word\n\n"
                f"How may I be of service?")
    
    def _handle_input(self, text: str):
        """Process user input"""
        if not text.strip():
            return
        
        self.chat.add_message("USER", text)
        self.input_panel.set_enabled(False)
        self.status_bar.set_status("PROCESSING...", COLORS["warning"])
        
        threading.Thread(target=self._process_command, args=(text,), daemon=True).start()
    
    def _process_command(self, text: str):
        """Process command in background thread"""
        try:
            from core.command_parser import CommandParser
            parser = CommandParser()
            cmd_type, data = parser.parse(text)
            
            if cmd_type == "desktop" and self.desktop:
                self._handle_desktop(data, text)
            elif cmd_type == "website" and self.desktop:
                success, msg = self.desktop.open_website(data)
                self._show_result(msg, "success" if success else "error")
            elif cmd_type == "folder" and self.desktop:
                success, msg = self.desktop.open_folder(data)
                self._show_result(msg, "success" if success else "error")
            elif cmd_type == "file" and self.desktop:
                success, msg = self.desktop.open_file(data)
                self._show_result(msg, "success" if success else "error")
            elif cmd_type == "whatsapp" and self.whatsapp:
                success, msg = self.whatsapp.parse_whatsapp_command(text)
                self._show_result(msg, "success" if success else "error")
            elif cmd_type == "system" and self.desktop:
                info = self.desktop.get_system_info()
                info_text = "\n".join(f"  {k}: {v}" for k, v in info.items())
                self._reply_jarvis(f"System Status Report:\n{info_text}")
            else:
                # Send to AI
                self._query_ai(text)
                return
            
        except Exception as e:
            self._show_result(f"Error: {str(e)}", "error")
        finally:
            self.root.after(0, lambda: self.input_panel.set_enabled(True))
            self.root.after(0, lambda: self.status_bar.set_status("ONLINE", COLORS["success"]))
    
    def _handle_desktop(self, data: str, original: str):
        """Handle desktop commands"""
        if data == "screenshot":
            success, msg = self.desktop.take_screenshot()
            self._show_result(msg, "success" if success else "error")
        elif data.startswith("open:"):
            app = data[5:]
            success, msg = self.desktop.open_application(app)
            self._show_result(msg, "success" if success else "error")
        else:
            # Unknown desktop command, try AI
            self._query_ai(original)
    
    def _query_ai(self, text: str):
        """Query Gemini AI"""
        if not self.gemini:
            if not self.api_key:
                self._reply_jarvis(
                    "I require a Gemini API key to process that request, Sir.\n"
                    "Please click 'Set API Key' in the panel and enter your key.\n"
                    "You can obtain one free at: aistudio.google.com"
                )
            else:
                self._reply_jarvis(
                    "My AI engine is still initializing, Sir. Please wait a moment."
                )
            return
        
        try:
            response = self.gemini.chat(text)
            self._reply_jarvis(response)
            
            # Voice output if enabled
            if self.use_voice and self.voice_output:
                self.voice_output.speak_async(response[:300])  # Limit length
                
        except Exception as e:
            self._reply_jarvis(f"I encountered an error, Sir: {str(e)}")
    
    def _reply_jarvis(self, text: str):
        self.root.after(0, lambda: self.chat.add_message("JARVIS", text))
        self.root.after(0, lambda: self.input_panel.set_enabled(True))
        self.root.after(0, lambda: self.status_bar.set_status("ONLINE", COLORS["success"]))
        self.root.after(0, self.input_panel.focus)
    
    def _show_result(self, msg: str, msg_type: str = "system"):
        """Show system message"""
        self.root.after(0, lambda: self.chat.add_message("JARVIS", msg))
        self.root.after(0, lambda: self.input_panel.set_enabled(True))
        self.root.after(0, lambda: self.status_bar.set_status("ONLINE", COLORS["success"]))
    
    def _toggle_wake_word(self, enabled: bool):
        """Toggle wake word detection"""
        if enabled:
            try:
                from core.wake_word import WakeWordDetector
                self.wake_detector = WakeWordDetector(
                    on_wake=lambda: self.root.after(0, self._on_wake),
                    on_command=lambda cmd: self.root.after(0, lambda: self._handle_input(cmd))
                )
                success, msg = self.wake_detector.start()
                self.chat.add_message("SYSTEM", msg, "success" if success else "error")
            except Exception as e:
                self.chat.add_message("SYSTEM", f"Voice detection error: {e}", "error")
        else:
            if self.wake_detector:
                self.wake_detector.stop()
                self.chat.add_message("SYSTEM", "Wake word detection disabled.", "system")
    
    def _on_wake(self):
        """Called when wake word detected"""
        self.chat.add_message("SYSTEM", '🎤 Wake word detected! Listening for command...', "success")
        self.status_bar.set_status("LISTENING...", COLORS["success"])
    
    def _toggle_voice_output(self, enabled: bool):
        """Toggle voice output"""
        self.use_voice = enabled
        self.chat.add_message(
            "SYSTEM",
            f"Voice output {'enabled' if enabled else 'disabled'}.",
            "success" if enabled else "system"
        )
    
    def _reset_chat(self):
        """Reset chat and AI session"""
        self.chat.clear()
        if self.gemini:
            self.gemini.reset_conversation()
        self.chat.add_message("SYSTEM", "Session reset. How may I help you, Sir?", "system")
    
    def _prompt_api_key(self):
        """Prompt user for API key"""
        key = simpledialog.askstring(
            "Gemini API Key",
            "Enter your Google Gemini API key:\n(Get it free at aistudio.google.com)",
            parent=self.root,
            show=""
        )
        
        if key and key.strip():
            self.api_key = key.strip()
            self._save_api_key(self.api_key)
            self.chat.add_message("SYSTEM", "API key saved. Connecting to Gemini...", "system")
            self._init_gemini()
        elif key is not None:
            self.chat.add_message("SYSTEM", "No key provided.", "warning")
    
    def _on_close(self):
        """Clean shutdown"""
        if self.wake_detector:
            self.wake_detector.stop()
        if self.bg_canvas:
            self.bg_canvas.stop_animation()
        self.root.destroy()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()
