"""
Exercise 09: Model Compression
Time: ~25 minutes

📚 Read:
- https://arxiv.org/abs/1710.09282 (Model Compression Survey)
- Model compression techniques for deep learning

📺 Watch:
- Model Compression Techniques

LEARNING OBJECTIVES:
- Understand pruning techniques
- Learn knowledge distillation basics
- Implement simple compression methods
- Understand why compression matters for ZKML

For ZKML, smaller models = smaller circuits = faster proofs!
Compression techniques:
1. Pruning: Remove unimportant weights
2. Knowledge distillation: Train smaller model to mimic larger one
3. Quantization: (already covered in ex08)
4. Low-rank factorization: Approximate matrices with smaller ones
"""

from typing import List, Tuple
import random


def magnitude_pruning(weights: List[float], sparsity: float) -> List[float]:
    """
    Prune weights by magnitude
    
    Remove the smallest weights (set to zero) until reaching desired sparsity.
    Sparsity = fraction of weights to remove (0.0 to 1.0)
    
    TODO: Implement magnitude pruning:
    1. Sort weights by absolute value
    2. Find threshold (e.g., if sparsity=0.5, median absolute value)
    3. Set weights below threshold to 0
    4. Return pruned weights
    
    HINT: Use sorted() with key=abs
    """
    # TODO: Your code here
    pass


def structured_pruning(weight_matrix: List[List[float]], prune_ratio: float) -> List[List[float]]:
    """
    Prune entire rows or columns
    
    Instead of pruning individual weights, prune entire neurons (rows).
    This is more hardware-friendly and maintains structure.
    
    TODO: Implement structured pruning:
    1. Calculate L2 norm of each row
    2. Prune rows with smallest norms
    3. Return pruned matrix
    
    Row L2 norm: sqrt(sum(row[i]^2))
    """
    # TODO: Your code here
    pass


def count_nonzero_weights(weights) -> int:
    """
    Count non-zero weights
    
    TODO: Count weights that are not zero
    Handle both lists and nested lists (matrices)
    """
    # TODO: Your code here
    pass


def calculate_sparsity(weights) -> float:
    """
    Calculate sparsity ratio
    
    TODO: Return fraction of zero weights
    sparsity = num_zeros / total_weights
    """
    # TODO: Your code here
    pass


class SparseLinearLayer:
    """
    A linear layer that efficiently handles sparse weights
    
    Instead of storing all weights, only store non-zero ones.
    Format: list of (row, col, value) tuples
    """
    
    def __init__(self, dense_weights: List[List[float]], bias: List[float]):
        """
        TODO: Convert dense weights to sparse format
        1. Find all non-zero weights
        2. Store as (row, col, value) tuples
        3. Store dimensions
        """
        # TODO: Your code here
        pass
    
    def forward(self, input_vec: List[float]) -> List[float]:
        """
        TODO: Implement sparse matrix-vector multiplication
        Only compute with non-zero weights!
        
        This is much faster when most weights are zero.
        """
        # TODO: Your code here
        pass
    
    def get_compression_ratio(self) -> float:
        """
        TODO: Calculate compression ratio
        = original_size / compressed_size
        """
        # TODO: Your code here
        pass


def low_rank_approximation(matrix: List[List[float]], rank: int) -> Tuple[List[List[float]], List[List[float]]]:
    """
    Approximate matrix with low-rank factorization
    
    Instead of storing an m×n matrix, store:
    - U: m×rank matrix
    - V: rank×n matrix
    Such that: Matrix ≈ U × V
    
    This is a simplified version (not true SVD).
    
    TODO: Create a simple low-rank approximation:
    1. Create random U (m × rank)
    2. Create random V (rank × n)
    3. Return (U, V)
    
    Note: In practice, you'd use SVD. This is just for demonstration.
    """
    # TODO: Your code here
    pass


def compare_model_sizes(original_weights: List[List[float]], 
                       pruning_ratio: float,
                       rank: int) -> dict:
    """
    Compare sizes of different compression techniques
    
    TODO: Calculate storage requirements for:
    1. Original dense model
    2. Pruned model (magnitude pruning)
    3. Low-rank approximation
    
    Return dict with:
    - 'dense_size': m * n
    - 'pruned_size': number of non-zero weights
    - 'lowrank_size': m * rank + rank * n
    - 'pruned_compression': dense_size / pruned_size
    - 'lowrank_compression': dense_size / lowrank_size
    """
    # TODO: Your code here
    pass


def estimate_circuit_impact(original_size: int, compressed_size: int) -> dict:
    """
    Estimate impact on ZK circuit size
    
    TODO: Return dict with:
    - 'original_constraints': original_size (1 per multiplication)
    - 'compressed_constraints': compressed_size
    - 'constraint_reduction': (original - compressed) / original
    - 'estimated_speedup': original / compressed
    
    In ZK, fewer multiplications = smaller proofs = faster verification!
    """
    # TODO: Your code here
    pass


