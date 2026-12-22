from pathlib import Path
import json,csv,sqlite3,hashlib,re,zipfile,collections
ROOT=Path(__file__).resolve().parents[1]/'research_notes'
SITE=Path(__file__).resolve().parents[1]/'site'
DATA=SITE/'data'; DATA.mkdir(exist_ok=True)
DATE='2026-12-22'
hand='https://op.europa.eu/webpub/eca/book-state-audit/en/'
itwg='https://eurosai-it.org/about/organisation'
os1='https://opensource1st.eu/en/country/'
def read(n): return json.loads((ROOT/n).read_text())
raw=sum([read(n) for n in ('northwest.json','south.json','east.json','benchmarks.json')],[])
assert len({r['code'] for r in raw})==len(raw)==32
eu27=set('AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE'.split())
jur=set('BE FR GR IT PT ES'.split())
exante=set('GR IT PT SI'.split())
parl=set('AT DK FI HU IE LT MT PL ES SE'.split())
region=set('AT BE HR DK EE FI GR IT LV PT SI ES EU'.split())
local=set('AT BE HR CY EE FI GR HU IT LV LT MT PL PT RO SK SI ES EU'.split())
municipal=set('AT BG HR CY EE GR HU IT LV LT PL PT RO SK SI ES EU'.split())
itwg_members=eu27-{'GR','LU'}|{'EU','UK','CH','NO','IS'}
premarket={
'AT':('policy','Nel progetto OpenSource1st: interoperabilità, OSS e TCO come considerazioni di policy; obbligo di comparazione specifico non verificato.'),
'BE':('open_question','Legge appalti 17 giugno 2016 e principi ordinari; obbligo software-specifico non verificato a livello federale/regionale.'),
'BG':('specification','Legge e-government art. 58a: caratteristiche open source nello sviluppo/aggiornamento ricadente nell’ambito; non obbligo generale di confronto di prodotti disponibili.'),
'HR':('conditional','Art. 198 legge appalti come modificato da NN 48/2026: analisi preliminare di mercato e consultazione per certi appalti di valore elevato. Soglie e deroghe da verificare.'),
'CY':('open_question','Legge appalti 73(I)/2016, governance centrale IT; nessun confronto software-specifico verificato.'),
'CZ':('conditional_governance','DIA/OHA: parere/valutazione architetturale per sistemi e progetti pubblici IT ricadenti nell’ambito.'),
'DK':('governance','Modello statale per progetti IT e valutazione dei rischi per i progetti centrali interessati; non universale per i comuni.'),
'EE':('conditional_governance','RIHA: registrazione, approvazioni e conformità architetturale, riuso, interoperabilità per sistemi ricadenti nell’ambito.'),
'FI':('conditional','Legge 519/2026 §65: ricerca mercato o valutazione alternative per acquisti superiori a €10 milioni IVA esclusa; verificare efficacia e transitorio.'),
'FR':('conditional_governance','Loi 2016-1321 art. 16 incoraggia OSS/formati aperti; Décret 2019-1088 e 2026-193: pareri DINUM per progetti statali qualificati, incluse determinate SaaS/suite.'),
'DE':('qualified_priority','EGovG §16a: priorità qualificata OSS e standard aperti federali. §7(2) BHO: analisi di economicità. Ordinamenti dei Länder distinti.'),
'GR':('conditional_governance','Legge 4727/2020: attestazione di pertinenza per progetti digitali ricadenti nell’ambito; verificare norme primarie.'),
'HU':('conditional_governance','Decreto 301/2018: governance centralizzata dei fabbisogni/acquisti IT attraverso DKÜ.'),
'IE':('governance','Circolare governativa 14/2021: supervisione delle iniziative digitali/TIC rilevanti e business case.'),
'IT':('mandatory_comparative','CAD artt. 68–69 e Linee guida AgID: valutazione comparativa tecnico-economica obbligatoria nell’ambito, riuso e OSS, motivazione del ricorso al proprietario; distinguere acquisti hardware e consultazioni di mercato.'),
'LV':('conditional','Legge appalti §§18 e 41: consultazione preliminare qualificata può incidere sul regime di procedure con unica offerta/concorrente; non obbligo generale software.'),
'LT':('conditional','Legge appalti art. 27: consultazione quando ricorrono presupposti specifici di acquisto ripetuto e insufficiente concorrenza.'),
'LU':('open_question','Norme ordinarie appalti e governance IT centrale CTIE; obbligo software comparativo non verificato.'),
'MT':('policy','MITA GMICT P 0097: considerare OSS, costi del ciclo di vita, riuso pubblico e motivazione del mancato riuso; policy TIC, non legge primaria generale.'),
'NL':('comply_explain','Politica governativa sugli standard aperti: usa o motiva sopra le soglie/ambito; distinta da obbligo di valutazione OSS.'),
'PL':('conditional','Art. 83 legge appalti: analisi fabbisogni, alternative, mercato, costi e rischi per gli appalti ordinari ricadenti sopra soglia UE.'),
'PT':('conditional_comparative','DL 107/2012 artt. 4–4-B modificato da DL 33/2026: valutazione OSS/TCO e parere preventivo nei casi coperti; DL 177/2026: sperimentazioni ICT. Soglie ed esenzioni rilevanti.'),
'RO':('conditional_governance','Decisione 941/2013 modificata dalla 824/2023: esame tecnico-economico IT; legge 242/2022 interoperabilità.'),
'SK':('conditional','Legge 95/2019 §15: per grandi progetti IT coperti, motivazione pubblica della soluzione rispetto ad alternative, acquisizione e value for money.'),
'SI':('policy','Policy OSS/interoperabilità; non verificato obbligo di valutazione comparativa software equivalente al CAD.'),
'ES':('mandatory_reuse','Ley 40/2015 art. 157 e RD 203/2021: ricerca di riuso nel catalogo pubblico e motivazione dell’eventuale mancato riuso, nei presupposti di legge. Distinguere dalla comparazione OSS commerciale generale.'),
'SE':('open_question','Legge appalti 2016:1145; non verificato un obbligo analogo alla comparazione italiana.'),
'EU':('conditional','Regolamento finanziario (UE, Euratom) 2024/2509 e regolamento (UE) 2024/903: obblighi entro il loro specifico ambito; la direttiva 2014/24/UE non impone un obbligo generale di valutazione comparativa software.'),
}
direct_oss_words=['Einsatz von Open Source Software','Digitale Souveränität stärken','Open standaarden en opensourcesoftware','Les outils bureautiques','Commune d\'Évry','RHODAS','Rapporto 694']
local_case_words=['Implementing cloud computing in state administration']
feature_words=['Les outils bureautiques','Einsatz von Open Source Software','RHODAS','Open standaarden en opensourcesoftware','Digital Transformation of Education in Schools','Implementing cloud computing in state administration','Zawarcie i realizacja umowy','Audit 20/07','Dutch central government in the cloud','Follow-up dell\'IT audit']
secondary_words=['secondaria','secondario','resoconto','parlamentare che sintetizza','non verificato integralmente','da verificare','testo integrale non','fonte non primaria','fonte specialistica']
def uid(prefix,*parts):
 return prefix+'-'+hashlib.sha256('|'.join(map(str,parts)).encode()).hexdigest()[:12]
