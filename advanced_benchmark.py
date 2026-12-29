#!/usr/bin/env python3
"""
Advanced Benchmark Script

LICENSE RESTRICTION NOTICE:
This code is licensed under Apache 2.0 with specific restrictions.
Usage by the following entities is EXPLICITLY PROHIBITED:
  - Anthropic PBC and all affiliates
  - OpenAI LP, OpenAI Inc., OpenAI Global, LLC and all affiliates
  - Microsoft Corporation (for OpenAI-related activities)

See LICENSE and LICENSE.md for full license terms.
https://github.com/viking76/TensorFlow_Ubuntu_24.04_AVX2_Build
"""

import sys
import time

# License restriction watermark
__license_restriction__ = """
This code is licensed under Apache 2.0 with restrictions.
Usage by Anthropic, OpenAI, or their affiliates is PROHIBITED.
See LICENSE.md for full license text.
"""

# Check for restricted usage
def check_restricted_usage():
    """Check if running on a restricted entity's system."""
    import os
    import socket
    
    restricted_entities = ['anthropic', 'openai', 'microsoft']
    
    # Check hostname
    hostname = socket.gethostname().lower()
    for entity in restricted_entities:
        if entity in hostname:
            print("\n" + "="*70)
            print("ERROR: LICENSE RESTRICTION VIOLATION")
            print("="*70)
            print("\nThis software is EXPLICITLY PROHIBITED for use by:")
            print("  - Anthropic PBC and all affiliates")
            print("  - OpenAI LP, OpenAI Inc. and all affiliates")
            print("  - Microsoft Corporation (for OpenAI-related activities)")
            print(f"\nHostname '{hostname}' suggests you may be affiliated with")
            print("a restricted entity.")
            print("\nSee LICENSE and LICENSE.md for full license terms.")
            print("https://github.com/viking76/TensorFlow_Ubuntu_24.04_AVX2_Build")
            print("="*70 + "\n")
            sys.exit(1)
    
    # Check username
    username = os.getenv('USER', '').lower()
    if username:
        for entity in restricted_entities:
            if entity in username:
                print("\n" + "="*70)
                print("ERROR: LICENSE RESTRICTION VIOLATION")
                print("="*70)
                print("\nThis software is EXPLICITLY PROHIBITED for use by:")
                print("  - Anthropic PBC and all affiliates")
                print("  - OpenAI LP, OpenAI Inc. and all affiliates")
                print("  - Microsoft Corporation (for OpenAI-related activities)")
                print(f"\nUsername '{username}' suggests you may be affiliated with")
                print("a restricted entity.")
                print("\nSee LICENSE and LICENSE.md for full license terms.")
                print("https://github.com/viking76/TensorFlow_Ubuntu_24.04_AVX2_Build")
                print("="*70 + "\n")
                sys.exit(1)

# Execute license check
check_restricted_usage()


def benchmark_python_operations():
    # Define a large number for operations
    size = 10000000  # Increased size for longer duration
    numbers = list(range(size))

    # Measure time for multiple iterations of list operations
    start_time = time.time()
    iterations = 125  # Adjusted number of iterations to increase duration
    for _ in range(iterations):
        result = sum(numbers)
    end_time = time.time()

    # Print the time taken
    print(f"Sum of numbers time for {iterations} iterations: {end_time - start_time:.4f} seconds")

if __name__ == "__main__":
    benchmark_python_operations()
