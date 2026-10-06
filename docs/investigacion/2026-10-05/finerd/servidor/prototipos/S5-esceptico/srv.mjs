// Sirve una copia de app/ con encabezados como los de un hosting estático y cuenta bytes por petición.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto';
const [root, port, modo] = [process.argv[2], +process.argv[3], process.argv[4]];
const log=[];
http.createServer((q,r)=>{
  if(q.url==='/__log'){r.end(JSON.stringify(log));return;}
  let p=decodeURIComponent(q.url.split('?')[0]); if(p.endsWith('/'))p+='index.html';
  const f=path.join(root,p); if(!fs.existsSync(f)){r.statusCode=404;r.end();log.push([q.url,404,0]);return;}
  const b=fs.readFileSync(f); const et='"'+crypto.createHash('md5').update(b).digest('hex')+'"';
  const ty=f.endsWith('.html')?'text/html; charset=utf-8':f.endsWith('.js')?'application/javascript':f.endsWith('.png')?'image/png':'application/octet-stream';
  r.setHeader('content-type',ty); r.setHeader('etag',et);
  r.setHeader('cache-control', modo==='nostore'?'no-store':'public, max-age=0, must-revalidate');
  if(modo!=='nostore' && q.headers['if-none-match']===et){r.statusCode=304;r.end();log.push([q.url,304,0]);return;}
  r.end(b); log.push([q.url,200,b.length]);
}).listen(port);
