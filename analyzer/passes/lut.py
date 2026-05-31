from analyzer.findings import Finding


TRANSCENDENTALS = [
    "sin",
    "cos",
    "tan",
    "sqrt",
    "pow",
    "exp",
    "log",
]



def run(ctx):
    findings = []

    for file in ctx.files:

        with open(file, "r", encoding="utf-8", errors="ignore") as f:
            code = f.read()

        hits = 0

        for item in TRANSCENDENTALS:
            hits += code.count(item)

        if hits < 20:
            continue

        findings.append(
            Finding(
                category="LUT",
                severity="MEDIUM",
                file=file,
                line=1,
                title="Heavy transcendental math usage detected.",
                recommendations=[
                    "Consider lookup tables.",
                    "Consider polynomial approximations.",
                    "Consider SIMD transcendental approximations.",
                ],
                score=hits,
            )
        )

    return findings