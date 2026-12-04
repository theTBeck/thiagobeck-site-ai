from pathlib import Path
from PIL import Image
import hashlib,json

root=Path(r'C:\TheMASTERBeck\cuirriculum')
media=root/'05_site/public/media'
analysis=root/'03_reel/analise'
sources={
 'jetour':root/'02_portfolio/JETOUR/originais/ator-troca-cenario.mp4',
 'ram-monster':root/'02_portfolio/RAM-MONSTER/originais/WhatsApp Video 2026-10-31 at 11.42.42.mp4',
 'cup-noodles':root/'02_portfolio/CUP-NOODLES/originais/Cupnoodles.mp4',
 'granola':root/'02_portfolio/GRANOLA/originais/Granola.mp4',
 'jeep-gladiator':root/'02_portfolio/JEEP-GLADIATOR/originais/JeepGladiator.mp4',
 'steve-spiegel':root/'02_portfolio/STEVE-SPIEGEL/originais/SteveSpigel-curtasequenciq.mp4'
}
def sha256(path):
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''): digest.update(chunk)
    return digest.hexdigest()
metadata=json.loads((analysis/'media_metadata.json').read_text(encoding='utf8'))
for item in metadata:
    slug=item['slug']
    path=media/(slug+'.jpg')
    im=Image.open(path).convert('RGB')
    im.thumbnail((1440,1440),Image.Resampling.LANCZOS)
    im.save(path,quality=86,optimize=True,progressive=True)
    video=media/(slug+'.mp4')
    source=sources[slug]
    source_hash=sha256(source)
    media_hash=sha256(video)
    assert source_hash==media_hash,slug
    item.update(source=str(source),video_path=str(video),video_bytes=video.stat().st_size,video_sha256=media_hash,video_is_original_byte_copy=True,poster_path=str(path),poster_width=im.width,poster_height=im.height,poster_bytes=path.stat().st_size)
booksource=Path(r'C:\TheMASTERBeck\O-ECLIPSE-DO-RIO-ARAGUAIA\assets\C1-capa-frontal.jpg')
book=Image.open(booksource).convert('RGB')
book.thumbnail((1000,1600),Image.Resampling.LANCZOS)
bookpath=media/'book-cover.jpg'
book.save(bookpath,quality=88,optimize=True,progressive=True)
result={'created':'2026-10-31','method':'Stills extracted with Blender; image sizing/encoding only with Pillow. Videos copied byte-for-byte. No generative edits, cuts or video transcoding. Original composition and inherited black bars retained.','inspection':'Nine sampled frames per video visually inspected; not continuous playback or audio review.','videos':metadata,'book':{'source':str(booksource),'path':str(bookpath),'width':book.width,'height':book.height,'bytes':bookpath.stat().st_size}}
(analysis/'asset_manifest.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf8')
for item in metadata: print(item['slug'],item['poster_width'],item['poster_height'],item['poster_bytes'],item['video_bytes'])
print('book',book.width,book.height,bookpath.stat().st_size)
