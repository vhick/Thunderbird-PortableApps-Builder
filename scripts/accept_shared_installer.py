"""Accept only an actual successful shared-action output, then run r7 payload checks."""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, sys
p=argparse.ArgumentParser();p.add_argument('--engine',choices=['official','custom-nsis'],required=True);engine=p.parse_args().engine
root=pathlib.Path.cwd()
source_dir=(root/'work'/('shared-official' if engine=='official' else 'shared-independent')).resolve()
source=pathlib.Path(os.environ['SHARED_FILE']).resolve(strict=True)
assert source.parent==source_dir and source.name.endswith('.paf.exe'), 'Unexpected shared output path'
assert os.environ['SHARED_ID']=='ThunderbirdPortable.gh', 'Unexpected AppID from shared action'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
actual=sha(source)
assert actual==os.environ['SHARED_SHA'].lower(), 'Shared output checksum mismatch'
proof=json.loads(pathlib.Path(str(source)+'.json').read_text('utf-8-sig'))
expected='official-3.9.24-source-compiled-bundled-nsis' if engine=='official' else 'independent-nsis'
assert proof['engine']==engine and proof['app_id']=='ThunderbirdPortable.gh' and proof['folder']=='ThunderbirdPortable.gh'
assert proof['sha256']==actual and proof['provenance']==expected, 'Installer provenance mismatch'
targets=json.loads((root/'work/targets.json').read_text('utf-8'))
dest=root/'dist'/targets['paf' if engine=='official' else 'paf_independent']
assert not dest.exists(), 'Refusing to overwrite an existing installer'
try:
    shutil.copy2(source,dest)
    assert sha(dest)==actual
    (root/'dist/installer-engine.txt').write_text('official PortableApps.com Installer 3.9.24 source-compiled' if engine=='official' else 'independent NSIS (not official PortableApps.com Installer)',encoding='utf-8')
    subprocess.run([sys.executable,'scripts/validate.py','--paf']+(['--independent'] if engine=='custom-nsis' else []),check=True,timeout=600)
    print('Accepted shared installer:',dest.name,actual,expected)
except BaseException:
    dest.unlink(missing_ok=True)
    raise
