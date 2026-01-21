import sqlite3
import random

conn = sqlite3.connect("./data/data.db")
cursor = conn.cursor()

laptop_gpt = [
    "My laptop is running very slow after the recent update",
    "Laptop battery draining quickly",
    "Windows is not booting properly",
    "Laptop overheating during normal usage",
    "Touchpad not responding sometimes",
    "WiFi keeps disconnecting on my laptop",
    "Laptop fan making loud noise",
    "Screen brightness not adjustable",
    "Bluetooth not working on laptop",
    "Laptop freezes while opening applications"
]

laptop_agent = [
    "Laptop screen is cracked",
    "Laptop not turning on at all",
    "Keyboard keys are physically damaged",
    "Laptop fell down and stopped working",
    "Motherboard failure in laptop",
    "Laptop charging port is broken",
    "Laptop display flickering due to hardware issue",
    "Hard disk making clicking noise",
    "Laptop battery swollen",
    "Water spilled on laptop"
]

mobile_gpt = [
    "Mobile phone heating during charging",
    "Battery draining fast on my phone",
    "Apps crashing frequently on mobile",
    "Phone is lagging after software update",
    "Mobile network issue indoors",
    "Phone not receiving notifications",
    "Mobile storage full warning",
    "Phone restarting automatically",
    "Camera app not opening",
    "Bluetooth not connecting on phone"
]

mobile_agent = [
    "Mobile screen is broken",
    "Phone not turning on after fall",
    "Charging port damaged",
    "Mobile phone fell into water",
    "Touch screen not responding",
    "Battery physically damaged",
    "Phone speaker not working due to damage",
    "Mobile camera lens broken",
    "Phone bent after pressure",
    "SIM slot broken"
]

all_data = []

for sentence in laptop_gpt:
    all_data.append((sentence, 1))

for sentence in mobile_gpt:
    all_data.append((sentence, 1))

for sentence in laptop_agent:
    all_data.append((sentence, 0))

for sentence in mobile_agent:
    all_data.append((sentence, 0))

random.shuffle(all_data)

cursor.executemany(
    "INSERT INTO BERT (PROBLEM, SOLVABLE) VALUES (?, ?)",
    all_data
)

conn.commit()
conn.close()

print("Inserted", len(all_data), "records into BERT table")