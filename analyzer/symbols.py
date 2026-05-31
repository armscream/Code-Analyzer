class Symbol:
    def __init__(
        self,
        name,
        kind,
        scope,
        file,
        line,
    ):

        self.name = name
        self.kind = kind
        self.scope = scope
        self.file = file
        self.line = line

        self.references = 0


class ScopeStack:
    def __init__(self):
        self.stack = ["global"]

    def push(self, name):
        self.stack.append(name)

    def pop(self):
        if len(self.stack) > 1:
            self.stack.pop()

    def current(self):
        return "::".join(self.stack)