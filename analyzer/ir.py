class LoopIR:
    def __init__(self):

        self.file = ""
        self.line = 0

        self.depth = 0

        self.array_accesses = 0
        self.float_ops = 0
        self.branches = 0
        self.function_calls = 0
        self.reductions = 0
        self.transcendentals = 0

        self.score = 0