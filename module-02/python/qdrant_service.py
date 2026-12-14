import os
import requests
from urllib.parse import quote
from dotenv import load_dotenv
load_dotenv()
base = os.environ['QDRANT_URL']
collection = os.environ['QDRANT_COLLECTION']
path = '/collections/'+quote(collection,safe='')

def request(method,url,body=None):
    response = requests.request(method,base+url,json=body,timeout=30)
    response.raise_for_status()
    return response.json()['result']

def create_collection():
    data = request('GET','/collections')
    size = int(os.environ['EMBEDDING_DIMENSIONS'])
    if not any(c['name']==collection for c in data['collections']):
        request('PUT',path,{'vectors':{'size':size,'distance':'Cosine'}})
    else:
        v = request('GET',path)['config']['params']['vectors']
        if v['size']!=size or v['distance']!='Cosine':
            raise ValueError('Collectionconfiguratie wijkt af')

def upsert_points(points):
    return request('PUT',path+'/points?wait=true',{'points':points})

def delete_document_points(source):
    return request('POST',path+'/points/delete?wait=true',{'filter':{'must':[{'key':'source','match':{'value':source}}]}})

def search_points(vector,limit=3,threshold=0.3):
    return request('POST',path+'/points/query',{'query':vector,'limit':limit,'score_threshold':threshold,'with_payload':True,'filter':{'must':[{'key':'embeddingModel','match':{'value':os.environ['EMBEDDING_MODEL']}}]}})['points']
