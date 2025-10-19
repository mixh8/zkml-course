"""
Exercise 11: Why ZKML?
Time: ~20 minutes

📚 Read:
- https://worldcoin.org/blog/engineering/intro-to-zkml
- https://arxiv.org/abs/2310.08351 (ZKML Survey)

📺 Watch:
- ZKML Overview by PSE (22 min)
  https://www.youtube.com/watch?v=xV2aDt9FeDE

LEARNING OBJECTIVES:
- Understand privacy-preserving ML
- Learn about verifiable computation
- Explore ZKML use cases
- Understand when to use ZKML

ZKML enables two key properties:
1. PRIVACY: Run ML inference without revealing inputs or model
2. VERIFIABILITY: Prove computation was done correctly
"""

from typing import Dict, List


def identify_zkml_use_case(scenario: Dict) -> Dict:
    """
    Determine if a scenario is a good fit for ZKML
    
    TODO: Analyze scenario and return dict with:
    - 'needs_privacy': bool - Does it need private inputs?
    - 'needs_verification': bool - Does it need proof of correct computation?
    - 'zkml_appropriate': bool - Is ZKML a good fit?
    - 'reason': str - Why or why not?
    
    Scenarios have keys: 'description', 'data_sensitive', 'trust_needed'
    """
    # TODO: Your code here
    pass


def calculate_zkml_overhead(model_operations: int, overhead_factor: float = 100) -> Dict:
    """
    Estimate computational overhead of ZKML
    
    ZKML is expensive! Typically 100-1000x slower than regular inference.
    
    TODO: Return dict with:
    - 'regular_ops': model_operations
    - 'zkml_ops': model_operations * overhead_factor
    - 'overhead_multiplier': overhead_factor
    - 'feasibility': str - 'fast', 'moderate', 'slow'
    
    Feasibility:
    - fast: < 1M operations
    - moderate: 1M - 100M operations  
    - slow: > 100M operations
    """
    # TODO: Your code here
    pass


def compare_privacy_techniques() -> Dict:
    """
    Compare different privacy-preserving ML techniques
    
    TODO: Return comparison of:
    - 'zkml': Zero-Knowledge Machine Learning
    - 'mpc': Multi-Party Computation
    - 'he': Homomorphic Encryption
    - 'tee': Trusted Execution Environments
    
    For each, include:
    - 'privacy_level': 'high', 'medium', 'low'
    - 'verifiability': bool
    - 'performance_overhead': 'low', 'medium', 'high'
    - 'complexity': 'low', 'medium', 'high'
    """
    # TODO: Your code here
    pass


# Example use cases
ZKML_USE_CASES = {
    'private_credit_scoring': {
        'description': 'Prove creditworthiness without revealing financial details',
        'data_sensitive': True,
        'trust_needed': True,
        'inputs': 'Private financial data',
        'outputs': 'Credit score proof',
        'benefit': 'Privacy for user, verification for lender'
    },
    'on_chain_ai': {
        'description': 'Run AI models on blockchain with proof of correct execution',
        'data_sensitive': False,
        'trust_needed': True,
        'inputs': 'Public data',
        'outputs': 'Verified ML prediction',
        'benefit': 'Trustless AI on-chain'
    },
    'private_biometrics': {
        'description': 'Verify identity without revealing biometric data',
        'data_sensitive': True,
        'trust_needed': True,
        'inputs': 'Face/fingerprint',
        'outputs': 'Identity proof',
        'benefit': 'Privacy-preserving authentication'
    },
    'medical_diagnosis': {
        'description': 'Get diagnosis proof without revealing medical records',
        'data_sensitive': True,
        'trust_needed': True,
        'inputs': 'Private medical data',
        'outputs': 'Diagnosis proof',
        'benefit': 'Medical privacy + verifiable diagnosis'
    },
    'simple_calculator': {
        'description': 'Basic arithmetic operations',
        'data_sensitive': False,
        'trust_needed': False,
        'inputs': 'Public numbers',
        'outputs': 'Result',
        'benefit': 'None - ZKML overkill'
    }
}


