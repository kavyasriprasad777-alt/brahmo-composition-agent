from data.nodes import nodes

context = ""

for node in nodes:
    context += f"[{node['type']}] {node['title']}\n"

print(context)