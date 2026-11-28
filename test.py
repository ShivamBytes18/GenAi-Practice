with open("requirements.txt","r") as fh:
    chunk=[]
    for line in fh:
        if line.startswith('#'):
            chunk.append(line)

for key,value in enumerate(chunk):
    print(f"{key}:{value[1:]}")                   