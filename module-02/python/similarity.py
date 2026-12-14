import math

def cosine_similarity(a,b):
    if not a or len(a)!=len(b):
        raise ValueError('Ongeldige dimensies')
    dot = sum(x*y for x,y in zip(a,b))
    denominator = math.sqrt(sum(x*x for x in a))*math.sqrt(sum(y*y for y in b))
    if not denominator:
        raise ValueError('Nulvector')
    return dot/denominator

if __name__ == '__main__':
    print(cosine_similarity([3,4],[6,8]),cosine_similarity([1,0],[0,1]),cosine_similarity([1,0],[-1,0]))