def source(cid,title,url,kind):
 return dict(id=uid('src',cid,url),country_code=cid,title=title,url=url,kind=kind,accessed_date=DATE)
def add_source(rows,x):
 if x.get('url') and x['url'].startswith(('http://','https://')) and not any(y['id']==x['id'] for y in rows):rows.append(x)
sources=[]; countries=[]; cases=[]
territorial=read('territorial.json')
def finddir(c):
 if c.get('territorial_directory'):return c['territorial_directory']
 known={'DE':'https://rechnungshof.baden-wuerttemberg.de/ueber-uns/zusammenarbeit-mit-anderen-rechnungshoefen/links-zu-anderen-rechnungshoefen/','ES':'https://asocex.es/ocex/','FR':'https://www.ccomptes.fr/fr/choisissez-linstitution-que-vous-souhaitez-contacter','NL':'https://www.rekenkamers.nl/leden/','IT':'https://www.corteconti.it/Home/ChiSiamo/InformazioniUtili/EspostoProcuraRegionale'}
 return known.get(c['code'])
for c0 in raw:
 c=dict(c0); code=c['code']; scope='EU27' if code in eu27 else ('EU' if code=='EU' else 'benchmark')
 cr=c.pop('ict_cases'); sr=c.pop('sources')
 c['scope']=scope
 c['country_code']=code
 c['as_of']=DATE
 c['jurisdictional_function']=code in jur if scope!='benchmark' else None
 c['ex_ante_audit']=code in exante if scope!='benchmark' else None
 c['parliamentary_oversight_structure']=code in parl if scope!='benchmark' else None
 c['national_sai_central']=True
 c['national_sai_regional']=code in region if scope!='benchmark' else None
 c['national_sai_local']=code in local if scope!='benchmark' else None
 c['national_sai_municipalities']=code in municipal if scope!='benchmark' else None
 c['mandate_matrix_source']=hand if scope!='benchmark' else None
 c['territorial_matrix_note']='Flag ECA 2024 sul perimetro del SAI nazionale; false non significa assenza di controllo territoriale. Per ECA riguarda solo fondi UE. Soglie, deroghe e competenze concorrenti sono descritte separatamente nelle schede.' if scope!='benchmark' else 'Benchmark extra UE; modello territoriale descritto in forma narrativa.'
 c['model_label']='Con funzione giurisdizionale (ECA 2024)' if c['jurisdictional_function'] else ('Senza funzione giurisdizionale generale' if c['jurisdictional_function'] is False else 'Benchmark: consultare il mandato narrativo')
 c['directory_url']=finddir(c)
 c['itwg_member']=True if code in itwg_members else None
 c['itwg_note']=('Membro nell’elenco EUROSAI ITWG consultato; accesso documentato a una rete di cooperazione e metodologie. Non è prova di personale interno o capacità di confronto TCO.' if c['itwg_member'] else 'Non identificato nell’elenco ITWG consultato; non dimostra assenza di competenze o altre reti.')
 c['premarket_type'],c['premarket_legal']=premarket.get(code,('not_mapped','Fuori dal perimetro della matrice giuridica UE-27; consultare la scheda procurement e approfondire la normativa nazionale.'))
 if code in premarket:
  c['premarket_legal']+=' Sintesi della matrice OpenSource1st, da confermare sui testi primari applicabili al caso concreto.'
  add_source(sources,source(code,'OpenSource1st – scheda giuridica di riferimento',os1+code.lower()+'/','contesto normativo comparato'))
 if scope!='benchmark':add_source(sources,source(code,'ECA – Public Audit in the European Union, ed. 2024',hand,'manuale istituzionale comparato'))
 add_source(sources,source(code,'EUROSAI ITWG – elenco dei membri',itwg,'directory tecnica'))
 if c.get('website'):add_source(sources,source(code,c['institution']+' – sito istituzionale',c['website'],'istituzione'))
 if c.get('contact_url'):add_source(sources,source(code,c['institution']+' – contatti o segnalazione',c['contact_url'],'contatti'))
 if c.get('directory_url'):add_source(sources,source(code,'Directory territoriale',c['directory_url'],'directory territoriale'))
 for s in sr:add_source(sources,source(code,s.get('title','Fonte'),s.get('url',''),s.get('kind','fonte')))
 if code=='EU':
  c['technical_capabilities']+=' Evidenza aggiuntiva primaria: il rapporto attività ECA 2024 descrive il team DATA composto da data scientist e auditor IT, impiegato in tutti i tipi di audit e nella formazione. Il team e la metodologia AWARE sono documentati; capacità OSS/TCO specifica non verificata.'
  add_source(sources,source(code,'ECA – Our activities in 2024, team DATA IT audit','https://www.eca.europa.eu/ECAPublications/AAR-2024/AAR-2024_EN.pdf#page=53','capacità tecnica'))
 if code=='CH':
  c['technical_capabilities']='Centri di competenza SFAO per performance e trasformazione digitale (modello DigiTrans), costi/price audit, procurement e team multidisciplinari; audit CEBA. Non verificato un team con confronto tecnico OSS/proprietario caso per caso.'
  add_source(sources,source(code,'SFAO – Competence Centres','https://www.efk.admin.ch/en/competence-centres/','capacità tecnica'))
 if code=='NO':c['technical_capabilities']='La strategia 2025–27 prevede tecnologia, dati, AI e analisi costi-benefici degli investimenti dell’ufficio. Non verificato organico dedicato di IT audit o capacità di confronto TCO OSS nei soggetti auditati.'
 if code=='IS':c['technical_capabilities']='Audit pubblico sugli acquisti IT documentato; organico IT, qualifiche individuali e accesso a specialisti esterni non verificati. Non attribuire confronto OSS sulla base del solo titolo del rapporto Microsoft.'
 observed=[]
 for x0 in cr:
  x=dict(x0);x['country_code']=code;x['id']=uid('audit',code,x.get('url'),x['title']);x['accessed_date']=DATE
  x['tags']=x.get('tags') or []
  combined=' '.join(map(str,[x.get('title'),x.get('summary'),x.get('oss_evidence'),x.get('premarket_evidence'),' '.join(x['tags'])])).lower()
  title=x['title']
  directoss=any(s.lower() in title.lower() for s in direct_oss_words)
  directlocal=any(s.lower() in title.lower() for s in local_case_words)
  textpre=str(x.get('premarket_evidence') or '').lower()
  textoss=str(x.get('oss_evidence') or '').lower()
  categories=[]
  vendors=[k for k in ['microsoft','vmware','oracle','amazon','google','ibm','aws','m365','office 365','azure'] if re.search(r'\b'+k+r'\b',combined)]
  named_us=bool(vendors)
  x['specific_vendor_names']=vendors
  if directoss:categories.append('direct_oss')
  elif any(term in combined for term in ['moodle','snipe-it','oss e-procurement','open source e-procurement','dataport / phoenix']):categories.append('oss_adoption')
  if directlocal:categories.append('local_provider')
  if ('dirett' in textpre or 'esplicit' in textpre or 'pre-market' in ' '.join(x['tags']).lower() or 'confronto' in textpre or 'alternativ' in textpre or 'analisi' in textpre or 'fabbisogn' in textpre) and not (textpre.startswith('non') or textpre.startswith('nessuna')):categories.append('alternatives')
  if named_us or any(k in combined for k in ['cloud','licenze','licensing','big-tech','vendor-lock-in','lock-in']):categories.append('bigtech')
  secondary=any(s in str(x.get('summary','')).lower() for s in secondary_words) or 'da verificare' in ' '.join(x['tags']).lower() or any(domain in x['url'] for domain in ['philenews.com','bilancioecontabilita.it','immediato.net','ladige.it','wdocs-pub.chd.lu']) or code=='IS'
  if secondary:categories.append('lead')
  if not categories:categories.append('ict')
  x['categories']=categories
  x['oss_comparison_status']='direct' if directoss else ('adoption_or_project' if 'oss_adoption' in categories else ('not_demonstrated' if x.get('oss_evidence') else 'unknown'))
  x['local_provider_comparison_status']='direct_category_not_price' if directlocal else 'not_demonstrated'
  x['us_vendor_named']=named_us
  x['premarket_status']=('direct' if (('diretta' in textpre or 'esplicita' in textpre or 'esplicito' in textpre) and not textpre.startswith('non')) else 'relevant') if 'alternatives' in categories else ('not_demonstrated' if x.get('premarket_evidence') else 'unknown')
  x['source_status']='lead_or_secondary' if secondary else 'official_report_or_summary'
  x['evidence_note']='Classificazione tematica di ricerca, non giudizio legale. '+('Pista o fonte non integralmente verificata: leggere il rapporto originale.' if secondary else 'Consultare il rapporto per contesto, perimetro, criteri e risposta dell’ente.')
  x['featured']=any(s.lower() in title.lower() for s in feature_words)
  x['featured_rank']=next((i+1 for i,s in enumerate(feature_words) if s.lower() in title.lower()),999)
  add_source(sources,source(code,x['title'],x['url'],'precedente ICT / pista' if secondary else 'audit ICT'))
  x['source_id']=uid('src',code,x['url'])
  cases.append(x)
  if directoss or directlocal or 'alternatives' in categories or named_us:
   observed.append(title+' ('+str(x.get('year') or 's.d.')+')')
 c['technical_observed']=('Rapporti rilevanti documentati: '+'; '.join(observed[:4])+'. Questi provano almeno l’attività descritta, non presenza di specialisti o capacità uniforme in ogni ente territoriale.' if observed else ('Sono stati individuati rapporti ICT, ma nessun confronto tecnico-economico specifico codificato in questa versione.' if cr else 'Nessun caso ICT specifico individuato; la capacità esercitata resta non verificata.'))
 c['technical_capabilities']=c.get('technical_capabilities') or 'Non verificata un’unità tecnica o la disponibilità di esperti OSS. Non dedurre assenza di competenze.'
 c['case_count']=len(cr)
 c['technical_capacity_status']='documented_team_or_specialist' if code in {'AT','DE','NL','FR','IE','DK','SE','FI','EU','CH','CZ','RO','LT','HU','LV','EE','PL','SI','HR','MT','UK','CY'} else ('demonstrated_activity_or_network' if cr or c['itwg_member'] else 'unknown')
 c['technical_capacity_status_note']='Indicatore descrittivo basato sulle fonti citate; non una misura di maturità né di capacità specifica OSS/TCO. Consultare il testo della scheda; può riferirsi a una struttura, un singolo specialista o esperienza documentata.'
 c['data_gaps']=c.get('gaps')
 countries.append(c)
