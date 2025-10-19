"""
Exercise 04: Arithmetic Circuits
Time: ~25 minutes

📚 Read:
- https://www.zeroknowledgeblog.com/index.php/the-pinocchio-protocol/arithmetic-circuits
- https://learn.0xparc.org/materials/circom/learning-group-1/circom-1/

📺 Watch:
- Arithmetic Circuits for ZK

LEARNING OBJECTIVES:
- Understand arithmetic circuits as directed acyclic graphs (DAGs)
- Convert programs to arithmetic circuits
- Optimize circuit depth and size
- Prepare for Circom

An arithmetic circuit is a computational model that:
- Has input wires, intermediate wires, and output wires
- Has gates that perform operations (usually + and *)
- Is represented as a DAG (Directed Acyclic Graph)
- Forms the basis for SNARKs
"""

from typing import List, Dict, Tuple, Set
from dataclasses import dataclass
from enum import Enum


class GateType(Enum):
    """Types of gates in our circuit"""
    ADD = "add"
    MUL = "mul"
    CONST = "const"
    INPUT = "input"


@dataclass
class Gate:
    """Represents a gate in the arithmetic circuit"""
    gate_type: GateType
    inputs: List[int]  # Wire indices that are inputs to this gate
    output: int  # Wire index for output
    value: int = 0  # For constants


class ArithmeticCircuit:
    """
    An arithmetic circuit over a finite field
    
    Wires are numbered starting from 0
    Gates connect wires and perform operations
    """
    
    def __init__(self):
        self.gates: List[Gate] = []
        self.num_wires = 0
        self.input_wires: List[int] = []
        self.output_wires: List[int] = []
    
    def add_input(self) -> int:
        """
        Add an input wire
        
        TODO: Implement this:
        1. Create a new wire index
        2. Add it to input_wires list
        3. Add an INPUT gate
        4. Return the wire index
        """
        # TODO: Your code here
        pass
    
    def add_constant(self, value: int) -> int:
        """
        Add a constant wire
        
        TODO: Implement this:
        1. Create a new wire index
        2. Add a CONST gate with the given value
        3. Return the wire index
        """
        # TODO: Your code here
        pass
    
    def add_gate(self, gate_type: GateType, input_wires: List[int]) -> int:
        """
        Add a gate to the circuit
        
        TODO: Implement this:
        1. Create a new wire index for the output
        2. Create a Gate object
        3. Add it to gates list
        4. Return the output wire index
        
        HINT: ADD gates take 2 inputs, MUL gates take 2 inputs
        """
        # TODO: Your code here
        pass
    
    def evaluate(self, inputs: List[int]) -> Dict[int, int]:
        """
        Evaluate the circuit with given inputs
        
        TODO: Implement circuit evaluation:
        1. Create a dict mapping wire -> value
        2. Set input wire values from inputs list
        3. Process gates in order, computing output values
        4. Return the complete wire assignment
        
        HINT: For ADD gate: output = input1 + input2
        HINT: For MUL gate: output = input1 * input2
        """
        # TODO: Your code here
        pass
    
    def mark_output(self, wire: int):
        """Mark a wire as an output wire"""
        self.output_wires.append(wire)
    
    def get_circuit_stats(self) -> Dict[str, int]:
        """
        Get statistics about the circuit
        
        TODO: Return a dict with:
        - 'num_gates': Total number of gates
        - 'num_mul_gates': Number of multiplication gates
        - 'num_add_gates': Number of addition gates
        - 'num_wires': Total number of wires
        - 'depth': Maximum depth (longest path from input to output)
        """
        # TODO: Your code here
        pass


def build_multiply_circuit(x: int, y: int) -> Tuple[ArithmeticCircuit, int]:
    """
    Build circuit for: out = x * y
    
    TODO: Implement this simple circuit:
    1. Create an ArithmeticCircuit
    2. Add two input wires
    3. Add a MUL gate connecting them
    4. Mark output wire
    5. Return (circuit, output_wire)
    """
    # TODO: Your code here
    pass


def build_square_circuit(x: int) -> Tuple[ArithmeticCircuit, int]:
    """
    Build circuit for: out = x^2
    
    TODO: Build circuit that squares the input
    """
    # TODO: Your code here
    pass