def prune_network_iteratively(weights: List[float], target_sparsity: float, steps: int) -> List[dict]:
    """
    Prune gradually over multiple steps
    
    In practice, pruning is done iteratively during fine-tuning.
    
    TODO: For each step:
    1. Calculate current sparsity
    2. Prune a fraction of weights
    3. Record statistics
    4. Return list of stats per step
    
    Each stat dict should have: 'step', 'sparsity', 'nonzero_count'
    """
    # TODO: Your code here
    pass


# Tests
def test_magnitude_pruning():
    """Test magnitude pruning"""
    weights = [0.1, -0.5, 0.8, -0.3, 0.6, 0.05, -0.02, 0.9]
    
    # Prune 50%
    pruned = magnitude_pruning(weights, sparsity=0.5)
    
    sparsity = calculate_sparsity(pruned)
    assert abs(sparsity - 0.5) < 0.15, f"Sparsity should be ~0.5, got {sparsity}"
    
    # Check that largest values remain
    assert abs(pruned[2]) == 0.8 or pruned[2] == 0, "Should keep or prune 0.8"
    assert abs(pruned[7]) == 0.9 or pruned[7] == 0, "Should keep or prune 0.9"
    
    print("✓ Magnitude pruning works")
    print(f"  Sparsity: {sparsity:.2f}")


def test_structured_pruning():
    """Test structured pruning"""
    matrix = [
        [0.1, 0.2, 0.1],
        [0.8, 0.9, 0.7],  # Large norm - should keep
        [0.05, 0.03, 0.02],  # Small norm - should prune
        [0.6, 0.5, 0.4]  # Medium norm
    ]
    
    pruned = structured_pruning(matrix, prune_ratio=0.25)
    
    # Should have pruned 1 row (25% of 4)
    assert len(pruned) == 3, "Should have 3 rows left"
    
    print("✓ Structured pruning works")


def test_sparse_layer():
    """Test sparse linear layer"""
    dense_weights = [
        [1.0, 0.0, 2.0],
        [0.0, 3.0, 0.0],
        [4.0, 0.0, 5.0]
    ]
    bias = [0.1, 0.2, 0.3]
    
    sparse_layer = SparseLinearLayer(dense_weights, bias)
    
    # Should only store 5 non-zero weights
    assert len(sparse_layer.sparse_weights) == 5, "Should have 5 non-zero weights"
    
    # Test forward pass
    input_vec = [1.0, 1.0, 1.0]
    output = sparse_layer.forward(input_vec)
    
    assert len(output) == 3, "Output should have 3 elements"
    
    # Check compression ratio
    ratio = sparse_layer.get_compression_ratio()
    assert ratio > 1.0, "Should have compression"
    
    print("✓ Sparse layer works")
    print(f"  Compression ratio: {ratio:.2f}x")


def test_low_rank_approximation():
    """Test low-rank approximation"""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rank = 2
    
    U, V = low_rank_approximation(matrix, rank)
    
    # Check dimensions
    assert len(U) == 3, "U should have 3 rows"
    assert len(U[0]) == rank, f"U should have {rank} columns"
    assert len(V) == rank, f"V should have {rank} rows"
    assert len(V[0]) == 3, "V should have 3 columns"
    
    print("✓ Low-rank approximation works")


def test_model_comparison():
    """Test model size comparison"""
    matrix = [[random.random() for _ in range(100)] for _ in range(50)]
    
    comparison = compare_model_sizes(matrix, pruning_ratio=0.8, rank=10)
    
    assert 'dense_size' in comparison
    assert 'pruned_size' in comparison
    assert comparison['dense_size'] == 5000, "Dense size should be 50*100"
    assert comparison['pruned_size'] < comparison['dense_size'], "Pruned should be smaller"
    
    print("✓ Model comparison works")
    print(f"  Dense: {comparison['dense_size']} parameters")
    print(f"  Pruned: {comparison['pruned_size']} parameters")
    print(f"  Compression: {comparison['pruned_compression']:.2f}x")


def test_iterative_pruning():
    """Test iterative pruning"""
    weights = [random.random() for _ in range(100)]
    
    history = prune_network_iteratively(weights, target_sparsity=0.7, steps=5)
    
    assert len(history) == 5, "Should have 5 steps"
    
    # Sparsity should increase over time
    sparsities = [h['sparsity'] for h in history]
    for i in range(len(sparsities) - 1):
        assert sparsities[i] <= sparsities[i+1], "Sparsity should increase"
    
    print("✓ Iterative pruning works")
    for i, h in enumerate(history):
        print(f"  Step {i+1}: sparsity = {h['sparsity']:.2f}")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 09: Model Compression")
    print("="*60 + "\n")
    
    try:
        test_magnitude_pruning()
        test_structured_pruning()
        test_sparse_layer()
        test_low_rank_approximation()
        test_model_comparison()
        test_iterative_pruning()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand model compression!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- Pruning removes unimportant weights")
        print("- Structured pruning is more hardware-friendly")
        print("- Sparse operations skip zero weights")
        print("- Low-rank factorization reduces parameters")
        print("- For ZKML: fewer parameters = smaller circuits")
        print("- Can often achieve 80-90% sparsity with minimal accuracy loss")
        print("\nNext: Finite field arithmetic for ZK!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Check your pruning logic and compression calculations")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Check your implementations")