def analyze_use_cases() -> Dict:
    """
    Analyze all use cases to determine ZKML appropriateness
    
    TODO: For each use case in ZKML_USE_CASES:
    1. Call identify_zkml_use_case()
    2. Store analysis results
    3. Return dict mapping use_case_name -> analysis
    """
    # TODO: Your code here
    pass


# Tests
def test_use_case_identification():
    """Test use case identification"""
    # Good use case: private credit scoring
    scenario = {
        'description': 'Credit scoring',
        'data_sensitive': True,
        'trust_needed': True
    }
    
    analysis = identify_zkml_use_case(scenario)
    assert analysis['zkml_appropriate'] == True, "Should identify as good ZKML use case"
    assert analysis['needs_privacy'] == True
    assert analysis['needs_verification'] == True
    
    # Bad use case: simple public calculation
    scenario2 = {
        'description': 'Calculator',
        'data_sensitive': False,
        'trust_needed': False
    }
    
    analysis2 = identify_zkml_use_case(scenario2)
    assert analysis2['zkml_appropriate'] == False, "Should identify as poor ZKML use case"
    
    print("✓ Use case identification works")


def test_overhead_calculation():
    """Test overhead estimation"""
    # Small model
    overhead = calculate_zkml_overhead(100_000, overhead_factor=100)
    assert overhead['feasibility'] == 'fast', "Small model should be fast"
    
    # Large model
    overhead = calculate_zkml_overhead(200_000_000, overhead_factor=100)
    assert overhead['feasibility'] == 'slow', "Large model should be slow"
    
    print("✓ Overhead calculation works")
    print(f"  100K ops -> {overhead['zkml_ops']:,} ZKML ops ({overhead['feasibility']})")


def test_privacy_comparison():
    """Test privacy technique comparison"""
    comparison = compare_privacy_techniques()
    
    assert 'zkml' in comparison
    assert 'mpc' in comparison
    assert 'he' in comparison
    assert 'tee' in comparison
    
    # ZKML should have high privacy and verifiability
    assert comparison['zkml']['privacy_level'] in ['high', 'medium']
    assert comparison['zkml']['verifiability'] == True
    
    print("✓ Privacy technique comparison works")
    for technique, props in comparison.items():
        print(f"  {technique.upper()}: privacy={props['privacy_level']}, "
              f"verifiable={props['verifiability']}")


def test_use_case_analysis():
    """Test full use case analysis"""
    analyses = analyze_use_cases()
    
    # Should analyze all use cases
    assert len(analyses) == len(ZKML_USE_CASES)
    
    # Private credit scoring should be appropriate
    assert analyses['private_credit_scoring']['zkml_appropriate'] == True
    
    # Simple calculator should not be appropriate
    assert analyses['simple_calculator']['zkml_appropriate'] == False
    
    print("✓ Use case analysis works")
    print("\nZKML Appropriateness:")
    for name, analysis in analyses.items():
        status = "✓ Good fit" if analysis['zkml_appropriate'] else "✗ Not suitable"
        print(f"  {name}: {status}")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Exercise 11: Why ZKML?")
    print("="*60 + "\n")
    
    try:
        test_use_case_identification()
        test_overhead_calculation()
        test_privacy_comparison()
        test_use_case_analysis()
        
        print("\n" + "="*60)
        print("🎉 All tests passed! You understand when to use ZKML!")
        print("="*60 + "\n")
        print("Key takeaways:")
        print("- ZKML provides privacy AND verifiability")
        print("- Best for: sensitive data + need for proof")
        print("- Overhead: 100-1000x slower than normal inference")
        print("- Trade-off: Privacy/trust vs performance")
        print("- Not always necessary - evaluate carefully!")
        print("\nNext: Converting ML models to circuits!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Hint: Consider both privacy needs and verification needs")
    except Exception as e:
        print(f"\n❌ Error: {e}")

