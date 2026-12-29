#!/usr/bin/env python3
"""
TensorFlow Benchmark Script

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
import tensorflow as tf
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


def benchmark_matrix_multiplication():
    # Define matrix dimensions
    size = 1000
    a = tf.random.normal([size, size])
    b = tf.random.normal([size, size])

    # Warm-up run
    _ = tf.matmul(a, b)

    # Measure time for matrix multiplication
    start_time = time.time()
    result = tf.matmul(a, b)
    end_time = time.time()

    # Print the time taken
    print(f"Matrix multiplication time: {end_time - start_time:.4f} seconds")

if __name__ == "__main__":
    benchmark_matrix_multiplication()