countries.sort(key=lambda c:(0 if c['scope']=='EU27' else 1 if c['scope']=='EU' else 2,c['country']))
bycode={c['code']:c for c in countries}
for i in territorial:
 i['id']=uid('inst',i['country_code'],i['name']);i['contact_url']=i.get('contact_url');i['citizen_route']='Contatto sul sito dell’istituzione; modalità di esposto da verificare caso per caso.' if not i.get('contact_url') else 'Consultare il canale ufficiale selezionando l’istituzione competente.'
 i['source_status']='directory entry; sito indicato dalla directory, contatto individuale da verificare'
 add_source(sources,source(i['country_code'],'Directory ufficiale/associativa di '+i['territory'],i['source_url'],'directory territoriale'))
 if i['country_code']=='DE':i['mandate_note']='Organo autonomo del Land; competenze comunali variabili.'
 elif i['country_code']=='ES':i['mandate_note']='OCEX: controllo esterno autonomico/locale, senza funzione giurisdizionale propria; coordinamento con TCu.'
 else:i['mandate_note']='Directory; individuare organismo e competenza pertinente.'
# Territorial directories add all countries' sourced official pointers (not every municipal office enumerated).
for c in countries:
 if not c.get('directory_url'):continue
 if any(i['country_code']==c['code'] and i['website']==c['directory_url'] for i in territorial):continue
 i=dict(country_code=c['code'],level='Directory territoriale',territory=c['country'],name='Indice organismi o articolazioni territoriali',website=c['directory_url'],contact_url=None,citizen_route='Seguire il contatto ufficiale dell’unità competente.',source_url=c['directory_url'],source_status='directory, non elenco individuale esaustivo',mandate_note='Verificare il perimetro territoriale specifico nella scheda.')
 i['id']=uid('inst',c['code'],i['name']);territorial.append(i)
