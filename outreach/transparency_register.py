"""Add EU Transparency Register organisations (public open data, no personal data) to directory.csv.
Usage: python3 transparency_register.py <export.xml>
Source: https://data.europa.eu/ (Organisations in Transparency Register, XML export)."""
import csv, re, sys, xml.etree.ElementTree as ET
NS = '{http://intragate.ec.europa.eu/transparencyregister/odp}'
KW = re.compile(r'open[- ]source|free software|software|digital sovereign|public procurement|procurement|interoperab|digital|cloud|ICT|e-?government|data protection|public sector', re.I)
ALWAYS = {'Think tanks and research institutions','Academic institutions','Associations and networks of public authorities','Law firms'}
KEEP_IF_KW = {'Non-governmental organisations, platforms and networks and similar','Trade and business associations','Trade unions and professional associations','Professional consultancies','Other organisations, public or mixed entities','Companies & groups','Self-employed individuals'}
TYPE = {'Think tanks and research institutions':'think-tank','Academic institutions':'education','Associations and networks of public authorities':'government','Law firms':'legal','Non-governmental organisations, platforms and networks and similar':'nonprofit','Trade and business associations':'association','Trade unions and professional associations':'association','Professional consultancies':'company','Other organisations, public or mixed entities':'government','Companies & groups':'company','Self-employed individuals':'company'}
CC = {'AUSTRIA':'AT','BELGIUM':'BE','BULGARIA':'BG','CROATIA':'HR','CYPRUS':'CY','CZECHIA':'CZ','CZECH REPUBLIC':'CZ','DENMARK':'DK','ESTONIA':'EE','FINLAND':'FI','FRANCE':'FR','GERMANY':'DE','GREECE':'GR','HUNGARY':'HU','IRELAND':'IE','ITALY':'IT','LATVIA':'LV','LITHUANIA':'LT','LUXEMBOURG':'LU','MALTA':'MT','NETHERLANDS':'NL','POLAND':'PL','PORTUGAL':'PT','ROMANIA':'RO','SLOVAKIA':'SK','SLOVENIA':'SI','SPAIN':'ES','SWEDEN':'SE','UNITED KINGDOM':'GB','SWITZERLAND':'CH','NORWAY':'NO','UNITED STATES':'US'}
rows = []
for _, el in ET.iterparse(sys.argv[1]):
    if el.tag != NS + 'interestRepresentative':
        continue
    cat = el.findtext(NS + 'registrationCategory'); web = (el.findtext(NS + 'webSiteURL') or '').strip()
    name = (el.findtext(NS + 'name/' + NS + 'originalName') or '').strip()
    text = ' '.join([el.findtext(NS + 'goals') or '', el.findtext(NS + 'interests') or '', name])
    hits = len(KW.findall(text))
    if web and name and (cat in ALWAYS or (cat in KEEP_IF_KW and hits >= 2)):
        co = (el.findtext(NS + 'headOffice/' + NS + 'country') or '').upper()
        rows.append(dict(name=name, country=CC.get(co, co[:2]), type=TYPE.get(cat, 'other'), website=web if web.startswith('http') else 'http://' + web,
                         ror='', openalex_id='', relevant_works=0, relevant_authors=0, relevance=hits,
                         source='EU Transparency Register ' + el.findtext(NS + 'identificationCode'), collected='2026-12-07'))
    el.clear()
cols = list(csv.DictReader(open('directory.csv')).fieldnames)
have = {r['website'].lower().rstrip('/') for r in csv.DictReader(open('directory.csv'))}
new = [r for r in rows if r['website'].lower().rstrip('/') not in have and not have.add(r['website'].lower().rstrip('/'))]
with open('directory.csv', 'a', newline='') as f:
    csv.DictWriter(f, fieldnames=cols).writerows(new)
print(len(rows), 'matched,', len(new), 'added')
