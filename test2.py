def chunking(text,chunk_size,overlap):
    chunk=[]
    start=0
    while start<len(text):
        end=start+chunk_size
        chunk.append(text[start:end])
        start+=chunk_size-overlap
    return chunk    

doc="Shivam Upadhy isBoss"
list=chunking(doc,5,1)
for i in list:
    print(str(i))