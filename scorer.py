from data.nodes import nodes

for node in nodes:

    if node["type"] == "CONSTRAINT":
        node["score"] = 10

    elif node["type"] == "DECISION":
        node["score"] = 8

    elif node["type"] == "FACT":
        node["score"] = 5


for node in nodes:
    print(node)