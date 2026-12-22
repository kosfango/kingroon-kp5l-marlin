from pathlib import Path
import sys
lang=sys.argv[1]
assert lang in ('ru','en')
for name,key,target in [('Configuration.h','LCD_LANGUAGE',lang),('Configuration_adv.h','LCD_LANGUAGE_2','ru' if lang=='en' else 'en')]:
 p=Path('Marlin')/name
 s=p.read_bytes()
 import re
 s,n=re.subn(rb'(?m)^([ \t]*#define '+key.encode()+rb'[ \t]+)(?:ru|en)\b',rb'\g<1>'+target.encode(),s)
 assert n==1
 p.write_bytes(s)
