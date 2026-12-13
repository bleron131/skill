from email.message import EmailMessage
from email.utils import make_msgid
import re, html
md=open('email.md',encoding='utf-8').read().split('---',1)[1].strip()
subject="Logo und Logo-Animation für alma – ein Entwurf zur Eröffnung"
b=lambda s: re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',html.escape(s))
def para(block):
    out=''; txt=[]; li=[]
    for l in block.split('\n'):
        if l.startswith('- '):
            if txt: out+='<p>'+'<br>'.join(b(x) for x in txt)+'</p>'; txt=[]
            li.append(l[2:])
        else:
            if li: out+='<ul>'+''.join(f'<li>{b(x)}</li>' for x in li)+'</ul>'; li=[]
            txt.append(l)
    if txt: out+='<p>'+'<br>'.join(b(x) for x in txt)+'</p>'
    if li: out+='<ul>'+''.join(f'<li>{b(x)}</li>' for x in li)+'</ul>'
    return out
body=''.join(para(x) for x in md.split('\n\n'))
open('email-outlook.html','w').write(body)
cid=make_msgid(domain='alma-entwurf')
inl=body.replace('<p><strong>Die Idee:','<p><img src="cid:'+cid[1:-1]+'" alt="Logo-Entwurf alma" width="560" style="max-width:100%"></p><p><strong>Die Idee:',1)
msg=EmailMessage()
msg['To']='info@alma-by-paulo-pinto.ch'; msg['From']='Bleron Mustafa <bleron-mustafa@hotmail.com>'; msg['Subject']=subject; msg['X-Unsent']='1'
msg.set_content(md.replace('**',''))
msg.add_alternative(f'<html><body style="font-family:Arial,Helvetica,sans-serif;font-size:15px;color:#1F2A30;line-height:1.5">{inl}</body></html>',subtype='html')
msg.get_payload()[1].add_related(open('email-anhaenge/alma_Logo-Entwurf.png','rb').read(),'image','png',cid=cid)
for f in ['alma_Logo-Entwurf.png','alma_Logo-Entwurf_Varianten.png','alma_Logo-Animation_Entwurf_Post_1080x1080.mp4','alma_Logo-Animation_Entwurf_Story_1080x1920.mp4']:
    mt,st=('image','png') if f.endswith('png') else ('video','mp4')
    msg.add_attachment(open('email-anhaenge/'+f,'rb').read(),maintype=mt,subtype=st,filename=f)
open('email-alma.eml','wb').write(bytes(msg)); print(len(bytes(msg))//1024,'KB')
