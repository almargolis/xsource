"""
Setup script for xsynth package.

XSynth is a preprocessor that transforms .xpy files into Python .py files,
adding data modeling and structured programming features.
"""

from setuptools import setup

setup(
    name="xsynth",
    version="0.4.0",
    author="Albert Margolis",
    author_email="almargolis@gmail.com",
    description="A preprocessor for Python adding data modeling and structured programming",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/almargolis/xsource",
    package_dir={'': 'src'},
    packages=['xsynth'],
    install_requires=[
        "qdbase>=0.2.0",
        "qdextra>=0.1.0",
    ],
    entry_points={
        "console_scripts": [
            "xsynth=xsynth.xsynth:main",
        ],
    },
    python_requires=">=3.9",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Code Generators",
        "Topic :: Software Development :: Pre-processors",
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    keywords="preprocessor metaprogramming code-generation data-modeling",
)
