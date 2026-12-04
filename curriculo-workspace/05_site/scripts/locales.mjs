import { readFile,writeFile,mkdir } from 'node:fs/promises';
import { ui,text } from '../src/content.js';
const html=await readFile('dist/index.html','utf8');
for(const lang of ['pt','en','it']){
  const localized=html.replace('lang="pt-BR"','lang="'+(lang==='pt'?'pt-BR':lang)+'"').replace(/<title>.*?<\/title>/,'<title>Thiago Beck — '+text(ui.role,lang)+'</title>').replace(/(<meta name="description" content=")[^"]*/,'$1'+text(ui.heroBody,lang)+' '+text(ui.role,lang)+'.');
  await mkdir('dist/'+lang,{recursive:true});
  await writeFile('dist/'+lang+'/index.html',localized);
  await mkdir('dist/'+lang+'/reel',{recursive:true});
  await writeFile('dist/'+lang+'/reel/index.html',localized.replace(/<title>.*?<\/title>/,'<title>Thiago Beck — Reel</title>'));
}
await writeFile('dist/robots.txt','User-agent: *\nDisallow: /\n');
console.log('Built /pt/, /en/ and /it/. Review version remains noindex.');
