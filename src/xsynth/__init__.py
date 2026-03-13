"""
XSynth - A preprocessor for Python that adds data modeling and structured programming.

XSynth transforms .xpy (XSynth Python) files into standard .py files, providing:
- Data modeling with #$ dict declarations
- Structured action/class generation with #$ action declarations
- Template substitution for generating repetitive code patterns
- SQLite database tracking of modules, classes, and dependencies

XSynth has two modes:
1. Stand-alone mode: Processes files with minimal dependencies
2. QuickDev mode: Full integration with the QuickDev framework
"""

__version__ = "0.4.0"

from xsynth.xsynth import XSynth

__all__ = ['XSynth']
