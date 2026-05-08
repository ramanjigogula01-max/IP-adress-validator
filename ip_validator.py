ip = input("Enter IP: ")

parts = ip.split(".")

if len(parts) == 4:
    valid = True

    for p in parts:
        if not p.isdigit() or int(p) < 0 or int(p) > 255:
            valid = False

    if valid:
        print("Valid IP")
    else:
        print("Invalid IP")
else:
    print("Invalid IP")
