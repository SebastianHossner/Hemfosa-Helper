import requests
import json

url_hfs_odp = "https://journeyplanner.integration.sl.se/v2/trips?language=sv&type_origin=any&name_origin=9091001000009725&type_destination=any&name_destination=9091001000009117&calc_number_of_trips=1"

def A_To_B(url):
    resp = requests.get(url)
    with open("hfs-odp.txt", "w") as file:
        json.dump(resp.json(), file, indent=4, ensure_ascii=False)
    
    jsonObj = resp.json()
    return int(jsonObj["journeys"][0]["tripRtDuration"])/60


print(A_To_B(url_hfs_odp))
