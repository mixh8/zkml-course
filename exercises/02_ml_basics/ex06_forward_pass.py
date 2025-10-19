"""
Exercise 06: Neural Network Forward Pass
Time: ~25 minutes

📚 Read:
- https://nnfs.io/ (Neural Networks from Scratch)

📺 Watch:
- Neural Networks Explained (19 min)
  https://www.youtube.com/watch?v=aircAruvnKk

LEARNING OBJECTIVES:
- Implement matrix multiplication from scratch
- Build a simple feedforward neural network
- Understand inference vs training
- Prepare ML operations for ZK circuits

For ZKML, we only do INFERENCE (not training) in zero-knowledge.
This means: forward pass only, no backpropagation needed!
"""

import numpy as np
from typing import List, Tuple


def matrix_multiply(A: List[List[float]], B: List[List[float]]) -> List[List[float]]:
    """
    Multiply two matrices A and B
    
    TODO: Implement matrix multiplication from scratch
    A is m x n, B is n x p, result is m x p
    Result[i][j] = sum of A[i][k] * B[k][j] for all k
    
    HINT: Use three nested loops: for i, for j, for k
    HINT: Remember to initialize result matrix with zeros
    """
    # TODO: Your code here
    pass


def vector_matrix_multiply(vector: List[float], matrix: List[List[float]]) -> List[float]:
    """
    Multiply a vector by a matrix
    
    TODO: Implement vector-matrix multiplication
    vector is 1 x n, matrix is n x m, result is 1 x m
    
    This is the core operation in neural networks!
    """
    # TODO: Your code here
    pass


def add_bias(vector: List[float], bias: List[float]) -> List[float]:
    """
    Add bias to a vector
    
    TODO: Element-wise addition: result[i] = vector[i] + bias[i]
    """
    # TODO: Your code here
    pass


class DenseLayer:
    """
    A single dense (fully connected) layer
    
    Computation: output = input @ weights + bias
    Where @ is matrix multiplication
    """
    
    def __init__(self, input_size: int, output_size: int):
        """
        Initialize layer with random weights and zero bias
        
        TODO: Initialize:
        - self.weights as output_size x input_size matrix of random values
        - self.bias as output_size vector of zeros
        
        HINT: Use list comprehension or nested loops
        HINT: Random values can be small (e.g., 0.01 * random)
        """
        # TODO: Your code here
        pass
    
    def forward(self, input_vec: List[float]) -> List[float]:
        """
        Forward pass through the layer
        
        TODO: Implement forward pass:
        1. Multiply input by weights
        2. Add bias
        3. Return result
        
        HINT: Use the functions you implemented above
        """
        # TODO: Your code here
        pass


class SimpleNeuralNetwork:
    """
    A simple 2-layer neural network
    Input -> Hidden Layer -> Output Layer
    """
    
    def __init__(self, input_size: int, hidden_size: int, output_size: int):
        """
        TODO: Initialize two dense layers:
        1. Input to hidden layer
        2. Hidden to output layer
        """
        # TODO: Your code here
        pass
    
    def forward(self, input_vec: List[float]) -> List[float]:
        """
        Forward pass through the entire network
        
        TODO: Implement forward pass:
        1. Pass input through first layer
        2. Pass result through second layer
        3. Return final output
        
        Note: We're not using activation functions yet (next exercise!)
        """
        # TODO: Your code here
        pass
    
    def count_operations(self) -> dict:
        """
        Count the number of operations in forward pass
        
        TODO: Return a dict with:
        - 'multiplications': Total number of multiplications
        - 'additions': Total number of additions
        
        For a layer with m inputs and n outputs:
        - Multiplications: m * n
        - Additions: m * n (for matrix mul) + n (for bias)
        
        This is important for ZK circuits! Each operation costs constraints.
        """
        # TODO: Your code here
        pass


def compare_implementations(size: int) -> dict:
    """
    Compare numpy vs custom implementation
    
    TODO: 
    1. Create random matrices A (size x size) and B (size x size)
    2. Multiply using numpy
    3. Multiply using your custom function
    4. Check if results are close (within epsilon)
    5. Return dict with 'numpy_result', 'custom_result', 'match'
    """
    # TODO: Your code here
    pass


