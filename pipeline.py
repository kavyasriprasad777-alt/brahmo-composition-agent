from data.nodes import nodes


def build_context():

    # SCORING
    for node in nodes:

        if node["type"] == "CONSTRAINT":
            node["score"] = 10

        elif node["type"] == "DECISION":
            node["score"] = 8

        elif node["type"] == "FACT":
            node["score"] = 5

    # SORTING
    nodes.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # PRUNING
    kept_nodes = nodes[:4]

    # COMPRESSION
    for node in kept_nodes:

        if node["type"] == "FACT":

            if len(node["title"]) > 30:
                node["title"] = node["title"][:30] + "..."

    # BUILD CONTEXT
    context = ""

    for node in kept_nodes:
        context += f"[{node['type']}] {node['title']}\n"

    return context