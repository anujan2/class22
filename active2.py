studentdata ={'id1':34,'id2':34,'id3':56,'id4':56,'id5':67}
result={}
for key,val in studentdata.items():
    if val not in result.values():
        result[key] = val

print(result)