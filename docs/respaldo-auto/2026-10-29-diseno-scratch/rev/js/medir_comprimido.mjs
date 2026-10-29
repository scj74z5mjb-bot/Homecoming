// uso: node medir_comprimido.mjs archivo  -> JSON con gzip -6, gzip -9, brotli q5, q11
import fs from 'node:fs';import z from 'node:zlib';
const b=fs.readFileSync(process.argv[2]);
const br=q=>z.brotliCompressSync(b,{params:{[z.constants.BROTLI_PARAM_QUALITY]:q,[z.constants.BROTLI_PARAM_LGWIN]:22,[z.constants.BROTLI_PARAM_SIZE_HINT]:b.length}}).length;
console.log(JSON.stringify({raw:b.length,gzip6:z.gzipSync(b,{level:6}).length,gzip9:z.gzipSync(b,{level:9}).length,br5:br(5),br11:br(11)}));
