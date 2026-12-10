#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt: the sentence mom repeats at every
dinner — a dinner-table interrogation with one exact detail (she counted
the chicken pieces). Authentic, specific to one recurring moment, and
funny because of the truth of growing up hearing it.
"""
import os

LINE = "Who ate the last piece of chicken? I counted them, there were six."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
