def reader(filename):
    logs = []
    with open(filename, 'r', newline="\n") as file:
        for row in file:
            if row.endswith("\n"):
                logs.append([row[:-2]])
            else:
                logs.append([row])
    return logs
