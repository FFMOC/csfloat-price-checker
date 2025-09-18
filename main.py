from getPrice import get_csfloat_price
from openpyxl import load_workbook
import time
from openpyxl.styles import PatternFill


green_fill = PatternFill(start_color="90EE90", end_color="90EE90", fill_type="solid")  
red_fill   = PatternFill(start_color="FF7F7F", end_color="FF7F7F", fill_type="solid")  
blue_fill  = PatternFill(start_color="87CEFA", end_color="87CEFA", fill_type="solid")  

wb = load_workbook("text.xlsx")
ws = wb.active  

for row in ws.iter_rows(min_row=2, max_row=10, min_col=1, max_col=5):
    if row[0].value == None:
        break
    
    time.sleep(1)
    site_price = get_csfloat_price(row[0].value)
    my_price = row[1].value
    row[2].value = site_price 
   
    if site_price < my_price:
        row[4].value = "Check"
        row[4].fill = blue_fill
    elif site_price == my_price:
        row[4].value = "Best"
        row[4].fill = green_fill
    else:
        row[4].value = "Not best"
        row[4].fill = red_fill

    wb.save("text.xlsx")
    print("Done!")
    