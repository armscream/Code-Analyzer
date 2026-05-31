def walk(node):
    yield node

    for child in node.children:
        yield from walk(child)



def node_text(node, source):
    return source[
        node.start_byte:node.end_byte
    ].decode("utf-8", errors="ignore")