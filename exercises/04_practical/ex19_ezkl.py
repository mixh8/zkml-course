"""
Exercise 19: Working with EZKL
Time: ~35 minutes

📚 Read:
- https://docs.ezkl.xyz/
- EZKL examples

📺 Watch:
- EZKL Tutorial (20 min)

LEARNING OBJECTIVES:
- Use EZKL framework
- Convert ONNX models to circuits
- Generate and verify proofs with EZKL

EZKL is a production-ready ZKML framework!

NOTE: This exercise requires EZKL installation:
pip install ezkl

The code below shows the workflow. Complete the TODOs.
"""

# import ezkl
# import torch

def create_simple_model():
    """
    TODO: Create a simple PyTorch model
    """
    # TODO: Your code here
    pass

def export_to_onnx(model, filepath="model.onnx"):
    """
    TODO: Export model to ONNX format
    """
    # TODO: Your code here
    pass

def generate_ezkl_proof():
    """
    TODO: Use EZKL to generate proof
    
    Steps:
    1. ezkl.gen_settings()
    2. ezkl.calibrate_settings()
    3. ezkl.compile_circuit()
    4. ezkl.setup()
    5. ezkl.prove()
    6. ezkl.verify()
    """
    # TODO: Your code here
    pass

if __name__ == "__main__":
    print("Exercise 19: EZKL Framework")
    print("Use EZKL for production ZKML!")
    print("\nInstall EZKL: pip install ezkl")
    print("Then complete the TODOs")

