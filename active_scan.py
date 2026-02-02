import argparse
import ipaddress
import os
import subprocess
from datetime import datetime
import signal

import nmap

def calculate_network_range(router_ip):
    """Calculate the network range based on the router's IP address."""
    network = ipaddress.ip_network(f"{router_ip}/24", strict=False)
    return str(network)

def nop_scan(network):
    """Perform a NoPing scan on the specified network using Nmap."""
    nm = nmap.PortScanner()
    nm.scan(hosts=network, arguments='-sn')  # '-sn' option for NoPing scan
    
    live_hosts = []
    for host in nm.all_hosts():
        if nm[host].state() == 'up':
            live_hosts.append(host)
            print(f"Host {host} is up")
    
    return live_hosts

def capture_packets(pcap_file):
    """Capture packets using tcpdump."""
    tcpdump_cmd = f"tcpdump -i any -w {pcap_file} -s 0 'tcp'"
    try:
        tcpdump_proc = subprocess.Popen(tcpdump_cmd, shell=True)
        tcpdump_proc.wait()  # Wait for tcpdump to finish
    except KeyboardInterrupt:
        print("\nCapture process interrupted.")
        tcpdump_proc.send_signal(signal.SIGINT)  # Send interrupt signal to tcpdump
        tcpdump_proc.wait()  # Wait for tcpdump to terminate

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NoPing Scan using Nmap and saving pcap file")
    parser.add_argument("router_ip", type=str, help="Router's IP address")
    
    args = parser.parse_args()
    network_range = calculate_network_range(args.router_ip)
    
    print(f"Starting NoPing scan on network: {network_range}")
    live_hosts = nop_scan(network_range)
    
    # Capture packets using tcpdump
    timestamp = datetime.now().strftime("%d_%b_%Y-%H_%M_%S")
    pcap_file = f"./output/ActiveScan_{timestamp}.pcap"
    os.makedirs("./output", exist_ok=True)
    
    try:
        capture_packets(pcap_file)
        print(f"\nRefer {pcap_file} for detail analysis")
    except Exception as e:
        print(f"Error capturing packets: {e}")
