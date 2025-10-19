"""
Exercise 02: Interactive vs Non-Interactive Proofs
Time: ~25 minutes

📚 Read:
- https://en.wikipedia.org/wiki/Non-interactive_zero-knowledge_proof
- Fiat-Shamir transformation

📺 Watch:
- Fiat-Shamir Explained (12 min)
  https://www.youtube.com/watch?v=9JtFHiHl_0Y

LEARNING OBJECTIVES:
- Understand the difference between interactive and non-interactive proofs
- Learn the Fiat-Shamir transformation
- Implement both versions and compare them

The Fiat-Shamir transformation converts an interactive proof into a non-interactive one
by replacing the verifier's random challenge with a hash of the commitment.
This is crucial for blockchain applications where interaction is expensive.
"""

import hashlib
import random
from typing import Tuple, Optional

P = 2**31 - 1
G = 2


def hash_to_challenge(*values) -> int:
    """
    Hash values to generate a deterministic challenge (Fiat-Shamir)
    This replaces the interactive challenge with a deterministic one
    """
    h = hashlib.sha256()
    for v in values:
        h.update(str(v).encode())
    return int.from_bytes(h.digest(), 'big') % (P - 1)


class InteractiveProof:
    """Traditional interactive proof - requires back-and-forth communication"""
    
    def __init__(self, secret: int):
        self.secret = secret
        self.public = pow(G, secret, P)
    
    def step1_commitment(self) -> Tuple[int, int]:
        """
        Prover: Generate random commitment
        
        TODO: Implement commitment generation
        1. Generate random r
        2. Compute t = g^r mod p
        3. Return (r, t)
        """
        # TODO: Your code here
        pass
    
    def step3_response(self, r: int, challenge: int) -> int:
        """
        Prover: Respond to verifier's challenge
        
        TODO: Compute s = r + c * secret (mod P-1)
        """
        # TODO: Your code here
        pass
    
    @staticmethod
    def step2_challenge() -> int:
        """
        Verifier: Generate random challenge
        This requires interaction!
        """
        return random.randint(1, P - 2)
    
    @staticmethod
    def step4_verify(public: int, commitment: int, challenge: int, response: int) -> bool:
        """
        Verifier: Check the proof
        
        TODO: Verify that g^s = t * y^c (mod p)
        """
        # TODO: Your code here
        pass


class NonInteractiveProof:
    """
    Non-interactive proof using Fiat-Shamir transformation
    No back-and-forth needed - prover can generate complete proof alone!
    """
    
    def __init__(self, secret: int):
        self.secret = secret
        self.public = pow(G, secret, P)
    
    def generate_proof(self) -> Tuple[int, int, int]:
        """
        Generate a complete non-interactive proof
        
        TODO: Implement Fiat-Shamir transformation:
        1. Generate random r and commitment t = g^r mod p
        2. Compute challenge as c = Hash(g, y, t)  <-- KEY DIFFERENCE!
        3. Compute response s = r + c * secret (mod P-1)
        4. Return (t, c, s) - the complete proof
        
        HINT: Use hash_to_challenge(G, self.public, t) for the challenge
        """
        # TODO: Your code here
        pass
    
    @staticmethod
    def verify_proof(public: int, commitment: int, challenge: int, response: int) -> bool:
        """
        Verify a non-interactive proof
        
        TODO: Implement verification:
        1. Recompute challenge: c' = Hash(g, y, t)
        2. Check that c' == c (challenge is correct)
        3. Check that g^s = t * y^c (mod p)
        4. Return True only if both checks pass
        
        HINT: First recompute the challenge with hash_to_challenge(G, public, commitment)
        """
        # TODO: Your code here
        pass


def compare_proof_sizes():
    """
    Compare interactive vs non-interactive proofs
    
    TODO: Implement this comparison:
    1. Create both interactive and non-interactive proofs
    2. Count the number of communication rounds
    3. Measure the proof size (number of field elements sent)
    """
    secret = 12345
    
    # Interactive proof
    interactive = InteractiveProof(secret)
    # TODO: Generate interactive proof and count rounds
    interactive_rounds = 0  # FIXME
    interactive_elements = 0  # FIXME (commitment, challenge, response)
    
    # Non-interactive proof
    non_interactive = NonInteractiveProof(secret)
    # TODO: Generate non-interactive proof
    non_interactive_rounds = 0  # FIXME (should be 0!)
    non_interactive_elements = 0  # FIXME (commitment, challenge, response)
    
    return {
        'interactive_rounds': interactive_rounds,
        'interactive_elements': interactive_elements,
        'non_interactive_rounds': non_interactive_rounds,
        'non_interactive_elements': non_interactive_elements
    }


