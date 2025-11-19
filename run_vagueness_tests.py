#!/usr/bin/env python3
"""
Test runner for vagueness detection on a set of sample prompts.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from prompt_agent import PromptAgent

def parse_test_prompts(file_path):
    """Parse test prompts from the test file."""
    prompts = []
    current_category = None
    current_test = None
    current_prompt = []
    
    with open(file_path, 'r') as f:
        for line in f:
            stripped = line.strip()
            
            # Skip empty lines and separators
            if not stripped or stripped == '---':
                if current_test and current_prompt:
                    # Save current prompt before category change
                    prompt_text = '\n'.join(current_prompt).strip()
                    if prompt_text:
                        prompts.append({
                            'category': current_category,
                            'test': current_test,
                            'prompt': prompt_text
                        })
                    current_prompt = []
                continue
            
            # Category header
            if stripped.startswith('##') and not stripped.startswith('###'):
                # Save previous prompt if exists
                if current_test and current_prompt:
                    prompt_text = '\n'.join(current_prompt).strip()
                    if prompt_text:
                        prompts.append({
                            'category': current_category,
                            'test': current_test,
                            'prompt': prompt_text
                        })
                current_category = stripped.replace('##', '').strip()
                current_test = None
                current_prompt = []
            
            # Test header
            elif stripped.startswith('###'):
                # Save previous prompt if exists
                if current_test and current_prompt:
                    prompt_text = '\n'.join(current_prompt).strip()
                    if prompt_text:
                        prompts.append({
                            'category': current_category,
                            'test': current_test,
                            'prompt': prompt_text
                        })
                current_test = stripped.replace('###', '').strip()
                current_prompt = []
            
            # Regular line - add to current prompt
            elif not stripped.startswith('#'):
                current_prompt.append(stripped)
    
    # Add last prompt
    if current_test and current_prompt:
        prompt_text = '\n'.join(current_prompt).strip()
        if prompt_text:
            prompts.append({
                'category': current_category,
                'test': current_test,
                'prompt': prompt_text
            })
    
    return prompts

def main():
    test_file = Path(__file__).parent / "test_prompts.txt"
    
    if not test_file.exists():
        print(f"Error: {test_file} not found")
        return
    
    prompts = parse_test_prompts(test_file)
    agent = PromptAgent()
    
    print("=" * 80)
    print("VAGUENESS DETECTION TEST SUITE")
    print("=" * 80)
    print()
    
    results = []
    
    for i, item in enumerate(prompts, 1):
        if not item['prompt']:
            continue
            
        print(f"\n[{i}] {item['test']}")
        print(f"Category: {item['category']}")
        print(f"Prompt: {item['prompt'][:100]}..." if len(item['prompt']) > 100 else f"Prompt: {item['prompt']}")
        print("-" * 80)
        
        report = agent.analyze(item['prompt'])
        
        print(f"Vagueness Score: {report.vagueness.score:.1f}/100.0")
        print(f"Word Count: {report.vagueness.word_count}")
        print(f"Fundamentals Coverage: {report.coverage:.2%}")
        print(f"Risk Level: {report.risk_level}")
        
        # Show vagueness factors
        if report.vagueness.contributing_factors:
            print("\nVagueness Factors:")
            for factor in report.vagueness.contributing_factors:
                print(f"  - {factor}")
        
        # Show vague terms found
        if report.vagueness.vague_terms:
            print(f"\nVague Terms Found: {', '.join(report.vagueness.vague_terms[:10])}")
        
        # Show missing fundamentals
        missing = [f.name for f in report.fundamentals if not f.met]
        if missing:
            print(f"\nMissing Fundamentals: {', '.join(missing)}")
        
        # Show quick actions
        if report.quick_actions:
            print(f"\nQuick Actions:")
            for action in report.quick_actions[:3]:
                print(f"  - {action}")
        
        results.append({
            'test': item['test'],
            'category': item['category'],
            'vagueness': report.vagueness.score,
            'coverage': report.coverage,
            'risk': report.risk_level
        })
        
        print()
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    
    # Group by category
    by_category = {}
    for r in results:
        cat = r['category']
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(r)
    
    for category, cat_results in by_category.items():
        avg_vagueness = sum(r['vagueness'] for r in cat_results) / len(cat_results)
        avg_coverage = sum(r['coverage'] for r in cat_results) / len(cat_results)
        print(f"\n{category}:")
        print(f"  Average Vagueness: {avg_vagueness:.2f}")
        print(f"  Average Coverage: {avg_coverage:.2%}")
        print(f"  Tests: {len(cat_results)}")
    
    # Overall stats
    if results:
        overall_vagueness = sum(r['vagueness'] for r in results) / len(results)
        overall_coverage = sum(r['coverage'] for r in results) / len(results)
        print(f"\nOverall:")
        print(f"  Average Vagueness: {overall_vagueness:.2f}")
        print(f"  Average Coverage: {overall_coverage:.2%}")
        print(f"  Total Tests: {len(results)}")
    else:
        print("\nNo prompts found to test!")

if __name__ == "__main__":
    main()

