def analyze_log():
    counts = {
        "INFO": 0,
        "ERROR": 0,
        "WARNING": 0
    }

    with open("log","r") as f:
        lines = f.readlines()

        for line in lines:
            words = line.strip().split()
            if len(words) > 0:
                level = words[0]
                if level in counts:
                    counts[level] += 1

    for key in counts:
        print(key + ":", counts[key])

analyze_log()