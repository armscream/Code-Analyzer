from analyzer.ast_utils import walk
from analyzer.findings import Finding



def run(ctx):
    findings = []

    for file in ctx.files:

        tree, source = ctx.parse(file)

        for node in walk(tree.root_node):

            if node.type != "for_statement":
                continue

            body = source[
                node.start_byte:node.end_byte
            ].decode("utf-8", errors="ignore")

            indexed = body.count("[")
            arithmetic = (
                body.count("+") +
                body.count("*")
            )

            if indexed < 8:
                continue

            if arithmetic < 8:
                continue

            findings.append(
                Finding(
                    category="SIMD",
                    severity="HIGH",
                    file=file,
                    line=node.start_point[0] + 1,
                    title="Loop appears vectorizable.",
                    recommendations=[
                        "Consider AVX2/SSE vectorization.",
                        "Use packed contiguous arrays.",
                        "Convert AoS to SoA.",
                    ],
                    score=indexed + arithmetic,
                )
            )

    return findings