def build_polynomial_circuit(x: int, coefficients: List[int]) -> Tuple[ArithmeticCircuit, int]:
    """
    Build circuit for polynomial: c0 + c1*x + c2*x^2 + c3*x^3 + ...
    
    TODO: Build a circuit that evaluates a polynomial
    1. Add input for x
    2. Add constants for coefficients
    3. Compute powers of x (x, x^2, x^3, ...)
    4. Multiply each power by its coefficient
    5. Add all terms together
    6. Return circuit
    
    Example: [1, 2, 3] means 1 + 2*x + 3*x^2
    
    HINT: Use Horner's method for efficiency: ((c3*x + c2)*x + c1)*x + c0
    """
    # TODO: Your code here
    pass


def optimize_circuit(operations: List[Tuple[str, List[int]]]) -> int:
    """
    Count the minimum number of multiplication gates needed
    
    Given a list of operations, figure out the optimal circuit size.
    Operations are like: [('mul', [0, 1]), ('add', [2, 3]), ...]
    
    TODO: Count multiplications (they're expensive in ZK!)
    Addition is free, so only count 'mul' operations.
    
    HINT: This is a simplified version - just count 'mul' operations
    """
    # TODO: Your code here
    pass


def compare_polynomial_methods(degree: int) -> Dict[str, int]:
    """
    Compare different methods of computing x^n
    
    TODO: Compare:
    1. Naive: x * x * x * ... (n-1 multiplications)
    2. Repeated squaring: Much more efficient!
    
    For x^8:
    - Naive: x*x*x*x*x*x*x*x = 7 multiplications
    - Squaring: x^2 = x*x, x^4 = x^2*x^2, x^8 = x^4*x^4 = 3 multiplications!
    
    Return dict with 'naive' and 'optimized' multiplication counts
    """
    # TODO: Your code here
    pass


# Tests
def test_multiply_circuit():
    """Test multiplication circuit"""
    circuit, output = build_multiply_circuit(5, 7)
    wire_values = circuit.evaluate([5, 7])
    
    assert wire_values[output] == 35, "5 * 7 should be 35"
    
    stats = circuit.get_circuit_stats()
    assert stats['num_mul_gates'] == 1, "Should have 1 multiplication gate"
    
    print("✓ Multiplication circuit works")


def test_square_circuit():
    """Test square circuit"""
    circuit, output = build_square_circuit(9)
    wire_values = circuit.evaluate([9])
    
    assert wire_values[output] == 81, "9^2 should be 81"
    
    print("✓ Square circuit works")


def test_polynomial_circuit():
    """Test polynomial circuit: 1 + 2x + 3x^2"""
    coeffs = [1, 2, 3]
    x = 2
    expected = 1 + 2*2 + 3*4  # = 1 + 4 + 12 = 17
    
    circuit, output = build_polynomial_circuit(x, coeffs)
    wire_values = circuit.evaluate([x])
    
    assert wire_values[output] == expected, f"Result should be {expected}"
    
    print("✓ Polynomial circuit works")


def test_circuit_optimization():
    """Test circuit optimization"""
    # These operations contain 3 multiplications and 2 additions
    ops = [
        ('mul', [0, 1]),
        ('add', [2, 3]),
        ('mul', [4, 5]),
        ('add', [6, 7]),
        ('mul', [8, 9])
    ]
    
    mul_count = optimize_circuit(ops)
    assert mul_count == 3, "Should count 3 multiplications"
    
    print("✓ Circuit optimization works")


def test_polynomial_efficiency():
    """Test efficiency comparison"""
    comparison = compare_polynomial_methods(8)
    
    assert comparison['naive'] == 7, "Naive x^8 should need 7 multiplications"
    assert comparison['optimized'] <= 3, "Optimized x^8 should need ≤3 multiplications"
    
    print("✓ Polynomial efficiency comparison works")
    print(f"  x^8 - Naive: {comparison['naive']} muls, Optimized: {comparison['optimized']} muls")
    print(f"  Savings: {comparison['naive'] - comparison['optimized']} multiplications!")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 04: Arithmetic Circuits")
    print("="*60 + "\n")
    
    try:
        test_multiply_circuit()
        test_square_circuit()
        test_polynomial_circuit()
        test_circuit_optimization()
        test_polynomial_efficiency()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You master arithmetic circuits!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Circuits are DAGs with gates and wires")
        print("- Addition is cheap, multiplication is expensive")
        print("- Circuit depth affects computation time")
        print("- Circuit size affects proof size")
        print("- Optimization is crucial for practical ZKML")
        print("\nNext: Your first real Circom circuit!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Build circuits step by step, connecting wires through gates")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your circuit construction logic")

