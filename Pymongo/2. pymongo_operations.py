import pymongo
import pprint

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client['user_data']
user=db['basic_info']

data=user.find({"user.name":'Atindro'},{'user.name':1,'activity':1,'_id':0})
for doc in data:
    pprint.pprint(doc)