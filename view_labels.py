# view_labels.py

label_names = {
    0: "apache2",
    1: "back",
    2: "buffer_overflow",
    3: "ftp_write",
    4: "guess_passwd",
    5: "imap",
    6: "ipsweep",
    7: "land",
    8: "loadmodule",
    9: "multihop",
    10: "nmap",
    11: "perl",
    12: "phf",
    13: "pod",
    14: "portsweep",
    15: "rootkit",
    16: "satan",
    17: "smurf",
    18: "neptune",
    19: "spy",
    20: "teardrop",
    21: "normal"
}

print("🔍 Label Index to Class Name Mapping:\n")
for idx in sorted(label_names.keys()):
    print(f"{idx} -> {label_names[idx]}")
