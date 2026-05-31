from analyzer.ast_utils import walk
from analyzer.findings import Finding
from analyzer.ir import LoopIR



def run(ctx):
    findings = []

    for file in ctx.files:

        tree, source = ctx.parse(file)

        for node in walk(tree.root_node):

            if node.type != "for_statement":
                continue

            loop = LoopIR()

            loop.file = file
            loop.line = node.start_point[0] + 1

            body = source[
                node.start_byte:node.end_byte
            ].decode("utf-8", errors="ignore")

            loop.array_accesses = body.count("[")
            loop.branches = body.count("if ")
            loop.function_calls = body.count("(")

            loop.float_ops = (
                body.count("+") +
                body.count("-") +
                body.count("*") +
                body.count("/")
            )

            loop.transcendentals = sum([
                body.count("sin"),
                body.count("cos"),
                body.count("sqrt"),
                body.count("pow"),
            ])

            loop.score = (
                loop.array_accesses * 5 +
                loop.float_ops * 3 +
                loop.transcendentals * 8 -
                loop.branches * 5
            )

            if loop.score < 40:
                continue

            findings.append(
                Finding(
                    category="Hot Loop",
                    severity="HIGH",
                    file=file,
                    line=loop.line,
                    title="High-cost loop detected.",
                    details=(
                        f"Array Accesses={loop.array_accesses}, "
                        f"Float Ops={loop.float_ops}, "
                        f"Branches={loop.branches}"
                    ),
                    score=loop.score,
                    recommendations=[
                        "Consider SIMD vectorization.",
                        "Consider branchless transforms.",
                        "Consider SoA layout.",
                        "Reduce function calls in loop body.",
                    ],
                )
            )

    return findings