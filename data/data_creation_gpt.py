import sqlite3

conn = sqlite3.connect('./data/data.db')
curr = conn.cursor()

gpt_support_data = [
    # Laptop GPT
    ("My laptop is running very slow after the recent update",
     "Restart the laptop, check Task Manager for high CPU or RAM usage, uninstall unnecessary startup apps, update drivers, and free up disk space."),

    ("Laptop battery draining quickly",
     "Reduce screen brightness, close background apps, disable Bluetooth and WiFi when not needed, and adjust power settings."),

    ("Windows is not booting properly",
     "Boot into Safe Mode, run Startup Repair, uninstall recent updates or drivers, and use System Restore if available."),

    ("Laptop overheating during normal usage",
     "Close heavy applications, clean air vents, ensure proper airflow, update drivers, and use a cooling pad if needed."),

    ("Touchpad not responding sometimes",
     "Enable touchpad from settings, update touchpad drivers, check function keys, and restart the system."),

    ("WiFi keeps disconnecting on my laptop",
     "Update network drivers, reset network settings, disable power saving for WiFi adapter, and restart the router."),

    ("Laptop fan making loud noise",
     "Close high-usage applications, clean vents, scan for malware, and ensure proper ventilation."),

    ("Screen brightness not adjustable",
     "Update display drivers, disable adaptive brightness, and check power settings."),

    ("Bluetooth not working on laptop",
     "Restart Bluetooth service, update drivers, remove paired devices, and re-pair them."),

    ("Laptop freezes while opening applications",
     "Check RAM usage, disable startup apps, scan for malware, and update the operating system."),

    # Mobile GPT
    ("Mobile phone heating during charging",
     "Avoid using the phone while charging, remove the case, use an original charger, and close background apps."),

    ("Battery draining fast on my phone",
     "Lower screen brightness, restrict background apps, disable GPS and Bluetooth, and check battery usage settings."),

    ("Apps crashing frequently on mobile",
     "Clear app cache, update apps, restart the phone, and ensure sufficient storage."),

    ("Phone is lagging after software update",
     "Restart the phone, clear cache, remove unused apps, and install the latest updates."),

    ("Mobile network issue indoors",
     "Switch network mode, enable WiFi calling, reset network settings, or move to a better signal area."),

    ("Phone not receiving notifications",
     "Disable battery optimization for apps, allow background data, and check notification permissions."),

    ("Mobile storage full warning",
     "Delete unused apps, clear cache, move files to cloud storage, and remove duplicates."),

    ("Phone restarting automatically",
     "Check for overheating, uninstall recent apps, update OS, and scan for malware."),

    ("Camera app not opening",
     "Clear camera cache, allow permissions, restart the phone, and update the camera app."),

    ("Bluetooth not connecting on phone",
     "Turn Bluetooth off and on, forget paired devices, restart the phone, and update OS.")
]

curr.executemany("""
    INSERT INTO GPT (PROBLEM, SOLUTION) VALUES (?, ?);
""", gpt_support_data)

conn.commit()
conn.close()