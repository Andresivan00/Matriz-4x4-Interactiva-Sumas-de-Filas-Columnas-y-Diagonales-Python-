import random  # Library to generate random numbers

# ============================================
# INITIAL VARIABLES
# ============================================
matrix = []             # List that will contain our 4x4 matrix
row_sum = 0            # Stores the sum of a specific row
col_sum = 0            # Stores the sum of a specific column
main_diag_sum = 0      # Stores the sum of the main diagonal
sec_diag_sum = 0       # Stores the sum of the secondary diagonal
n = 4                   # Matrix size (4 rows x 4 columns)

# ============================================
# INITIAL MENU
# ============================================
# Show menu for the first time and store user's choice
option = int(input('''Choose operation to perform:
               1. Fill matrix
               2. Sum a row
               3. Sum a column
               4. Sum and show main diagonal
               5. Sum and show secondary diagonal
               6. Exit
Enter option: '''))

# ============================================
# MAIN LOOP → Repeats until user chooses to exit
# ============================================
while option != 6:  # While not option 6 (exit), keep repeating
    
    # OPTION 1 → Fill matrix with random numbers
    if option == 1:
        matrix = []  # Reset matrix (in case it was already filled)
        print("\nGenerated matrix:")
        for i in range(n):  # Traverse rows (0 to 3)
            matrix.append([])  # Add new empty row
            for j in range(n):  # Traverse columns (0 to 3)
                # Generate random number between 1 and 10 and add to row
                matrix[i].append(random.randint(1, 10))
                print(matrix[i][j], end=" ")  # Show generated number on same line
            print()  # Line break after each row
    
    # OPTION 2 → Sum specific row
    elif option == 2:
        if matrix:  # Check that matrix has been filled
            row = int(input("Enter row to sum (0-3): "))  # Ask for row number
            if 0 <= row < n:  # Verify number is within range
                row_sum = 0  # Reset accumulator
                for i in range(n):  # Traverse columns of that row
                    row_sum += matrix[row][i]  # Add value
                print(f"Sum of row {row} is: {row_sum}")
            else:
                print("Invalid row")  # Error message if row doesn't exist
        else:
            print("First you must fill the matrix (option 1).")
    
    # OPTION 3 → Sum specific column
    elif option == 3:
        if matrix:
            col = int(input("Enter column to sum (0-3): "))  # Ask for column number
            if 0 <= col < n:  # Verify column exists
                col_sum = 0  # Reset accumulator
                for i in range(n):  # Traverse rows adding value from that column
                    col_sum += matrix[i][col]
                print(f"Sum of column {col} is: {col_sum}")
            else:
                print("Invalid column")
        else:
            print("First you must fill the matrix (option 1).")
    
    # OPTION 4 → Sum and show main diagonal
    elif option == 4:
        if matrix:
            main_diag_sum = 0  # Reset accumulator
            print("Main diagonal:", end=" ")
            for i in range(n):
                value = matrix[i][i]  # Take positions [0,0], [1,1], [2,2], [3,3]
                print(value, end=" ")  # Show value
                main_diag_sum += value  # Accumulate
            print(f"\nSum of main diagonal: {main_diag_sum}")
        else:
            print("First you must fill the matrix (option 1).")
    
    # OPTION 5 → Sum and show secondary diagonal
    elif option == 5:
        if matrix:
            sec_diag_sum = 0  # Reset accumulator
            print("Secondary diagonal:", end=" ")
            for i in range(n):
                value = matrix[i][n - 1 - i]  # Take [0,3], [1,2], [2,1], [3,0]
                print(value, end=" ")  # Show value
                sec_diag_sum += value  # Accumulate
            print(f"\nSum of secondary diagonal: {sec_diag_sum}")
        else:
            print("First you must fill the matrix (option 1).")
    
    # If option is invalid
    else:
        print("Invalid option. Try again.")
    
    # ============================================
    # Ask for option again after each operation
    # ============================================
    option = int(input(
        "\nChoose operation to perform:\n"
        "1. Fill matrix\n"
        "2. Sum a row\n"
        "3. Sum a column\n"
        "4. Sum and show main diagonal\n"
        "5. Sum and show secondary diagonal\n"
        "6. Exit\n\n"
    ))

# Final message when exiting loop
print("Exiting program... Goodbye!")
