import json, time, sys, urllib.request, urllib.parse
UA={"User-Agent":"HarkVideoStudio/1.0 (tribute video; contact YOUR_EMAIL)"}
API="https://commons.wikimedia.org/w/api.php"
def get(params):
    params=dict(params,format="json",formatversion=2)
    url=API+"?"+urllib.parse.urlencode(params)
    for k in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40) as r: d=json.load(r)
            time.sleep(4.5); return d
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(20*(k+1)); continue
            raise
        except Exception as e:
            time.sleep(10)
    raise SystemExit("fail "+url)
def catfiles(cat, depth=1):
    out=[]; d=get({"action":"query","list":"categorymembers","cmtitle":"Category:"+cat,"cmlimit":200,"cmtype":"file|subcat"})
    for m in d["query"]["categorymembers"]:
        if m["ns"]==6: out.append(m["title"])
        elif m["ns"]==14 and depth>0: out+=catfiles(m["title"][9:],depth-1)
    return out
def info(titles):
    res={}
    for i in range(0,len(titles),40):
        d=get({"action":"query","prop":"imageinfo","titles":"|".join(titles[i:i+40]),"iiprop":"url|size|extmetadata|mime","iiurlwidth":1920})
        for p in d["query"]["pages"]:
            if "imageinfo" not in p: continue
            ii=p["imageinfo"][0]; md=ii.get("extmetadata",{})
            g=lambda k:(md.get(k,{}).get("value","") or "")
            res[p["title"]]=dict(w=ii["width"],h=ii["height"],mime=ii["mime"],url=ii["url"],thumb=ii.get("thumburl"),lic=g("LicenseShortName"),artist=g("Artist"),date=g("DateTimeOriginal")[:60],desc=g("ImageDescription")[:200])
    return res
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="cat":
        cat=sys.argv[2]; out=sys.argv[3]; depth=int(sys.argv[4]) if len(sys.argv)>4 else 1
        t=catfiles(cat,depth)[:160]; json.dump(info(t) if t else {},open(out,"w"),indent=1); print(cat,len(t))
    elif mode=="search":
        q=sys.argv[2]; out=sys.argv[3]
        d=get({"action":"query","list":"search","srsearch":q,"srnamespace":6,"srlimit":40})
        t=[x["title"] for x in d["query"]["search"]]; json.dump(info(t) if t else {},open(out,"w"),indent=1); print(q,len(t))
