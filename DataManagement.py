import pyodbc
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 18 for SQL Server};'
    'SERVER=localhost\\SQLEXPRESS;'
    'DATABASE=Anshik;'
    'Trusted_Connection=yes;'
    'TrustServerCertificate=yes;'
    
)
cursor=conn.cursor()
 
 
def create_table():
    table = input('Table Name :')
    n = int(input('Number of columns :'))
    cols = []
    for i in range(n):
        name = input(f'Column {i+1} name :')
        dtype = input('Data type (e.g. int, varchar(50)) :')
        extra = input('Constraints (e.g. primary key, not null, references dept(id)) or Enter :')
        cols.append(f'{name} {dtype} {extra}')
    p.cursor.execute(f"create table {table} ({', '.join(cols)})")
    p.conn.commit()
    print('Table created.')
 
 
def insert_values():
    table = input('Table Name :')
    cols = input('Column names (comma separated) :')
    values = [input(f'Value for {c.strip()} :') for c in cols.split(',')]
    marks = ', '.join(['%s'] * len(values))
    p.cursor.execute(f'insert into {table} ({cols}) values ({marks})', values)
    p.conn.commit()
    print('Record inserted.')
 
 
def delete_values():
    table = input('Table Name :')
    col = input('Column for condition :')
    val = input(f'Delete where {col} = ')
    p.cursor.execute(f'delete from {table} where {col} = %s', (val,))
    p.conn.commit()
    print('Record deleted.')
 
 
def view_table():
    table = input('Table Name :')
    p.cursor.execute(f'select * from {table}')
    for row in p.cursor.fetchall():
        print(row)
 
 
def drop_table():
    table = input('Table Name :')
    p.cursor.execute(f'drop table {table}')
    p.conn.commit()
    print('Table dropped.')
 
 
def alter_table():
    print('''
   Alter Menu
1. Add Column
2. Drop Column
3. Modify Column Data Type
4. Rename Column
5. Rename Table
6. Back''')
    choice = int(input('Enter Your Choice :'))
    if choice == 6:
        return
    table = input('Table Name :')
    match choice:
        case 1:
            col = input('New column name :')
            dtype = input('Data type (e.g. int, varchar(50)) :')
            extra = input('Constraints or Enter :')
            query = f'alter table {table} add {col} {dtype} {extra}'
        case 2:
            col = input('Column to drop :')
            query = f'alter table {table} drop column {col}'
        case 3:
            col = input('Column to modify :')
            dtype = input('New data type :')
            query = f'alter table {table} modify {col} {dtype}'
        case 4:
            old = input('Old column name :')
            new = input('New column name :')
            query = f'alter table {table} rename column {old} to {new}'
        case 5:
            new = input('New table name :')
            query = f'alter table {table} rename to {new}'
        case _:
            print('Invalid choice.')
            return
    p.cursor.execute(query)
    p.conn.commit()
    print('Table altered.')
 
 
while True:
    print('''
   Menu
1. Create Table
2. Insert Values
3. Delete Values
4. View Tables
5. Drop Table
6. Alter Table
7. Exit''')
    choice = int(input('Enter Your Choice :'))
    try:
        match choice:
            case 1: create_table()
            case 2: insert_values()
            case 3: delete_values()
            case 4: view_table()
            case 5: drop_table()
            case 6: alter_table()
            case 7: break
            case _: print('Invalid choice.')
    except Exception as e:
        print('Error:', e)
 
