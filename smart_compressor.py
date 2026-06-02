nodes = [
    {"id": "C-01", "type": "CONSTRAINT", "title": "No NSAIDs with Warfarin"},
    {"id": "D-01", "type": "DECISION", "title": "Paracetamol first-line"},
    {"id": "F-01", "type": "FACT", "title": "Patient Rajan takes Warfarin daily"}
]

for node in nodes:

    if node["type"] == "FACT":
        node["title"] = node["title"][:20] + "..."

for node in nodes:
    print(node)