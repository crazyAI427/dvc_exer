import json

with open("dataset_diff.json", encoding="utf-8-sig") as f:
    diff = json.load(f)

added = diff.get("added", [])
modified = diff.get("modified", [])
deleted = diff.get("deleted", [])

print("Added:", added)
print("Modified:", modified)
print("Deleted:", deleted)