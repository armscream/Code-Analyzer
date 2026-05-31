import os
import sys

from analyzer.parser import parse_file


class AnalyzerContext:
    def __init__(self):

        if len(sys.argv) > 1:
            self.root = os.path.abspath(sys.argv[1])
        else:
            self.root = os.getcwd()

        self.files = self._collect_odin_files()

        self.parse_cache = {}

    def _collect_odin_files(self):
        odin_files = []

        ignored = {
            ".git",
            "vendor",
            "build",
            "bin",
            "third_party",
            "external",
            "Engine/Libs",
        }

        for dirpath, dirnames, filenames in os.walk(self.root):

            normalized = dirpath.replace("\\", "/")

            skip = False

            for item in ignored:
                if item.replace("\\", "/") in normalized:
                    skip = True
                    break

            if skip:
                continue

            for f in filenames:
                if f.endswith(".odin"):
                    odin_files.append(
                        os.path.join(dirpath, f)
                    )

        return odin_files

    def parse(self, path):
        if path not in self.parse_cache:
            self.parse_cache[path] = parse_file(path)

        return self.parse_cache[path]