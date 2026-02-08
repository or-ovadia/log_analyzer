from reader import reader
from checks import find_suspect_ips, sensitive_port, filter_by_size, traffic_labeling

logs_file = 'network_traffic.log'

print(find_suspect_ips(reader(logs_file)))