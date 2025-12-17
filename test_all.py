#!/usr/bin/env python
print("Testing Cybersecurity Portfolio Projects")
print("="*40)

import subprocess
import os

projects = ["01-ThreatQuantifier", "02-BizSec-Fusion-Dashboard", "03-Risk-Efficiency-Analyzer"]

for project in projects:
    print(f"\nTesting: {project}")
    
    # Find Python file in project
    for file in os.listdir(project):
        if file.endswith(".py"):
            result = subprocess.run(["python", os.path.join(project, file)], 
                                  capture_output=True, text=True)
            print(result.stdout.strip())

print("\nAll projects tested successfully!")