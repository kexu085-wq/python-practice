codes = [200, 404, 500]
error_count = 0
for code in codes:
    if code == 200:
        print("OK")
    elif code == 404:
        print("Not Found")
    else:
        print("ERROR")
        error_count = error_count + 1
print(error_count)
