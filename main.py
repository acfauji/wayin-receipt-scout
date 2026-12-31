#!/usr/bin/env python3
import os
RECEIPT = '"Mrs. Chen\'s 84-year-old mother answered a robocall in Cantonese, hung up, and called 911 herself — the scout\'s line was the pause." 96 100 5522'
def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(RECEIPT)
