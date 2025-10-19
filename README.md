# 🔐 ZKML Course - Zero-Knowledge Machine Learning

Welcome to the ZKML course! This is a comprehensive 12-hour interactive course designed in the style of Rustlings to teach you Zero-Knowledge Machine Learning from fundamentals to advanced implementations.

## 🎯 Course Overview

This course combines Zero-Knowledge Proofs (ZKP) and Machine Learning (ML) to teach you how to build privacy-preserving ML systems. You'll learn through hands-on exercises that gradually increase in complexity.

**Total Duration:** ~12 hours
- **Video Content:** ~4 hours
- **Reading Materials:** ~3 hours  
- **Coding Exercises:** ~4 hours
- **Final Project:** ~1 hour

## 📚 Course Structure

### Module 1: Introduction to Zero-Knowledge Proofs (2 hours)
**Exercises 1-5** | Fundamentals of ZKP, proof systems, and basic implementations
- Understanding ZK proofs and their properties
- Interactive vs non-interactive proofs
- ZK-SNARKs basics
- Circuit representations
- Simple proof constructions

### Module 2: Machine Learning Basics (2 hours)
**Exercises 6-10** | ML fundamentals relevant to ZKML
- Neural networks and forward propagation
- Matrix operations in ML
- Quantization and fixed-point arithmetic
- Model inference vs training
- Optimization for constrained environments

### Module 3: ZKML Fundamentals (2.5 hours)
**Exercises 11-15** | Core concepts of Zero-Knowledge Machine Learning
- Why ZKML matters: privacy and verifiability
- Arithmetic circuits for ML operations
- Converting ML models to circuits
- Witness generation
- Proof generation for ML inference

### Module 4: Practical ZKML Implementations (2.5 hours)
**Exercises 16-20** | Building real ZKML systems
- Implementing ZK-friendly activation functions
- Building verifiable neural networks
- Working with existing ZKML frameworks
- Optimizing circuit size and proof time
- Model-specific optimizations

### Module 5: Advanced ZKML Topics (2 hours)
**Exercises 21-25** | Cutting-edge ZKML techniques
- Recursive proofs for deep networks
- Batch verification
- ZK training (not just inference)
- Hybrid approaches and optimizations
- Real-world deployment considerations

### Module 6: Final Project (1 hour)
Build a complete ZKML application from scratch!

## 🚀 Getting Started

### Prerequisites
- Basic understanding of Python or Rust
- Familiarity with command line
- Basic cryptography knowledge (helpful but not required)
- Basic ML knowledge (helpful but not required)

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Verify installation
python zkml_course.py verify

# Start the course
python zkml_course.py watch
```

### How It Works

Just like Rustlings, this course uses a "watch" mode that:
1. Automatically detects which exercise you're on
2. Runs tests when you save changes
3. Provides hints when you're stuck
4. Guides you through the entire curriculum

Each exercise contains:
- `// TODO:` or `# TODO:` markers where you need to write code
- `// FIXME:` or `# FIXME:` markers for code you need to fix
- Comments explaining the concepts
- Test cases to verify your solution

## 📖 Using the Course

### Running Exercises

```bash
# Watch mode (recommended) - auto-runs tests on file changes
python zkml_course.py watch

# Run a specific exercise
python zkml_course.py run exercises/01_intro/zkp_basics.py

# Get hints for current exercise
python zkml_course.py hint

# Check your progress
python zkml_course.py progress

# Run all tests
python zkml_course.py test
```

### Exercise Format

Each exercise file looks like this:

```python
"""
Exercise: [Name]
Time: ~XX minutes

📚 Read: [reading materials]
📺 Watch: [video links]

[Explanation of the concept]
"""

# TODO: Your code here

def solution():
    # FIXME: Fix this implementation
    pass

# Tests (don't modify)
def test_solution():
    assert solution() == expected_result
```

## 🎓 Learning Resources

Each exercise includes curated resources:
- **Video lectures** from leading researchers
- **Research papers** and blog posts
- **Documentation** from ZKML frameworks
- **Interactive demos** when available

## 🏆 Completion

Upon completing all exercises and the final project, you will:
- ✅ Understand Zero-Knowledge Proof fundamentals
- ✅ Know how to convert ML models to arithmetic circuits
- ✅ Be able to build verifiable ML systems
- ✅ Have practical experience with ZKML frameworks
- ✅ Understand privacy-preserving ML techniques
- ✅ Have a portfolio project showcasing your skills

## 🛠️ Tech Stack

This course uses:
- **Python** for most exercises and scripting
- **Circom** for circuit definitions
- **snarkjs** for proof generation
- **PyTorch/NumPy** for ML operations
- **Rust** (optional, for advanced exercises)

## 📁 Course Structure

```
zkml/
├── README.md                 # This file
├── COURSE_INFO.md           # Detailed syllabus and resources
├── zkml_course.py           # Course runner script
├── requirements.txt         # Python dependencies
├── package.json            # Node.js dependencies (for Circom)
├── exercises/              # All course exercises
│   ├── 01_intro/          # Module 1: ZK Proofs Intro
│   ├── 02_ml_basics/      # Module 2: ML Basics
│   ├── 03_zkml_fundamentals/  # Module 3: ZKML Core
│   ├── 04_practical/      # Module 4: Implementations
│   ├── 05_advanced/       # Module 5: Advanced Topics
│   └── 06_final_project/  # Final Project
├── solutions/             # Reference solutions (hidden until completion)
└── resources/            # Additional learning materials
```

## 🤝 Contributing

Found an issue or want to improve an exercise? Contributions welcome!

## 📝 License

This course is open source and available for educational purposes.

## 🌟 Acknowledgments

Inspired by:
- Rustlings (Rust learning tool)
- Modern ZKML research from PSE, a16z crypto, Modulus Labs
- zkML community initiatives

---

Ready to begin? Run `python zkml_course.py watch` and start your ZKML journey! 🚀

