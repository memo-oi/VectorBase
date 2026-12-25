import menu

def main() -> None:
    while True:
        menu.display_menu()
        try:
            choice = menu.get_user_choice()
        except ValueError:
            print('Invalid input')
            continue
        except EOFError:
            print('Exiting...')
            break
        match choice:
            case 1:
                print('Creating document...')
                # Add logic to create a document
            case 2:
                print('Getting all documents...')
                # Add logic to get all documents
            case 3:
                print('Getting document by ID...')
                # Add logic to get a document by ID
            case 4:
                print('Updating document...')
                # Add logic to update a document
            case 5:
                print('Deleting document...')
                # Add logic to delete a document
            case 6:
                print('Searching document...')
                # Add logic to search for a document
            case 0:
                print('Exiting...')
                break
            case _:
                print('Invalid option')
    

if __name__ == "__main__":
    main()