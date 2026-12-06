def empirical_pmf(samples):
    if len(samples) ==0:
        return []
    dic={}
    for i in samples:
        dic[i]=dic.get(i,0)+1
    
    listt=[]
    for key in sorted(dic):
        pron = dic[key] /len(samples)
        listt.append((key,pron))  
    return listt