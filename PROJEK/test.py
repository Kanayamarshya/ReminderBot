import time, requests
from datetime import datetime

webhook = "https://discord.com/api/webhooks/1465137859458633753/4crxdocn3PX9pDYSmZPlDYl6M24_ORG1YULtEYiC2EskELjwraZLd3EZzakp4wMoAzwi"
foto = "eve1.jpg" 


def reminder_event():
    event = input("Nama event: ")
    notes = input("Notes: ")
    link = input("Link (boleh dikosongkan): ")
    tanggal = input("Tanggal (YYYY-MM-DD): ")
    jam = input("Jam (HH:MM): ")

    waktu = datetime.strptime(f"{tanggal} {jam}", "%Y-%m-%d %H:%M")
    print("Reminder aktif...")

    while True:
        if datetime.now() >= waktu:
            pesan = (
                f" event: {event}\n"
                f" 📝notes: {notes}\n"
                f" 📅date: {tanggal}\n"
            )

            if link:
                pesan += f" Link: {link}\n"

            with open(foto, "rb") as img:
                requests.post(
                    webhook,
                    files={"file": img},
                    data={"content": pesan}
                )
            break

        time.sleep(30)

reminder_event()
