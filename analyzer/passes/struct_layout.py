from analyzer.ast_utils import walk
from analyzer.ast_utils import node_text
from analyzer.findings import Finding
from analyzer.typesys import TYPE_INFO



def align_to(offset, alignment):
    return (offset + alignment - 1) & ~(alignment - 1)



def run(ctx):
    findings = []

    for file in ctx.files:

        tree, source = ctx.parse(file)

        for node in walk(tree.root_node):

            if node.type != "struct_declaration":
                continue

            size = 0
            waste = 0

            fields = []

            for child in node.children:

                if child.type != "field_declaration":
                    continue

                type_node = child.child_by_field_name("type")

                if not type_node:
                    continue

                type_name = node_text(type_node, source)

                if type_name not in TYPE_INFO:
                    continue

                field_size, alignment = TYPE_INFO[type_name]

                aligned = align_to(size, alignment)

                waste += aligned - size

                size = aligned
                size += field_size

                fields.append(type_name)

            if waste < 8:
                continue

            findings.append(
                Finding(
                    category="Struct Layout",
                    severity="MEDIUM",
                    file=file,
                    line=node.start_point[0] + 1,
                    title="Struct has significant padding waste.",
                    details=f"Estimated padding waste: {waste} bytes",
                    recommendations=[
                        "Reorder fields by alignment.",
                        "Group bools together.",
                        "Place f64 fields first.",
                    ],
                    score=waste,
                )
            )

    return findings