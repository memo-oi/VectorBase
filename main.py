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
                    title, content, category = get_document_input()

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
                display_document(documents)
                 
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

def get_document_input() -> tuple[str, str, str]:
    title = input('Enter document title: ')
    content = input('Enter document content: ')
    category = input('Enter document category: ')
    return title, content, category

def display_document(documents: dict[int, dict[str, str]]) -> None:
    if not documents:
        print('No documents found.')
    else:
        print('========== DOCUMENT LIST ==========')
        for doc_id, doc in documents.items():
            print()
            print("ID           :", doc_id)
            print("Title        :", doc['title'])
            print("Content      :", doc['content'])
            print("Category     :", doc['category'])
            print()
            print('-----------------------------------')
        print('Total documents:', len(documents))

if __name__ == "__main__":
    main()