# Final Project Examples

Here are detailed examples for each project option to help you get started.

## Example 1: Private Image Classifier (MNIST)

### Concept
Prove you have an image of digit "7" without revealing the image itself.

### Simple Architecture
```
Input: 28x28 image (784 pixels)
→ Flatten to 784 values
→ Dense layer: 784 → 128 (ReLU)
→ Dense layer: 128 → 10 (Softmax)
→ Output: 10 class probabilities
```

### Circuit Size Estimate
- Layer 1: 784 × 128 = 100,352 multiplications
- ReLU: 128 × 2 = 256 multiplications (polynomial)
- Layer 2: 128 × 10 = 1,280 multiplications
- **Total: ~102,000 constraints**

### Key Challenges
- Quantize to reduce precision
- Use polynomial ReLU approximation
- Consider pruning to reduce layer sizes

### Example Use Case
"Prove I have a valid CAPTCHA solution without revealing it"

---

## Example 2: Private Credit Scoring

### Concept
Prove credit score > 700 without revealing exact income, debt, etc.

### Simple Architecture
```
Input: [income, debt, history, age, employment] (5 features)
→ Normalize inputs
→ Dense layer: 5 → 10 (ReLU)
→ Dense layer: 10 → 1 (Sigmoid)
→ Output: Credit score (0-1000)
```

### Circuit Size Estimate
- Layer 1: 5 × 10 = 50 multiplications
- ReLU: 10 × 2 = 20 multiplications
- Layer 2: 10 × 1 = 10 multiplications
- **Total: ~100 constraints** (very small!)

### Key Features
- Threshold proof: score > 700
- Range proof: 0 < score < 1000
- Categorical output: "approved" / "rejected"

### Example Use Case
"Apply for loan with privacy - lender only sees approval, not details"

---

## Example 3: Verifiable Recommendation System

### Concept
Prove movie recommendations are based on stated algorithm, not bias.

### Simple Architecture (Matrix Factorization)
```
Input: User vector (10 preferences)
Item matrix: 100 movies × 10 features
→ Dot product: user @ item.T
→ Top-K recommendations
→ Output: Recommended movie IDs
```

### Circuit Size Estimate
- 100 dot products of size 10 = 1000 multiplications
- Sorting/Top-K: ~500 comparisons
- **Total: ~2,000 constraints**

### Key Features
- Prove top-K selection
- Prove no bias terms added
- Public algorithm, private preferences

### Example Use Case
"Prove content recommendations aren't politically biased"

---

## Example 4: Privacy-Preserving Sentiment Analysis

### Concept
Classify text sentiment without revealing the text.

### Simple Architecture
```
Input: Text → Bag-of-words (100 common words)
→ Count vector (100 dimensions)
→ Dense layer: 100 → 20 (ReLU)
→ Dense layer: 20 → 3 (Softmax)
→ Output: [Positive, Neutral, Negative]
```

### Circuit Size Estimate
- Layer 1: 100 × 20 = 2,000 multiplications
- ReLU: 20 × 2 = 40 multiplications
- Layer 2: 20 × 3 = 60 multiplications
- **Total: ~2,200 constraints**

### Key Features
- Bag-of-words encoding
- Sentiment classification
- Proof of classification

### Example Use Case
"Anonymous feedback analysis - verify sentiment without revealing comments"

---

## Optimization Tips for All Projects

### 1. Start Tiny
```python
# Instead of:
layers = [784, 256, 128, 10]  # 227k constraints!

# Start with:
layers = [784, 32, 10]  # 25k constraints
```

### 2. Quantize Aggressively
```python
# Use 8-bit or even 4-bit quantization
model = quantize_model(model, bits=8)
```

### 3. Prune Heavily
```python
# Remove 80-90% of weights
model = prune_model(model, sparsity=0.8)
```

### 4. Use Polynomial Activations
```python
# Instead of: ReLU (expensive comparison)
# Use: x^2 / (1 + x^2) (cheap polynomial)
```

### 5. Reduce Layer Count
```python
# 3 layers instead of 5
# Simpler is better for ZK!
```

---

## Sample Timeline

### Hour 1: Foundation
- [ ] Choose project
- [ ] Create synthetic data
- [ ] Train simple model
- [ ] Verify accuracy

### Hour 2: Circuit
- [ ] Design circuit
- [ ] Implement in Python
- [ ] Test with sample inputs
- [ ] Count constraints

### Hour 3: Optimization
- [ ] Apply quantization
- [ ] Apply pruning
- [ ] Test accuracy after optimization
- [ ] Reduce constraint count

### Hour 4: Proof System
- [ ] Choose proof system (EZKL or Circom)
- [ ] Generate first proof
- [ ] Verify proof
- [ ] Measure performance

### Hour 5: Polish
- [ ] Write documentation
- [ ] Create demo script
- [ ] Add error handling
- [ ] Final testing

---

## Evaluation Rubric

### Functionality (40 points)
- [ ] Model trains successfully (10 pts)
- [ ] Circuit compiles (10 pts)
- [ ] Proof generates (10 pts)
- [ ] Proof verifies (10 pts)

### Efficiency (20 points)
- [ ] Circuit size < 1M constraints (10 pts)
- [ ] Proof time < 5 minutes (10 pts)

### Code Quality (20 points)
- [ ] Clean, readable code (10 pts)
- [ ] Tests included (10 pts)

### Documentation (20 points)
- [ ] Clear README (5 pts)
- [ ] Usage examples (5 pts)
- [ ] Performance analysis (5 pts)
- [ ] Design decisions explained (5 pts)

---

## Bonus Ideas

Want to stand out? Try these:

### 🌟 Advanced Optimizations
- Implement recursive proofs
- Add batch verification
- Optimize to < 10k constraints

### 🌟 Better UX
- Build a web interface
- Add CLI with pretty output
- Create visualizations

### 🌟 Real Deployment
- Deploy verifier on-chain
- Integrate with real API
- Production-ready error handling

### 🌟 Novel Applications
- Combine multiple models
- Federated learning with ZK
- Privacy-preserving voting
- Anonymous credentials

---

## Getting Help

Stuck? Here's where to look:

1. **Review Exercises**: Exercises 11-20 have most of what you need
2. **Check COURSE_INFO.md**: Detailed resources for each topic
3. **EZKL Examples**: https://github.com/zkonduit/ezkl/tree/main/examples
4. **Circom Docs**: https://docs.circom.io/

---

Good luck! Build something cool! 🚀

