#!/usr/bin/env python3
"""
ZKML Course Runner - Rustlings-style interactive learning tool
"""

import os
import sys
import time
import subprocess
import json
from pathlib import Path
from typing import List, Dict, Optional
import argparse

# Color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    END = '\033[0m'

EXERCISE_ORDER = [
    # Module 1: Introduction to Zero-Knowledge Proofs
    "exercises/01_intro/ex01_zkp_basics.py",
    "exercises/01_intro/ex02_interactive_proofs.py",
    "exercises/01_intro/ex03_snarks.py",
    "exercises/01_intro/ex04_circuits.py",
    "exercises/01_intro/ex05_first_circom.circom",
    
    # Module 2: Machine Learning Basics
    "exercises/02_ml_basics/ex06_forward_pass.py",
    "exercises/02_ml_basics/ex07_activations.py",
    "exercises/02_ml_basics/ex08_quantization.py",
    "exercises/02_ml_basics/ex09_compression.py",
    "exercises/02_ml_basics/ex10_finite_fields.py",
    
    # Module 3: ZKML Fundamentals
    "exercises/03_zkml_fundamentals/ex11_why_zkml.py",
    "exercises/03_zkml_fundamentals/ex12_ml_to_circuits.py",
    "exercises/03_zkml_fundamentals/ex13_witness_generation.py",
    "exercises/03_zkml_fundamentals/ex14_proof_generation.py",
    "exercises/03_zkml_fundamentals/ex15_end_to_end.py",
    
    # Module 4: Practical ZKML Implementations
    "exercises/04_practical/ex16_zk_activations.py",
    "exercises/04_practical/ex17_linear_classifier.py",
    "exercises/04_practical/ex18_neural_network.py",
    "exercises/04_practical/ex19_ezkl.py",
    "exercises/04_practical/ex20_optimization.py",
    
    # Module 5: Advanced ZKML Topics
    "exercises/05_advanced/ex21_recursive_proofs.py",
    "exercises/05_advanced/ex22_batch_verification.py",
    "exercises/05_advanced/ex23_private_training.py",
    "exercises/05_advanced/ex24_hybrid_approaches.py",
    "exercises/05_advanced/ex25_deployment.py",
]

PROGRESS_FILE = ".zkml_progress.json"

def load_progress() -> Dict:
    """Load progress from file"""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r') as f:
            return json.load(f)
    return {"completed": [], "current": 0}

def save_progress(progress: Dict):
    """Save progress to file"""
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(progress, f, indent=2)

def get_current_exercise() -> Optional[str]:
    """Get the current exercise to work on"""
    progress = load_progress()
    current_idx = progress.get("current", 0)
    if current_idx < len(EXERCISE_ORDER):
        return EXERCISE_ORDER[current_idx]
    return None

def check_todo_fixme(file_path: str) -> bool:
    """Check if file contains TODO or FIXME markers"""
    try:
        with open(file_path, 'r') as f:
            content = f.read()
            return 'TODO' in content or 'FIXME' in content
    except:
        return True

