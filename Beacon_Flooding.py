import subprocess
import signal
import sys

def start_beacon_flood(interface, frequency_file):
    def stop_monitor_mode():
        print("Stopping monitor mode...")
        subprocess.run(['sudo', 'airmon-ng', 'stop', f"{interface}mon"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def signal_handler(sig, frame):
        print("\nInterrupt received. Stopping beacon flooding...")
        if flood_process:
            flood_process.terminate()
            flood_process.wait()
        stop_monitor_mode()
        sys.exit(0)

    def print_first_10_lines(file_path):
        try:
            with open(file_path, 'r') as file:
                lines = file.readlines()
                print("Please check the nearby Wi-Fi SSID as below:")
                for line in lines[:10]:
                    print(line.strip())
        except Exception as e:
            print(f"Error reading {file_path}: {e}")

    # Register the signal handler
    signal.signal(signal.SIGINT, signal_handler)

    try:
        # Start monitor mode
        print("Starting monitor mode...")
        subprocess.run(['sudo', 'airmon-ng', 'start', interface], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Start beacon flooding
        print("Starting beacon flooding...")
        print("\033[1mBeacon Flooding Started\033[0m")  # Bold text
        flood_process = subprocess.Popen(['sudo', 'mdk3', 'wlan0mon', 'b', '-f', frequency_file], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # Print first 10 lines of the frequency file
        print_first_10_lines(frequency_file)

        # Wait for the process to complete
        flood_process.wait()
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")
        stop_monitor_mode()
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        stop_monitor_mode()
    finally:
        stop_monitor_mode()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python script.py <interface> <frequency_file>")
        sys.exit(1)
    
    interface = sys.argv[1]
    frequency_file = sys.argv[2]
    
    flood_process = None
    start_beacon_flood(interface, frequency_file)
