def display_menu() -> None:
    print('=================================')
    print('           VECTORBASE           ')
    print('             v0.1.0             ')
    print('=================================')
    print()
    print('1. Create document')
    print('2. Get all documents')
    print('3. Get document by ID')
    print('4. Update document')
    print('5. Delete document')
    print('6. Search document')
    print('0. Exit')
    print()
    print('Select an option: ')
    
def get_user_choice() -> int:
    return int(input())