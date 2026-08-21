#!/usr/bin/env python3
"""Read salesman sales from commission.txt and write commissions to commission v2.txt."""

INPUT_FILE = "commission.txt"
OUTPUT_FILE = "commission v2.txt"


def commission_rate(sales: float) -> float:
    if sales <= 30000:
        return 0.01
    if sales <= 50000:
        return 0.02
    return 0.03


def format_amount(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return f"{value:.2f}"


def main() -> None:
    with open(INPUT_FILE, encoding="utf-8") as infile:
        lines = [line.rstrip("\n") for line in infile if line.strip()]

    if not lines:
        raise SystemExit(f"{INPUT_FILE} is empty")

    header = lines[0].split()
    if len(header) < 2 or header[0].lower() != "name" or header[1].lower() != "sales":
        raise SystemExit(f"{INPUT_FILE} must start with columns Name and Sales")

    output_lines = ["Name\tSales\tCommission"]
    for line in lines[1:]:
        name, sales_text = line.split(None, 1)
        sales = float(sales_text)
        commission = sales * commission_rate(sales)
        output_lines.append(
            f"{name}\t{format_amount(sales)}\t{format_amount(commission)}"
        )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as outfile:
        outfile.write("\n".join(output_lines) + "\n")


if __name__ == "__main__":
    main()
