"""
Exercise 10: Matrix Operations in Finite Fields
Time: ~25 minutes

📚 Read:
- https://en.wikipedia.org/wiki/Finite_field_arithmetic
- Modular arithmetic primer

📺 Watch:
- Finite Field Arithmetic for ZK

LEARNING OBJECTIVES:
- Perform arithmetic in finite fields
- Implement modular matrix multiplication
- Understand field characteristics
- Prepare for ZK circuit operations

ZK circuits operate in finite fields (integers modulo a prime p).
All operations must be done modulo p!

Common primes used in ZK:
- Baby Jubjub: 21888242871839275222246405745257275088548364400416034343698204186575808495617
- BN254: Similar large prime
- For this exercise: We'll use p = 2^31 - 1 (Mersenne prime)
"""

# Use a reasonable-sized prime for educational purposes
P = 2**31 - 1  # 2147483647


def mod_add(a: int, b: int, p: int = P) -> int:
    """
    Add two numbers in finite field
    
    TODO: Return (a + b) mod p
    """
    # TODO: Your code here
    pass


def mod_sub(a: int, b: int, p: int = P) -> int:
    """
    Subtract two numbers in finite field
    
    TODO: Return (a - b) mod p
    Make sure result is positive!
    """
    # TODO: Your code here
    pass


def mod_mul(a: int, b: int, p: int = P) -> int:
    """
    Multiply two numbers in finite field
    
    TODO: Return (a * b) mod p
    """
    # TODO: Your code here
    pass


def mod_inv(a: int, p: int = P) -> int:
    """
    Find multiplicative inverse of a in finite field
    
    Find x such that (a * x) mod p = 1
    
    TODO: Implement using extended Euclidean algorithm or Fermat's little theorem
    Fermat's little theorem: a^(p-1) = 1 (mod p) for prime p
    Therefore: a^(-1) = a^(p-2) (mod p)
    
    HINT: Use Python's built-in pow(a, p-2, p)
    """
    # TODO: Your code here
    pass


def mod_div(a: int, b: int, p: int = P) -> int:
    """
    Divide two numbers in finite field
    
    Division is multiplication by inverse: a / b = a * b^(-1)
    
    TODO: Compute a * mod_inv(b, p) mod p
    """
    # TODO: Your code here
    pass


def to_field_element(value: float, scale: int = 1000, p: int = P) -> int:
    """
    Convert float to field element
    
    We scale the float, round to integer, then take modulo p
    
    TODO: 
    1. Multiply value by scale
    2. Round to integer
    3. Take modulo p
    4. Ensure result is positive
    """
    # TODO: Your code here
    pass


def from_field_element(element: int, scale: int = 1000, p: int = P) -> float:
    """
    Convert field element back to float
    
    TODO:
    1. If element > p/2, treat as negative: element = element - p
    2. Divide by scale
    3. Return float
    """
    # TODO: Your code here
    pass


def mod_matrix_multiply(A: list, B: list, p: int = P) -> list:
    """
    Multiply two matrices in finite field
    
    TODO: Implement matrix multiplication with modular arithmetic
    All operations must be done modulo p!
    
    HINT: Same as regular matrix multiply, but use mod_mul and mod_add
    """
    # TODO: Your code here
    pass


def mod_vector_dot(a: list, b: list, p: int = P) -> int:
    """
    Dot product in finite field
    
    TODO: Compute sum(a[i] * b[i]) mod p
    """
    # TODO: Your code here
    pass


class FieldLinearLayer:
    """
    Linear layer that operates entirely in finite field
    This is how layers work in ZK circuits!
    """
    
    def __init__(self, weights: list, bias: list, scale: int = 1000, p: int = P):
        """
        TODO: Initialize layer with field elements:
        1. Convert float weights to field elements
        2. Convert float bias to field elements
        3. Store scale and p
        """
        # TODO: Your code here
        pass
    
    def forward(self, inputs: list) -> list:
        """
        TODO: Forward pass in finite field:
        1. Convert inputs to field elements
        2. Compute weights @ inputs (in field)
        3. Add bias (in field)
        4. Convert back to floats
        """
        # TODO: Your code here
        pass


def test_field_arithmetic_properties(p: int = P) -> dict:
    """
    Test properties of finite field arithmetic
    
    TODO: Test and return dict with:
    - 'additive_identity': 0 works as identity (a + 0 = a)
    - 'multiplicative_identity': 1 works as identity (a * 1 = a)
    - 'additive_inverse': Every element has inverse (a + (-a) = 0)
    - 'multiplicative_inverse': Non-zero elements have inverse (a * a^(-1) = 1)
    - 'commutative': a + b = b + a, a * b = b * a
    - 'associative': (a + b) + c = a + (b + c)
    
    Test with random values, return True/False for each property
    """
    # TODO: Your code here
    pass


