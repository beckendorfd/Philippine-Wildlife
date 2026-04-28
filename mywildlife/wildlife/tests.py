from openpyxl import Workbook
from models import Tane

# Create a new workbook and get the active sheet
wb = Workbook()
ws = wb.active

# Insert values into cells
ws['A1'] = Tane.common
ws['B1'] = Tane.kaikyuu

# Save the workbook
wb.save("seed_data.xlsx")
print("Done! 'John' is in A1 and 'Smith' is in B1. File saved as seed_data.xlsx")




