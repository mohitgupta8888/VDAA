
import os
import requests

API_URL = "https://online.maavaishnodevi.org/api/v1/eAccommodation/accomSummary"

TARGET_DATE = "2027-02-20"

PAYLOAD = {
    "locationId": "3",
    "accomTypeId": "1"
}

def check_availability():
    session = requests.Session()

    session.headers.update({
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Origin": "https://online.maavaishnodevi.org",
        "Referer": "https://online.maavaishnodevi.org/"
    })

    response = session.post(
        API_URL,
        json=PAYLOAD,
        timeout=30
    )
    response.raise_for_status()

    data = response.json()
    available_dates = data.get("availableDatesList", [])

    print("Available dates:", available_dates)

    if TARGET_DATE in available_dates:
        print("TARGET DATE AVAILABLE!")

        requests.post(
            f"https://ntfy.sh/{os.environ['NTFY_TOPIC']}",
            data=f"Accommodation available for {TARGET_DATE}!",
            headers={
                "Title": "Vaishno Devi Accommodation Alert",
                "Priority": "urgent"
            },
            timeout=20
        ).raise_for_status()

        print("Notification sent!")
    else:
        print("Not available yet.")


if __name__ == "__main__":
    check_availability()
