documents: dict[int, dict[str, str]] = {}
next_id: int = 1

def create_document(title: str, content: str, category: str) -> int:
    validate_document_types(title, content, category)
    title, content, category = normalize_document(title, content, category)
    validate_document(title, content, category)

    global next_id
    document_id = next_id

    documents[document_id] = {'title': title, 'content': content, 'category': category}
    next_id += 1

    return document_id

def get_all_documents() -> dict[int, dict[str, str]]:
    return {
        key: value.copy()
        for key, value in documents.items()
    }

def get_document_by_id(document_id: int) -> dict[str, str] | None:
    validate_document_id(document_id)
    document = documents.get(document_id)
    return document.copy() if document is not None else None

def validate_document_types(title: str, content: str, category: str) -> None:
    value = [title, content, category]
    if not all(isinstance(v, str) for v in value):
        raise TypeError('Title, content, and category must be strings')

def validate_document(title: str, content: str, category: str) -> None:
    if not title or not content or not category:
        raise ValueError('Title, content, and category cannot be empty')

def normalize_document(title: str, content: str, category: str) -> tuple[str, str, str]:
    return title.strip(), content.strip(), category.strip()

def validate_document_id(document_id: int) -> None:
    if type(document_id) is not int:
        raise TypeError('Invalid document ID type')
    elif document_id <= 0:
        raise ValueError('Invalid document ID')