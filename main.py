import menu
import document_service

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
                try:
                    print('Creating document...')
                    title = input('Enter document title: ')
                    content = input('Enter document content: ')
                    category = input('Enter document category: ')
    
                    validate_document_types(title, content, category)
                    title, content, category = nomalize_document(title, content, category)
                    validate_document(title, content, category)

                    doc_id = document_service.create_document(title, content, category)
                    print(f'Document created with ID: {doc_id}')
                except EOFError:
                    print('Exiting...')
                    break

                except ValueError as e:
                    print(f'Error: {e}')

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

def validate_document_types(title: str, content: str, category: str) -> None:
    value = [title, content, category]
    if not all(isinstance(v, str) for v in value):
        raise ValueError('Title, content, and category must be strings')

def validate_document(title: str, content: str, category: str) -> None:
    if not title or not content or not category:
        raise ValueError('Title, content, and category cannot be empty')

def nomalize_document(title: str, content: str, category: str) -> tuple[str, str, str]:
    return title.strip(), content.strip(), category.strip()
   

if __name__ == "__main__":
    main()