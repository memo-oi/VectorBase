documents: dict[int, dict[str, str]] = {}
next_id: int = 1

def create_document(title: str, content: str, category: str) -> int:
    global next_id

    title = title.strip()
    content = content.strip()
    category = category.strip()

    if not title or not content or not category:
        raise ValueError('Title, content, and category cannot be empty')

    documents[next_id] = {'title': title, 'content': content, 'category': category}
    next_id += 1
    return next_id