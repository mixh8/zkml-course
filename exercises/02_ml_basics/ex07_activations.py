"""
Exercise 07: Activation Functions
Time: ~20 minutes

📚 Read:
- https://towardsdatascience.com/activation-functions-neural-networks-1cbd9f8d91d6
- https://eprint.iacr.org/2021/851.pdf (ZK-Friendly Activations)

📺 Watch:
- Activation Functions Explained

LEARNING OBJECTIVES:
- Implement common activation functions
- Understand why non-linearity matters
- Learn about ZK-friendly alternatives
- Understand the trade-offs for ZKML

Challenge: Standard activations (ReLU, Sigmoid) are EXPENSIVE in ZK!
Solution: Use polynomial approximations or lookup tables
"""

import math
from typing import List, Callable


def relu(x: float) -> float:
    """
    ReLU: Rectified Linear Unit
    Returns max(0, x)
    
    TODO: Implement ReLU
    """
    # TODO: Your code here
    pass


def sigmoid(x: float) -> float:
    """
    Sigmoid: 1 / (1 + e^(-x))
    Squashes input to range (0, 1)
    
    TODO: Implement sigmoid
    HINT: Use math.exp()
    """
    # TODO: Your code here
    pass


def tanh(x: float) -> float:
    """
    Tanh: Hyperbolic tangent
    Squashes input to range (-1, 1)
    
    TODO: Implement tanh
    tanh(x) = (e^x - e^(-x)) / (e^x + e^(-x))
    Or use math.tanh()
    """
    # TODO: Your code here
    pass


def softmax(values: List[float]) -> List[float]:
    """
    Softmax: Converts values to probability distribution
    softmax(x_i) = e^(x_i) / sum(e^(x_j))
    
    TODO: Implement softmax
    HINT: For numerical stability, subtract max value first
    """
    # TODO: Your code here
    pass


def polynomial_relu_approximation(x: float, degree: int = 2) -> float:
    """
    Approximate ReLU with a polynomial
    
    ReLU is problematic for ZK because it's not smooth (has a corner at 0)
    We can approximate it with: x^2 / (x^2 + 1) or similar
    
    TODO: Implement a polynomial approximation of ReLU
    One simple version: x^2 if x > 0 else 0
    Better version: x^2 / (1 + x^2) which is smooth
    
    HINT: This approximation is ZK-friendly because it's a polynomial!
    """
    # TODO: Your code here
    pass


def polynomial_sigmoid_approximation(x: float) -> float:
    """
    Approximate sigmoid with a polynomial
    
    Standard sigmoid uses exp() which is expensive in ZK.
    We can approximate it with polynomials.
    
    One approximation: 0.5 + 0.25 * x (linear)
    Better: 0.5 + 0.25 * x - 0.015625 * x^3 (cubic)
    
    TODO: Implement polynomial approximation of sigmoid
    Use the cubic approximation above
    """
    # TODO: Your code here
    pass


def compare_activations(activation_fn: Callable, values: List[float]) -> dict:
    """
    Compare activation function behavior
    
    TODO: Apply activation function to all values and return:
    - 'inputs': The input values
    - 'outputs': The activated values
    - 'mean': Mean of outputs
    - 'max': Max of outputs
    - 'min': Min of outputs
    """
    # TODO: Your code here
    pass


def count_operations_for_activation(activation_name: str, vector_size: int) -> dict:
    """
    Count operations needed for different activations
    
    TODO: Return operation counts for applying activation to a vector:
    
    For ReLU (standard):
    - Comparisons: vector_size (not easily expressible in arithmetic circuits!)
    - Multiplications: 0
    
    For Polynomial ReLU (x^2 / (1 + x^2)):
    - Multiplications: 2 * vector_size (x^2 and then divide)
    - Additions: vector_size
    
    For Sigmoid (standard):
    - Exponentiations: vector_size (very expensive!)
    
    For Polynomial Sigmoid:
    - Multiplications: 2 * vector_size (for x^3 term)
    - Additions: 2 * vector_size
    
    Return a dict with 'multiplications', 'additions', 'special_ops'
    """
    # TODO: Your code here
    pass


def approximate_relu_error(test_values: List[float]) -> float:
    """
    Calculate approximation error for polynomial ReLU
    
    TODO: 
    1. Apply both standard ReLU and polynomial approximation
    2. Calculate mean absolute error
    3. Return the error
    
    This helps us understand the accuracy trade-off!
    """
    # TODO: Your code here
    pass


