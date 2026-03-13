import os
import requests

api_address = "localhost"
api_port = 8000
full_log = ""
actual_status_code = None
test_cases = [
    ('alice', 'wonderland', 'v1', 200),
    ('alice', 'wonderland', 'v2', 200),
    ('bob', 'builder', 'v1', 200),
    ('bob', 'builder', 'v2', 403),
]

for username, password, version, expected in test_cases:
    url = f"http://{api_address}:{api_port}/{version}/sentiment"
    try:
        r = requests.get(
            url=url,
            params={
                'username': username,
                'password': password,
                'sentence': 'Life is beautiful'
            },
            timeout=5
        )
        actual_status_code = r.status_code
    except requests.exceptions.ConnectionError:
        actual_status_code = "CONNECTION_ERROR"

    if actual_status_code == expected:
        test_status = "SUCCESS"
    else:
        test_status = "FAILURE"
    output = f"""
====================================
    Authorization Test: {version}
====================================
User: {username}
endpoint: {version}/sentiment
expected result = {expected}
actual result = {actual_status_code}
==> {test_status}
"""

    print(output)
    full_log += output

if os.environ.get('LOG') == '1':
    with open('logs/api_test.log', 'a') as file:
        file.write(full_log)




