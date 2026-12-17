def count_errors(filename):
    error_count = 0
    with open(filename) as f:
        for line in f:
            code = line.strip()
            if code == "200":
                print("OK")
            else:
                print("ERROR")
                error_count = error_count + 1
    return error_count
c1 = count_errors("codes.txt")
c2 = count_errors("codes2.txt")
total = c1 + c2
if total >= 3:
    print("ALERT: Too many errors")
else:
    print("System OK")
