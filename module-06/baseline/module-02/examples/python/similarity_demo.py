from similarity import cosine_similarity

for a, b in [([3, 4], [6, 8]), ([1, 0], [0, 1]), ([1, 0], [-1, 0])]:
    print(cosine_similarity(a, b))
