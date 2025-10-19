"""
Exercise 08: Quantization and Fixed-Point Arithmetic
Time: ~25 minutes

📚 Read:
- https://arxiv.org/abs/2103.13630 (Quantization for Neural Networks)
- https://www.tensorflow.org/lite/performance/post_training_quantization

📺 Watch:
- Neural Network Quantization (15 min)
  https://www.youtube.com/watch?v=kw2fgzHIw3g

LEARNING OBJECTIVES:
- Convert floating-point to fixed-point representation
- Implement quantization for neural networks
- Understand precision trade-offs
- Prepare models for ZK circuits

Why quantization matters for ZKML:
- ZK circuits work with finite fields (integers)
- Floating-point is extremely expensive
- Fixed-point arithmetic is the standard approach
- Trade precision for efficiency
"""

from typing import Tuple
import math


class FixedPoint:
    """
    Fixed-point number representation
    
    Represents a number as: value = integer / (2^fractional_bits)
    Example: 3.5 with 8 fractional bits = 896 / 256 = 3.5
    """
    
    def __init__(self, value: float, fractional_bits: int = 8):
        """
        TODO: Convert float to fixed-point
        1. Store fractional_bits
        2. Store integer representation: int(value * 2^fractional_bits)
        
        HINT: self.int_value = int(value * (1 << fractional_bits))
        """
        # TODO: Your code here
        pass
    
    def to_float(self) -> float:
        """
        TODO: Convert back to float
        return int_value / (2^fractional_bits)
        """
        # TODO: Your code here
        pass
    
    def __add__(self, other: 'FixedPoint') -> 'FixedPoint':
        """
        TODO: Add two fixed-point numbers
        
        If they have same fractional_bits, just add the int_values!
        This is why fixed-point is great for ZK.
        """
        # TODO: Your code here
        pass
    
    def __mul__(self, other: 'FixedPoint') -> 'FixedPoint':
        """
        TODO: Multiply two fixed-point numbers
        
        Tricky: (a / 2^f) * (b / 2^f) = (a * b) / 2^(2f)
        So multiply int_values, then shift back by fractional_bits
        
        result = (self.int_value * other.int_value) >> self.fractional_bits
        """
        # TODO: Your code here
        pass
    
    def __repr__(self):
        return f"FixedPoint({self.to_float():.4f})"


def quantize_value(value: float, bits: int = 8, min_val: float = -128, max_val: float = 127) -> int:
    """
    Quantize a floating-point value to an integer
    
    TODO: Implement quantization:
    1. Clip value to [min_val, max_val]
    2. Scale to [0, 2^bits - 1]
    3. Round to nearest integer
    4. Return quantized value
    
    Formula: quantized = round((value - min_val) / (max_val - min_val) * (2^bits - 1))
    """
    # TODO: Your code here
    pass


def dequantize_value(quantized: int, bits: int = 8, min_val: float = -128, max_val: float = 127) -> float:
    """
    Convert quantized integer back to float
    
    TODO: Implement dequantization (inverse of quantize):
    value = quantized / (2^bits - 1) * (max_val - min_val) + min_val
    """
    # TODO: Your code here
    pass


def quantize_weights(weights: list, bits: int = 8) -> Tuple[list, float, float]:
    """
    Quantize all weights in a list
    
    TODO: Implement weight quantization:
    1. Find min and max of weights
    2. Quantize each weight to 'bits' bits
    3. Return (quantized_weights, min_val, max_val)
    
    We need to store min/max to dequantize later!
    """
    # TODO: Your code here
    pass


def calculate_quantization_error(original: list, bits: int = 8) -> float:
    """
    Calculate error introduced by quantization
    
    TODO: 
    1. Quantize the values
    2. Dequantize them back
    3. Calculate mean squared error: mean((original - dequantized)^2)
    """
    # TODO: Your code here
    pass


class QuantizedLinearLayer:
    """
    A linear layer that uses quantized weights
    """
    
    def __init__(self, weights: list, bias: list, weight_bits: int = 8, activation_bits: int = 8):
        """
        TODO: Initialize quantized layer:
        1. Quantize weights and store min/max
        2. Quantize bias
        3. Store bit precision for activations
        """
        # TODO: Your code here
        pass
    
    def forward(self, inputs: list) -> list:
        """
        TODO: Perform quantized forward pass:
        1. Quantize inputs
        2. Perform matrix multiplication with quantized values
        3. Add quantized bias
        4. Dequantize output
        """
        # TODO: Your code here
        pass


