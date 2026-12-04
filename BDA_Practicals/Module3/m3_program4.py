import json

telemetry=[
{"device":"D1","temperature":28.5,"vibration":1.2},
{"device":"D1","temperature":31.2,"vibration":2.8},
{"device":"D2","temperature":29.8,"vibration":1.9}
]

with open("Telemetry.json","w") as f:
    json.dump(telemetry,f,indent=2)

temps=[x["temperature"] for x in telemetry]
vibs=[x["vibration"] for x in telemetry]

print("Maximum temperature:",max(temps),"°C")
print("Average temperature:",round(sum(temps)/len(temps),2),"°C")
print("Maximum vibration:",max(vibs))

print("\nTelemetry analytics completed successfully.")
