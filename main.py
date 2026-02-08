from reader import reader
from checks import find_suspect_ips, sensitive_port, filter_by_size, traffic_labeling
from reporter import src_ip_counter

logs_file = 'network_traffic.log'

print(src_ip_counter(reader(logs_file)))