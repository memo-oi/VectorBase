documents: dict[int, dict[str, str]] = {}
next_id: int = 1

def create_document(title: str, content: str, category: str) -> int:
    global next_id
    document_id = next_id

    validate_document(title, content, category)

    documents[document_id] = {'title': title, 'content': content, 'category': category}
    next_id += 1

    return document_id

def validate_document(title: str, content: str, category: str) -> None:
    try:
        title = title.strip()
        content = content.strip()
        category = category.strip()
    except AttributeError:
        raise ValueError('Title, content, and category must be strings')
    
    if not title or not content or not category:
        raise ValueError('Title, content, and category cannot be empty')