def compare_precision_levels(value: float, bit_levels: list) -> dict:
    """
    Compare quantization at different bit precisions
    
    TODO: For each bit level in bit_levels:
    1. Quantize value
    2. Dequantize it
    3. Calculate error
    4. Return dict mapping bits -> error
    
    This shows the accuracy/efficiency trade-off!
    """
    # TODO: Your code here
    pass


def estimate_circuit_savings(original_weights: list, quantize_to_bits: int) -> dict:
    """
    Estimate circuit size savings from quantization
    
    TODO: Return a dict with:
    - 'original_bits': 32 (assuming float32)
    - 'quantized_bits': quantize_to_bits
    - 'compression_ratio': original_bits / quantized_bits
    - 'space_savings': 1 - (quantized_bits / original_bits)
    
    Smaller numbers = smaller circuits = faster proofs!
    """
    # TODO: Your code here
    pass


# Tests
def test_fixed_point_basic():
    """Test basic fixed-point operations"""
    a = FixedPoint(3.5, fractional_bits=8)
    assert abs(a.to_float() - 3.5) < 0.01, "Fixed-point should preserve value"
    
    b = FixedPoint(2.25, fractional_bits=8)
    c = a + b
    assert abs(c.to_float() - 5.75) < 0.01, "Fixed-point addition should work"
    
    d = a * b
    assert abs(d.to_float() - 7.875) < 0.1, "Fixed-point multiplication should work"
    
    print("✓ Fixed-point arithmetic works")


def test_quantization():
    """Test value quantization"""
    # Test quantizing to 8 bits
    value = 50.0
    quantized = quantize_value(value, bits=8, min_val=-128, max_val=127)
    dequantized = dequantize_value(quantized, bits=8, min_val=-128, max_val=127)
    
    # Should be close to original
    assert abs(value - dequantized) < 1.0, "Quantization error should be small"
    
    print("✓ Quantization works")
    print(f"  {value} -> {quantized} -> {dequantized:.2f}")


def test_weight_quantization():
    """Test weight quantization"""
    weights = [0.1, -0.5, 0.8, -0.3, 0.6]
    quantized, min_val, max_val = quantize_weights(weights, bits=8)
    
    assert len(quantized) == len(weights), "Should quantize all weights"
    assert all(isinstance(q, int) for q in quantized), "Quantized values should be integers"
    
    print("✓ Weight quantization works")


def test_quantization_error():
    """Test error calculation"""
    values = [1.5, 2.7, -0.3, 4.2, -1.8]
    
    error_8bit = calculate_quantization_error(values, bits=8)
    error_4bit = calculate_quantization_error(values, bits=4)
    
    # Lower bits = higher error
    assert error_4bit > error_8bit, "4-bit should have more error than 8-bit"
    
    print("✓ Quantization error calculation works")
    print(f"  8-bit error: {error_8bit:.6f}")
    print(f"  4-bit error: {error_4bit:.6f}")


def test_precision_comparison():
    """Test precision comparison"""
    value = 3.14159
    bit_levels = [4, 8, 16]
    comparison = compare_precision_levels(value, bit_levels)
    
    # More bits = less error
    assert comparison[4] > comparison[8], "4-bit should have more error than 8-bit"
    assert comparison[8] > comparison[16], "8-bit should have more error than 16-bit"
    
    print("✓ Precision comparison works")
    for bits, error in sorted(comparison.items()):
        print(f"  {bits}-bit: error = {error:.6f}")


def test_circuit_savings():
    """Test circuit savings estimation"""
    weights = [0.1] * 100
    savings = estimate_circuit_savings(weights, quantize_to_bits=8)
    
    assert savings['compression_ratio'] == 4.0, "32-bit to 8-bit should be 4x compression"
    assert savings['space_savings'] == 0.75, "Should save 75% space"
    
    print("✓ Circuit savings estimation works")
    print(f"  Compression ratio: {savings['compression_ratio']}x")
    print(f"  Space savings: {savings['space_savings']*100:.0f}%")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 08: Quantization and Fixed-Point Arithmetic")
    print("="*60 + "\n")
    
    try:
        test_fixed_point_basic()
        test_quantization()
        test_weight_quantization()
        test_quantization_error()
        test_precision_comparison()
        test_circuit_savings()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand quantization!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- ZK circuits need integer arithmetic (finite fields)")
        print("- Fixed-point is the standard approach for ZKML")
        print("- Quantization trades accuracy for efficiency")
        print("- 8-bit quantization often sufficient for inference")
        print("- Smaller numbers = smaller circuits = faster proofs")
        print("\nNext: Model compression techniques!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Remember to handle the scaling factors correctly")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your quantization formulas")

