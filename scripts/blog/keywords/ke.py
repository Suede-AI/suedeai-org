import os, json, sys, urllib.request, urllib.parse
K=os.environ["KEYWORDS_EVERYWHERE_API_KEY"]; B="https://api.keywordseverywhere.com/v1/"
def post(ep, fields):
    data=urllib.parse.urlencode(fields, doseq=True).encode()
    r=urllib.request.Request(B+ep, data=data, headers={"Authorization":"Bearer "+K,"Accept":"application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))
if __name__=="__main__":
    seeds=sys.argv[1:]
    out={}
    for s in seeds:
        rel=post("get_related_keywords",{"keyword":s,"num":40}).get("data",[])
        pasf=post("get_pasf_keywords",{"keyword":s,"num":40}).get("data",[])
        out[s]=sorted(set(rel)|set(pasf))
    json.dump(out, open("related.json","w"), indent=1)
    print(sum(len(v) for v in out.values()), "terms")
