🛡️ BlackCipher Sentinel v1.0

A lightweight System Integrity Monitor designed to detect unauthorized file changes, additions, and deletions inside any directory.
Built for cybersecurity learners, SOC analysts, and digital forensic beginners.

🔍 Overview

BlackCipher Sentinel continuously watches a target folder and immediately reports:

New files created

Existing files deleted

Files modified

Hash changes (SHA-256)

All events logged in sentinel_log.txt

Acts as a mini intrusion detection system (IDS) for your local machine.
Simple, clean, and highly practical.

🚀 Features

Real-time directory monitoring

SHA-256 file hashing

Auto-generated logs of all changes

Reports additions, deletions, and modifications

Works on Windows, Linux, and macOS

Zero dependencies — pure Python

Great portfolio addition for cybersecurity roles

🧠 Use Cases

Learn how integrity monitoring works

Build foundations for digital forensics

Detect suspicious file activity

Observe malware behavior safely (in controlled folders)

Understand SOC-level defensive tools

🧰 Installation & Usage
1. Clone the Repository
git clone https://github.com/0xBlackcipher/BlackCipher-Sentinel.git
cd BlackCipher-Sentinel

2. Run the Monitor
python3 sentinel_monitor.py

3. Enter Directory to Monitor

Example:

C:\Users\YourName\Desktop\WatchThis
/home/user/Documents/security_folder


The tool will now monitor this directory every 3 seconds.

📂 Output Example

Terminal:

[NEW] /home/user/Documents/security_folder/config.txt
[MODIFIED] /home/user/Documents/security_folder/key.json
[DELETED] /home/user/Documents/security_folder/old_notes.txt


Log file (sentinel_log.txt):

[NEW] /path/file
[MODIFIED] /path/file
[DELETED] /path/file

⚠️ Legal & Safety Notes

This tool is meant for local system monitoring only.
Use it ethically, responsibly, and within your own directories.

🧠 Author

BlackCipher
Cybersecurity Learner | Analyst in Training | Building recon & defense tools one step at a time.

⭐ Support

If this project helps you, consider starring ⭐ the repository