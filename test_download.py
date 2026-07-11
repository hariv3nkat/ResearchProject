import requests

USERNAME = 'hariv3nkat'
PASSWORD = input('Enter Earthdata password: ').strip()

url = 'https://ladsweb.modaps.eosdis.nasa.gov/archive/allData/61/MOD08_M3/2023/001/MOD08_M3.A2023001.061.2023033165301.hdf'

session = requests.Session()
session.auth = (USERNAME, PASSWORD)

print("Sending request...")
r = session.get(url, stream=True, allow_redirects=True)
print(f'Status: {r.status_code}')
print(f'Content-Type: {r.headers.get("Content-Type")}')
print(f'First 200 bytes: {r.content[:200]}')