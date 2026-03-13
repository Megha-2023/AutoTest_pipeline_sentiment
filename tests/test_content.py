import os
import requests

api_address = "localhost"
api_port = 8000

full_log = ""
actual_status_code = None
actual_score = None
test_cases = [
    ('v1', 'life is beautiful', 'postitive'),
    ('v2', 'life is beautiful', 'postitive'),
    ('v1', 'that sucks', 'negative'),
    ('v2', 'that sucks', 'negative')
]

for version, message, expected_score in test_cases:
    url = f"http://{api_address}:{api_port}/{version}/sentiment"
    try:
        r = requests.get(
            url=url,
            params={
                'username': 'alice',
                'password': 'wonderland',
                'sentence': message
            },
            timeout=5
        )
        actual_score = r.json()["score"]
        actual_status_code = r.status_code
    except requests.exceptions.ConnectionError:
        actual_status_code = "CONNECTION_ERROR"

    if actual_status_code == 200:
        test_status = "SUCCESS"
    else:
        test_status = "FAILURE"
    output = f"""
====================================
    Content Test: {message}
====================================
User: 'alice'
endpoint: {version}/sentiment
expected score: {expected_score}
actual score = {actual_score}
==> {test_status}
"""
    print(output)
    full_log += output

if os.environ.get('LOG') == '1':
    with open('logs/api_test.log', 'a') as file:
        file.write(full_log)




