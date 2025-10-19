"""
Exercise 03: Understanding SNARKs
Time: ~25 minutes

📚 Read:
- https://medium.com/@VitalikButerin/quadratic-arithmetic-programs-from-zero-to-hero-f6d558cea649
- https://arxiv.org/abs/1906.07221 (Why and How zk-SNARK Works)

📺 Watch:
- Introduction to SNARKs (20 min)
  https://www.youtube.com/watch?v=jr95o_k_SwI

LEARNING OBJECTIVES:
- Understand SNARK: Succinct, Non-interactive, ARgument of Knowledge
- Learn R1CS (Rank-1 Constraint System) representation
- Create simple constraints
- Convert programs to constraint systems

SNARKs are special ZK proofs that are:
- Succinct: Proof size is small and verification is fast
- Non-interactive: No back-and-forth needed
- Argument: Computationally sound (not information-theoretically)
- of Knowledge: Prover must "know" a witness
"""

from typing import List, Tuple
import numpy as np


class R1CS:
    """
    Rank-1 Constraint System (R1CS)
    
    Each constraint has form: (A·s) * (B·s) = (C·s)
    where s is the solution vector (witness)
    
    Example: To prove you know x such that x^2 = 9
    Variables: [1, x, out]  (1 is always included for constants)
    Constraint: x * x = out
    """
    
    def __init__(self, num_variables: int):
        self.num_variables = num_variables
        self.constraints: List[Tuple[List[int], List[int], List[int]]] = []
    
    def add_constraint(self, A: List[int], B: List[int], C: List[int]):
        """
        Add a constraint: (A·s) * (B·s) = (C·s)
        
        A, B, C are coefficient vectors of length num_variables
        """
        assert len(A) == self.num_variables, f"A must have {self.num_variables} elements"
        assert len(B) == self.num_variables, f"B must have {self.num_variables} elements"
        assert len(C) == self.num_variables, f"C must have {self.num_variables} elements"
        self.constraints.append((A, B, C))
    
    def verify_witness(self, witness: List[int]) -> bool:
        """
        Verify that a witness satisfies all constraints
        
        TODO: Implement witness verification
        For each constraint (A, B, C):
        1. Compute a = A · witness (dot product)
        2. Compute b = B · witness
        3. Compute c = C · witness
        4. Check that a * b = c
        5. Return True if all constraints satisfied
        
        HINT: Use numpy dot product or manual multiplication
        """
        # TODO: Your code here
        pass


def create_multiplication_circuit(x: int, y: int) -> Tuple[R1CS, List[int]]:
    """
    Create an R1CS for: out = x * y
    
    Variables: [1, x, y, out]
    Constraint: x * y = out
    
    TODO: Implement this circuit:
    1. Create R1CS with 4 variables
    2. Add constraint where:
       - A has coefficient 1 for x (position 1)
       - B has coefficient 1 for y (position 2)
       - C has coefficient 1 for out (position 3)
    3. Create witness [1, x, y, x*y]
    4. Return (r1cs, witness)
    
    HINT: A = [0, 1, 0, 0] means "select x"
    """
    # TODO: Your code here
    pass


def create_square_circuit(x: int) -> Tuple[R1CS, List[int]]:
    """
    Create an R1CS for: out = x^2
    
    Variables: [1, x, out]
    Constraint: x * x = out
    
    TODO: Implement this circuit:
    1. Create R1CS with 3 variables
    2. Add constraint for x * x = out
    3. Create witness [1, x, x^2]
    4. Return (r1cs, witness)
    """
    # TODO: Your code here
    pass


def create_quadratic_equation(x: int, a: int, b: int, c: int) -> Tuple[R1CS, List[int]]:
    """
    Create an R1CS for: a*x^2 + b*x + c = out
    
    This requires multiple constraints!
    Variables: [1, x, x^2, b*x, a*x^2, a*x^2+b*x, out]
    
    Constraints:
    1. x * x = x^2
    2. b * x = b*x
    3. a * x^2 = a*x^2
    4. a*x^2 + b*x = a*x^2+b*x
    5. a*x^2+b*x + c = out
    
    TODO: Implement this multi-constraint circuit
    This shows how complex computations are broken down!
    
    HINT: You'll need 7 variables and 5 constraints
    HINT: For addition, use the pattern: 1*var1 + 1*var2 = result
    """
    # TODO: Your code here
    pass


