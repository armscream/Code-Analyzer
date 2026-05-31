from analyzer.ast_utils import walk
from analyzer.ast_utils import node_text
from analyzer.findings import Finding


IGNORED = {
    "main",
    "init",
    "update",
    "draw",
    "render",
}


class ProcSymbol:
    def __init__(self, name, file, line):
        self.name = name
        self.file = file
        self.line = line
        self.refs = 0



def run(ctx):
    findings = []

    proc_defs = {}

    for file in ctx.files:

        tree, source = ctx.parse(file)

        for node in walk(tree.root_node):

            if node.type == "procedure_declaration":

                name_node = node.child_by_field_name("name")

                if not name_node:
                    continue

                name = node_text(name_node, source)

                if name in IGNORED:
                    continue

                proc_defs[name] = ProcSymbol(
                    name,
                    file,
                    node.start_point[0] + 1,
                )

    for file in ctx.files:

        tree, source = ctx.parse(file)

        for node in walk(tree.root_node):

            if node.type == "call_expression":

                func = node.child_by_field_name("function")

                if not func:
                    continue

                name = node_text(func, source)

                if name in proc_defs:
                    proc_defs[name].refs += 1

    for proc in proc_defs.values():

        if proc.refs == 0:
            findings.append(
                Finding(
                    category="Unused Symbol",
                    severity="LOW",
                    file=proc.file,
                    line=proc.line,
                    title=f"Unused procedure '{proc.name}'",
                    recommendations=[
                        "Remove dead procedure.",
                        "Mark as exported if externally referenced.",
                    ],
                )
            )

    return findings