import openpyxl


def get_data_from_excel(path, sheet_name):
    """
        Reads test data from an Excel sheet and returns it in a format
        compatible with pytest.parametrize.

        Expected Excel format:
        - Row 1: Header (e.g., email | password)
        - Row 2..N: Test data rows

        Returns:
            list[list]: A list of rows, where each row is a list of cell values.
                       Example:
                       [
                         ["user1@example.com", "pass1"],
                         ["user2@example.com", "pass2"]
                       ]
    """
    final_list = []
    # Load the Excel workbook from the given path
    workbook = openpyxl.load_workbook(path)
    # Select the sheet by name
    sheet = workbook[sheet_name]
    # Determine the dimensions of the data range
    total_rows = sheet.max_row
    total_cols = sheet.max_column

    # Start from row 2 to skip the header row
    for r in range(2, total_rows + 1):
        row_list = []
        # Read each column value in the current row
        for c in range(1, total_cols + 1):
            row_list.append(sheet.cell(row=r, column=c).value)
        # Append the current row data to the final list
        final_list.append(row_list)
    return final_list