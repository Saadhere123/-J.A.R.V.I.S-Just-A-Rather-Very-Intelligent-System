#!/usr/bin/env python3
"""
JARVIS - Just A Rather Very Intelligent System
Powered by Google Gemini AI
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def main():
    """Main entry point"""
    print("""
    ╔══════════════════════════════════════════╗
    ║     J.A.R.V.I.S  INITIALIZING...        ║
    ║  Just A Rather Very Intelligent System   ║
    ╚══════════════════════════════════════════╝
    """)
    
    # Check dependencies
    try:
        import tkinter
    except ImportError:
        print("[ERROR] tkinter not found. Install it with: sudo apt-get install python3-tk")
        sys.exit(1)

    # Launch GUI
    from gui.main_window import JarvisGUI
    app = JarvisGUI()
    app.run()

if __name__ == "__main__":
    main()
