import sys, json, os
app, shim, out, muts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
b = open(app, 'rb').read()
s = open(shim, encoding='utf-8').read().replace('__MUT__', json.dumps(muts))
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'wb').write(b + ('\n<script>\n' + s + '\n</script>\n').encode('utf-8'))
print(out, len(b), '+', len(s))
