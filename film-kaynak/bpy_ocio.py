import PyOpenColorIO as O,glob,numpy as np,sys,os
cfg=O.Config.CreateFromFile(glob.glob(os.path.join([p for p in sys.path if p.endswith('dist-packages') or p.endswith('site-packages')][0],'bpy','*','datafiles','colormanagement','config.ocio'))[0] if glob.glob('/usr/local/lib/python3.13/*-packages/bpy/*/datafiles/colormanagement/config.ocio')==[] else glob.glob('/usr/local/lib/python3.13/*-packages/bpy/*/datafiles/colormanagement/config.ocio')[0])
def mk(look='AgX - Medium High Contrast'):
    t=O.LookTransform() ; g=O.GroupTransform(); looks=[l.getName() for l in cfg.getLooks()]
    v=O.DisplayViewTransform(src=O.ROLE_SCENE_LINEAR,display='sRGB',view='AgX')
    if look in looks: v.setLooksBypass(True); vt=O.LegacyViewingPipeline(); vt.setDisplayViewTransform(v); vt.setLooksOverrideEnabled(True); vt.setLooksOverride(look); v.setLooksBypass(False); return vt.getProcessor(cfg).getDefaultCPUProcessor()
    print('looks',looks); return cfg.getProcessor(v).getDefaultCPUProcessor()
P=mk(os.environ.get('LOOK','AgX - Medium High Contrast'))
def agx(x):
    y=np.ascontiguousarray(x,dtype=np.float32).copy(); P.applyRGB(y); return y