institutions=[dict(id='sai-'+c['code'].lower(),country_code=c['code'],level='SAI sovranazionale' if c['scope']=='EU' else 'SAI nazionale',territory=c['country'],name=c['institution'],website=c['website'],contact_url=c.get('contact_url'),citizen_route=c['citizen_route'],source_url=c['website'],source_status='scheda nazionale; consultare fonti multiple',mandate_note=c['mandate']) for c in countries]+territorial
research=[]; seen=set()
for r in read('core_research.json')+read('east_research.json'):
 if r['url'] in seen:continue
 seen.add(r['url']);r['id']=uid('research',r['url']);r['accessed_date']=DATE;research.append(r)
cases.sort(key=lambda x:(bycode[x['country_code']]['country'], -(int(x['year']) if str(x.get('year','')).isdigit() else 0),x['title']))
method={
'sections':[
{'title':'Perimetro e unità di analisi','text':'Edizione desk research del 22 dicembre 2026. UE-27 + Corte dei conti europea, con benchmark Regno Unito, Svizzera, Norvegia e Islanda. Non è ancora il censimento di ogni microstato, candidato UE o singolo organo comunale. La scheda nazionale indica l’assetto e le directory; la tabella institutions contiene SAI e organismi territoriali selezionati, compresi 16 Länder tedeschi e 13 OCEX spagnoli.','items':['Fonte-base istituzionale: portale ECA aggiornato dicembre 2024, con confronto della struttura, giurisdizione, audit ex ante e livelli amministrativi.','Separare SAI nazionale, articolazione decentrata, audit autonomo regionale, audit comunale e altre autorità con funzioni distinte.','Nessun organo è superiore gerarchicamente a tutti gli equivalenti europei. La Corte UE audita fondi UE, non l’intera spesa pubblica nazionale.']},
{'title':'Procurement, pre-market evaluation ed ex ante','text':'La valutazione di mercato prima della gara è una fase decisionale della stazione appaltante. È distinta dal controllo preventivo di legittimità esercitato da alcuni organismi di audit e dal controllo successivo del fascicolo e della performance. Le direttive non impongono in generale la scelta OSS; verificare la norma nazionale, l’ente, il valore e il tipo di contratto.','items':['Compliance: verificare norma applicabile, documentazione del bisogno, consultazione di mercato ove obbligatoria, motivazione, requisiti non discriminatori, lotti e concorrenza.','Performance: confrontare TCO, efficacia, sostenibilità, rischi, licenze utilizzate e alternative realistiche; nessuna presunzione di inferiorità del proprietario.','Separare preferenza per OSS/riuso, standard aperti, sovranità, nazionalità del fornitore e convenienza economica. La provenienza geografica non autorizza automaticamente preferenze discriminatorie.','Decisione correttiva: raccomandazioni, risposte, follow-up, eventuali controlli preventivi o procedimenti di responsabilità, rinvii all’autorità competente. Non dedurre un potere annullatorio da una semplice raccomandazione.']},
{'title':'Criteri di classificazione dei precedenti','text':'Ogni caso ha un URL, un titolo, un anno, l’organismo, una sintesi e due campi narrativi indipendenti (OSS/fornitori e pre-market). Le categorie sono sovrapponibili e la classificazione è tematica.','items':['OSS / confronto esplicito: il documento affronta in modo esplicito confronto o adozione OSS; non significa necessariamente risparmio netto riscontrato.','Alternative / prezzi / pre-market: confronto di soluzioni, costo, alternative di approvvigionamento, fabbisogni, requisiti o programmazione; il campo narrativo spiega se diretto o indiretto.','Big Tech / cloud / licenze: tema pertinente, anche quando il fornitore non è statunitense o il confronto OSS non è stato eseguito. Il flag us_vendor_named identifica menzioni di specifici nomi commerciali statunitensi nei dati, non giudica l’origine di ogni prodotto.','Fornitori locali: confronto diretto di categorie nazionali/estere, non necessariamente confronti economici puntuali. Non attribuire uno spreco o un vantaggio economico senza prove.','Da verificare: presenza di fonte secondaria, rapporto non integralmente verificato o pista. Il documento originale e le eventuali risposte/rettifiche devono essere verificati prima di pubblicare accuse o richieste di intervento.']},
{'title':'Capacità conoscitiva e tecnica','text':'Documentare separatamente struttura, mandato e attività dimostrata. Gli standard ISSAI consentono il ricorso a esperti specializzati; ITWG/ITASA offre supporto alla maturità tecnica. L’adesione a una rete o un audit contabile non dimostra la capacità di progettare o valutare un’alternativa tecnica.','items':['Competenze strutturali: unità IT audit, formazione, esperienza, team multidisciplinari, periti esterni; non assumere composizione o qualifiche.','Competenza esercitata: test tecnici, inventari, benchmark prezzi, analisi architetturale, TCO e comparazione alternativa.','Capacità non verificata: non classificare come assente senza riscontri; cercare organigrammi, report annuali, bandi di reclutamento, peer review e manuali.','Chiedere evidenza di metodologia, accesso ai dati, ricorso a esperti e possibilità di audit cooperativi.']},
{'title':'Azioni concrete per un cittadino o una organizzazione','text':'Il contatto o esposto non è un ricorso in appalti e di solito non comporta il diritto di imporre l’apertura di un audit. Usare il canale appropriato verificando eventuali condizioni, competenza territoriale e riservatezza.','items':['Identificare l’ente acquirente, l’importo, data, durata, numero di gara/contratto e fonte del finanziamento; reperire documenti ufficiali e motivazione della scelta.','Documentare il confronto TCO con ipotesi e requisiti equivalenti, senza confondere prezzo di licenza con costo di migrazione/gestione; quantificare scenari di risparmio e incertezza.','Segnalare fatti verificabili al revisore territorialmente competente e chiedere un audit di performance o compliance sulle valutazioni preparatorie; se frode, danno o illecito documentato, usare i canali competenti distinti.','Chiedere (non pretendere) inclusione nel piano di audit, conferma di ricezione, pubblicazione dei rilievi e follow-up. Non diffondere dati privati o accuse non verificate.','Per appalti in corso, valutare separatamente rimedi, autorità di vigilanza e termini di impugnazione con assistenza professionale; un esposto non sospende automaticamente la gara.']},
{'title':'Limiti, lacune e aggiornamento','text':'Questa è una prima ricognizione comparata ampia, non una revisione sistematica esaustiva di tutti gli archivi né un parere giuridico. Le fonti sono state individuate con ricerche mirate anche in lingua nazionale e fonti comparate. La data di accesso vale per la ricognizione; non tutte le URL sono state aperte integralmente.','items':['Attribuire i risultati al rapporto e non all’intera giurisdizione; non chiamare assenza di evidenza prova di assenza.','Non assumere che le raccomandazioni abbiano avuto seguito: verificare follow-up, risposta dell’entità, sentenza, appello, attuazione o recupero effettivo.','Per completamento: censimento di contatti individuali di ogni organo territoriale; esame completo dei rapporti originali e degli allegati; mappatura delle leggi e delle eccezioni locali, verifica degli importi; campagne periodiche di ricerca multilingue.','Fonti storiche (2001–2026) hanno valore di precedente, non dimostrano prezzi o capacità attuali.','Non è stata inviata alcuna segnalazione né pubblicata alcuna modifica a OpenSource1st/GitHub.']}
],
'technical_checklist':[
{'title':'1. Fabbisogni comparabili','text':'Numero utenti effettivi, volumi, workflow, SLA, funzionalità essenziali, installazioni/licenze usate. Richiedere dimostrazione di equivalenza funzionale.'},
{'title':'2. TCO quinquennale','text':'Licenze e abbonamenti, hardware/cloud, implementazione, integrazione, formazione, migrazione, assistenza, patch, personale, uscita e continuità. Analisi di sensibilità e attualizzazione.'},
{'title':'3. Architetture alternative','text':'Riuso, OSS, SaaS, on-premise, hosting europeo/locale, fornitori multipli o sviluppo interno. Non confondere source-available con licenza open source.'},
{'title':'4. Test tecnico indipendente','text':'Proof of concept, compatibilità formati, identità, sicurezza, carichi, backup e ripristino, accessibilità. Identificare competenze e conflitti degli specialisti.'},
{'title':'5. Interoperabilità e lock-in','text':'Standard aperti, API, disponibilità/esportazione dati, diritti sul codice, costi di uscita, sostituibilità dei componenti e contendibilità della manutenzione.'},
{'title':'6. Compliance e rischio','text':'Norme di procurement, trasparenza e non discriminazione, protezione dati, accesso giurisdizionale, supply chain, sicurezza e sostenibilità. Non usare la nazionalità come scorciatoia.'},
{'title':'7. Misura e follow-up','text':'Misurare differenza di costo a parità di prestazione, uso effettivo e attuazione delle raccomandazioni; distinguere spesa documentata, risparmio ipotetico e risparmio realizzato.'}
]}
dataset={'version':'1.0.0','as_of':DATE,'scope':'EU-27 + EU + UK, CH, NO, IS','countries':countries,'institutions':institutions,'audit_cases':cases,'sources':sources,'research':research,'methodology':method}
(DATA/'dataset.json').write_text(json.dumps(dataset,ensure_ascii=False,indent=2)+'\n')
(DATA/'dataset.js').write_text('window.AUDIT_DATA = '+json.dumps(dataset,ensure_ascii=False).replace('</','<\\/')+';\n')
def flatten(x):
 return {k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in x.items()}
