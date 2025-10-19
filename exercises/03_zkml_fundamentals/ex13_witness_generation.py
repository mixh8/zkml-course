"""
Exercise 13: Witness Generation
Time: ~30 minutes

LEARNING OBJECTIVES:
- Generate witness from ML model inputs
- Compute intermediate values
- Serialize witness data
- Understand the prover's computation

The witness contains ALL intermediate values in the circuit.
The prover computes this, then generates a proof using it.
"""

from typing import List, Dict
import json


class WitnessGenerator:
    """Generate witness for ML inference circuit"""
    
    def __init__(self):
        self.values = {}  # wire_id -> value
        self.next_wire_id = 0
    
    def add_value(self, value: float) -> int:
        """
        Add a value and return its wire ID
        
        TODO: Assign value to next wire ID
        """
        # TODO: Your code here
        pass
    
    def get_value(self, wire_id: int) -> float:
        """Get value for a wire"""
        return self.values.get(wire_id)


def generate_linear_layer_witness(inputs: List[float], 
                                  weights: List[List[float]], 
                                  bias: List[float]) -> Dict:
    """
    Generate witness for linear layer computation
    
    TODO: Compute y = W @ x + b and track ALL intermediate values:
    1. Store input values
    2. Compute each weight * input product
    3. Sum products for each output
    4. Add bias
    5. Return dict mapping wire_ids to values
    
    This is what the prover actually computes!
    """
    # TODO: Your code here
    pass


def generate_neural_network_witness(input_data: List[float],
                                    weights_per_layer: List[List[List[float]]],
                                    biases_per_layer: List[List[float]]) -> Dict:
    """
    Generate complete witness for neural network
    
    TODO: For each layer:
    1. Generate witness for linear transformation
    2. Generate witness for activation
    3. Use output as input to next layer
    4. Return complete witness
    """
    # TODO: Your code here
    pass


def serialize_witness(witness: Dict, output_file: str):
    """
    Serialize witness to file
    
    TODO: Convert witness to JSON and save
    Circom expects format: {"values": [val0, val1, val2, ...]}
    """
    # TODO: Your code here
    pass


def validate_witness(witness: Dict, circuit_constraints: List) -> bool:
    """
    Validate that witness satisfies all constraints
    
    TODO: For each constraint:
    1. Get input wire values
    2. Compute expected output
    3. Check against actual output value
    4. Return True if all constraints satisfied
    
    This is what the verifier checks (symbolically)!
    """
    # TODO: Your code here
    pass


# Tests
def test_witness_generator():
    """Test basic witness generation"""
    gen = WitnessGenerator()
    
    wire0 = gen.add_value(3.14)
    wire1 = gen.add_value(2.71)
    
    assert gen.get_value(wire0) == 3.14
    assert gen.get_value(wire1) == 2.71
    
    print("✓ Witness generator works")


def test_linear_layer_witness():
    """Test linear layer witness generation"""
    inputs = [1.0, 2.0]
    weights = [[0.5, 0.3], [0.2, 0.7]]
    bias = [0.1, 0.2]
    
    witness = generate_linear_layer_witness(inputs, weights, bias)
    
    # Should have values for inputs, products, sums, and outputs
    assert len(witness) > len(inputs), "Should have intermediate values"
    
    print("✓ Linear layer witness generation works")
    print(f"  Generated {len(witness)} wire values")


def test_network_witness():
    """Test full network witness generation"""
    input_data = [1.0, 2.0, 3.0]
    
    # Simple 2-layer network: 3 -> 2 -> 1
    weights = [
        [[0.1, 0.2, 0.3], [0.4, 0.5, 0.6]],  # Layer 1: 3->2
        [[0.7, 0.8]]  # Layer 2: 2->1
    ]
    biases = [
        [0.1, 0.2],  # Layer 1
        [0.3]  # Layer 2
    ]
    
    witness = generate_neural_network_witness(input_data, weights, biases)
    
    assert len(witness) > 0, "Should generate witness"
    
    print("✓ Network witness generation works")


def test_witness_serialization():
    """Test witness serialization"""
    witness = {0: 1.0, 1: 2.0, 2: 3.0}
    
    serialize_witness(witness, "test_witness.json")
    
    # Read back
    with open("test_witness.json", "r") as f:
        data = json.load(f)
    
    assert "values" in data or len(data) > 0
    
    print("✓ Witness serialization works")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 13: Witness Generation")
    print("="*60 + "\n")
    
    try:
        test_witness_generator()
        test_linear_layer_witness()
        test_network_witness()
        test_witness_serialization()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You can generate witnesses!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Witness = all intermediate computation values")
        print("- Prover computes witness from inputs + model")
        print("- Witness must satisfy ALL circuit constraints")
        print("- Witness is private (not shared with verifier)")
        print("\nNext: Proof generation!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

