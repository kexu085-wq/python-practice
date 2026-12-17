host = "web-server-01"# check status
port = 80
status_code = 404
print(f"Host: {host} | Port: {port} | Status: {status_code}")
if status_code == 200:
    print("OK")
elif status_code == 404:
    print("Not Found")
else:
    print("ERROR")
