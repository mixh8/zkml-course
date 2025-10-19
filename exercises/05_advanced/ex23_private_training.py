"""
Exercise 23: Private Training (Not Just Inference)
Time: ~30 minutes

LEARNING OBJECTIVES:
- Prove correct training steps
- Handle gradient computations in ZK
- Understand challenges of ZK training
"""

def forward_pass_with_gradients(inputs, weights):
    """TODO: Compute forward pass and track gradients"""
    # TODO: Your code here
    pass

def backward_pass_in_circuit(loss, gradients):
    """TODO: Prove correct gradient computation"""
    # TODO: Your code here
    pass

def prove_training_step(data, model, learning_rate):
    """
    TODO: Prove a single training step was done correctly
    
    Challenge: This is MUCH harder than proving inference!
    - Need to prove gradient computation
    - Need to prove weight updates
    - Circuit becomes huge
    """
    # TODO: Your code here
    pass

if __name__ == "__main__":
    print("Exercise 23: Private Training")
    print("The frontier of ZKML research!")

