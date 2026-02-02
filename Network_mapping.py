import nmap
import netifaces
import ipaddress
import sys

def get_network_range(interface):
    try:
        addrs = netifaces.ifaddresses(interface)
        ip_info = addrs[netifaces.AF_INET][0]
        ip_address = ip_info['addr']
        netmask = ip_info['netmask']
        network = ipaddress.IPv4Network(f"{ip_address}/{netmask}", strict=False)
        return str(network)
    except Exception as e:
        print(f"Error detecting network range for interface {interface}: {e}")
        sys.exit(1)

def network_map(network, interface):
    nm = nmap.PortScanner()
    print(f"Starting network mapping on network: {network} using interface: {interface}")
    
    # Convert network to list of IPs
    hosts = list(ipaddress.IPv4Network(network).hosts())
    total_hosts = len(hosts)
    
    for i, host in enumerate(hosts, start=1):
        nm.scan(hosts=str(host), arguments='-O')
        
        # Display the results
        if host in nm.all_hosts():
            print(f"Host: {host}")
            print(f"State: {nm[host].state()}")
            
            if 'osclass' in nm[host]:
                for osclass in nm[host]['osclass']:
                    print(f"OS Class Type: {osclass['type']}")
                    print(f"OS Class Vendor: {osclass['vendor']}")
                    print(f"OS Class OS family: {osclass['osfamily']}")
                    print(f"OS Class OS generation: {osclass['osgen']}")
                    print(f"OS Class Accuracy: {osclass['accuracy']}")
                    print(f"OS Class CPE: {osclass['cpe']}")
            
            if 'osmatch' in nm[host]:
                for osmatch in nm[host]['osmatch']:
                    print(f"OS Match Name: {osmatch['name']}")
                    print(f"OS Match Accuracy: {osmatch['accuracy']}")
                    print(f"OS Match Line: {osmatch['line']}")

            if 'tcp' in nm[host]:
                for port in nm[host]['tcp']:
                    print(f"Port: {port}")
                    print(f"State: {nm[host]['tcp'][port]['state']}")
                    print(f"Service: {nm[host]['tcp'][port]['name']}")

            print("------")
        
        # Display progress
        completion_percentage = (i / total_hosts) * 100
        print(f"Progress: {completion_percentage:.2f}% ({i}/{total_hosts} hosts scanned)")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: sudo python network_mapper.py <interface>")
        sys.exit(1)

    interface = sys.argv[1]
    network = get_network_range(interface)
    
    network_map(network, interface)
