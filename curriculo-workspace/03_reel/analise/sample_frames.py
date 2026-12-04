import bpy, json
from pathlib import Path
root=Path(r'C:\TheMASTERBeck\cuirriculum')
media=root/'05_site/public/media'
out=root/'03_reel/analise/frames'
out.mkdir(exist_ok=True)
samples={'cup-noodles':[1,2,5,7,9,11,13,15,17],'granola':[1,4,7,10,13,16,19,22,25],'jeep-gladiator':[10,20,30,40,50,65,85,100,115],'steve-spiegel':[15,30,60,100,150,220,300,400,500],'jetour':[1,2,3,4,5,6,7,8,9],'ram-monster':[1,5,9,13,17,21,25,27,29]}
for name,times in samples.items():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    strip=scene.sequence_editor_create().strips.new_movie(name,str(media/(name+'.mp4')),channel=1,frame_start=1)
    elem=strip.elements[0]
    fps=strip.fps or 24
    scene.render.fps=round(fps)
    scene.render.fps_base=round(fps)/fps
    scene.render.resolution_x=elem.orig_width
    scene.render.resolution_y=elem.orig_height
    scene.render.resolution_percentage=max(1,round(640/elem.orig_width*100))
    scene.render.image_settings.file_format='JPEG'
    scene.render.image_settings.quality=84
    scene.view_settings.view_transform='Standard'
    scene.render.use_sequencer=True
    for t in times:
        scene.frame_set(1+round(t*fps))
        scene.render.filepath=str(out/(name+'_'+str(t)+'.jpg'))
        bpy.ops.render.render(write_still=True)
    print('SHEET_FRAMES_READY',name,flush=True)
(root/'03_reel/analise/samples.json').write_text(json.dumps(samples),encoding='utf8')
