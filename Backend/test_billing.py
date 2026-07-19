from services.billing_service import (
    extract_parts_from_invoice,
    parse_parts,
    fill_excel_template
)

parts = extract_parts_from_invoice(
    r"C:\Users\Purujeet Kumar\Documents\Policy\uploads\Pre Inv - 4453.pdf"
)

data = parse_parts(parts)

output = fill_excel_template(
    data,
    r"templates\JH 01EZ 2738.xlsx",
    r"generated_bills\output.xlsx"
)

print(output)