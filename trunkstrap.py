# -*- coding: utf-8 -*-
"""Trunkstrap — open-source companion launcher & settings manager for Sober.
Entry point. Architecture: core/ (logic) · ui/ (GTK4) · theme/ (palette+CSS)."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.window import TrunkStrapApp

if __name__ == "__main__":
    app = TrunkStrapApp()
    app.run(sys.argv)
