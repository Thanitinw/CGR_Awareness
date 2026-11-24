# Syllable dictionary for the steady-pace rule (≈3.85 syllables/s): word → syllables, words as the browser segments them
import json, os, re, subprocess, sys
from pythainlp.tokenize import syllable_tokenize
here = os.path.dirname(os.path.abspath(__file__))
tmp = os.path.join(here, '_words.json')
subprocess.run(['node', os.path.join(here, 'syl_dump.js'), tmp], check=True, cwd=os.environ.get('PW_DIR', here))
W = json.load(open(tmp, encoding='utf-8')); os.remove(tmp)
FIX = {'บริษัท': 3, 'กรรมการ': 3, 'คุณภาพ': 3, 'ผลไม้': 3, 'ราชการ': 3, 'ธนาคาร': 3, 'สัญญา': 3, 'วัฒนธรรม': 4, 'ภรรยา': 2}
def count(w):
    if w in FIX: return FIX[w]
    if re.fullmatch(r'[A-Z]{2,}', w): return len(w)
    if re.fullmatch(r'[A-Za-z]+', w): return max(1, len(re.findall(r'[aeiouy]+', re.sub(r'e$', '', w.lower()))))
    return len([x for x in syllable_tokenize(w) if x.strip()])
out = {w: count(w) for w in W}
json.dump(out, open(os.path.join(here, 'syl.json'), 'w', encoding='utf-8'), ensure_ascii=False, sort_keys=True)
print('syl.json', len(out))
