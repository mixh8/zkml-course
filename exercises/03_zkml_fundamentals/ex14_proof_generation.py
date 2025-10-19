"""
Exercise 14: Proof Generation for Inference
Time: ~30 minutes

LEARNING OBJECTIVES:
- Generate proofs for ML predictions
- Measure proof size and time
- Understand proof system parameters
"""

from typing import Dict
import time


def simulate_proof_generation(circuit_size: int, witness_size: int) -> Dict:
    """
    Simulate proof generation (actual proving uses Circom/snarkjs)
    
    TODO: Return dict with:
    - 'proof_time': Simulated time based on circuit size
    - 'proof_size_bytes': Estimated proof size (Groth16: ~200 bytes)
    - 'public_inputs': Number of public inputs
    - 'success': bool
    
    HINT: Proof time roughly scales with circuit_size * 0.001 seconds
    """
    # TODO: Your code here
    pass


def estimate_verification_cost(proof_size: int, num_public_inputs: int) -> Dict:
    """
    Estimate verification cost
    
    TODO: Return dict with:
    - 'gas_cost': Estimated gas for on-chain verification (if blockchain)
    - 'verification_time_ms': Time to verify (~5-10ms for Groth16)
    
    HINT: Groth16 verification is constant time, very fast!
    """
    # TODO: Your code here
    pass


def compare_proof_systems() -> Dict:
    """
    Compare different proof systems
    
    TODO: Return comparison of:
    - 'groth16': Fast proving, constant-size proofs, trusted setup
    - 'plonk': Slower, universal trusted setup
    - 'stark': No trusted setup, larger proofs, post-quantum
    
    For each: proof_size, proving_time_relative, trusted_setup_needed
    """
    # TODO: Your code here
    pass


# Tests
def test_proof_generation():
    """Test proof generation simulation"""
    result = simulate_proof_generation(circuit_size=100_000, witness_size=1000)
    
    assert result['success'] == True
    assert result['proof_size_bytes'] < 1000, "Groth16 proofs are small"
    assert result['proof_time'] > 0
    
    print("✓ Proof generation works")
    print(f"  Time: {result['proof_time']:.2f}s")
    print(f"  Size: {result['proof_size_bytes']} bytes")


def test_verification_cost():
    """Test verification cost estimation"""
    cost = estimate_verification_cost(proof_size=200, num_public_inputs=3)
    
    assert 'verification_time_ms' in cost
    assert cost['verification_time_ms'] < 100, "Verification should be fast"
    
    print("✓ Verification cost estimation works")


def test_proof_system_comparison():
    """Test proof system comparison"""
    comparison = compare_proof_systems()
    
    assert 'groth16' in comparison
    assert 'plonk' in comparison
    assert 'stark' in comparison
    
    print("✓ Proof system comparison works")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 14: Proof Generation")
    print("="*60 + "\n")
    
    try:
        test_proof_generation()
        test_verification_cost()
        test_proof_system_comparison()
        
        print("\n" + "="*60)
        print("🎉 All tests passed!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Proof generation is expensive (minutes)")
        print("- Proof verification is fast (milliseconds)")
        print("- Proofs are small (~200 bytes for Groth16)")
        print("- Choose proof system based on requirements")
        print("\nNext: End-to-end ZKML pipeline!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

