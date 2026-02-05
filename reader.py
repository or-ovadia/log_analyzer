import csv

logs_file = 'network_traffic.log'

def reader(filename):
    with open(filename, 'r') as file:
        txt = csv.reader(file)
        logs = [row for row in txt]
    return logs
