import { readFile,writeFile,mkdir } from 'node:fs/promises';
import { ui,text } from '../src/content.js';
import { brandName } from '../src/brand.js';
const html=await readFile('dist/index.html','utf8');
for(const lang of ['pt','en','it']){
  const title=brandName+' — '+text(ui.role,lang);
  const description=text(ui.heroBody,lang)+' '+text(ui.role,lang)+'.';
  const localized=html
    .replace('lang="pt-BR"','lang="'+(lang==='pt'?'pt-BR':lang)+'"')
    .replace(/<title>.*?<\/title>/,'<title>'+title+'</title>')
    .replace(/(<meta name="description" content=")[^"]*/,'$1'+description)
    .replace(/(<meta property="og:title" content=")[^"]*/,'$1'+title)
    .replace(/(<meta property="og:description" content=")[^"]*/,'$1'+description)
    .replace(/(<meta name="twitter:title" content=")[^"]*/,'$1'+title)
    .replace(/(<meta name="twitter:description" content=")[^"]*/,'$1'+description);
  await mkdir('dist/'+lang,{recursive:true});
  await writeFile('dist/'+lang+'/index.html',localized);
  await mkdir('dist/'+lang+'/reel',{recursive:true});
  await writeFile('dist/'+lang+'/reel/index.html',localized.replace(/<title>.*?<\/title>/,'<title>'+brandName+' — Reel</title>'));
}
await writeFile('dist/robots.txt','User-agent: *\nAllow: /\n');
await writeFile('dist/.nojekyll','');
await writeFile('dist/index.html','<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=pt/"><title>'+brandName+'</title><a href="pt/">Português</a></html>');
console.log('Built /pt/, /en/ and /it/.');
