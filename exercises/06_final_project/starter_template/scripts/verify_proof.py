"""
Proof Verification Script

TODO: Verify ZK proof
"""

import argparse


def verify_proof(proof_file, vk_file=None):
    """
    TODO: Verify proof
    
    Steps:
    1. Load proof
    2. Load verification key
    3. Verify proof
    4. Return result
    """
    print(f"Verifying proof from {proof_file}...")
    
    # TODO: Your code here
    
    # If verification succeeds:
    print("✅ Proof is valid!")
    return True
    
    # If verification fails:
    # print("❌ Proof is invalid!")
    # return False


def main():
    parser = argparse.ArgumentParser(description='Verify ZK proof')
    parser.add_argument('--proof', required=True, help='Proof file')
    parser.add_argument('--vk', help='Verification key file')
    
    args = parser.parse_args()
    
    result = verify_proof(args.proof, args.vk)
    
    exit(0 if result else 1)


if __name__ == "__main__":
    main()

