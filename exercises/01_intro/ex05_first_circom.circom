/*
Exercise 05: First Circom Circuit
Time: ~25 minutes

📚 Read:
- https://docs.circom.io/
- https://iden3.io/blog/circom-and-snarkjs-tutorial2.html

📺 Watch:
- Circom Tutorial (18 min)
  https://www.youtube.com/watch?v=CTJ1JkYLiyw

LEARNING OBJECTIVES:
- Write your first Circom circuit
- Understand Circom syntax
- Compile circuits
- Generate and verify proofs

Circom is a domain-specific language for writing arithmetic circuits.
It compiles to R1CS constraints that can be used with various ZK backends.

INSTALLATION:
npm install -g circom
npm install -g snarkjs

USAGE:
circom this_file.circom --r1cs --wasm --sym
*/

pragma circom 2.0.0;

/*
Template 1: Simple Multiplier
Proves that c = a * b
*/
template Multiplier() {
    // TODO: Define signals
    // Input signals: a and b
    // Output signal: c
    
    // HINT: Use 'signal input' and 'signal output'
    // signal input a;
    // signal input b;
    // signal output c;
    
    // TODO: Add constraint that c = a * b
    // HINT: Use <== for assignment with constraint
}

/*
Template 2: Square
Proves that out = in^2
*/
template Square() {
    // TODO: Define input signal 'in'
    // TODO: Define output signal 'out'
    
    // TODO: Add constraint that out = in * in
}

/*
Template 3: SquareSum
Proves that out = a^2 + b^2
*/
template SquareSum() {
    // TODO: Define input signals a and b
    // TODO: Define output signal out
    
    // TODO: Use Square template twice to compute a^2 and b^2
    // HINT: component sq_a = Square();
    // HINT: sq_a.in <== a;
    
    // TODO: Add constraint that out = a^2 + b^2
}

/*
Template 4: RangeCheck
Proves that 'in' is in range [0, n)
This is important for many applications!
*/
template RangeCheck(n) {
    signal input in;
    signal output out;
    
    // TODO: Check that in < n
    // HINT: One approach is to check in * (in - 1) * ... * (in - n + 1) != 0
    // But this is inefficient!
    
    // Better approach: Use binary decomposition
    // TODO: Decompose 'in' into bits
    // TODO: Check each bit is 0 or 1
    // TODO: Check that sum of bits equals 'in'
    // TODO: Check that in < n
    
    // For now, let's do a simple version:
    // Just constrain that in < n by requiring in - n to not exist
    // (This is a simplified version for learning)
    
    // TODO: Add basic constraint
    out <== 1; // Placeholder
}

/*
Template 5: IsEqual
Check if a == b, output 1 if true, 0 if false
*/
template IsEqual() {
    signal input in[2];
    signal output out;
    
    // TODO: Implement equality check
    // HINT: If a == b, then (a - b) == 0
    // HINT: Use an intermediate signal for (a - b)
    // HINT: output should be 1 if difference is 0, else 0
    
    // This is tricky! You need to check if a value is zero.
    // One method: use an inverse
    signal inv;
    signal diff;
    
    // TODO: Compute diff = in[0] - in[1]
    // TODO: If diff == 0, out = 1, else out = 0
    // HINT: Use the pattern: diff * inv = 1 - out
    // and (1 - out) * diff = 0
}

/*
Template 6: SimpleNeuron
A single neuron: output = weight * input + bias
This is your first ML component!
*/
template SimpleNeuron() {
    // TODO: Define inputs: input value, weight, bias
    // TODO: Define output
    
    // TODO: Implement: output = weight * input + bias
    
    // This is the building block of neural networks!
}

/*
Template 7: DotProduct
Compute dot product of two vectors of size n
*/
template DotProduct(n) {
    signal input a[n];
    signal input b[n];
    signal output out;
    
    // TODO: Compute sum of a[i] * b[i] for all i
    // HINT: Create intermediate signals for products
    // HINT: Sum them up
    
    signal products[n];
    // TODO: Compute each product
    // TODO: Sum all products
}

/*
Main component: Choose which template to test
*/
// TODO: Uncomment one of these to test:
// component main = Multiplier();
// component main = Square();
// component main = SquareSum();
// component main = RangeCheck(16);
// component main = IsEqual();
// component main = SimpleNeuron();
// component main = DotProduct(3);

// HINT: To test this file:
// 1. Uncomment one main component
// 2. Run: circom ex05_first_circom.circom --r1cs --wasm --sym
// 3. If it compiles successfully, you've completed that template!
// 4. Complete all templates, then uncomment the final component below

// Final test: Use SimpleNeuron as main
component main = SimpleNeuron();

/*
NEXT STEPS after completing all templates:

1. Create an input file (input.json):
{
  "input": "3",
  "weight": "2",
  "bias": "1"
}

2. Generate witness:
node ex05_first_circom_js/generate_witness.js ex05_first_circom_js/ex05_first_circom.wasm input.json witness.wtns

3. Generate proof (using Groth16):
snarkjs groth16 setup ex05_first_circom.r1cs pot12_final.ptau circuit_0000.zkey
snarkjs zkey contribute circuit_0000.zkey circuit_final.zkey
snarkjs zkey export verificationkey circuit_final.zkey verification_key.json
snarkjs groth16 prove circuit_final.zkey witness.wtns proof.json public.json

4. Verify proof:
snarkjs groth16 verify verification_key.json public.json proof.json

If verification succeeds, congratulations! You've created and verified your first ZKML component!
*/

/*
KEY TAKEAWAYS:
- Circom uses templates to define reusable circuit components
- Signals are the wires in your circuit
- <== assigns and adds a constraint
- === adds a constraint without assignment
- You can compose templates to build complex circuits
- SimpleNeuron is your first ZKML building block!

DEBUGGING TIPS:
- Use --inspect flag to see the constraint system
- Check that your constraints fully determine the output
- Make sure you constrain intermediate signals
- Underconstraining is a common vulnerability!
*/

