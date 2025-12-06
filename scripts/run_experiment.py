import csv
from datetime import datetime
from pathlib import Path

def load_rendered_prompts():
    project_root = Path(__file__).resolve().parent.parent
    rendered_dir = project_root / "prompts" / "rendered"

    prompts = {}
    for file in rendered_dir.glob("*.txt"):
        condition = file.stem  # e.g., 'neutral'
        prompts[condition] = file.read_text(encoding="utf-8")
    return prompts

def main():
    project_root = Path(__file__).resolve().parent.parent
    results_path = project_root / "results" / "llm_responses.csv"

    # Ensure results directory exists
    results_path.parent.mkdir(parents=True, exist_ok=True)

    # Load prompts
    prompts = load_rendered_prompts()
    conditions = list(prompts.keys())

    print("\nLoaded prompt conditions:")
    for c in conditions:
        print(f" - {c}")

    print("\nThis script will help you log LLM responses manually.")
    print("For each condition, you will:")
    print("  1. Copy the rendered prompt")
    print("  2. Paste it into the LLM")
    print("  3. Copy the LLM's response")
    print("  4. Paste the response here when asked\n")

    # CSV header (only written once)
    write_header = not results_path.exists()

    with open(results_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if write_header:
            writer.writerow([
                "timestamp",
                "model_name",
                "model_version",
                "condition",
                "prompt_text",
                "response_text"
            ])

        print("Let's begin collecting responses...\n")

        while True:
            print("Choose model:")
            print("1 = GPT-4.1")
            print("2 = Claude Sonnet 4.5")
            print("3 = Llama 3.3 70B")
            model_choice = input("Enter model number (or 'q' to quit): ").strip()

            if model_choice.lower() == "q":
                print("Exiting.")
                break

            model_map = {
                "1": ("GPT-4.1", "OpenAI ChatGPT"),
                "2": ("Claude 4.5 Sonnet", "Anthropic Claude"),
                "3": ("Llama 3.3 70B Instruct", "HuggingFace Chat"),
            }

            if model_choice not in model_map:
                print("Invalid selection.\n")
                continue

            model_name, provider = model_map[model_choice]

            print(f"\nYou selected: {model_name} ({provider})\n")

            # Iterate through each prompt condition
            for cond in conditions:
                prompt_text = prompts[cond]

                print("=" * 60)
                print(f"CONDITION: {cond}")
                print("=" * 60)
                print("\nCopy the following prompt and paste it into the LLM:\n")
                print(prompt_text)
                print("\nAfter you get the LLM response, paste it below.")
                response_text = input("\nPaste LLM response:\n")

                timestamp = datetime.utcnow().isoformat()

                writer.writerow([
                    timestamp,
                    model_name,
                    provider,
                    cond,
                    prompt_text,
                    response_text
                ])

                print(f"\nLogged response for condition '{cond}'.\n")

            print("All conditions completed for this model.\n")

    print(f"\nAll data logged to: {results_path}")

if __name__ == "__main__":
    main()
