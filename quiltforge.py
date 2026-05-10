import sqlite3

# connect to database (creates file if it doesn't exist)
connection = sqlite3.connect('quiltforge.db')

# create a cursor - this actually runs the SQL commands
cursor = connection.cursor()

# where the tables live - if they don't exist, create them
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS fabrics (
    id INTEGER PRIMARY KEY,
    designer TEXT,
    line TEXT,
    width REAL,
    length REAL,
    color TEXT,
    material TEXT,
    print_type TEXT,
    project TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS blocks (
    id INTEGER PRIMARY KEY,
    name TEXT,
    type TEXT,
    level TEXT,
    size REAL,
    pieces REAL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS fabric_block (
    id INTEGER PRIMARY KEY,
    fabric_id INTEGER,
    block_id INTEGER
    )
""")

# Seed default quilt blocks
cursor.execute("INSERT OR IGNORE INTO blocks (id, name, type, level, size, pieces) VALUES (1, 'Nine Patch', 'Traditional', 'Intermediate', 12.0, 8)")
cursor.execute("INSERT OR IGNORE INTO blocks (id, name, type, level, size, pieces) VALUES (2, '9-Square', 'Traditional', 'Beginner', 9.0, 9)")
cursor.execute("INSERT OR IGNORE INTO blocks (id, name, type, level, size, pieces) VALUES (3, 'Half-square Triangle', 'Traditional', 'Beginner', 4.5, 2)")
cursor.execute("INSERT OR IGNORE INTO blocks (id, name, type, level, size, pieces) VALUES (4, 'Flying Geese', 'Traditional', 'Intermediate', 6.5, 3)")
cursor.execute("INSERT OR IGNORE INTO blocks (id, name, type, level, size, pieces) VALUES (5, 'Log Cabin', 'Traditional', 'Advanced', 9.0, 13)")
connection.commit()

# Display welcome message and prompt for user name
print("""
*~ Welcome to Quiltforge~*
Where every stitch tells a story.
""")

name = input('Hello! What is your name? ')
print()

# Check if user exists in the database
cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
result = cursor.fetchone()

if result is None:
    cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
    connection.commit()
    print('Welcome to Quiltforge', name)

elif result:
    print('Welcome back to Quiltforge,', name)

# Main application loop
while True:
    print("""
    Menu Options

    1. Quilt Wizard - coming soon
    2. Fabric Calculator
    3. Block Catalog - manage your quilt blocks
    4. Fabric Stash
    5. My Projects
    6. Exit - Sew long for now!
    """)
    print()

    option = input('Please pick an option: ')

    if option == '1':
        print('Quilt Wizard')

    elif option == '2':
        print('Fabric Calculator')

    elif option == '3':
    # Block Catalog - displays pre-seeded quilt blocks.
        while True:
            print("""
            Block Catalog
            1. View all blocks
            2. Back to Main Menu  
            """)
            print('')

            option = input('Please pick an option: ')
            # View seeded blocks
            if option == '1':
                cursor.execute("SELECT * FROM blocks")
                blocks = cursor.fetchall()
                print()

                if blocks == []:
                    print('There are no blocks in the Database')

                elif blocks:
                    for block in blocks:
                        print(f"Block Name: {block[1]} \nBlock Type: {block[2]} \nDifficulty Level: {block[3]} \nBlock Size (unfinished): {block[4]} \nPiece Count: {block[5]}")                        
                        print('-' * 30)    
            elif option == '2':
                print('Back to main menu')
                break
            else:
                print('Invalid Response')
    
    # Fabric Stash - manage your fabric inventory - full CRUD functionality
    elif option == '4':
        while True:
            print("""
            Fabric Stash
            1. Add a fabric
            2. View all fabrics
            3. Update a fabric
            4. Delete a fabric
            5. Back to main menu      
            """)
            print('')

            #  adding menu option for adding a fabric
            option = input('Please pick an option: ')
            # Add a fabric
            if option == '1':
                print('Add a fabric')

                designer = input('Please enter the designer name (can be found on selvege): ')
                line = input('Enter fabric line name (can be found on selvege): ')
                width = float(input('Enter width in inches (most fabrics are 42): '))
                length = float(input('Enter length (in yards, e.g. 0.25 for a fat quarter): '))              
                color = input('Enter color: ')
                material = input('Enter material (e.g. cotton): ')
                print_type = input('Enter print type (e.g. calico, graphic, stripe): ')
            
                
                cursor.execute("INSERT INTO fabrics (designer, line, width, length, color, material, print_type) VALUES (?, ?, ?, ?, ?, ?, ?)", (designer, line, width, length, color, material, print_type))
                connection.commit()

            # Retrieve and display all fabrics
            elif option == '2':
                cursor.execute("SELECT * FROM fabrics")
                fabrics = cursor.fetchall()
                print()

                if fabrics == []:
                    print('There are no fabrics in the Database')

                elif fabrics:
                    for fabric in fabrics:
                        print(f"Designer: {fabric[1]} \nLine: {fabric[2]} \nColor: {fabric[5]} \nMaterial: {fabric[6]} \nFabric Print: {fabric[7]} \nLength: {fabric[4]} \nWidth: {fabric[3]}")                        
                        print('-' * 30)

            # Update fabric yardage by ID
            elif option == '3':
                cursor.execute("SELECT * FROM fabrics")
                fabrics = cursor.fetchall()

                for fabric in fabrics:
                    print(f"ID: {fabric[0]} \nDesigner: {fabric[1]} \nLine: {fabric[2]}")
                    print('-' * 30)

                fabric_id = input('Enter the ID of the fabric you want to update: ')
                new_length = float(input('Enter the new length in yards: ')) 

                cursor.execute('UPDATE fabrics SET length = ? WHERE id = ?', (new_length, fabric_id))
                connection.commit()
                print('Your fabric was updated')

            # Delete a fabric by ID with confirmation prompt
            elif option == '4':
                cursor.execute("SELECT * FROM fabrics")
                fabrics = cursor.fetchall()

                for fabric in fabrics:
                    print(f"ID: {fabric[0]} \nDesigner: {fabric[1]} \nLine: {fabric[2]}")
                    print('-' * 30)
                
                fabric_id = input('Which fabric do you want to delete: ')
                warning = input('Are you sure you want to delete this fabric? yes/no: ')

                if warning == 'no':
                    print ('No fabric was deleted')

                elif warning == 'yes':
                    cursor.execute('DELETE FROM fabrics WHERE id = ?', (fabric_id,))
                    connection.commit()
                    print('Your fabric was deleted')
            
            elif option == '5':
                print('Back to main menu')
                break

            else:
                print('Please enter a number between 1 and 5')

    # My Projects - assign fabrics to blocks to plan your quilt projects    
    elif option == '5':
        while True:
            print("""
            My Projects
            1. Assign a fabric to a block
            2. View all project assignments
            3. Back to main menu
            """)
            print('')

            option = input('Please pick an option: ')
            # INSERT into junction table linking fabric to block
            if option == '1':
                cursor.execute("SELECT * FROM fabrics")
                fabrics = cursor.fetchall()

                for fabric in fabrics:
                    print(f"ID: {fabric[0]} \nDesigner: {fabric[1]} \nLine: {fabric[2]}")
                    print('-' * 30)
                fabric_id = input('Enter the fabric ID to assign: ')

                cursor.execute("SELECT * FROM blocks")
                blocks = cursor.fetchall()

                for block in blocks:
                    print(f"ID: {block[0]}, \nBlock Name: {block[1]} \nBlock Type: {block[2]}")
                    print('-' * 30)

                block_id = input('Enter the block ID to assign: ')
                cursor.execute("INSERT INTO fabric_block (fabric_id, block_id) VALUES (?, ?)", (fabric_id, block_id))
                connection.commit()
                print('Fabric assigned to block successfully!')

             # JOIN query - retrieve fabrics and their assigned blocks
            elif option == '2':
                cursor.execute("SELECT fabrics.designer, fabrics.line, blocks.name FROM fabric_block JOIN fabrics ON fabric_block.fabric_id = fabrics.id JOIN blocks ON fabric_block.block_id = blocks.id")
                assignments = cursor.fetchall()
                print()

                if assignments == []:
                    print('No project assignments yet')

                elif assignments:
                    for assignment in assignments:
                        print(f"Designer: {assignment[0]} \nLine: {assignment[1]} \nBlock: {assignment[2]}")
                        print('-' * 30)

            elif option == '3':
                print('Back to main menu')
                break

            else:
                print('Invalid Response')

    elif option == '6':
        print('Sew long for now!')
        break    

    else:
        print('Please enter a number between 1 and 5')

