def src_ip_counter(logs_list):
    return {ip[1]: len([log for log in logs_list if log[1] == ip[1]]) for ip in logs_list}