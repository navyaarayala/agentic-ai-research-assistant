import argparse
from pathlib import Path

from src.workflow import build_workflow


def main():
    parser = argparse.ArgumentParser(
        description="Agentic AI Research Assistant"
    )

    parser.add_argument(
        "question",
        help="Research question to investigate",
    )

    parser.add_argument(
        "--max-iterations",
        type=int,
        default=2,
        choices=range(1, 6),
        help="Maximum research iterations (1-5)",
    )

    parser.add_argument(
        "--output",
        default="results/research_report.md",
        help="Output report file",
    )

    args = parser.parse_args()

    if not args.question.strip():
        parser.error("Research question cannot be empty.")

    state = {
        "question": args.question,
        "research_plan": [],
        "evidence": [],
        "evaluation_feedback": "",
        "sufficient_evidence": False,
        "iteration": 0,
        "max_iterations": args.max_iterations,
        "final_report": "",
        "errors": [],
    }

    print("Starting research workflow...")

    workflow = build_workflow()
    result = workflow.invoke(state)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        result["final_report"], encoding="utf-8"
    )

    print(result["final_report"])
    print("\n--- Research Summary ---")
    print(f"Iterations: {result['iteration']}")
    print(f"Sources collected: {len(result['evidence'])}")
    print(f"Errors: {len(result['errors'])}")
    print(f"Report saved to: {output}")


if __name__ == "__main__":
    main()
