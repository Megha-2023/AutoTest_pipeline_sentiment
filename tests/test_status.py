import os
import requests

api_address = "localhost"
api_port = 8000
try:
    r = requests.get(
        url=f'http://{api_address}:{api_port}/status',
        timeout=5
    )
    if r.status_code == 200:
        actual_result = r.text.strip()
    else:
        actual_result = f"HTTP {r.status_code}"

except requests.exceptions.ConnectionError:
    status_code = "CONNECTION_ERROR"

expected_result = '1'

if actual_result == expected_result:
    test_status = 'SUCCESS'
else:
    test_status = 'FAILURE'

output = f"""
=================
    Status Test
=================
request done at '/status'
expected result = {expected_result}
actual result = {actual_result}
==> {test_status}
"""
print(output)

if os.environ.get('LOG') == '1':
    with open('logs/api_test.log', 'a') as file:
        file.write(output)




