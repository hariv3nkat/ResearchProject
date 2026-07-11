import requests
import os
import re

TOKEN = input('Paste your Earthdata token: ').strip()
headers = {'Authorization': f'Bearer {TOKEN}'}

BASE = 'https://ladsweb.modaps.eosdis.nasa.gov/archive/allData/61/MOD08_M3'

DAYS = {
    '2023': ['001', '032', '060', '091', '121', '152', '182', '213', '244', '274', '305', '335'],
    '2024': ['001', '032', '061', '092', '122', '153', '183', '214', '245', '275', '306', '336']
}

os.makedirs('./data/shared/mod08', exist_ok=True)

urls = []
print("Finding files...")
for year, daylist in DAYS.items():
    for day in daylist:
        url = f'{BASE}/{year}/{day}/'
        r = requests.get(url, headers=headers)
        matches = re.findall(r'MOD08_M3\.A\d+\.\d+\.\d+\.hdf(?!")', r.text)
        matches = list(set(matches))
        matches = [m for m in matches if not m.endswith('.xml')]
        if matches:
            fname = matches[0]
            full_url = f'{BASE}/{year}/{day}/{fname}'
            urls.append((fname, full_url))
            print(f'  {year}/{day}: {fname}')

print(f'\nTotal files to download: {len(urls)}')


for fname, url in urls:
    output_path = f'./data/shared/mod08/{fname}'
    if os.path.exists(output_path):
        print(f'  Already exists, skipping: {fname}')
        continue
    print(f'  Downloading: {fname}')
    r = requests.get(url, headers=headers, stream=True)
    if r.status_code == 200:
        with open(output_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f'  Done: {fname}')
    else:
        print(f'  FAILED ({r.status_code}): {fname}')

print(f'\nDONE! Total files: {len(os.listdir("./data/shared/mod08"))}')
