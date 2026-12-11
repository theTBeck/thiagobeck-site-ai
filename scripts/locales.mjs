import { readFile,writeFile,mkdir } from 'node:fs/promises';
import { ui,text } from '../src/content.js';
import { brandName, publicSiteUrl, brandAssets } from '../src/brand.js';

const html=await readFile('dist/index.html','utf8');
const origin=publicSiteUrl.endsWith('/')?publicSiteUrl:publicSiteUrl+'/';
const ogImage=origin+brandAssets.ogImage;
const iconBase=new URL(origin).pathname;
const faviconTags=[
  `<link rel="icon" href="${iconBase}${brandAssets.faviconSvg}" type="image/svg+xml">`,
  `<link rel="icon" href="${iconBase}${brandAssets.faviconIco}" sizes="any">`,
  `<link rel="icon" href="${iconBase}${brandAssets.favicon16}" type="image/png" sizes="16x16">`,
  `<link rel="icon" href="${iconBase}${brandAssets.favicon32}" type="image/png" sizes="32x32">`,
  `<link rel="icon" href="${iconBase}${brandAssets.favicon512}" type="image/png" sizes="512x512">`,
  `<link rel="apple-touch-icon" href="${iconBase}${brandAssets.appleTouchIcon}" sizes="180x180">`,
].join('');

function localize(source,{lang,title,description,canonical}){
  let page=source
    .replace('lang="pt-BR"','lang="'+(lang==='pt'?'pt-BR':lang)+'"')
    .replace(/<title>.*?<\/title>/,'<title>'+title+'</title>')
    .replace(/(<meta name="description" content=")[^"]*/,'$1'+description)
    .replace(/(<link rel="canonical" href=")[^"]*/,'$1'+canonical)
    .replace(/(<meta property="og:url" content=")[^"]*/,'$1'+canonical)
    .replace(/(<meta property="og:title" content=")[^"]*/,'$1'+title)
    .replace(/(<meta property="og:description" content=")[^"]*/,'$1'+description)
    .replace(/(<meta property="og:image" content=")[^"]*/,'$1'+ogImage)
    .replace(/(<meta name="twitter:title" content=")[^"]*/,'$1'+title)
    .replace(/(<meta name="twitter:description" content=")[^"]*/,'$1'+description)
    .replace(/(<meta name="twitter:image" content=")[^"]*/,'$1'+ogImage);
  if(!/rel="icon"[^>]+favicon-tb\.svg/.test(page)){
    page=page.replace('</title>','</title>'+faviconTags);
  }
  return page;
}

for(const lang of ['pt','en','it']){
  const title=brandName+' — '+text(ui.role,lang);
  const description=text(ui.heroBody,lang)+' '+text(ui.role,lang)+'.';
  const canonical=origin+lang+'/';
  const localized=localize(html,{lang,title,description,canonical});
  await mkdir('dist/'+lang,{recursive:true});
  await writeFile('dist/'+lang+'/index.html',localized);
  await mkdir('dist/'+lang+'/reel',{recursive:true});
  await writeFile('dist/'+lang+'/reel/index.html',localize(html,{
    lang,
    title:brandName+' — Reel',
    description,
    canonical:origin+lang+'/reel/',
  }));
}
await writeFile('dist/robots.txt','User-agent: *\nAllow: /\n');
await writeFile('dist/.nojekyll','');
await writeFile('dist/index.html','<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=pt/"><title>'+brandName+'</title><a href="pt/">Português</a></html>');
console.log('Built /pt/, /en/ and /it/.');