def run_exercise(exercise_path: str) -> tuple[bool, str]:
    """Run an exercise and return (success, output)"""
    if not os.path.exists(exercise_path):
        return False, f"Exercise file not found: {exercise_path}"
    
    # Check for TODO/FIXME
    if check_todo_fixme(exercise_path):
        return False, "Exercise still contains TODO or FIXME markers. Complete them first!"
    
    # Run based on file type
    if exercise_path.endswith('.py'):
        result = subprocess.run(
            [sys.executable, exercise_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        success = result.returncode == 0
        output = result.stdout + result.stderr
        return success, output
    
    elif exercise_path.endswith('.circom'):
        # For Circom files, check if they compile
        result = subprocess.run(
            ['circom', exercise_path, '--r1cs', '--wasm', '--sym'],
            capture_output=True,
            text=True,
            timeout=30
        )
        success = result.returncode == 0
        output = result.stdout + result.stderr
        return success, output
    
    return False, "Unknown file type"

def print_header():
    """Print course header"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}")
    print("╔═══════════════════════════════════════════════════════════╗")
    print("║           🔐 ZKML Course - Interactive Learning          ║")
    print("║           Zero-Knowledge Machine Learning                ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    print(f"{Colors.END}\n")

def print_progress():
    """Print current progress"""
    progress = load_progress()
    completed = len(progress.get("completed", []))
    total = len(EXERCISE_ORDER)
    percentage = (completed / total) * 100 if total > 0 else 0
    
    print(f"{Colors.BOLD}Progress: {completed}/{total} exercises completed ({percentage:.1f}%){Colors.END}")
    print(f"{'█' * int(percentage / 2)}{'░' * (50 - int(percentage / 2))}")
    print()

def print_exercise_info(exercise_path: str):
    """Print information about current exercise"""
    print(f"{Colors.BOLD}{Colors.BLUE}Current Exercise:{Colors.END} {exercise_path}\n")
    
    # Try to extract exercise description from file
    try:
        with open(exercise_path, 'r') as f:
            lines = f.readlines()
            in_docstring = False
            for line in lines[:30]:  # Check first 30 lines
                if '"""' in line or "'''" in line:
                    in_docstring = not in_docstring
                    continue
                if in_docstring:
                    print(f"{Colors.CYAN}{line.rstrip()}{Colors.END}")
    except:
        pass
    print()

def get_hint(exercise_path: str) -> str:
    """Get hint for current exercise"""
    # Try to find hint in the exercise file
    try:
        with open(exercise_path, 'r') as f:
            content = f.read()
            if '# HINT:' in content:
                lines = content.split('\n')
                hints = [line.replace('# HINT:', '').strip() 
                        for line in lines if '# HINT:' in line]
                return '\n'.join(hints)
    except:
        pass
    return "No hints available for this exercise."

def watch_mode():
    """Watch mode - continuously check for changes and run tests"""
    print_header()
    print(f"{Colors.YELLOW}👀 Watch mode activated! Save your files to run tests.{Colors.END}")
    print(f"{Colors.YELLOW}Press Ctrl+C to exit.{Colors.END}\n")
    
    last_modified = {}
    
    try:
        while True:
            exercise = get_current_exercise()
            if not exercise:
                print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 Congratulations! You've completed all exercises!{Colors.END}")
                print(f"{Colors.GREEN}Time to start your final project!{Colors.END}\n")
                break
            
            # Check if file was modified
            if os.path.exists(exercise):
                current_mtime = os.path.getmtime(exercise)
                if exercise not in last_modified or last_modified[exercise] != current_mtime:
                    last_modified[exercise] = current_mtime
                    
                    os.system('clear' if os.name != 'nt' else 'cls')
                    print_header()
                    print_progress()
                    print_exercise_info(exercise)
                    
                    print(f"{Colors.YELLOW}Running tests...{Colors.END}\n")
                    success, output = run_exercise(exercise)
                    
                    if success:
                        print(f"{Colors.GREEN}{Colors.BOLD}✓ All tests passed!{Colors.END}")
                        print(output)
                        print(f"\n{Colors.GREEN}Moving to next exercise...{Colors.END}\n")
                        
                        # Mark as completed and move to next
                        progress = load_progress()
                        if exercise not in progress["completed"]:
                            progress["completed"].append(exercise)
                        progress["current"] = progress.get("current", 0) + 1
                        save_progress(progress)
                    else:
                        print(f"{Colors.RED}{Colors.BOLD}✗ Tests failed!{Colors.END}")
                        print(f"{Colors.RED}{output}{Colors.END}")
                        print(f"\n{Colors.YELLOW}💡 Hint: Run 'python zkml_course.py hint' for help{Colors.END}\n")
            
            time.sleep(1)
    
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Watch mode stopped.{Colors.END}")

def run_command(exercise_path: str):
    """Run a specific exercise"""
    print_header()
    print(f"{Colors.BLUE}Running: {exercise_path}{Colors.END}\n")
    
    success, output = run_exercise(exercise_path)
    
    if success:
        print(f"{Colors.GREEN}{Colors.BOLD}✓ All tests passed!{Colors.END}")
        print(output)
    else:
        print(f"{Colors.RED}{Colors.BOLD}✗ Tests failed!{Colors.END}")
        print(f"{Colors.RED}{output}{Colors.END}")
    
    sys.exit(0 if success else 1)

def hint_command():
    """Show hint for current exercise"""
    exercise = get_current_exercise()
    if not exercise:
        print(f"{Colors.GREEN}You've completed all exercises!{Colors.END}")
        return
    
    print_header()
    print(f"{Colors.BOLD}Hint for {exercise}:{Colors.END}\n")
    print(f"{Colors.CYAN}{get_hint(exercise)}{Colors.END}\n")

def verify_command():
    """Verify installation"""
    print_header()
    print(f"{Colors.BOLD}Verifying installation...{Colors.END}\n")
    
    checks = [
        ("Python", [sys.executable, "--version"]),
        ("pip", ["pip", "--version"]),
    ]
    
    all_good = True
    for name, cmd in checks:
        try:
            result = subprocess.run(cmd, capture_output=True, timeout=5)
            if result.returncode == 0:
                print(f"{Colors.GREEN}✓ {name} installed{Colors.END}")
            else:
                print(f"{Colors.RED}✗ {name} not found{Colors.END}")
                all_good = False
        except:
            print(f"{Colors.RED}✗ {name} not found{Colors.END}")
            all_good = False
    
    if all_good:
        print(f"\n{Colors.GREEN}{Colors.BOLD}All checks passed! You're ready to start.{Colors.END}")
        print(f"{Colors.GREEN}Run: python zkml_course.py watch{Colors.END}\n")
    else:
        print(f"\n{Colors.RED}Some checks failed. Please install missing dependencies.{Colors.END}\n")

def progress_command():
    """Show detailed progress"""
    print_header()
    print_progress()
    
    progress = load_progress()
    completed = set(progress.get("completed", []))
    
    print(f"{Colors.BOLD}Exercise Status:{Colors.END}\n")
    
    current_module = None
    for i, exercise in enumerate(EXERCISE_ORDER):
        # Extract module name
        module = exercise.split('/')[1]
        if module != current_module:
            current_module = module
            print(f"\n{Colors.BOLD}{Colors.MAGENTA}{module.replace('_', ' ').title()}{Colors.END}")
        
        status = f"{Colors.GREEN}✓{Colors.END}" if exercise in completed else f"{Colors.YELLOW}○{Colors.END}"
        current = f" {Colors.CYAN}← current{Colors.END}" if i == progress.get("current", 0) else ""
        print(f"  {status} {os.path.basename(exercise)}{current}")
    
    print()

def main():
    parser = argparse.ArgumentParser(description='ZKML Course Runner')
    parser.add_argument('command', nargs='?', default='watch',
                       choices=['watch', 'run', 'hint', 'verify', 'progress', 'test'],
                       help='Command to run')
    parser.add_argument('exercise', nargs='?', help='Exercise to run (for run command)')
    
    args = parser.parse_args()
    
    if args.command == 'watch':
        watch_mode()
    elif args.command == 'run':
        if not args.exercise:
            print(f"{Colors.RED}Error: Please specify an exercise to run{Colors.END}")
            sys.exit(1)
        run_command(args.exercise)
    elif args.command == 'hint':
        hint_command()
    elif args.command == 'verify':
        verify_command()
    elif args.command == 'progress':
        progress_command()
    elif args.command == 'test':
        # Run all tests
        print_header()
        print(f"{Colors.BOLD}Running all tests...{Colors.END}\n")
        passed = 0
        failed = 0
        for exercise in EXERCISE_ORDER:
            if os.path.exists(exercise):
                success, _ = run_exercise(exercise)
                if success:
                    print(f"{Colors.GREEN}✓{Colors.END} {exercise}")
                    passed += 1
                else:
                    print(f"{Colors.RED}✗{Colors.END} {exercise}")
                    failed += 1
        print(f"\n{Colors.BOLD}Results: {passed} passed, {failed} failed{Colors.END}\n")

if __name__ == "__main__":
    main()

