import os
import time
import hashlib

def get_file_hash(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
            return hashlib.sha256(data).hexdigest()
    except:
        return None

def scan_directory(target):
    file_map = {}
    for root, dirs, files in os.walk(target):
        for file in files:
            full_path = os.path.join(root, file)
            file_hash = get_file_hash(full_path)
            file_map[full_path] = file_hash
    return file_map

def main():
    print("=== BlackCipher Sentinel v1.0 ===")
    target = input("Enter directory to monitor: ").strip()

    print(f"\nMonitoring changes in: {target}")
    log_file = "sentinel_log.txt"

    previous_state = scan_directory(target)

    while True:
        time.sleep(3)
        current_state = scan_directory(target)

        # Check for new files
        for file in current_state:
            if file not in previous_state:
                print(f"[NEW] {file}")
                with open(log_file, "a") as f:
                    f.write(f"[NEW] {file}\n")

        # Check for deleted files
        for file in previous_state:
            if file not in current_state:
                print(f"[DELETED] {file}")
                with open(log_file, "a") as f:
                    f.write(f"[DELETED] {file}\n")

        # Check for modified files
        for file in current_state:
            if file in previous_state:
                if current_state[file] != previous_state[file]:
                    print(f"[MODIFIED] {file}")
                    with open(log_file, "a") as f:
                        f.write(f"[MODIFIED] {file}\n")

        previous_state = current_state

if __name__ == "__main__":
    main()
