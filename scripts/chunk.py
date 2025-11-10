import uuid

def make_chunks(text: str, size: int):
    chunks = []
    start = 0

    while start < len(text):
        part = text[start : start + size]
        if part.strip():
            chunks.append({
                "chunk_id": str(uuid.uuid4()),
                "content": part.strip(),
                "size": len(part)
            })
        start += size

    return chunks
