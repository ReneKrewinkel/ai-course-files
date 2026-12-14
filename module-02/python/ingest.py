import os
import uuid
from document_reader import read_documents
from chunker import chunk_text
from embedding_service import create_embedding
from qdrant_service import create_collection,upsert_points,delete_document_points

def main():
    create_collection()
    for doc in read_documents('../documents'):
        points = []
        for i,chunk in enumerate(chunk_text(doc['text'])):
            points.append({'id':str(uuid.uuid4()),'vector':create_embedding(chunk),'payload':{'source':doc['source'],'chunk':i+1,'text':chunk,'embeddingModel':os.environ['EMBEDDING_MODEL']}})
        delete_document_points(doc['source'])
        if points:
            upsert_points(points)
        print(doc['source'],len(points),'chunks')

if __name__ == '__main__':
    main()
