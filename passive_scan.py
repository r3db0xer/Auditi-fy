import nmap
import argparse
import ipaddress

def calculate_network_range(router_ip):
    """Calculate the network range based on the router's IP address."""
    # Assume a /24 subnet mask for the network
    network = ipaddress.ip_network(f"{router_ip}/24", strict=False)
    return str(network)

def ping_sweep(network):
    """Perform a ping sweep scan on the specified network using nmap."""
    nm = nmap.PortScanner()

    print(f"Starting ping sweep on network: {network}")
    
    # Perform the ping sweep scan
    nm.scan(hosts=network, arguments='-sn')

    # Iterate over all hosts and print the ones that are up
    live_hosts = []
    for host in nm.all_hosts():
        if nm[host].state() == 'up':
            live_hosts.append(host)
            print(f"Host {host} is up")

    print(f"\nPing sweep completed. {len(live_hosts)} live hosts found.")
    return live_hosts

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ping Sweep Scan using Nmap")
    parser.add_argument("router_ip", type=str, help="Router's IP address")

    args = parser.parse_args()
    network_range = calculate_network_range(args.router_ip)
    ping_sweep(network_range)
