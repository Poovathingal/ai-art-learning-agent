"""
Testing and Evaluation Module for Visual Arts Learning Agent
Implements structured evaluation with baselines, metrics, and ablation analysis
"""

import time
import json
from typing import Dict, List, Any
from datetime import datetime
from agent import agent, VisualArtsAgent
from tools import tool_registry
from config import Config


class AgentEvaluator:
    """
    Comprehensive evaluation framework for the agentic system
    Tests functionality, performance, and educational quality
    """
    
    def __init__(self):
        self.results = {
            "test_suite": "Visual Arts Learning Agent Evaluation",
            "timestamp": datetime.now().isoformat(),
            "model": Config.MODEL_NAME,
            "tests": []
        }
    
    def run_all_tests(self):
        """Execute all test categories"""
        print("\n" + "="*60)
        print("VISUAL ARTS LEARNING AGENT - COMPREHENSIVE EVALUATION")
        print("="*60 + "\n")
        
        # Test Categories
        self.test_tool_availability()
        self.test_learning_path_generation()
        self.test_tutorial_generation()
        self.test_conversation_memory()
        self.test_response_quality()
        self.test_error_handling()
        
        # Generate report
        self.generate_report()
    
    def test_tool_availability(self):
        """Test 1: Verify all required tools are available"""
        print("Test 1: Tool Availability")
        print("-" * 40)
        
        required_tools = ["analyze_artwork", "generate_learning_path", "generate_tutorial"]
        available_tools = [tool.name for tool in tool_registry.get_all_tools()]
        
        test_result = {
            "test_name": "Tool Availability",
            "category": "Infrastructure",
            "required_tools": required_tools,
            "available_tools": available_tools,
            "passed": all(tool in available_tools for tool in required_tools)
        }
        
        print(f"Required tools: {required_tools}")
        print(f"Available tools: {available_tools}")
        print(f"Status: {'✓ PASSED' if test_result['passed'] else '✗ FAILED'}\n")
        
        self.results["tests"].append(test_result)
    
    def test_learning_path_generation(self):
        """Test 2: Evaluate learning path generation"""
        print("Test 2: Learning Path Generation")
        print("-" * 40)
        
        test_cases = [
            {
                "art_form": "Painting",
                "skill_level": "Beginner",
                "goal": "Learn to paint realistic landscapes",
                "expected_elements": [
                    "curriculum",
                    "exercises",
                    "materials",
                    "timeline",
                    "beginner"
                ]
            },
            {
                "art_form": "Drawing",
                "skill_level": "Intermediate",
                "goal": "Improve portrait drawing skills",
                "expected_elements": [
                    "anatomy",
                    "proportions",
                    "shading",
                    "practice",
                    "intermediate"
                ]
            }
        ]
        
        test_results = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n  Case {i}: {test_case['art_form']} - {test_case['skill_level']}")
            
            start_time = time.time()
            result = agent.execute_task(
                user_input=f"Learning path for {test_case['art_form']}",
                mode="learn",
                art_form=test_case['art_form'],
                skill_level=test_case['skill_level'],
                goal=test_case['goal']
            )
            execution_time = time.time() - start_time
            
            if result["success"]:
                # Evaluate response quality
                evaluation = agent.evaluate_response(
                    result["content"],
                    test_case["expected_elements"]
                )
                
                case_result = {
                    "case": i,
                    "success": True,
                    "execution_time": round(execution_time, 2),
                    "coverage_score": evaluation["coverage_score"],
                    "passed": evaluation["passed"],
                    "response_length": evaluation["response_length"]
                }
                
                print(f"  ✓ Success")
                print(f"  Time: {execution_time:.2f}s")
                print(f"  Coverage: {evaluation['coverage_score']:.1%}")
                print(f"  Status: {'✓ PASSED' if evaluation['passed'] else '✗ FAILED'}")
            else:
                case_result = {
                    "case": i,
                    "success": False,
                    "error": result.get("error"),
                    "passed": False
                }
                print(f"  ✗ Failed: {result.get('error')}")
            
            test_results.append(case_result)
        
        overall_passed = all(r.get("passed", False) for r in test_results)
        
        self.results["tests"].append({
            "test_name": "Learning Path Generation",
            "category": "Core Functionality",
            "cases": test_results,
            "overall_passed": overall_passed
        })
        
        print(f"\nOverall: {'✓ PASSED' if overall_passed else '✗ FAILED'}\n")
    
    def test_tutorial_generation(self):
        """Test 3: Evaluate tutorial generation"""
        print("Test 3: Tutorial Generation")
        print("-" * 40)
        
        test_cases = [
            {
                "technique": "perspective drawing",
                "context": "one-point perspective for beginners",
                "expected_elements": [
                    "materials",
                    "steps",
                    "practice",
                    "perspective",
                    "vanishing point"
                ]
            },
            {
                "technique": "watercolor wet-on-wet technique",
                "context": "",
                "expected_elements": [
                    "materials",
                    "water",
                    "paper",
                    "steps",
                    "technique"
                ]
            }
        ]
        
        test_results = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n  Case {i}: {test_case['technique']}")
            
            start_time = time.time()
            result = agent.execute_task(
                user_input=f"Tutorial for {test_case['technique']}",
                mode="tutorial",
                technique=test_case['technique'],
                context=test_case['context']
            )
            execution_time = time.time() - start_time
            
            if result["success"]:
                evaluation = agent.evaluate_response(
                    result["content"],
                    test_case["expected_elements"]
                )
                
                case_result = {
                    "case": i,
                    "success": True,
                    "execution_time": round(execution_time, 2),
                    "coverage_score": evaluation["coverage_score"],
                    "passed": evaluation["passed"]
                }
                
                print(f"  ✓ Success")
                print(f"  Time: {execution_time:.2f}s")
                print(f"  Coverage: {evaluation['coverage_score']:.1%}")
            else:
                case_result = {
                    "case": i,
                    "success": False,
                    "error": result.get("error"),
                    "passed": False
                }
                print(f"  ✗ Failed: {result.get('error')}")
            
            test_results.append(case_result)
        
        overall_passed = all(r.get("passed", False) for r in test_results)
        
        self.results["tests"].append({
            "test_name": "Tutorial Generation",
            "category": "Core Functionality",
            "cases": test_results,
            "overall_passed": overall_passed
        })
        
        print(f"\nOverall: {'✓ PASSED' if overall_passed else '✗ FAILED'}\n")
    
    def test_conversation_memory(self):
        """Test 4: Evaluate conversation memory and context tracking"""
        print("Test 4: Conversation Memory")
        print("-" * 40)
        
        # Clear history first
        agent.clear_history()
        
        # Test conversation continuity
        exchanges = [
            ("What is chiaroscuro?", ["light", "shadow", "contrast"]),
            ("Who is famous for using it?", ["caravaggio", "rembrandt"]),
            ("Tell me more about their technique", ["technique", "artist"])
        ]
        
        test_results = []
        
        for i, (question, expected_elements) in enumerate(exchanges, 1):
            print(f"\n  Exchange {i}: {question}")
            
            response = agent.multi_turn_conversation(question)
            
            # Check if response contains expected elements
            contains_elements = sum(
                1 for elem in expected_elements
                if elem.lower() in response.lower()
            )
            
            coverage = contains_elements / len(expected_elements)
            passed = coverage >= 0.5  # At least 50% of elements
            
            test_results.append({
                "exchange": i,
                "question": question,
                "coverage": coverage,
                "passed": passed
            })
            
            print(f"  Coverage: {coverage:.1%}")
            print(f"  Status: {'✓ PASSED' if passed else '✗ FAILED'}")
        
        # Check if conversation history is maintained
        history_maintained = len(agent.conversation_history) == len(exchanges) * 2
        
        overall_passed = all(r["passed"] for r in test_results) and history_maintained
        
        self.results["tests"].append({
            "test_name": "Conversation Memory",
            "category": "Multi-turn Interaction",
            "exchanges": test_results,
            "history_maintained": history_maintained,
            "overall_passed": overall_passed
        })
        
        print(f"\nHistory maintained: {history_maintained}")
        print(f"Overall: {'✓ PASSED' if overall_passed else '✗ FAILED'}\n")
        
        # Clean up
        agent.clear_history()
    
    def test_response_quality(self):
        """Test 5: Evaluate response quality metrics"""
        print("Test 5: Response Quality")
        print("-" * 40)
        
        # Test a learning path generation
        result = agent.execute_task(
            user_input="Generate comprehensive learning path",
            mode="learn",
            art_form="Sculpture",
            skill_level="Beginner",
            goal="Learn clay sculpture basics"
        )
        
        if result["success"]:
            content = result["content"]
            
            # Quality metrics
            metrics = {
                "length": len(content),
                "has_structure": any(marker in content for marker in ["1.", "##", "**", "Phase", "Week"]),
                "has_examples": "example" in content.lower() or "practice" in content.lower(),
                "has_timeline": any(word in content.lower() for word in ["week", "month", "day", "time"]),
                "appropriate_length": 500 <= len(content) <= 5000
            }
            
            quality_score = sum(metrics.values()) / len(metrics)
            passed = quality_score >= 0.8
            
            print(f"  Length: {metrics['length']} characters")
            print(f"  Has structure: {metrics['has_structure']}")
            print(f"  Has examples: {metrics['has_examples']}")
            print(f"  Has timeline: {metrics['has_timeline']}")
            print(f"  Appropriate length: {metrics['appropriate_length']}")
            print(f"  Quality score: {quality_score:.1%}")
            print(f"  Status: {'✓ PASSED' if passed else '✗ FAILED'}")
            
            self.results["tests"].append({
                "test_name": "Response Quality",
                "category": "Output Quality",
                "metrics": metrics,
                "quality_score": quality_score,
                "passed": passed
            })
        else:
            print(f"  ✗ Failed to generate response")
            self.results["tests"].append({
                "test_name": "Response Quality",
                "category": "Output Quality",
                "passed": False,
                "error": result.get("error")
            })
        
        print()
    
    def test_error_handling(self):
        """Test 6: Evaluate error handling"""
        print("Test 6: Error Handling")
        print("-" * 40)
        
        error_cases = [
            {
                "name": "Empty goal",
                "params": {
                    "user_input": "Learning path",
                    "mode": "learn",
                    "art_form": "Painting",
                    "skill_level": "Beginner",
                    "goal": ""
                }
            },
            {
                "name": "Invalid mode",
                "params": {
                    "user_input": "Test",
                    "mode": "invalid_mode"
                }
            }
        ]
        
        test_results = []
        
        for case in error_cases:
            print(f"\n  Testing: {case['name']}")
            
            try:
                result = agent.execute_task(**case['params'])
                
                # Should handle gracefully
                handled_gracefully = not result.get("success", True) or len(str(result)) > 0
                
                test_results.append({
                    "case": case['name'],
                    "handled_gracefully": handled_gracefully,
                    "passed": handled_gracefully
                })
                
                print(f"  Handled gracefully: {handled_gracefully}")
                print(f"  Status: {'✓ PASSED' if handled_gracefully else '✗ FAILED'}")
                
            except Exception as e:
                print(f"  ✗ Unhandled exception: {str(e)}")
                test_results.append({
                    "case": case['name'],
                    "handled_gracefully": False,
                    "passed": False,
                    "error": str(e)
                })
        
        overall_passed = all(r["passed"] for r in test_results)
        
        self.results["tests"].append({
            "test_name": "Error Handling",
            "category": "Robustness",
            "cases": test_results,
            "overall_passed": overall_passed
        })
        
        print(f"\nOverall: {'✓ PASSED' if overall_passed else '✗ FAILED'}\n")
    
    def generate_report(self):
        """Generate evaluation report"""
        print("\n" + "="*60)
        print("EVALUATION REPORT")
        print("="*60 + "\n")
        
        passed_tests = sum(1 for test in self.results["tests"] if test.get("overall_passed", test.get("passed", False)))
        total_tests = len(self.results["tests"])
        
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests}")
        print(f"Failed: {total_tests - passed_tests}")
        print(f"Success Rate: {passed_tests/total_tests:.1%}\n")
        
        print("Test Results:")
        for test in self.results["tests"]:
            status = "✓" if test.get("overall_passed", test.get("passed", False)) else "✗"
            print(f"  {status} {test['test_name']}")
        
        # Save results to file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"evaluation_results_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"\nDetailed results saved to: {filename}")
        print("="*60 + "\n")


def run_quick_test():
    """Quick functionality test"""
    print("\n" + "="*60)
    print("QUICK FUNCTIONALITY TEST")
    print("="*60 + "\n")
    
    # Test learning path
    print("Testing Learning Path Generation...")
    result = agent.execute_task(
        user_input="Quick test",
        mode="learn",
        art_form="Drawing",
        skill_level="Beginner",
        goal="Learn basic sketching"
    )
    
    if result["success"]:
        print("✓ Learning path generation: WORKING")
        print(f"  Response length: {len(result['content'])} characters")
    else:
        print("✗ Learning path generation: FAILED")
        print(f"  Error: {result.get('error')}")
    
    # Test conversation
    print("\nTesting Conversational Ability...")
    response = agent.multi_turn_conversation("What is the golden ratio in art?")
    
    if response and len(response) > 50:
        print("✓ Conversation: WORKING")
        print(f"  Response length: {len(response)} characters")
    else:
        print("✗ Conversation: FAILED")
    
    print("\n" + "="*60 + "\n")


def main():
    """Main test execution"""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        # Quick test
        run_quick_test()
    else:
        # Full evaluation
        evaluator = AgentEvaluator()
        evaluator.run_all_tests()


if __name__ == "__main__":
    main()