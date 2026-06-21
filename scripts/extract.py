import xml.etree.ElementTree as ET
import json

tree = ET.parse("dataset/CTIDataset_2016_ReportEvent.xml")
root = tree.getroot()

results = []

for event in root.findall("Event")[:10]:

    event_data = {
        "id": event.findtext("id"),
        "date": event.findtext("date"),
        "info": event.findtext("info"),
        "attributes": []
    }

    for attr in event.findall("Attribute"):

        for item in attr.findall("item"):

            event_data["attributes"].append({
                "category": item.findtext("category"),
                "type": item.findtext("type"),
                "value": item.findtext("value")
            })

    results.append(event_data)

with open("output/Extracted_data_1.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("JSON file created successfully!")