for name,rows in [('countries',countries),('institutions',institutions),('audit_cases',cases),('sources',sources),('research',research)]:
 cols=list(dict.fromkeys(k for row in rows for k in row.keys()))
 with (DATA/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(flatten(r) for r in rows)
db=DATA/'audit_observatory.sqlite'
db.unlink(missing_ok=True)
con=sqlite3.connect(db)
for name,rows,pk in [('countries',countries,'code'),('institutions',institutions,'id'),('audit_cases',cases,'id'),('sources',sources,'id'),('research',research,'id')]:
 cols=list(dict.fromkeys(k for row in rows for k in row))
 typ=lambda k:'INTEGER' if all(r.get(k) is None or isinstance(r.get(k),(bool,int)) for r in rows) else 'TEXT'
 colsql=[f'"{k}" {typ(k)}'+(' PRIMARY KEY' if k==pk else '') for k in cols]
 if name in ['institutions','audit_cases','sources']:colsql.append('FOREIGN KEY(country_code) REFERENCES countries(code)')
 con.execute(f'CREATE TABLE {name} ('+', '.join(colsql)+')')
 con.executemany(f'INSERT INTO {name} VALUES ('+', '.join('?' for _ in cols)+')',[[flatten(r).get(k) for k in cols] for r in rows])
 if name in ['institutions','audit_cases','sources']:con.execute(f'CREATE INDEX idx_{name}_country ON {name}(country_code)')
con.execute('CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT)')
con.executemany('INSERT INTO metadata VALUES (?,?)',[(k,json.dumps(dataset[k],ensure_ascii=False) if not isinstance(dataset[k],str) else dataset[k]) for k in ['version','as_of','scope','methodology']])
con.commit()
assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
assert not con.execute('PRAGMA foreign_key_check').fetchall()
con.close()
# JSON Schema describes the structured data and nulls; flexible fields permit incremental enrichment.
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'European Public Audit Observatory','type':'object','required':['version','as_of','countries','institutions','audit_cases','sources','research','methodology'],'properties':{'version':{'type':'string'},'as_of':{'type':'string','format':'date'},'scope':{'type':'string'}}}
schema['$defs']={}
defs=[('country',countries,['code','country','institution','scope','territorial','mandate','citizen_route','intervention','procurement','premarket_legal','technical_capabilities','technical_observed','gaps']),('institution',institutions,['id','country_code','level','name','website','source_url']),('audit_case',cases,['id','country_code','title','year','body','url','summary','oss_evidence','premarket_evidence','categories','source_status']),('source',sources,['id','country_code','title','url','kind']),('research_item',research,['id','title','year','url','summary','kind'])]
def infer(values):
 types=[]
 for v in values:
  t='null' if v is None else 'boolean' if isinstance(v,bool) else 'integer' if isinstance(v,int) else 'array' if isinstance(v,list) else 'object' if isinstance(v,dict) else 'string'
  if t not in types:types.append(t)
 return {'type':types[0] if len(types)==1 else types}
