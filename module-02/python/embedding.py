from embedding_service import create_embedding
vector = create_embedding('JavaScript is een programmeertaal.')
print('Dimensies:',len(vector),vector[:5])
