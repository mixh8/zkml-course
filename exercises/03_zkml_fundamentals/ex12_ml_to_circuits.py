"""
Exercise 12: Converting ML to Circuits
Time: ~30 minutes

📚 Read:
- https://0xparc.org/blog/zk-mnist
- ML Models as Arithmetic Circuits

📺 Watch:
- Converting Neural Networks to Circuits

LEARNING OBJECTIVES:
- Transform neural network layers into arithmetic circuits
- Handle matrix operations in circuits
- Optimize constraint count
- Build complete ML circuit

This is the heart of ZKML: representing ML inference as a circuit!
"""

from typing import List, Tuple, Dict


class CircuitBuilder:
    """Helper class to build arithmetic circuits"""
    
    def __init__(self):
        self.constraints = []
        self.next_wire = 0
        
    def new_wire(self) -> int:
        """Allocate a new wire"""
        wire = self.next_wire
        self.next_wire += 1
        return wire
    
    def add_constraint(self, constraint_type: str, inputs: List[int], output: int):
        """Add a constraint to the circuit"""
        self.constraints.append({
            'type': constraint_type,
            'inputs': inputs,
            'output': output
        })


def linear_layer_to_circuit(input_size: int, output_size: int) -> Dict:
    """
    Convert a linear layer to an arithmetic circuit
    
    Linear layer: y = W @ x + b
    Where W is output_size × input_size, x is input_size, b is output_size
    
    TODO: Build circuit for linear layer:
    1. For each output neuron:
       - Multiply each input by weight (input_size multiplications)
       - Sum results (input_size - 1 additions)  
       - Add bias (1 addition)
    2. Count total constraints
    3. Return dict with 'mul_gates', 'add_gates', 'total_constraints'
    
    HINT: Each multiplication is 1 constraint, additions can be combined
    """
    # TODO: Your code here
    pass


def relu_to_circuit(input_size: int, method: str = 'comparison') -> Dict:
    """
    Convert ReLU activation to circuit
    
    ReLU is tricky! Several approaches:
    1. Comparison-based: Check if x > 0 (needs special gates)
    2. Polynomial approximation: x^2 / (1 + x^2) (cheaper!)
    
    TODO: Calculate circuit size for ReLU:
    - If 'comparison': Expensive, ~5 constraints per element
    - If 'polynomial': 2 multiplications per element
    
    Return dict with constraint counts
    """
    # TODO: Your code here
    pass


def neural_network_to_circuit(layer_sizes: List[int], activation: str = 'relu') -> Dict:
    """
    Convert entire neural network to circuit
    
    TODO: For network with given layer sizes:
    1. Count constraints for each linear layer
    2. Count constraints for each activation
    3. Sum totals
    4. Return detailed breakdown
    
    Example: [784, 128, 10] with ReLU
    - Layer 1: 784 * 128 = 100,352 multiplications
    - ReLU 1: 128 * 2 = 256 multiplications (polynomial)
    - Layer 2: 128 * 10 = 1,280 multiplications
    - Total: ~101,888 constraints
    """
    # TODO: Your code here
    pass


def optimize_circuit(circuit_info: Dict) -> Dict:
    """
    Suggest optimizations for circuit
    
    TODO: Analyze circuit and suggest:
    - Use polynomial activations instead of ReLU
    - Reduce layer sizes (pruning)
    - Use lower precision (quantization)
    - Remove unnecessary operations
    
    Return dict with optimization suggestions
    """
    # TODO: Your code here
    pass


def build_simple_perceptron_circuit() -> CircuitBuilder:
    """
    Build a complete circuit for a single perceptron: y = w1*x1 + w2*x2 + b
    
    TODO: Use CircuitBuilder to create:
    1. Input wires for x1, x2, w1, w2, b
    2. Multiplication constraints for w1*x1 and w2*x2
    3. Addition constraints for sum
    4. Return the builder
    
    This is a concrete example of circuit construction!
    """
    # TODO: Your code here
    pass


# Tests
def test_linear_layer_circuit():
    """Test linear layer to circuit conversion"""
    circuit = linear_layer_to_circuit(input_size=10, output_size=5)
    
    # Should have 10*5=50 multiplications for weights
    assert circuit['mul_gates'] == 50, "Should have 50 multiplication gates"
    
    # Each output: 10 muls + additions + bias
    assert circuit['total_constraints'] > 50, "Should have more than just multiplications"
    
    print("✓ Linear layer to circuit works")
    print(f"  10 -> 5 layer: {circuit['total_constraints']} constraints")


def test_relu_circuit():
    """Test ReLU to circuit conversion"""
    # Comparison-based (expensive)
    circuit1 = relu_to_circuit(100, method='comparison')
    
    # Polynomial (cheaper)
    circuit2 = relu_to_circuit(100, method='polynomial')
    
    assert circuit2['total_constraints'] < circuit1['total_constraints'], \
        "Polynomial should be cheaper than comparison"
    
    print("✓ ReLU to circuit works")
    print(f"  Comparison ReLU: {circuit1['total_constraints']} constraints")
    print(f"  Polynomial ReLU: {circuit2['total_constraints']} constraints")


def test_neural_network_circuit():
    """Test full neural network to circuit"""
    # Small MNIST-like network
    circuit = neural_network_to_circuit([784, 128, 10], activation='relu')
    
    assert 'total_constraints' in circuit
    assert circuit['total_constraints'] > 100_000, "MNIST network should be large"
    
    print("✓ Neural network to circuit works")
    print(f"  [784, 128, 10] network: {circuit['total_constraints']:,} constraints")


def test_circuit_optimization():
    """Test circuit optimization suggestions"""
    circuit = {'total_constraints': 500_000, 'mul_gates': 400_000}
    optimizations = optimize_circuit(circuit)
    
    assert 'suggestions' in optimizations
    assert len(optimizations['suggestions']) > 0
    
    print("✓ Circuit optimization works")
    print("  Suggestions:")
    for sugg in optimizations['suggestions']:
        print(f"    - {sugg}")


def test_perceptron_circuit():
    """Test building a simple perceptron circuit"""
    circuit = build_simple_perceptron_circuit()
    
    assert circuit.next_wire > 0, "Should have allocated wires"
    assert len(circuit.constraints) > 0, "Should have constraints"
    
    # Should have 2 multiplications and additions
    mul_count = sum(1 for c in circuit.constraints if c['type'] == 'mul')
    assert mul_count == 2, "Perceptron should have 2 multiplications"
    
    print("✓ Perceptron circuit works")
    print(f"  Wires: {circuit.next_wire}")
    print(f"  Constraints: {len(circuit.constraints)}")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 12: Converting ML to Circuits")
    print("="*60 + "\n")
    
    try:
        test_linear_layer_circuit()
        test_relu_circuit()
        test_neural_network_circuit()
        test_circuit_optimization()
        test_perceptron_circuit()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can convert ML to circuits!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Each matrix multiplication = many constraints")
        print("- Activations add significant overhead")
        print("- Polynomial activations are ZK-friendly")
        print("- Circuit size directly impacts proof time")
        print("- Optimization is crucial for practical ZKML")
        print("\nNext: Witness generation!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

