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
                    title, content, category = menu.get_document_input()

                    doc_id = document_service.create_document(title, content, category)
                    print(f'Document created with ID: {doc_id}')
                except EOFError:
                    print('Exiting...')
                    break

                except ValueError as e:
                    print(f'Error: {e}')

            case 2:
                print('Getting all documents...')
                documents = document_service.get_all_documents()
                menu.display_documents(documents)
                 
            case 3:
                print('Getting document by ID...')
                try:
                    document_id = menu.get_document_id_input()
                except EOFError:
                    print('Exiting...')
                    break
                except ValueError as e:
                    print('Invalid input')
                    continue
                try:
                    document = document_service.get_document_by_id(document_id)
                    menu.display_document(document_id, document)
                except (ValueError, TypeError) as e:
                    print(f'Error: {e}')
                    continue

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