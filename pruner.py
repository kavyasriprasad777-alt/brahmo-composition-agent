from data.nodes import nodes

nodes[0]["score"] = 10
nodes[1]["score"] = 8
nodes[2]["score"] = 5

nodes.sort(key=lambda x: x["score"], reverse=True)

kept_nodes = nodes[:2]

for node in kept_nodes:
    print(node)