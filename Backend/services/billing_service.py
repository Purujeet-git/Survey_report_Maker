import pdfplumber
import re
from openpyxl import load_workbook
import os
from copy import copy


def extract_parts_from_invoice(pdf_path):
    parts = []

    inside_parts = False

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if not text:
                continue

            lines = text.split("\n")

            for line in lines:

                if "Part Invoice" in line:
                    inside_parts = True
                    continue

                if "Labour and Services" in line:
                    inside_parts = False
                    break

                if not inside_parts:
                    continue

                # only rows beginning with serial no
                if re.match(r"^\d+\s", line):

                    parts.append(line)

    return parts

def parse_parts(parts):
    
    parsed = []
    
    for row in parts:
        
        try:
            tokens = row.split()
            
            bill_sl_no = int(tokens[0])
            
            qty_index = None
            
            for i, token in enumerate(tokens):
                
                if re.fullmatch(r"\d+\.\d+",token):
                    
                    qty_index = i
                    break
                
            if qty_index is None:
                continue
            
            qty = float(tokens[qty_index])
            
            amount = float(tokens[-1].replace(",",""))
            
            name = " ".join(tokens[2:qty_index-2])
            
            parsed.append(
                {
                    "sl_no":len(parsed) + 1,
                    "name_of_parts":name,
                    "qty":qty,
                    "condition":"",
                    "est_sl_no":"",
                    "bill_sl_no":bill_sl_no,
                    "at_0_deprn":amount
                }
            )
            
        except Exception as e:
            
            print("Failed:",row)
            print(e)
            
    return parsed


def fill_excel_template(
    parts_data,
    template_data,
    output_data
):
    
    wb = load_workbook(template_data)
    ws = wb.active
    
    start_row = 2
    
    ws.insert_rows(
        start_row,
        amount=len(parts_data) -1 
    )
    
    
    template_row = 2
    
    for row in range(3,start_row + len(parts_data)):
        
        for col in range(1,8):
            
            source = ws.cell(template_row,col)
            target = ws.cell(row,col)
            
            target.font = copy(source.font)
            target.border = copy(source.border)
            target.fill = copy(source.fill)
            target.number_format = copy(source.number_format)
            target.protection = copy(source.protection)
            target.alignment = copy(source.alignment)
        
    for i, item in enumerate(parts_data):
        
        row = start_row + i
            
        ws[f"A{row}"] = item["sl_no"]
        ws[f"B{row}"] = item["name_of_parts"]
        ws[f"C{row}"] = item["qty"]
        ws[f"D{row}"] = item["condition"]
        ws[f"E{row}"] = item["est_sl_no"]
        ws[f"F{row}"] = item["bill_sl_no"]
        ws[f"G{row}"] = item["at_0_deprn"]
        
    last_part_row = start_row + len(parts_data) - 1
        
    total_row = last_part_row + 1
    gst_row = total_row + 1
    net_row = gst_row + 1
        
    ws[f"B{total_row}"] = "Total" 
    
    ws[f"G{total_row}"] = (
        f"=SUM(G2:G{last_part_row})"
    )
    
    ws[f"B{gst_row}"] = "Add GST @18%"
    
    ws[f"G{gst_row}"] = (
        f"=G{total_row}*18/100"
    )
    
    ws[f"B{net_row}"] = "Net Parts Total"
    
    ws[f"G{net_row}"] = (
        f"=G{total_row}+G{gst_row}"
    )
    
    for col in range(1,8):
        
        source = ws.cell(2,col)
        
        ws.cell(total_row,col)._style = copy(source._style)
        ws.cell(gst_row,col)._style = copy(source._style)
        ws.cell(net_row,col)._style = copy(source._style)
        
    os.makedirs(
        "generated_bills",
        exist_ok=True
    )
    
    wb.save(output_data)
    
    return output_data