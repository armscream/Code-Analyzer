
PROJECT_ROOT = "C:/Users/czvan/Syncthing/Programming/Odin/Ymir-Engine"
RESULTS_PATH = f"{PROJECT_ROOT}/tools/analyzer_results.txt"

# =========================================================
# Configuration
# =========================================================

ANALYZER_CONFIG = {
    "ignored_paths": [
        ".git",
        "vendor",
        "bin",
        "build",
        "Engine/Libs",
        "third_party",
        "external",
        "examples",
    ],

    "suppress_result_paths": [
        "vendor",
        "third_party",
        "external",
        "tests",
        "Engine/Libs",
        "examples",
    ],

    "ignore_files": [
        "generated.odin",
        "bindings.odin",
        "ymir_inputs.odin",
    ],
}

IGNORED_PROC_NAMES = {
    "main",
    "init",
    "update",
    "draw",
    "render",
    "tick",
    "frame",
}
