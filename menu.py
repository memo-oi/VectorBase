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

def get_document_id_input() -> int:
    return int(input('Enter document ID: '))

def display_documents(documents: dict[int, dict[str, str]]) -> None:
    print('========== DOCUMENT LIST ==========')
    if not documents:
        print('No documents found.')
    else:
        for doc_id, doc in documents.items():
            print()
            display_document_detail(doc_id, doc)
            print()
            print('-----------------------------------')
        print('Total documents:', len(documents))

def display_document(document_id: int, document: dict[str, str] | None) -> None:
    print('========== DOCUMENT DETAILS ==========')
    if document is None:
        print(f'Document with ID {document_id} not found')
    else:
        display_document_detail(document_id, document)

def display_document_detail(document_id: int, document: dict[str, str]) -> None:
        print("ID           :", document_id)
        print("Title        :", document['title'])
        print("Content      :", document['content'])
        print("Category     :", document['category'])
