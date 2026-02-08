def find_suspect_ips(logs_list):
     ## second part (index 1) in every log is the source IP
    return [log[1] for log in logs_list if not log[1].startswith(("10.","192.168"))]

# exm log['2024-01-16 18:52:33', '192.168.1.15', '10.0.0.2', '80', 'HTTP', '1026']

def sensitive_port(logs_list):
    ## forth part (index 3) in every log is the destination port
    return [log for log in logs_list if log[3] in ['3389', '22', '23']]

def filter_by_size(logs_list):
    ## last part (index 5) in every log is the packet size
    return [log for log in logs_list if int(log[-1]) > 5000]

def traffic_labeling(logs_list):
    return [log + ['large'] if int(log[-1]) > 5000 else log + ['normal'] for log in logs_list]
