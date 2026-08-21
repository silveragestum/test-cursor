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


def calculate_commissions(text: str) -> tuple[list[dict[str, str]], str]:
    """Parse Name/Sales text and return table rows plus output file contents."""
    lines = [line.rstrip("\n") for line in text.splitlines() if line.strip()]
    if not lines:
        raise ValueError("The file is empty.")

    header = lines[0].split()
    if len(header) < 2 or header[0].lower() != "name" or header[1].lower() != "sales":
        raise ValueError("The file must start with columns Name and Sales.")

    rows: list[dict[str, str]] = []
    output_lines = ["Name\tSales\tCommission"]
    for line in lines[1:]:
        parts = line.split(None, 1)
        if len(parts) < 2:
            raise ValueError(f"Each data row needs a name and sales amount: {line!r}")
        name, sales_text = parts
        try:
            sales = float(sales_text)
        except ValueError as exc:
            raise ValueError(f"Invalid sales amount for {name}: {sales_text!r}") from exc
        commission = sales * commission_rate(sales)
        row = {
            "Name": name,
            "Sales": format_amount(sales),
            "Commission": format_amount(commission),
        }
        rows.append(row)
        output_lines.append(f"{row['Name']}\t{row['Sales']}\t{row['Commission']}")

    return rows, "\n".join(output_lines) + "\n"


def main() -> None:
    with open(INPUT_FILE, encoding="utf-8") as infile:
        text = infile.read()

    try:
        _rows, output = calculate_commissions(text)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    with open(OUTPUT_FILE, "w", encoding="utf-8") as outfile:
        outfile.write(output)


if __name__ == "__main__":
    main()
