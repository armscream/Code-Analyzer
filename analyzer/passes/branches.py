from analyzer.findings import Finding



def run(ctx):
    findings = []

    for file in ctx.files:

        with open(file, "r", encoding="utf-8", errors="ignore") as f:
            code = f.read()

        branches = code.count("if ")
        loops = code.count("for ")

        if loops == 0:
            continue

        density = branches / loops

        if density < 3:
            continue

        findings.append(
            Finding(
                category="Branch Density",
                severity="MEDIUM",
                file=file,
                line=1,
                title="High branch density detected.",
                recommendations=[
                    "Hoist invariant branches.",
                    "Use branchless masks/selects.",
                    "Consider LUT replacements.",
                ],
                score=int(density * 10),
            )
        )

    return findings