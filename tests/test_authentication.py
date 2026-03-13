import os
import requests

api_address = "localhost"
api_port = 8000
full_log = ""
actual_status_code = None
test_cases = [
    ('alice', 'wonderland'),
    ('clementine', 'mandarine')
]

for username, password in test_cases:
    try:
        r = requests.get(
            url=f'http://{api_address}:{api_port}/permissions',
            params={
                'username': username,
                'password': password
            },
            timeout=5
        )
        actual_status_code = r.status_code
    except requests.exceptions.ConnectionError:
        actual_status_code = "CONNECTION_ERROR"

    if actual_status_code == 200:
        output_message = "Authentication Succeed"
        test_status = 'SUCCESS'
    else:
        output_message = "Authentication Failed"
        test_status = 'FAILURE'

    output = f"""
========================================
    Authentication Test User {username}
========================================
request done at '/permissions'
expected result = 200
actual result = {actual_status_code}
message = {output_message}
==> {test_status}
"""
    print(output)
    full_log += output

if os.environ.get('LOG') == '1':
    with open('logs/api_test.log', 'a') as file:
        file.write(full_log)




