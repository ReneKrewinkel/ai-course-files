import sys
from retrieval_service import retrieve
for result in retrieve(' '.join(sys.argv[1:])):
    print(result)
