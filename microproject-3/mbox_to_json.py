import mailbox, sys, re, email.utils, json
from email.header import decode_header, make_header
def hdr(m,k):
    try: return re.sub(r"\s+"," ",str(make_header(decode_header(m.get(k,"") or ""))))
    except Exception: return re.sub(r"\s+"," ",str(m.get(k,"")))
def body(m):
    out=[]
    for p in (m.walk() if m.is_multipart() else [m]):
        if p.get_content_type().startswith("text/"):
            out.append((p.get_payload(decode=True) or b"").decode("utf-8","replace"))
    return "\n".join(out)
for path in sys.argv[1:]:
    res=[]
    for m in mailbox.mbox(path):
        try: d=email.utils.parsedate_to_datetime(m["Date"]).strftime("%Y-%m-%d %H:%M")
        except Exception: d=""
        b=body(m)
        files=sorted(set(re.findall(r"^diff --git a/(\S+)", b, re.M)))
        res.append(dict(id=hdr(m,"Message-ID").strip("<> "), irt=hdr(m,"In-Reply-To").strip("<> "),
            refs=re.findall(r"<([^>]+)>", m.get("References","") or ""), date=d, frm=hdr(m,"From"),
            subj=hdr(m,"Subject"), body=b, files=files))
    json.dump(res, open(path.replace(".mbox",".json"),"w"))
    print(path, len(res))
