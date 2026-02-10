def src_ip_counter(logs_list):
    return {ip[1]: len([log for log in logs_list if log[1] == ip[1]]) for ip in logs_list}

def dst_ports_protocols(logs_list):
    return {log[3]: log[4] for log in logs_list}

def all_checks(logs_list):
    external_ip = lambda log: not log[1].startswith(("10.","192.168"))
    sensitive_port = lambda log: log[3] in ['3389', '22', '23']
    large_packet = lambda log: int(log[-1]) > 5000
    night_activity = lambda log: 6 > int(log[0].split()[1].split(":")[0]) > 0
    func_dict = {
        'external_ip': external_ip,
        'sensitive_port': sensitive_port,
        'large_packet': large_packet,
        'night_activity': night_activity
    }
    chek = lambda log: [k for k, func in func_dict.items() if not func(log)]
    return {log[1]: chek(log) for log in logs_list}

def filter_by_2_suspects(logs_dict):
    return {k: v for k, v in logs_dict.items() if len(v) > 1}

if __name__ == "__main__":
    from reader import reader
    l = reader('network_traffic.log')
    print(*filter_by_2_suspects(all_checks(l)).items(), sep="\n")