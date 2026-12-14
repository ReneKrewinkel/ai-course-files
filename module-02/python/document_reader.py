from pathlib import Path

def read_documents(directory):
    return [{'source':p.name,'text':p.read_text(encoding='utf-8')} for p in sorted(Path(directory).glob('*.md')) if p.is_file() and not p.is_symlink()]