def count_constraints_for_operations():
    """
    Count how many constraints different operations need
    
    TODO: Return a dict with constraint counts:
    - 'addition': How many constraints for a + b = c?
    - 'multiplication': How many constraints for a * b = c?
    - 'square': How many constraints for a^2 = c?
    - 'cube': How many constraints for a^3 = c?
    
    HINT: Addition is FREE in R1CS (can be done in the same constraint)!
    HINT: Multiplication needs 1 constraint
    HINT: For cube: need x^2 first, then x^2 * x
    """
    # TODO: Your code here
    pass


# Tests
def test_r1cs_verification():
    """Test that R1CS verification works"""
    # Simple multiplication: 3 * 4 = 12
    r1cs = R1CS(4)  # [1, x, y, out]
    r1cs.add_constraint(
        [0, 1, 0, 0],  # A: select x
        [0, 0, 1, 0],  # B: select y
        [0, 0, 0, 1]   # C: select out
    )
    
    # Valid witness
    valid_witness = [1, 3, 4, 12]
    assert r1cs.verify_witness(valid_witness), "Valid witness should verify"
    
    # Invalid witness
    invalid_witness = [1, 3, 4, 11]
    assert not r1cs.verify_witness(invalid_witness), "Invalid witness should fail"
    
    print("✓ R1CS verification works")


def test_multiplication_circuit():
    """Test multiplication circuit"""
    x, y = 5, 7
    r1cs, witness = create_multiplication_circuit(x, y)
    
    assert len(witness) == 4, "Witness should have 4 elements"
    assert witness[0] == 1, "First element should be 1"
    assert witness[1] == x, "Second element should be x"
    assert witness[2] == y, "Third element should be y"
    assert witness[3] == x * y, "Fourth element should be x*y"
    assert r1cs.verify_witness(witness), "Multiplication witness should verify"
    
    print("✓ Multiplication circuit works")


def test_square_circuit():
    """Test square circuit"""
    x = 9
    r1cs, witness = create_square_circuit(x)
    
    assert len(witness) == 3, "Witness should have 3 elements"
    assert witness[2] == x * x, "Result should be x^2"
    assert r1cs.verify_witness(witness), "Square witness should verify"
    
    print("✓ Square circuit works")


def test_quadratic_equation():
    """Test quadratic equation circuit"""
    # Test: 2*x^2 + 3*x + 1 where x = 4
    x, a, b, c = 4, 2, 3, 1
    expected = a * x * x + b * x + c  # = 2*16 + 3*4 + 1 = 45
    
    r1cs, witness = create_quadratic_equation(x, a, b, c)
    
    assert witness[-1] == expected, f"Result should be {expected}"
    assert r1cs.verify_witness(witness), "Quadratic witness should verify"
    
    print("✓ Quadratic equation circuit works")


def test_constraint_counting():
    """Test constraint counting"""
    counts = count_constraints_for_operations()
    
    assert counts['addition'] == 0, "Addition should be free (0 constraints)"
    assert counts['multiplication'] == 1, "Multiplication needs 1 constraint"
    assert counts['square'] == 1, "Square needs 1 constraint"
    assert counts['cube'] == 2, "Cube needs 2 constraints (x^2, then x^2*x)"
    
    print("✓ Constraint counting is correct")
    print(f"  Addition: {counts['addition']} constraints")
    print(f"  Multiplication: {counts['multiplication']} constraint(s)")
    print(f"  Square: {counts['square']} constraint(s)")
    print(f"  Cube: {counts['cube']} constraints")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 03: Understanding SNARKs and R1CS")
    print("="*60 + "\n")
    
    try:
        test_r1cs_verification()
        test_multiplication_circuit()
        test_square_circuit()
        test_quadratic_equation()
        test_constraint_counting()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand R1CS!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- R1CS constraints have form: (A·s) * (B·s) = (C·s)")
        print("- Addition is FREE (can combine in one constraint)")
        print("- Multiplication costs 1 constraint")
        print("- Complex computations need multiple constraints")
        print("- Circuit size directly impacts proof size and time")
        print("\nThis is the foundation of SNARKs! Next: Arithmetic circuits!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Remember (A·s) * (B·s) = (C·s)")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your constraint construction")

