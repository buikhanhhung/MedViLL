import json

def fix_empty_label(input_path, output_path):
    """
    Đọc file jsonl, chuyển label '' thành 'No Finding'
    """
    fixed_data = []

    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            sample = json.loads(line)

            if sample.get("label") == "''":
                sample["label"] = "'No Finding'"

            fixed_data.append(sample)

    with open(output_path, 'w', encoding='utf-8') as f:
        for sample in fixed_data:
            f.write(json.dumps(sample) + "\n")

if __name__ == "__main__":
    input_path = r"C:\Users\GIGABYTE\Documents\PPTTPTDLTG\MedViLL\Train_253_1.jsonl"
    output_path = r"C:\Users\GIGABYTE\Documents\PPTTPTDLTG\MedViLL\Train_253_2.jsonl"
    fix_empty_label(input_path, output_path)