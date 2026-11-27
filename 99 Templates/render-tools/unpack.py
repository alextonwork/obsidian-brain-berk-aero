import zipfile,glob,sys,os
V=os.path.expanduser('~/mnt/obsidian vault for circuits'); n=sys.argv[1]
for z in sorted(glob.glob(V+'/99 Templates/render-tools/_packs/pack_%s_*.zip'%n)):
    zf=zipfile.ZipFile(z)
    for m in zf.namelist():
        if m.startswith('assets/'): zf.extract(m,V)
        else: open(V+'/99 Templates/render-tools/_packs/'+m,'wb').write(zf.read(m))
print('unpacked',n)
