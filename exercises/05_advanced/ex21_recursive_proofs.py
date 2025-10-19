"""
Exercise 21: Recursive Proofs
Time: ~30 minutes

📚 Read:
- https://eprint.iacr.org/2021/370.pdf (Nova: Recursive SNARKs)
- https://zcash.github.io/halo2/background/recursion.html

LEARNING OBJECTIVES:
- Understand proof composition
- Implement recursive verification
- Handle deep networks with proof aggregation
"""

def verify_single_layer_proof(proof, public_inputs):
    """TODO: Verify a single layer's proof"""
    # TODO: Your code here
    pass

def compose_proofs(proof1, proof2):
    """
    TODO: Compose two proofs into one
    
    This allows proving deep networks layer by layer,
    then aggregating all proofs into a single proof!
    """
    # TODO: Your code here
    pass

def recursive_network_proving(network, input_data):
    """
    TODO: Prove network inference recursively:
    1. Prove layer 1
    2. Prove layer 2 + verification of layer 1's proof
    3. Prove layer 3 + verification of previous proof
    ...
    
    Final proof is small and verifies the entire network!
    """
    # TODO: Your code here
    pass

if __name__ == "__main__":
    print("Exercise 21: Recursive Proofs")
    print("Make deep networks practical with proof composition!")