class ActivationLayer:
    """
    A layer that applies an activation function
    """
    
    def __init__(self, activation_fn: Callable):
        """
        TODO: Store the activation function
        """
        # TODO: Your code here
        pass
    
    def forward(self, inputs: List[float]) -> List[float]:
        """
        Apply activation function to all inputs
        
        TODO: Apply self.activation to each element
        """
        # TODO: Your code here
        pass


# Tests
def test_relu():
    """Test ReLU activation"""
    assert relu(5) == 5, "ReLU(5) should be 5"
    assert relu(-3) == 0, "ReLU(-3) should be 0"
    assert relu(0) == 0, "ReLU(0) should be 0"
    print("✓ ReLU works")


def test_sigmoid():
    """Test sigmoid activation"""
    result = sigmoid(0)
    assert abs(result - 0.5) < 0.01, "Sigmoid(0) should be ~0.5"
    
    result = sigmoid(100)
    assert result > 0.99, "Sigmoid(100) should be ~1"
    
    result = sigmoid(-100)
    assert result < 0.01, "Sigmoid(-100) should be ~0"
    
    print("✓ Sigmoid works")


def test_softmax():
    """Test softmax activation"""
    values = [1.0, 2.0, 3.0]
    result = softmax(values)
    
    # Check that it sums to 1
    assert abs(sum(result) - 1.0) < 0.01, "Softmax should sum to 1"
    
    # Check that all values are positive
    assert all(x > 0 for x in result), "Softmax values should be positive"
    
    # Check that larger inputs give larger outputs
    assert result[2] > result[1] > result[0], "Larger inputs should give larger softmax values"
    
    print("✓ Softmax works")


def test_polynomial_approximations():
    """Test polynomial approximations"""
    # Test at a few points
    for x in [0.5, 1.0, 2.0]:
        standard = relu(x)
        approx = polynomial_relu_approximation(x)
        # Approximation should be close
        assert abs(standard - approx) < 2.0, f"ReLU approximation should be reasonable at x={x}"
    
    # Test sigmoid approximation
    for x in [-1.0, 0.0, 1.0]:
        standard = sigmoid(x)
        approx = polynomial_sigmoid_approximation(x)
        # Should be in similar range
        assert 0 <= approx <= 1, f"Sigmoid approximation should be in [0,1] at x={x}"
    
    print("✓ Polynomial approximations work")


def test_operation_counting():
    """Test operation counting"""
    counts = count_operations_for_activation('polynomial_relu', 100)
    
    assert 'multiplications' in counts
    assert counts['multiplications'] == 200  # 2 per element
    
    print("✓ Operation counting works")
    print(f"  Polynomial ReLU on 100 elements: {counts['multiplications']} multiplications")


def test_approximation_error():
    """Test approximation error calculation"""
    test_vals = [-2, -1, 0, 1, 2]
    error = approximate_relu_error(test_vals)
    
    assert isinstance(error, float), "Error should be a float"
    assert error >= 0, "Error should be non-negative"
    
    print("✓ Approximation error calculation works")
    print(f"  Mean absolute error: {error:.4f}")


def test_activation_layer():
    """Test activation layer"""
    layer = ActivationLayer(relu)
    inputs = [-2, -1, 0, 1, 2]
    outputs = layer.forward(inputs)
    
    expected = [0, 0, 0, 1, 2]
    assert outputs == expected, f"Expected {expected}, got {outputs}"
    
    print("✓ Activation layer works")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 07: Activation Functions")
    print("="*60 + "\n")
    
    try:
        test_relu()
        test_sigmoid()
        test_softmax()
        test_polynomial_approximations()
        test_operation_counting()
        test_approximation_error()
        test_activation_layer()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand activations!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Activation functions add non-linearity to neural networks")
        print("- Standard activations (ReLU, Sigmoid) are expensive in ZK")
        print("- Polynomial approximations are ZK-friendly")
        print("- There's a trade-off: accuracy vs circuit size")
        print("- For ZKML, we often use simpler activations or fewer layers")
        print("\nNext: Quantization and fixed-point arithmetic!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Check the mathematical formulas for each activation")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your implementations")