def estimate_circuit_size(layer_sizes: List[int]) -> dict:
    """
    Estimate circuit size for a neural network
    
    Given layer sizes [input, hidden1, hidden2, ..., output],
    estimate the number of operations needed.
    
    TODO: Calculate:
    - Total multiplications
    - Total additions
    - Estimated constraints (1 per multiplication)
    
    Example: [784, 128, 10] (MNIST network)
    - Layer 1: 784 * 128 = 100,352 multiplications
    - Layer 2: 128 * 10 = 1,280 multiplications
    - Total: 101,632 multiplications = roughly 101k constraints!
    """
    # TODO: Your code here
    pass


# Tests
def test_matrix_multiply():
    """Test matrix multiplication"""
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    result = matrix_multiply(A, B)
    
    # [1,2]   [5,6]   [1*5+2*7, 1*6+2*8]   [19, 22]
    # [3,4] * [7,8] = [3*5+4*7, 3*6+4*8] = [43, 50]
    expected = [[19, 22], [43, 50]]
    
    assert result == expected, f"Expected {expected}, got {result}"
    print("✓ Matrix multiplication works")


def test_vector_matrix_multiply():
    """Test vector-matrix multiplication"""
    vector = [1, 2, 3]
    matrix = [[1, 2], [3, 4], [5, 6]]
    result = vector_matrix_multiply(vector, matrix)
    
    # [1,2,3] * [[1,2],[3,4],[5,6]] = [1*1+2*3+3*5, 1*2+2*4+3*6] = [22, 28]
    expected = [22, 28]
    
    assert result == expected, f"Expected {expected}, got {result}"
    print("✓ Vector-matrix multiplication works")


def test_dense_layer():
    """Test dense layer"""
    layer = DenseLayer(3, 2)
    
    # Set known weights and bias for testing
    layer.weights = [[1, 2, 3], [4, 5, 6]]
    layer.bias = [10, 20]
    
    input_vec = [1, 1, 1]
    output = layer.forward(input_vec)
    
    # [1,1,1] @ [[1,2,3],[4,5,6]]^T + [10,20]
    # = [1*1+1*2+1*3, 1*4+1*5+1*6] + [10,20]
    # = [6, 15] + [10, 20] = [16, 35]
    expected = [16, 35]
    
    assert output == expected, f"Expected {expected}, got {output}"
    print("✓ Dense layer works")


def test_simple_neural_network():
    """Test simple neural network"""
    nn = SimpleNeuralNetwork(3, 4, 2)
    
    input_vec = [1.0, 2.0, 3.0]
    output = nn.forward(input_vec)
    
    assert len(output) == 2, "Output should have 2 elements"
    assert isinstance(output[0], (int, float)), "Output should be numeric"
    
    print("✓ Neural network forward pass works")


def test_operation_counting():
    """Test operation counting"""
    nn = SimpleNeuralNetwork(10, 5, 2)
    ops = nn.count_operations()
    
    # Layer 1: 10 * 5 = 50 multiplications, 50 + 5 = 55 additions
    # Layer 2: 5 * 2 = 10 multiplications, 10 + 2 = 12 additions
    # Total: 60 multiplications, 67 additions
    
    assert ops['multiplications'] == 60, f"Expected 60 multiplications, got {ops['multiplications']}"
    assert ops['additions'] == 67, f"Expected 67 additions, got {ops['additions']}"
    
    print("✓ Operation counting works")
    print(f"  {ops['multiplications']} multiplications")
    print(f"  {ops['additions']} additions")


def test_circuit_size_estimation():
    """Test circuit size estimation"""
    # Small MNIST network
    sizes = [784, 128, 10]
    estimate = estimate_circuit_size(sizes)
    
    expected_muls = 784 * 128 + 128 * 10
    assert estimate['multiplications'] == expected_muls
    
    print("✓ Circuit size estimation works")
    print(f"  Network: {sizes}")
    print(f"  Estimated constraints: ~{estimate['multiplications']:,}")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 06: Neural Network Forward Pass")
    print("="*60 + "\n")
    
    try:
        test_matrix_multiply()
        test_vector_matrix_multiply()
        test_dense_layer()
        test_simple_neural_network()
        test_operation_counting()
        test_circuit_size_estimation()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand neural network basics!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Neural networks are just matrix multiplications + biases")
        print("- Forward pass is sufficient for ZKML (no backprop needed)")
        print("- Each multiplication becomes a constraint in ZK")
        print("- Real networks need thousands to millions of constraints!")
        print("\nNext: Activation functions (the non-linear parts)!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Double-check your matrix multiplication logic")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your implementations")

