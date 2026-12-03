"""Hugging Face Space entrypoint for the Course Finder Agent Gradio UI."""

import os
import sys

# Add the ui module to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from ui.app import main

if __name__ == "__main__":
    main()