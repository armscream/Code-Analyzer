import os
from tree_sitter import Language, Parser

# Dynamically resolve the DLL path for tree-sitter-odin
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DLL_PATH = os.path.normpath(os.path.join(
    BASE_DIR,
    '..',
    'tree-sitter-odin',
    'build',
    'odin.dll'
))

ODIN_LANGUAGE = Language(DLL_PATH, "odin")
parser = Parser()
parser.set_language(ODIN_LANGUAGE)


def parse_file(path):
    with open(path, "rb") as f:
        source = f.read()

    tree = parser.parse(source)

    return tree, source