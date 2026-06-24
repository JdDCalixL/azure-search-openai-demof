#!/usr/bin/env python3
"""Quick validation script to test if azd environment variables are accessible."""

import os
import sys
from pathlib import Path

# Load the azd environment variables
env_file = Path(".azure/azsearchrgeus/.env")
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                key, value = line.split("=", 1)
                value = value.strip('"').strip("'")
                os.environ[key] = value

# Test if variables are accessible
print("✓ Environment Variables Validation")
print("-" * 50)

required_vars = ["AZURE_ENV_NAME", "DEPLOYMENT_TARGET"]
all_present = True

for var in required_vars:
    value = os.environ.get(var)
    if value:
        print(f"✓ {var:<30} = {value}")
    else:
        print(f"✗ {var:<30} = NOT FOUND")
        all_present = False

print("-" * 50)
if all_present:
    print("✓ All variables are accessible!")
    sys.exit(0)
else:
    print("✗ Some variables are missing!")
    sys.exit(1)
