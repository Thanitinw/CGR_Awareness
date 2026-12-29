"""ปี 2570 (ม.ค.–ธ.ค. 2570): 26 ตอน ทุกอังคารเว้นอังคาร ตอนละไม่เกิน 3 นาที (review 8 ธ.ค. 2569)
ครอบคลุมหัวข้อบังคับ 10 ข้อ (★1–★10) ผสมหัวข้อเสริม · ข้อมูลตอนอยู่ใน ep*.py ในโฟลเดอร์นี้

Run: python3 src/drama/y2570/build.py
  -> src/drama/y2570.json (ฉากสุดท้ายของละคร, POV, labels) · แถวใหม่ใน src/rows9.json · ส่วน ## <id> ใน src/drama/flow_en.txt
แล้วรัน gen.py + build_page.py ตามปกติ
id ของตอน = วันอังคารที่ออกอากาศ + 1 วัน (วันพุธ) เพื่อไม่ชนกับ id เดิม · วันออกจริงมาจากลำดับในหน้าเว็บ (slotOf)"""
import json, os, re, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from dur import syl

N = 'ผู้บรรยาย'
TMON = ["ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.", "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
STAR = {'1': 'ผลประโยชน์ทับซ้อน', '2': 'รักษาความลับ', '3': 'ข้อมูลภายใน-หุ้น', '4': 'ต่อต้านทุจริต', '5': 'แจ้งเบาะแส',
        '6': 'แข่งขันเป็นธรรม', '7': 'ความปลอดภัยอาชีวอนามัย / สิ่งแวดล้อม', '8': 'Cyber & AI', '9': 'สิทธิมนุษยชน', '10': 'ฟอกเงิน'}
# หัวข้อรอง (○) ของแต่ละตอนในตาราง "สรุป 10 หัวข้อ" = หัวข้อเสริมที่ผสมอยู่ในเนื้อหาของตอน
SEC = {"2027-01-06": ["การควบคุมภายใน"], "2027-01-20": ["ทรัพย์สินทางปัญญา", "การรักษาข้อมูลความลับ"], "2027-02-03": ["การกำกับดูแลบริษัทย่อย", "ความขัดแย้งทางผลประโยชน์"], "2027-02-17": ["การเปิดเผยข้อมูลและความโปร่งใส"], "2027-03-03": ["การบริหารทรัพยากรบุคคล"], "2027-03-17": ["การควบคุมภายใน"], "2027-03-31": [], "2027-04-14": ["ทรัพย์สินทางปัญญา", "การกำกับดูแลข้อมูล (Data Governance)"], "2027-04-28": ["การรักษาข้อมูลความลับ"], "2027-05-12": ["ธรรมาภิบาลและการตัดสินใจเชิงจริยธรรม", "การต่อต้านการทุจริตคอร์รัปชัน", "การควบคุมภายใน"], "2027-05-26": ["การกำกับดูแลข้อมูล (Data Governance)", "การรักษาข้อมูลความลับ", "ข้อมูลภายในและการซื้อขายหลักทรัพย์"], "2027-06-09": ["การควบคุมภายใน"], "2027-06-23": ["การรายงานการมีส่วนได้เสีย", "การต่อต้านการทุจริตคอร์รัปชัน"], "2027-07-07": ["ธรรมาภิบาลและการตัดสินใจเชิงจริยธรรม"], "2027-07-21": ["การเปิดเผยข้อมูลและความโปร่งใส", "การรักษาข้อมูลความลับ"], "2027-08-04": ["การบริหารสัญญา", "ความปลอดภัย อาชีวอนามัย และสภาพแวดล้อมการทำงาน"], "2027-08-18": ["การบริหารสัญญา", "การต่อต้านการทุจริตคอร์รัปชัน"], "2027-09-01": ["การคุ้มครองข้อมูลส่วนบุคคล", "การเปิดเผยข้อมูลและความโปร่งใส"], "2027-09-15": ["การควบคุมภายใน"], "2027-09-29": ["การรักษาข้อมูลความลับ", "ทรัพย์สินทางปัญญา"], "2027-10-13": ["การบริหารทรัพยากรบุคคล", "สิทธิมนุษยชน"], "2027-10-27": ["ธรรมาภิบาลและการตัดสินใจเชิงจริยธรรม", "การบริหารทรัพยากรบุคคล"], "2027-11-10": ["การเปิดเผยข้อมูลและความโปร่งใส", "การกำกับดูแลข้อมูล (Data Governance)"], "2027-11-24": ["การรายงานการมีส่วนได้เสีย", "การควบคุมภายใน"], "2027-12-08": ["การรักษาข้อมูลความลับ"], "2027-12-22": ["การควบคุมภายใน"],
       # ตอนเพิ่มปี 2571–2573 (ep07.py)
       "2028-04-12": ["การควบคุมภายใน"], "2028-08-16": ["การแข่งขันทางการค้าอย่างเป็นธรรม"], "2029-04-11": [], "2029-08-15": ["การกำกับดูแลข้อมูล (Data Governance)", "การคุ้มครองข้อมูลส่วนบุคคล"], "2030-04-10": ["การต่อต้านการทุจริตคอร์รัปชัน"], "2030-08-14": ["ความมั่นคงปลอดภัยสารสนเทศและ AI", "การกำกับดูแลข้อมูล (Data Governance)"]}
EPS = []
for f in sorted(os.listdir(HERE)):
    if re.match(r'ep\d+\.py$', f): EPS += importlib.import_module(f[:-3]).EPS


def q(who, t):
    return t if who == N or t.startswith('“') else '“' + t + '”'


def scenes_of(e):
    parts, out = [], []
    for pname, scs in e['parts']:
        L = []
        for s in scs:
            title, fx, vis, aud = s
            L.append(dict(title=title, visual=vis, audio=[[w, q(w, t)] for w, t in aud], fx=fx))
        parts.append(dict(name=pname, scenes=L))
    return parts


def fmt_t(x):
    x = int(round(x)); return f'{x // 60}:{x % 60:02d}'


def case_sb(e, parts):
    t, n, P = 0.0, 0, []
    for p in parts:
        S = []
        for s in p['scenes']:
            n += 1
            k = syl(' '.join(x for _, x in s['audio']))
            d = max(3.0, k / 4.1 + 0.6)
            S.append(dict(no=n, time=fmt_t(t) + '–' + fmt_t(t + d), title=s['title'], desc=s['title'], visual=s['visual'],
                          audio=[list(a) for a in s['audio']], screen=[['ข้อความบนจอ', e['title']]] if n == 1 else []))
            t += d
        P.append(dict(name=p['name'], scenes=S))
    return P, int(round(t))


def script_of(P):
    L = []
    for p in P:
        L.append(f"[{p['scenes'][0]['time'].split('–')[0]}–{p['scenes'][-1]['time'].split('–')[1]} | {p['name']}]")
        for s in p['scenes']:
            for w, x in s['audio']: L.append(f'{w}: {x}')
        L.append('')
    return '\n'.join(L).strip()


def main():
    rows_p = os.path.join(SRC, 'rows9.json')
    D = json.load(open(rows_p))
    ids = {e['id'] for e in EPS}
    D = [d for d in D if d.get('date') not in ids]
    Y, flow, probs = {}, [], []
    for i, e in enumerate(sorted(EPS, key=lambda e: e['id'])):
        y, m, dd = map(int, e['pub'].split('-'))
        mth = f'{TMON[m - 1]} {y + 543}'
        parts = scenes_of(e)
        P, est = case_sb(e, parts)
        tot = sum(syl(' '.join(x for _, x in s['audio'])) for p in parts for s in p['scenes'])
        for p in parts:
            for s in p['scenes']:
                k = syl(' '.join(x for _, x in s['audio']))
                if k > 38: probs.append(f"{e['id']} {s['title']}: {k} พยางค์")
        if est > 172: probs.append(f"{e['id']}: {est} วินาที")
        key = '\n'.join('• ' + x for x in e['key']) + '\n\nKey Message: ' + e['msg'] + '\n\nแนวทางที่พนักงานควรทำ:\n' + '\n'.join('• ' + x for x in e['act'])
        row = dict(m=mth, slot='สัปดาห์ที่ 1', fmt='Main Story\n3 นาที', cat=e['cat'], topic=e['title'],
                   story='ตัวละคร: ' + ' / '.join(e['cast']) + '\nฉากตั้งต้น: ' + e['story'] + '\nจุดตัดสินใจ / คำถาม: ' + e['title'],
                   script=script_of(P), key=key,
                   note=f'ปี {y + 543} · หัวข้อบังคับ ★' + e['star'] + ' ' + STAR[e['star']] + ' + หัวข้อเสริม: ' + e['plus'] + ' · อ้างอิง: ' + e['refs'] + ' · ให้เจ้าของนโยบายตรวจตัวเลขก่อนผลิต',
                   w=11 + i, date=e['id'], date_th=f"อ. {dd} {TMON[m - 1]} {y + 543} · 17:00 น.", est=est,
                   sb=dict(audience=e['aud'], theme=e['theme'], parts=P), owner=e['owner'], co=e['co'],
                   y70=dict(star=e['star'], plus=e['plus'], refs=e['refs'], syl=tot, sec=SEC.get(e['id'], [])),
                   prod=dict(script='done', review='todo', footage='todo', edit='todo', approve='todo', upload='todo', publish='todo', follow='todo', note=''))
        D.append(row)
        Y[e['id']] = dict(m=mth, w=11 + i, parts=parts, pov=e.get('pov', ''), labels=e['lab'], cast=e['cast'], lead=e['lead'])
        flow.append(f"## {e['id']}")
        flow += e.get('x', [])
    json.dump(D, open(rows_p, 'w'), ensure_ascii=False, indent=1)
    json.dump(Y, open(os.path.join(os.path.dirname(HERE), 'y2570.json'), 'w'), ensure_ascii=False, indent=1)
    fp = os.path.join(os.path.dirname(HERE), 'flow_en.txt')
    txt = open(fp, encoding='utf-8').read()
    txt = re.sub(r'\n# ---- y2570 ----.*\Z', '', txt, flags=re.S).rstrip('\n')
    open(fp, 'w', encoding='utf-8').write(txt + '\n\n# ---- y2570 ----\n' + '\n'.join(flow) + '\n')
    print(len(EPS), 'episodes')
    for e in sorted(EPS, key=lambda e: e['id']):
        r = next(d for d in D if d.get('date') == e['id'])
        print(' ', e['id'], '★' + e['star'], r['est'], 's', r['y70']['syl'], 'syl', e['title'])
    for p in probs: print('  !', p)


if __name__ == '__main__':
    main()
