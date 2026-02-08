from reader import reader
from checks import find_suspect_ips, sensitive_port, filter_by_size, traffic_labeling
from reporter import src_ip_counter, dst_ports_protocols

logs_file = 'network_traffic.log'

print(dst_ports_protocols(reader(logs_file)))