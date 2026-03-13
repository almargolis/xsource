# XSynth Skill Reference

XSynth is a preprocessor that transforms `.xpy` (XSynth Python) files into standard `.py` files. It provides code generation from high-level declarations.

## Running XSynth

```bash
# Process .xpy files in a directory
xsynth /path/to/project

# Or run directly
python -m xsynth.xsynth /path/to/project
```

## XSynth Modes

1. **Stand-alone mode**: Processes files with minimal dependencies (used during bootstrapping)
2. **QuickDev mode**: Full integration with the QuickDev framework

## .xpy File Syntax

XSynth source files use `#$` directives for code generation:

### Data modeling with `#$ dict`

```python
#$ dict ClassName
#$   field_name    type    default
#$ enddict
```

Generates Python class with typed attributes, constructors, and serialization.

### Action declarations with `#$ action`

```python
#$ action ActionName
#$   step description
#$ endaction
```

Generates structured execution patterns.

### Template substitution

XSynth uses dictionary-driven substitution to generate repetitive code patterns from templates.

## Architecture

- `xsynth.py` - CLI entry point and main preprocessor logic
- `xsource.py` - Source file processing classes (reads .xpy, writes .py)
- `xsynth.db` - SQLite database tracking modules, classes, and dependencies during synthesis

## Dependencies

- `qdbase` - Foundation package (exenv, cliargs, qdsqlite, pdict)
- `qdextra` - For simplelex (lexical scanner used by xsource)

## .xpy Files and Repositories

The `.xpy` source files live with the packages they generate (in quickdev, qdextra, etc.). XSynth is the tool that processes them. Projects with `.xpy` files install xsource as a dev dependency.

## Repository Structure

```
xsource/
├── src/xsynth/
│   ├── __init__.py
│   ├── xsynth.py      # CLI main entry point
│   └── xsource.py     # Source file processing
├── xsynth_tests/
├── setup.py
└── README.md
```
