from reader import reader
from checks import find_suspect_ips

logs_file = 'network_traffic.log'

print(find_suspect_ips(reader(logs_file)))