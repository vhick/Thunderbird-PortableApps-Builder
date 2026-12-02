"""Check the selected shared action's tag and declared contract before downloading Thunderbird."""
import json,re,urllib.request
repo='vhick/Portable-Package-Builder';tag='v1.1.0'
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ThunderbirdPortableBuilder/8.0'}),timeout=30) as r:return r.read().decode('utf-8')
obj=json.loads(get(f'https://api.github.com/repos/{repo}/git/ref/tags/{tag}'))['object']
if obj['type']=='tag':obj=json.loads(get(obj['url']))['object']
assert obj['type']=='commit' and re.fullmatch('[a-f0-9]{40}',obj['sha']), 'Tag did not resolve to a commit'
action=get(f'https://raw.githubusercontent.com/{repo}/{tag}/action.yml')
inputs=('source-dir','output-dir','engine','running-exe','timeout-seconds','package-revision')
outputs=('official-installer-file','official-installer-sha256','custom-installer-file','custom-installer-sha256','app-id')
for key in inputs+outputs:
    assert re.search(r'(?m)^  '+re.escape(key)+r':\s*$',action), 'Shared contract missing '+key
assert 'custom-nsis' in action and 'official' in action and '3.9.24' in action
print('Verified shared Package Builder tag commit and contract:',obj['sha'])
