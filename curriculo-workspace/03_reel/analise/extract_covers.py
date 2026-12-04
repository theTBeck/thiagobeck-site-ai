import bpy, json, os
from pathlib import Path
root=Path(r'C:\TheMASTERBeck\cuirriculum')
media=root/'05_site/public/media'
meta=[]
selected={'jetour':4,'ram-monster':13,'cup-noodles':9,'granola':16,'jeep-gladiator':40,'steve-spiegel':400}
for name in ['jetour','ram-monster','cup-noodles','granola','jeep-gladiator','steve-spiegel']:
    video=media/(name+'.mp4')
    if not video.exists(): continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    editor=scene.sequence_editor_create()
    strip=editor.strips.new_movie(name,str(video),channel=1,frame_start=1)
    elem=strip.elements[0]
    width,height=elem.orig_width,elem.orig_height
    fps=strip.fps or 24
    scene.render.fps=round(fps)
    scene.render.fps_base=round(fps)/fps
    scene.render.resolution_x=width
    scene.render.resolution_y=height
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='JPEG'
    scene.render.image_settings.quality=91
    scene.view_settings.view_transform='Standard'
    scene.render.use_sequencer=True
    duration=strip.frame_final_duration/fps
    target=selected[name]
    scene.frame_set(1+round(target*fps))
    scene.render.filepath=str(media/(name+'.jpg'))
    bpy.ops.render.render(write_still=True)
    meta.append(dict(slug=name,width=width,height=height,fps=fps,duration=duration,cover_time=target))
    print('ASSET_READY',name,flush=True)
(root/'03_reel/analise/media_metadata.json').write_text(json.dumps(meta,indent=2),encoding='utf8')