def estimate_field_size_needed(max_value: float, scale: int) -> int:
    """
    Estimate minimum field size needed
    
    TODO: Calculate minimum prime p needed to represent values:
    p > max_value * scale * num_operations
    
    For neural networks with n layers and m neurons per layer:
    We might need p > scale * m^n to avoid overflow
    
    Return the estimated minimum bits needed for p
    """
    # TODO: Your code here
    pass


# Tests
def test_basic_field_operations():
    """Test basic field operations"""
    a, b = 100, 50
    
    # Addition
    result = mod_add(a, b, P)
    assert result == 150, "Field addition should work like regular addition for small numbers"
    
    # Multiplication
    result = mod_mul(a, b, P)
    assert result == 5000, "Field multiplication should work"
    
    # Subtraction
    result = mod_sub(a, b, P)
    assert result == 50, "Field subtraction should work"
    
    print("✓ Basic field operations work")


def test_modular_inverse():
    """Test multiplicative inverse"""
    a = 42
    a_inv = mod_inv(a, P)
    
    # Check that a * a_inv = 1 (mod p)
    product = mod_mul(a, a_inv, P)
    assert product == 1, f"a * a^(-1) should be 1, got {product}"
    
    print("✓ Modular inverse works")


def test_division():
    """Test field division"""
    a, b = 100, 4
    result = mod_div(a, b, P)
    
    # Check that result * b = a (mod p)
    check = mod_mul(result, b, P)
    assert check == a, "Division should be inverse of multiplication"
    
    print("✓ Field division works")


def test_float_conversion():
    """Test float to field element conversion"""
    value = 3.14159
    scale = 10000
    
    element = to_field_element(value, scale, P)
    recovered = from_field_element(element, scale, P)
    
    # Should be close to original
    assert abs(value - recovered) < 0.01, f"Should recover value, got {recovered}"
    
    print("✓ Float conversion works")
    print(f"  {value} -> {element} -> {recovered:.5f}")


def test_field_matrix_multiply():
    """Test matrix multiplication in field"""
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    
    result = mod_matrix_multiply(A, B, P)
    
    # For small numbers, should match regular multiplication
    expected = [[19, 22], [43, 50]]
    assert result == expected, f"Expected {expected}, got {result}"
    
    print("✓ Field matrix multiplication works")


def test_field_linear_layer():
    """Test linear layer in field"""
    weights = [[0.5, 0.3], [0.2, 0.7]]
    bias = [0.1, 0.2]
    
    layer = FieldLinearLayer(weights, bias, scale=1000)
    
    inputs = [1.0, 2.0]
    output = layer.forward(inputs)
    
    # Should be approximately: [[0.5, 0.3], [0.2, 0.7]] @ [1.0, 2.0] + [0.1, 0.2]
    # = [0.5*1 + 0.3*2, 0.2*1 + 0.7*2] + [0.1, 0.2]
    # = [1.1, 1.6] + [0.1, 0.2] = [1.2, 1.8]
    expected_0 = 0.5 * 1.0 + 0.3 * 2.0 + 0.1  # 1.2
    expected_1 = 0.2 * 1.0 + 0.7 * 2.0 + 0.2  # 1.8
    
    assert abs(output[0] - expected_0) < 0.1, f"Output[0] should be ~{expected_0}, got {output[0]}"
    assert abs(output[1] - expected_1) < 0.1, f"Output[1] should be ~{expected_1}, got {output[1]}"
    
    print("✓ Field linear layer works")
    print(f"  Input: {inputs}")
    print(f"  Output: {[f'{x:.2f}' for x in output]}")


def test_field_properties():
    """Test that finite field satisfies field properties"""
    props = test_field_arithmetic_properties(P)
    
    assert all(props.values()), f"All field properties should hold: {props}"
    
    print("✓ Field properties verified")
    for prop, holds in props.items():
        print(f"  {prop}: {holds}")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 10: Matrix Operations in Finite Fields")
    print("="*60 + "\n")
    print(f"Using prime p = {P} (2^31 - 1)\n")
    
    try:
        test_basic_field_operations()
        test_modular_inverse()
        test_division()
        test_float_conversion()
        test_field_matrix_multiply()
        test_field_linear_layer()
        test_field_properties()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand finite field arithmetic!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- ZK circuits operate in finite fields (modulo prime p)")
        print("- All operations (add, mul, sub, div) are modular")
        print("- Division = multiplication by inverse")
        print("- We convert floats to integers, compute in field, convert back")
        print("- Need to choose large enough p to avoid overflow")
        print("- This is the foundation of all ZK computations!")
        print("\n🎓 Module 2 Complete! Ready for ZKML Fundamentals!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Remember all operations are modulo p")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your modular arithmetic")

