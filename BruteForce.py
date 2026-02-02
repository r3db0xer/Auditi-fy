import subprocess
import os
import sys
import argparse
from datetime import datetime

def run_command(command):
    """Run a shell command and print the output dynamically."""
    proc = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in iter(proc.stdout.readline, ''):
        sys.stdout.write(line)  # Write the line to stdout immediately
        sys.stdout.flush()      # Flush the buffer to ensure immediate output
    proc.communicate()  # Wait for the command to complete
    return proc.returncode

def generate_output_filename(ssid, extension):
    """Generate output filename based on ssid and extension."""
    return f"{ssid}.{extension}"

def main():
    parser = argparse.ArgumentParser(description='Process and crack WPA handshake files.')
    parser.add_argument('cap_file', type=str, help='The path to the target cap file.')
    args = parser.parse_args()

    # Ensure the output directory exists
    output_dir = "./hs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Extract SSID from the cap file name
    cap_file = os.path.basename(args.cap_file)
    parts = cap_file.split("_")
    if len(parts) < 4 or not parts[0].startswith("handshake"):
        print("Invalid cap file name format. Should be handshake_SSID_mac_date.cap")
        return

    ssid = parts[1]  # Assuming SSID is the second part split by underscore

    # Define the full paths for the files
    cap_file_path = args.cap_file

    # Step 1: Run aircrack-ng
    output_extension = "hccapx"
    output_path = os.path.join(output_dir, generate_output_filename(ssid, output_extension))
    aircrack_command = f"aircrack-ng -J {output_path} {cap_file_path}"
    print(f"Running: {aircrack_command}")
    run_command(aircrack_command)
    
    # Step 2: Run hccap2john
    john_output_extension = "john"
    hccapx_file = f"{output_path}.hccap"  # Corrected file path
    john_output_path = os.path.join(output_dir, generate_output_filename(ssid, john_output_extension))
    hccap2john_command = f"hccap2john {hccapx_file} > {john_output_path}"
    print(f"Running: {hccap2john_command}")
    run_command(hccap2john_command)
    
    # Step 3: Run john
    john_command = f"john --pot={os.path.join(output_dir, 'john.pot')} --format=wpapsk {john_output_path}"
    print(f"Running: {john_command}")
    run_command(john_command)

if __name__ == "__main__":
    main()
