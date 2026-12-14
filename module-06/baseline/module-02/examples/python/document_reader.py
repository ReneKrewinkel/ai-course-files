from pathlib import Path


def read_documents(directory):
    documents = []
    for path in sorted(Path(directory).iterdir()):
        if not path.is_file() or path.is_symlink() or path.suffix != ".md":
            continue
        if path.stat().st_size > 100000:
            raise ValueError("Oefenbestand te groot")
        documents.append({"source": path.name, "text": path.read_text(encoding="utf-8")})
    return documents
