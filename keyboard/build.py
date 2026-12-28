"""Puts the font, the keys and the converter into one page that works without the internet: aim-keyboard.html.
Run after font/build.py: python3 keyboard/build.py"""
import base64,os
H=os.path.dirname(os.path.abspath(__file__));read=lambda *p:open(os.path.join(H,*p),encoding='utf-8').read()
t=read('page.html')
for k,v in {'%FONT%':base64.b64encode(open(os.path.join(H,'..','font','Aim-Regular.ttf'),'rb').read()).decode(),'%KEYS%':read('keys.json').strip(),'%CONVERT%':read('convert.js').strip()}.items():
    assert t.count(k)==1,k;t=t.replace(k,v)
p=os.path.join(H,'aim-keyboard.html');open(p,'w',encoding='utf-8').write(t);print(p,len(t)//1024,'KB')
