"""Настройки Sphinx."""

import os
import sys

sys.path.insert(0, os.path.abspath(".."))

project = "Dopamine New Year"
author = "Titova Kamila, Gladkova Nadezhda"
language = "ru"
extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon"]
exclude_patterns = ["_build"]