# HINT: The Fiat-Shamir transformation makes the challenge deterministic
# by hashing the transcript so far. This prevents the prover from choosing
# a challenge that would allow cheating.

# Tests
def test_interactive_proof():
    """Test that interactive proof works"""
    secret = 42
    prover = InteractiveProof(secret)
    
    # Step 1: Prover generates commitment
    r, t = prover.step1_commitment()
    
    # Step 2: Verifier sends challenge
    c = InteractiveProof.step2_challenge()
    
    # Step 3: Prover generates response
    s = prover.step3_response(r, c)
    
    # Step 4: Verifier checks
    assert InteractiveProof.step4_verify(prover.public, t, c, s), "Interactive proof should verify"
    
    print("✓ Interactive proof works")


def test_non_interactive_proof():
    """Test that non-interactive proof works"""
    secret = 42
    prover = NonInteractiveProof(secret)
    
    # Generate complete proof in one go
    t, c, s = prover.generate_proof()
    
    # Verify the proof
    assert NonInteractiveProof.verify_proof(prover.public, t, c, s), "Non-interactive proof should verify"
    
    print("✓ Non-interactive proof works")


def test_fiat_shamir_security():
    """Test that Fiat-Shamir transformation is secure"""
    secret = 42
    prover = NonInteractiveProof(secret)
    
    # Generate a valid proof
    t, c, s = prover.generate_proof()
    
    # Try to cheat by changing the commitment
    fake_t = (t + 1) % P
    # This should fail because challenge won't match
    assert not NonInteractiveProof.verify_proof(prover.public, fake_t, c, s), \
        "Modified commitment should fail verification"
    
    # Try to cheat by changing the challenge
    fake_c = (c + 1) % (P - 1)
    # This should fail because challenge won't match hash
    assert not NonInteractiveProof.verify_proof(prover.public, t, fake_c, s), \
        "Modified challenge should fail verification"
    
    print("✓ Fiat-Shamir transformation is secure")


def test_deterministic_challenge():
    """Test that challenge is deterministic (same input = same challenge)"""
    secret = 42
    prover = NonInteractiveProof(secret)
    
    # Generate proof twice with same randomness
    random.seed(12345)
    proof1 = prover.generate_proof()
    
    random.seed(12345)
    proof2 = prover.generate_proof()
    
    # The proofs should be identical because challenge is deterministic
    assert proof1 == proof2, "Same randomness should give same proof"
    
    print("✓ Challenge generation is deterministic")


def test_comparison():
    """Test the comparison function"""
    stats = compare_proof_sizes()
    
    assert stats['interactive_rounds'] == 3, "Interactive proof has 3 rounds"
    assert stats['non_interactive_rounds'] == 0, "Non-interactive proof has 0 rounds"
    assert stats['interactive_elements'] == 3, "Interactive proof sends 3 elements"
    assert stats['non_interactive_elements'] == 3, "Non-interactive proof sends 3 elements"
    
    print("✓ Comparison works correctly")
    print(f"  Interactive: {stats['interactive_rounds']} rounds, {stats['interactive_elements']} elements")
    print(f"  Non-interactive: {stats['non_interactive_rounds']} rounds, {stats['non_interactive_elements']} elements")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 02: Interactive vs Non-Interactive Proofs")
    print("="*60 + "\n")
    
    try:
        test_interactive_proof()
        test_non_interactive_proof()
        test_fiat_shamir_security()
        test_deterministic_challenge()
        test_comparison()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You mastered Fiat-Shamir!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Interactive proofs require multiple rounds of communication")
        print("- Fiat-Shamir makes proofs non-interactive using hash functions")
        print("- Non-interactive proofs are crucial for blockchains")
        print("- Security comes from using hash of transcript as challenge")
        print("\nReady for SNARKs? Save this file to continue!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Challenge should be Hash(g, y, t) in non-interactive version")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your Fiat-Shamir implementation")

