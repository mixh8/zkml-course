"""
Exercise 15: End-to-End ZKML Pipeline
Time: ~30 minutes

LEARNING OBJECTIVES:
- Build complete ZKML workflow
- From model training to proof verification
- Integrate all components
"""

from typing import Dict, List


class ZKMLPipeline:
    """Complete ZKML pipeline"""
    
    def __init__(self):
        self.model = None
        self.circuit = None
        self.proving_key = None
        self.verification_key = None
    
    def train_model(self, training_data: List, labels: List):
        """
        Step 1: Train ML model (regular training, not in ZK)
        
        TODO: Implement basic model training
        """
        # TODO: Your code here
        pass
    
    def optimize_for_zk(self):
        """
        Step 2: Optimize model for ZK
        
        TODO: Apply optimizations:
        - Quantize weights
        - Prune unnecessary connections
        - Use ZK-friendly activations
        """
        # TODO: Your code here
        pass
    
    def compile_to_circuit(self):
        """
        Step 3: Convert model to arithmetic circuit
        
        TODO: Generate circuit from optimized model
        """
        # TODO: Your code here
        pass
    
    def setup_proving_system(self):
        """
        Step 4: Generate proving and verification keys
        
        TODO: Simulate trusted setup
        """
        # TODO: Your code here
        pass
    
    def generate_proof(self, input_data: List) -> Dict:
        """
        Step 5: Generate proof for prediction
        
        TODO: 
        1. Run inference to get prediction
        2. Generate witness
        3. Create proof
        4. Return proof + public outputs
        """
        # TODO: Your code here
        pass
    
    def verify_proof(self, proof: Dict, public_inputs: List) -> bool:
        """
        Step 6: Verify the proof
        
        TODO: Implement verification
        """
        # TODO: Your code here
        pass


def build_simple_zkml_system():
    """
    Build a complete simple ZKML system
    
    TODO: Create pipeline and run all steps
    """
    # TODO: Your code here
    pass


# Tests
def test_complete_pipeline():
    """Test end-to-end pipeline"""
    pipeline = ZKMLPipeline()
    
    # Mock training data
    training_data = [[1, 2], [3, 4], [5, 6]]
    labels = [0, 1, 0]
    
    # Step 1: Train
    pipeline.train_model(training_data, labels)
    assert pipeline.model is not None
    
    # Step 2: Optimize
    pipeline.optimize_for_zk()
    
    # Step 3: Compile
    pipeline.compile_to_circuit()
    assert pipeline.circuit is not None
    
    # Step 4: Setup
    pipeline.setup_proving_system()
    assert pipeline.proving_key is not None
    assert pipeline.verification_key is not None
    
    # Step 5: Prove
    test_input = [2, 3]
    proof = pipeline.generate_proof(test_input)
    assert proof is not None
    
    # Step 6: Verify
    result = pipeline.verify_proof(proof, test_input)
    assert result == True
    
    print("✓ Complete pipeline works!")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 15: End-to-End ZKML Pipeline")
    print("="*60 + "\n")
    
    try:
        test_complete_pipeline()
        
        print("\n" + "="*60)
        print("🎉 Module 3 Complete!")
        print("="*60 + "\n")
        print("You now understand the complete ZKML workflow:")
        print("  1. Train model (normal ML)")
        print("  2. Optimize for ZK")
        print("  3. Convert to circuit")
        print("  4. Setup proving system")
        print("  5. Generate proofs")
        print("  6. Verify proofs")
        print("\nNext: Practical ZKML implementations!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

