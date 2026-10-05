import csv
from agent import run_agent, load_config, TOOLS
from task_set import TASKS

def evaluate(tasks, config, tools, output_csv="results.csv"):
    results = []
    correct = 0

    for task in tasks:
        print(f"\n=== Running {task['id']} ===")
        answer, steps, reason = run_agent(task["goal"], config, tools)
        passed = task["correct_answer_check"](answer)
        if passed:
            correct += 1
        results.append({
            "id": task["id"],
            "goal": task["goal"],
            "answer": answer,
            "steps": steps,
            "reason": reason,
            "passed": passed,
        })
        print(f"  Passed: {passed} | Steps: {steps} | Reason: {reason}")

    accuracy = correct / len(tasks)
    print(f"\nAccuracy: {correct}/{len(tasks)} = {accuracy:.1%}")

    with open(output_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    return accuracy, results

if __name__ == "__main__":
    config = load_config()
    evaluate(TASKS, config, TOOLS)
