# 📘 ZKML Course - Detailed Information

## Complete Course Breakdown

### Module 1: Introduction to Zero-Knowledge Proofs (2 hours)

#### Exercise 01: ZKP Fundamentals (20 min)
**Learning Objectives:**
- Understand what zero-knowledge proofs are
- Learn the three properties: completeness, soundness, zero-knowledge
- Implement a simple proof-of-knowledge

**Resources:**
- 📺 [ZK Whiteboard Sessions - Introduction](https://www.youtube.com/watch?v=h-94UhJLeck) (15 min)
- 📚 [ZK Proofs: An Illustrated Primer](https://blog.cryptographyengineering.com/2014/11/27/zero-knowledge-proofs-illustrated-primer/)
- 📄 [Interactive Proofs Wikipedia](https://en.wikipedia.org/wiki/Interactive_proof_system)

#### Exercise 02: Interactive vs Non-Interactive Proofs (25 min)
**Learning Objectives:**
- Understand Fiat-Shamir transformation
- Implement both interactive and non-interactive versions
- Learn about random oracles

**Resources:**
- 📺 [Fiat-Shamir Explained](https://www.youtube.com/watch?v=9JtFHiHl_0Y) (12 min)
- 📚 [Non-Interactive Zero-Knowledge](https://en.wikipedia.org/wiki/Non-interactive_zero-knowledge_proof)

#### Exercise 03: Understanding SNARKs (25 min)
**Learning Objectives:**
- Learn SNARK properties: succinct, non-interactive, argument of knowledge
- Understand R1CS (Rank-1 Constraint Systems)
- Create simple constraints

**Resources:**
- 📺 [Introduction to SNARKs](https://www.youtube.com/watch?v=jr95o_k_SwI) (20 min)
- 📚 [Vitalik's SNARK Series - Part 1](https://medium.com/@VitalikButerin/quadratic-arithmetic-programs-from-zero-to-hero-f6d558cea649)
- 📚 [Why and How zk-SNARK Works](https://arxiv.org/abs/1906.07221)

#### Exercise 04: Arithmetic Circuits (25 min)
**Learning Objectives:**
- Represent computations as arithmetic circuits
- Convert programs to circuits
- Understand gates and wires

**Resources:**
- 📚 [Arithmetic Circuits for ZK](https://www.zeroknowledgeblog.com/index.php/the-pinocchio-protocol/arithmetic-circuits)
- 📄 [Circuit Representations](https://learn.0xparc.org/materials/circom/learning-group-1/circom-1/)

#### Exercise 05: First Circom Circuit (25 min)
**Learning Objectives:**
- Write your first Circom circuit
- Compile and generate witnesses
- Create and verify a proof

**Resources:**
- 📺 [Circom Tutorial](https://www.youtube.com/watch?v=CTJ1JkYLiyw) (18 min)
- 📚 [Circom Documentation](https://docs.circom.io/)
- 🔧 [Circom 2 Primer](https://iden3.io/blog/circom-and-snarkjs-tutorial2.html)

---

### Module 2: Machine Learning Basics (2 hours)

#### Exercise 06: Neural Network Forward Pass (25 min)
**Learning Objectives:**
- Implement matrix multiplication from scratch
- Build a simple feedforward network
- Understand inference vs training

**Resources:**
- 📺 [Neural Networks Explained](https://www.youtube.com/watch?v=aircAruvnKk) (19 min)
- 📚 [Neural Networks from Scratch](https://nnfs.io/)

#### Exercise 07: Activation Functions (20 min)
**Learning Objectives:**
- Implement ReLU, Sigmoid, Softmax
- Understand non-linearity importance
- Learn ZK-friendly alternatives

**Resources:**
- 📚 [Activation Functions in Neural Networks](https://towardsdatascience.com/activation-functions-neural-networks-1cbd9f8d91d6)
- 📄 [ZK-Friendly Activation Functions](https://eprint.iacr.org/2021/851.pdf)

#### Exercise 08: Quantization and Fixed-Point Arithmetic (25 min)
**Learning Objectives:**
- Convert floating-point to fixed-point
- Implement quantization
- Understand precision trade-offs

**Resources:**
- 📺 [Neural Network Quantization](https://www.youtube.com/watch?v=kw2fgzHIw3g) (15 min)
- 📚 [Quantization for Neural Networks](https://arxiv.org/abs/2103.13630)

#### Exercise 09: Model Compression (25 min)
**Learning Objectives:**
- Pruning techniques
- Knowledge distillation basics
- Why compression matters for ZKML

**Resources:**
- 📚 [Model Compression Survey](https://arxiv.org/abs/1710.09282)
- 📄 [Efficient Neural Networks](https://towardsdatascience.com/model-compression-techniques-in-deep-learning-a-comprehensive-guide-b59c1b8c4c2d)

#### Exercise 10: Matrix Operations in Finite Fields (25 min)
**Learning Objectives:**
- Perform arithmetic in finite fields
- Implement modular matrix multiplication
- Understand field characteristics

**Resources:**
- 📚 [Finite Field Arithmetic](https://en.wikipedia.org/wiki/Finite_field_arithmetic)
- 📄 [Modular Arithmetic Primer](https://www.khanacademy.org/computing/computer-science/cryptography/modarithmetic/a/what-is-modular-arithmetic)

---

### Module 3: ZKML Fundamentals (2.5 hours)

#### Exercise 11: Why ZKML? (20 min)
**Learning Objectives:**
- Understand privacy-preserving ML
- Learn about verifiable computation
- Explore ZKML use cases

**Resources:**
- 📺 [ZKML Overview by PSE](https://www.youtube.com/watch?v=xV2aDt9FeDE) (22 min)
- 📚 [The State of ZKML](https://worldcoin.org/blog/engineering/intro-to-zkml)
- 📄 [ZKML: A Survey](https://arxiv.org/abs/2310.08351)

#### Exercise 12: Converting ML to Circuits (30 min)
**Learning Objectives:**
- Transform a neural network layer into a circuit
- Handle matrix operations in circuits
- Optimize constraint count

**Resources:**
- 📚 [ML Models as Arithmetic Circuits](https://0xparc.org/blog/zk-mnist)
- 📄 [Efficient Circuit Design for ML](https://eprint.iacr.org/2020/1586.pdf)

#### Exercise 13: Witness Generation (30 min)
**Learning Objectives:**
- Generate witness from ML model inputs
- Compute intermediate values
- Serialize witness data

**Resources:**
- 📚 [Understanding Witnesses](https://learn.0xparc.org/materials/circom/additional-learning-resources/r1cs%20explainer/)
- 📺 [Witness Generation Explained](https://www.youtube.com/watch?v=CTJ1JkYLiyw&t=1200s) (8 min)

#### Exercise 14: Proof Generation for Inference (30 min)
**Learning Objectives:**
- Generate proofs for ML predictions
- Verify ML computation
- Measure proof size and time

**Resources:**
- 📄 [Verifiable ML Inference](https://eprint.iacr.org/2020/1351.pdf)
- 📚 [Proof Generation Pipeline](https://docs.circom.io/getting-started/proving-circuits/)

#### Exercise 15: End-to-End ZKML Pipeline (30 min)
**Learning Objectives:**
- Build complete ZKML workflow
- From model training to proof verification
- Handle all components together

**Resources:**
- 📺 [Building ZKML Applications](https://www.youtube.com/watch?v=dEJHSvnEqh8) (25 min)
- 🔧 [ZKML Template Project](https://github.com/zkonduit/ezkl)

---

### Module 4: Practical ZKML Implementations (2.5 hours)

#### Exercise 16: ZK-Friendly Activation Functions (25 min)
**Learning Objectives:**
- Implement polynomial approximations
- Use lookup tables in circuits
- Compare accuracy vs efficiency

**Resources:**
- 📄 [Polynomial Activations for ZKML](https://eprint.iacr.org/2021/851.pdf)
- 📚 [ReLU Alternatives in ZK](https://github.com/privacy-scaling-explorations/zkml#activation-functions)

#### Exercise 17: Building a Verifiable Linear Classifier (30 min)
**Learning Objectives:**
- Create a simple linear classifier circuit
- Implement weight loading
- Generate proofs for classifications

**Resources:**
- 📺 [ZKML Classifier Example](https://www.youtube.com/watch?v=0dPpY3spRFo) (15 min)
- 🔧 [Circomlib ML Components](https://github.com/darkforest-eth/darkforest-v0.3/tree/master/circuits)

#### Exercise 18: Verifiable Neural Network (35 min)
**Learning Objectives:**
- Build multi-layer perceptron in Circom
- Handle multiple layers efficiently
- Test with real data

**Resources:**
- 📚 [ZKML for Neural Networks](https://medium.com/@danieldkang/zkml-programming-the-next-frontier-in-trustless-ai-b6ab58b86c2b)
- 🔧 [Reference Implementation](https://github.com/socathie/circomlib-ml)

#### Exercise 19: Working with EZKL (35 min)
**Learning Objectives:**
- Use EZKL framework
- Convert ONNX models to circuits
- Generate and verify proofs

**Resources:**
- 📺 [EZKL Tutorial](https://www.youtube.com/watch?v=6CZjC9p4JmM) (20 min)
- 📚 [EZKL Documentation](https://docs.ezkl.xyz/)
- 🔧 [EZKL Examples](https://github.com/zkonduit/ezkl/tree/main/examples)

#### Exercise 20: Optimization Techniques (25 min)
**Learning Objectives:**
- Reduce constraint count
- Optimize proof generation time
- Balance accuracy and efficiency

**Resources:**
- 📄 [Circuit Optimization Strategies](https://eprint.iacr.org/2022/777.pdf)
- 📚 [ZKML Performance Guide](https://medium.com/inference-labs/optimizing-zkml-performance-89a07c2e2a82)

---

### Module 5: Advanced ZKML Topics (2 hours)

#### Exercise 21: Recursive Proofs (30 min)
**Learning Objectives:**
- Understand proof composition
- Implement recursive verification
- Handle deep networks

**Resources:**
- 📺 [Recursive SNARKs](https://www.youtube.com/watch?v=0LW-qeVe5aI) (18 min)
- 📚 [Nova: Recursive SNARKs](https://eprint.iacr.org/2021/370.pdf)
- 📄 [Proof Composition Techniques](https://zcash.github.io/halo2/background/recursion.html)

#### Exercise 22: Batch Verification (20 min)
**Learning Objectives:**
- Verify multiple proofs efficiently
- Implement batch verification
- Amortize verification costs

**Resources:**
- 📚 [Batch Verification in SNARKs](https://www.michaelstraka.com/posts/batchverification/)

#### Exercise 23: Private Training (not just Inference) (30 min)
**Learning Objectives:**
- Prove correct training steps
- Handle gradient computations
- Understand ZKML training challenges

**Resources:**
- 📺 [ZK Machine Learning Training](https://www.youtube.com/watch?v=xV2aDt9FeDE&t=1800s) (12 min)
- 📄 [Verifiable Training Paper](https://arxiv.org/abs/2402.06711)

#### Exercise 24: Hybrid Approaches (20 min)
**Learning Objectives:**
- Combine ZK with other privacy techniques
- Off-chain computation, on-chain verification
- Optimistic vs ZK trade-offs

**Resources:**
- 📚 [Hybrid ZKML Architectures](https://a16zcrypto.com/posts/article/zero-knowledge-proofs-hardware-acceleration/)

#### Exercise 25: Real-World Deployment (20 min)
**Learning Objectives:**
- Production considerations
- Cost analysis
- Security best practices

**Resources:**
- 📚 [Deploying ZKML Systems](https://medium.com/modulus-labs/chapter-5-deploying-production-zkml-b1e82a7e0e20)
- 📄 [ZKML Security Considerations](https://eprint.iacr.org/2023/1304.pdf)

---

### Module 6: Final Project (1 hour)

**Build Your Own ZKML Application**

Choose one of these projects:

1. **Private Image Classifier**: Build a verifiable image classification system
2. **ZK Credit Scoring**: Private credit score verification
3. **Verifiable Recommendation System**: Prove recommendations without revealing user data
4. **Privacy-Preserving Sentiment Analysis**: Analyze text while keeping it private
5. **Custom Project**: Your own ZKML application idea

**Deliverables:**
- Working ZKML implementation
- Circuit design and optimization
- Test suite
- Documentation
- Performance analysis

---

## Assessment Criteria

### Exercise Completion (70%)
- All 25 exercises completed
- Tests passing
- Code quality

### Final Project (30%)
- Functionality (40%)
- Circuit efficiency (20%)
- Code quality (20%)
- Documentation (20%)

## Additional Resources

### Papers
- [ZKML: A Survey](https://arxiv.org/abs/2310.08351)
- [DIZK: Distributed Zero Knowledge Proof System](https://eprint.iacr.org/2018/691.pdf)
- [Bulletproofs](https://eprint.iacr.org/2017/1066.pdf)

### Frameworks & Tools
- [Circom](https://github.com/iden3/circom)
- [EZKL](https://github.com/zkonduit/ezkl)
- [Halo2](https://github.com/zcash/halo2)
- [circomlib-ml](https://github.com/socathie/circomlib-ml)

### Communities
- [0xPARC](https://0xparc.org/)
- [Privacy & Scaling Explorations](https://appliedzkp.org/)
- [ZKML Community Discord](https://discord.gg/zkml)

### Blogs & Tutorials
- [Vitalik's Blog](https://vitalik.ca/)
- [0xPARC Learning Resources](https://learn.0xparc.org/)
- [ZK Whiteboard Sessions](https://zkhack.dev/whiteboard/)

---

## Estimated Time Breakdown

| Module | Videos | Reading | Coding | Total |
|--------|--------|---------|--------|-------|
| Module 1 | 40 min | 30 min | 50 min | 2h |
| Module 2 | 35 min | 30 min | 55 min | 2h |
| Module 3 | 45 min | 40 min | 65 min | 2.5h |
| Module 4 | 35 min | 30 min | 85 min | 2.5h |
| Module 5 | 30 min | 30 min | 60 min | 2h |
| Final Project | - | 15 min | 45 min | 1h |
| **Total** | **~4h** | **~3h** | **~5h** | **~12h** |

Good luck on your ZKML journey! 🚀

