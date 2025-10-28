#base requirements
import pymongo
from bson import ObjectId
client= pymongo.MongoClient("mongodb://localhost:27017/")
print(client)

#creating collections and db
db=client['user_data']
basic_info=db['basic_info']
# dictionary={'name':'Atindro','phone':'7075962211'}
#insert
# user_data.insert_one(dictionary)

#read
data=basic_info.find({'user.name':'Atindro'})
for doc in data:
    print(doc)

# data=list(basic_info.find({'user.name':'Atindro'}))
# print(data)


prev={"user.name":"Atindro"}
nextt={"$set":{"activity":"winner"}}
basic_info.update_one(prev,nextt)
data=basic_info.find({"user.name":"Atindro"})
# for doc in data:
#     print(doc)

import pandas as pd
data=list(basic_info.find({"user.name":"Atindro"}))
# df=pd.DataFrame(data)
# print(df)

data=list(basic_info.find({"user.name":"Atindro"}))
df=pd.json_normalize(data)
df.columns=df.columns.str.replace(".","_")
print(df)