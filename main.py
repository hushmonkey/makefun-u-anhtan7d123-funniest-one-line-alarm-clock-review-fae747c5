#!/usr/bin/env python3

import os

# Define the funny one-line review of the alarm clock
review = "My alarm clock screams 'Rise and shine!' like a tiny drill sergeant, but I hit snooze and it just sighs."

# Write to /output/entry.txt
output_path = "/output/entry.txt"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(review)

print(f"Wrote review to {output_path}")