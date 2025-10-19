"""
Exercise 01: Zero-Knowledge Proof Basics
Time: ~20 minutes

📚 Read: 
- https://blog.cryptographyengineering.com/2014/11/27/zero-knowledge-proofs-illustrated-primer/
- https://en.wikipedia.org/wiki/Interactive_proof_system

📺 Watch:
- ZK Whiteboard Sessions - Introduction (15 min)
  https://www.youtube.com/watch?v=h-94UhJLeck

LEARNING OBJECTIVES:
- Understand the three properties of zero-knowledge proofs:
  1. Completeness: If statement is true, honest verifier will be convinced
  2. Soundness: If statement is false, cheating prover cannot convince verifier
  3. Zero-Knowledge: Verifier learns nothing beyond the truth of the statement

In this exercise, you'll implement a simple proof of knowledge of a discrete logarithm.
This is a classic example: prove you know x such that g^x = y (mod p), without revealing x.
"""

import hashlib
import random

# Prime modulus (small for educational purposes)
P = 2**31 - 1
# Generator
G = 2


def hash_to_int(*args):
    """Hash arguments to create a challenge (Fiat-Shamir)"""
    h = hashlib.sha256()
    for arg in args:
        h.update(str(arg).encode())
    return int.from_bytes(h.digest(), 'big') % (P - 1)


class DiscreteLogProver:
    """Prover who knows the secret x such that y = g^x mod p"""
    
    def __init__(self, secret: int):
        self.secret = secret
        self.public = pow(G, secret, P)
    
    def generate_commitment(self) -> tuple[int, int]:
        """
        Step 1: Generate a random value and compute commitment
        
        TODO: Implement this method
        1. Generate a random value r in range [1, P-2]
        2. Compute commitment t = g^r mod p
        3. Return (r, t) - r is kept secret, t is sent to verifier
        
        HINT: Use random.randint() and pow() function
        """
        # TODO: Your code here
        pass
    
    def generate_response(self, r: int, challenge: int) -> int:
        """
        Step 3: Generate response to verifier's challenge
        
        TODO: Implement this method
        Calculate: s = r + challenge * secret (mod P-1)
        This is the response that proves knowledge without revealing the secret
        
        HINT: Use modular arithmetic: (r + c * x) % (P - 1)
        """
        # TODO: Your code here
        pass


class DiscreteLogVerifier:
    """Verifier who checks the proof without learning the secret"""
    
    def __init__(self, public_value: int):
        self.public_value = public_value
    
    def verify(self, commitment: int, challenge: int, response: int) -> bool:
        """
        Verify the proof by checking: g^s = t * y^c (mod p)
        
        TODO: Implement verification
        1. Compute left side: g^s mod p
        2. Compute right side: (t * y^c) mod p
        3. Return True if they match
        
        Where:
        - g is the generator (G)
        - s is the response
        - t is the commitment
        - y is the public value
        - c is the challenge
        
        HINT: Use pow(base, exp, mod) for modular exponentiation
        HINT: For multiplication: (a * b) % p
        """
        # TODO: Your code here
        pass


def create_interactive_proof(secret: int) -> bool:
    """
    Run the complete interactive proof protocol
    
    TODO: Implement the full protocol:
    1. Prover creates commitment
    2. Verifier sends challenge
    3. Prover generates response
    4. Verifier checks the proof
    """
    prover = DiscreteLogProver(secret)
    verifier = DiscreteLogVerifier(prover.public)
    
    # Step 1: Prover generates commitment
    # TODO: Call prover.generate_commitment()
    r, commitment = None, None  # FIXME
    
    # Step 2: Verifier generates challenge (random number)
    challenge = random.randint(1, P - 2)
    
    # Step 3: Prover generates response
    # TODO: Call prover.generate_response(r, challenge)
    response = None  # FIXME
    
    # Step 4: Verifier checks the proof
    # TODO: Call verifier.verify(commitment, challenge, response)
    return False  # FIXME


# HINT: The verification equation g^s = t * y^c comes from:
# g^s = g^(r + cx) = g^r * g^(cx) = g^r * (g^x)^c = t * y^c

# Tests
def test_prover_commitment():
    """Test that commitment generation works"""
    prover = DiscreteLogProver(42)
    r, t = prover.generate_commitment()
    assert isinstance(r, int), "r should be an integer"
    assert isinstance(t, int), "t should be an integer"
    assert 0 < r < P, "r should be in valid range"
    assert t == pow(G, r, P), "commitment should be g^r mod p"
    print("✓ Commitment generation works")


def test_prover_response():
    """Test that response generation works"""
    prover = DiscreteLogProver(42)
    r = 12345
    challenge = 100
    response = prover.generate_response(r, challenge)
    expected = (r + challenge * 42) % (P - 1)
    assert response == expected, f"Response should be {expected}, got {response}"
    print("✓ Response generation works")


def test_verifier():
    """Test that verifier correctly validates proofs"""
    secret = 42
    prover = DiscreteLogProver(secret)
    verifier = DiscreteLogVerifier(prover.public)
    
    # Generate a valid proof
    r, commitment = prover.generate_commitment()
    challenge = 100
    response = prover.generate_response(r, challenge)
    
    # Should verify correctly
    assert verifier.verify(commitment, challenge, response), "Valid proof should verify"
    
    # Test with wrong response (should fail)
    wrong_response = (response + 1) % (P - 1)
    assert not verifier.verify(commitment, challenge, wrong_response), "Invalid proof should not verify"
    
    print("✓ Verifier works correctly")


def test_complete_protocol():
    """Test the complete interactive proof"""
    # Should work for any secret
    for secret in [42, 100, 999, 12345]:
        result = create_interactive_proof(secret)
        assert result == True, f"Proof should verify for secret {secret}"
    
    print("✓ Complete protocol works")


def test_soundness():
    """Test that a cheating prover cannot create valid proofs for wrong public values"""
    secret = 42
    prover = DiscreteLogProver(secret)
    
    # Create verifier with wrong public value
    wrong_public = pow(G, 99, P)  # Different from prover's public value
    verifier = DiscreteLogVerifier(wrong_public)
    
    # Try to generate proof
    r, commitment = prover.generate_commitment()
    challenge = 100
    response = prover.generate_response(r, challenge)
    
    # Should not verify because public values don't match
    assert not verifier.verify(commitment, challenge, response), "Proof with wrong public value should fail"
    print("✓ Soundness property holds")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 01: Zero-Knowledge Proof Basics")
    print("="*60 + "\n")
    
    try:
        test_prover_commitment()
        test_prover_response()
        test_verifier()
        test_complete_protocol()
        test_soundness()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand ZKP basics!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Completeness: Honest prover convinces verifier")
        print("- Soundness: Cheating prover fails")
        print("- Zero-Knowledge: Verifier learns nothing about secret")
        print("\nReady for the next exercise? Save this file to continue!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Make sure you implement all TODO sections")
        print("Remember: g^s should equal t * y^c (mod p)")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your implementation for errors")

