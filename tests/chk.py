import re
h=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html')).read();b=re.search(r'const VOICE=\{(.*?)\};',h,re.S).group(1);v=dict(re.findall(r"(\w+):'([^']*)'",b))
docs=re.findall(r"\{id:'(\w+)',title",h.split('const VOICE')[0]); used=re.findall(r"\],'(\w+)'\)",h)
print(len(v),len(docs),'missing:',sorted(set(docs+used)-set(v)))
