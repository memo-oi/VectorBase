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

def get_user_choice() -> int:
    return int(input('Select an option: '))

def get_document_input() -> tuple[str, str, str]:
    title = input('Enter document title: ')
    content = input('Enter document content: ')
    category = input('Enter document category: ')
    return title, content, category

def display_document(documents: dict[int, dict[str, str]]) -> None:
    print('========== DOCUMENT LIST ==========')
    
    if not documents:
        print('No documents found.')
    else:
        for doc_id, doc in documents.items():
            print()
            print("ID           :", doc_id)
            print("Title        :", doc['title'])
            print("Content      :", doc['content'])
            print("Category     :", doc['category'])
            print()
            print('-----------------------------------')
        print('Total documents:', len(documents))