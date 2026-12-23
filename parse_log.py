error_count = 0
try:
    with open("access_sample.log") as f:
        for line in f:
            parts = line.split()
            code = parts[2]
            if code != "200":
                print("ERROR", parts[1], code)
                error_count = error_count + 1
    print("Total error", error_count)
except FileNotFoundError:
    print("Log file not found!")
