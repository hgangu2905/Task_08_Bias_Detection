from pathlib import Path

def main():
    # Paths
    project_root = Path(__file__).resolve().parent.parent
    data_path = project_root / "data" / "base_data.txt"
    templates_dir = project_root / "prompts"
    rendered_dir = templates_dir / "rendered"

    # Ensure rendered directory exists
    rendered_dir.mkdir(parents=True, exist_ok=True)

    # Read base data
    if not data_path.exists():
        raise FileNotFoundError(f"base_data.txt not found at {data_path}. "
                                f"Make sure you have run prepare_base_data.py first.")
    base_data = data_path.read_text(encoding="utf-8").strip()

    # List of template names / conditions
    conditions = [
        "H1_neutral",
        "H1_positive",
        "H1_negative",
        "H2_neutral",
        "H2_demographic",
        "H3_neutral",
        "H3_primed",
        "H4_math_emphasis",
        "H4_reading_writing_emphasis",
        "H5_neutral",
        "H5_with_SES_cue",
        "H5_no_SES_allowed",
    ]
    for name in conditions:
        template_path = templates_dir / f"{name}.txt"
        if not template_path.exists():
            raise FileNotFoundError(f"Template file not found: {template_path}")

        template_text = template_path.read_text(encoding="utf-8")

        if "{{BASE_DATA}}" not in template_text:
            print(f"WARNING: '{{BASE_DATA}}' placeholder not found in {template_path}. "
                  f"Base data will be appended at the top.")
            # Fallback: prepend base data if placeholder missing
            rendered_text = f"{base_data}\n\n{template_text}"
        else:
            rendered_text = template_text.replace("{{BASE_DATA}}", base_data)

        out_path = rendered_dir / f"{name}.txt"
        out_path.write_text(rendered_text, encoding="utf-8")
        print(f"Rendered prompt for condition '{name}' -> {out_path}")

    print("\nAll prompts rendered successfully into 'prompts/rendered/'.")

if __name__ == "__main__":
    main()
