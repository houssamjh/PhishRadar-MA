import re, sys
for f in sys.argv[1:]:
    src = open(f, encoding='utf-8').read()
    k = int(re.search(r'var K = (\d+);', src).group(1))
    rid = re.search(r'var RID = "([^"]+)"', src)
    print(f"================= {f}  K={k}  RID={rid.group(1) if rid else '?'}")
    cobj = src[src.index('var C = {'):]
    for name, arr in re.findall(r'(\w+):\[([\d,\s]+)\]', cobj[:cobj.index('};')+2]):
        txt = ''.join(chr(int(x) ^ k) for x in arr.split(','))
        print(f"  {name:10} {txt}")