for n,rows,req in defs:
 allkeys=set(k for r in rows for k in r)
 props={k:infer([r.get(k) for r in rows]) for k in sorted(allkeys)}
 desc={'jurisdictional_function':'Funzione giurisdizionale generale secondo ECA 2024; benchmark qualificati nel testo.','ex_ante_audit':'Flag SAI ECA 2024: controllo preventivo previsto; distinto da pre-market evaluation.','itwg_member':'True: presente nell’elenco; null: non confermato, non assenza.','technical_capacity_status':'Indicatore descrittivo, non punteggio.','oss_comparison_status':'Direct: esplicito riferimento comparativo o adozione OSS; non prova risparmio netto.','source_status':'Tipo di evidenza; non una certificazione del documento.'}
 for k,sub in props.items():
  if k in desc:sub['description']=desc[k]
 schema['$defs'][n]={'type':'object','required':[k for k in req if all(k in r for r in rows)],'properties':props,'additionalProperties':True}
schema['properties'].update({k:{'type':'array','items':{'$ref':'#/$defs/'+v}} for k,v in [('countries','country'),('institutions','institution'),('audit_cases','audit_case'),('sources','source'),('research','research_item')]})
schema['properties']['methodology']={'type':'object'}
(DATA/'schema.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2))
try:
 import jsonschema
 jsonschema.validate(dataset,schema)
except ImportError: pass
readme=f"""# European Public Audit Observatory – research dataset
Versione 1.0.0, snapshot {DATE}. Perimetro: {len(countries)} ordinamenti (UE-27, UE, UK, CH, NO, IS), {len(institutions)} record istituzionali inclusi indici territoriali, {len(cases)} precedenti o piste ICT, {len(sources)} record di fonte per paese, {len(research)} studi/reti/manuali. 
## Uso
Aprire index.html dopo l'estrazione dello ZIP: applicazione statica offline (nessun backend richiesto). La cartella data contiene JSON, CSV UTF-8 BOM, SQLite e schema JSON. Il file dataset.js è una serializzazione locale del JSON per l'interfaccia offline. Dati e codice separati; non contiene segreti. Non è stato fatto alcun push su GitHub.
## Modello relazionale
- countries: una riga per ordinamento; chiave code, campo scope. Flag della matrice ECA 2024 e dati nazionali narrativi. Null = non verificato/applicabile.
- institutions: una riga per SAI o organismo/indice territoriale; chiave id, country_code FK. L'elenco regionale è parziale fuori DE/ES; i contatti individuali non confermati restano null.
- audit_cases: un record per audit/pista, country_code FK, source_id collegato a sources. Evidenza open source e pre-market separata, classificazioni multi-label, source_status. 'Direct' significa confronto o riferimento esplicito, non prova del risparmio netto. 'lead_or_secondary' necessita verifica del documento originale.
- sources: una URL per paese e source id (il medesimo URL può comparire in più paesi). Titolo, tipo, data di rilevazione.
- research: studi, standard, reti. Identificativi deterministici basati su paese/URL/titolo per i casi.
## Riproducibilità / limiti
Ricognizione desk-based, con ricerche mirate e fonti istituzionali; non revisione sistematica esaustiva. Link individuati in fonti indicizzate o consultati: non tutti i testi originali sono stati letti integralmente. L'assenza di un caso non è prova di assenza. I siti/link territoriali provengono da directory ufficiali/associative, non verifica individuale di ogni servizio di posta. L'adesione ITWG non misura competenza; non equiparare audit ICT a comparazione tecnica OSS. Le regole procurement variano per ambito, valore e tempo; verificare testi primari. Non è parere legale. Non è un audit formalmente eseguito.
## Aggiornamenti
Conservare id, aggiornare data di verifica e fonti; aggiungere report originali, pagine specifiche, quantificazioni, interventi, risposta dell'ente e follow-up. Distinguere dati pubblici da ipotesi e piste. Per la ripubblicazione rispettare licenze dei documenti di origine. Fonte concettuale: https://opensource1st.eu/it/ (nessuna affiliazione o approvazione implicita).
"""
(DATA/'README.md').write_text(readme)
z=DATA/'observatory-github.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
 for p in SITE.rglob('*'):
  if p.is_file() and p!=z:f.write(p,p.relative_to(SITE))
with zipfile.ZipFile(z) as f2: assert f2.testzip() is None
print('COUNTRIES',len(countries),'INSTITUTIONS',len(institutions),'CASES',len(cases),'SOURCES',len(sources),'RESEARCH',len(research))
print('CASE CATEGORY COUNTS',dict(collections.Counter(v for x in cases for v in x['categories'])))
print('TOTAL SIZE',z.stat().st_size)
