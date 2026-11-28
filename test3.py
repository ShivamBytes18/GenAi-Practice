import numpy as np
def cosine_sim(i,j):
 vector_i=np.array(i)
 vector_j=np.array(j)
 dot=np.dot(vector_j,vector_i)
 nor_i=np.linalg.norm(vector_i)
 nor_j=np.linalg.norm(vector_j)
 if(nor_i ==0 or nor_j ==0):
  return 0
 return dot/(nor_i*nor_j) 


documents = [
    {
        "text": "Python is a programming language",
        "embedding": [0.9, 0.1]
    },
    {
        "text": "Cats are domestic animals",
        "embedding": [0.1, 0.9]
    },
    {
        "text": "Python supports object oriented programming",
        "embedding": [0.8, 0.2]
    }
]

query=[0.1,0.8]

def top(q,text,k):
 res=[]
 for doc in text:
  val=cosine_sim(q,doc["embedding"])
  res.append((doc,val))
 res.sort(
 key=lambda x:x[1],
 reverse=True
 )
 return res

val=top(query,documents,3)
print(f"Top 3 frequent element is:")
for key,val in val:
 print(f"{val:.4f}=> {key['text']}")