#!/usr/bin/env python3
"""Test the single-file StudyPermit app with synthetic records; remote APIs are mocked.
Usage: python tests/regression.py --app index.html --browser /path/to/chromium
Optional: --baseline verified_prior.html --out qa_results (never commit exports).
Requires playwright and PyMuPDF. Use playwright install chromium or an installed browser.
"""
import argparse, base64, csv, functools, hashlib, http.server, json, math, re, shutil, tempfile, threading, urllib.parse
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--app',type=Path,default=Path('index.html'))
parser.add_argument('--baseline',type=Path)
parser.add_argument('--browser',default=None)
parser.add_argument('--out',type=Path,default=Path('qa_results'))
args=parser.parse_args()
args.out.mkdir(parents=True,exist_ok=True)
checks=[];errors=[];exports=[]
def check(name,condition,detail=None):
    record={'case':name,'result':'PASS' if condition else 'FAIL'}
    if detail is not None:record['detail']=detail
    checks.append(record)
    if not condition:print('FAIL',name,detail,flush=True)
def near(a,b):return isinstance(a,(int,float)) and math.isclose(a,b,abs_tol=.01,rel_tol=0)
FIXTURE="""()=>{let d=collectAssessment();d.fields={...d.fields,studentName:'Test Subject',institution:'University of Manitoba',program:'Civil Engineering',duration:'4',tuitionMode:'same',annualTuition:'27000',scholarshipMode:'yes',scholarship:'1000',living:'23448',intake:'2027-09',classStart:'2027-09-01',fundingMethod:'B',fx:'86.991',fxOrigin:'manual',loanMode:'manual',investorStructure:'both',fdrAmount:'3000000',savAmount:'2000000',invFdrStart:'2026-12-01',invSavStart:'2026-12-01',fdrMonths:'9',savMonths:'9',fdrMarginPct:'10',fdrChargePct:'2',fdrProfitPct:'8.5',fdrProfitBasis:'gross',fdrTaxPct:'10',agreement:true,investorAccess:'byIntake',savAccess:'byIntake',investorReceived:false,savReceived:false,sponsorCount:'1',parent1:'Father',parentName1:'Test Father',depositSource:'own',depositStatus:'plannedOwn',tuitionPaid:'10000',arrivalReserveBDT:'0',familyExpenseAnnual:'1000000',familyPeriod:'1',taxOverride:'0',wkWage:'16.4',wkCD:'3',wkCM:'7',wkHD:'8',wkHM:'5'};d.sponsorData=[{accounts:[{id:'test-account',type:'Savings Account',amount:2700000,start:'2026-12-27',age:0,unit:'months'}]}];d.incomeItems=[];d.docStatus={};applyAssessment(d)}"""
def prepare(pg):
    pg.evaluate(FIXTURE);pg.wait_for_timeout(160)
def model(pg):return pg.evaluate('window.__calculation')
def raw(pg):return pg.evaluate("""()=>{const d=collectAssessment();delete d.savedAt;return {c:window.__calculation,r:window.__R,d}}""")
def field(pg,id,val):
    pg.locator('#'+id).evaluate("""(el,v)=>{if(el.type==='checkbox')el.checked=v;else el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}""",val)
    pg.wait_for_timeout(100)
def theme(pg,key):pg.locator('select[data-app-theme]').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('change',{bubbles:true}))}",key);pg.wait_for_timeout(220)
def notice(pg,key):return pg.locator('[data-notice="'+key+'"]')
def get_notice(pg,key,expected):
    try:notice(pg,key).get_by_text(expected,exact=False).first.wait_for(timeout=3500);return True
    except: return False
def save_dialog(pg,ok='Save'):
    pg.locator('#floatingSave button').click()
    pg.locator('#pickDialog[open] [data-ok]').click()
def downloadable(pg,selector,filename):
    with pg.expect_download(timeout=15000) as event:pg.locator(selector).click(timeout=7000)
    d=event.value;path=args.out/filename;d.save_as(path)
    check('Actual download '+filename,path.exists() and path.stat().st_size>0 and d.failure() is None,{'size':path.stat().st_size,'filename':d.suggested_filename})
    exports.append({'file':filename,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    return path
class MockGit:
    def __init__(self):self.files={};self.requests=[];self.fail=None
    def route(self,r):
        req=r.request;url=urllib.parse.urlparse(req.url);path=url.path.split('/contents/',1)[-1]
        self.requests.append((req.method,path))
        if url.netloc!='api.github.com' or not url.path.startswith('/repos/test-owner/test-projection/contents/'):r.abort();return
        if self.fail and req.method=='PUT' and path.startswith(self.fail):r.fulfill(status=403,json={'message':'test rejection'});return
        if req.method=='PUT':
            self.files[path]=json.loads(base64.b64decode(req.post_data_json['content']).decode());r.fulfill(status=201,json={'content':{'sha':'mock'}});return
        if req.method=='GET':
            if path in self.files:
                r.fulfill(json={'content':base64.b64encode(json.dumps(self.files[path]).encode()).decode()});return
            prefix=path.rstrip('/')+'/';children={}
            for key in self.files:
                if key.startswith(prefix):
                    tail=key[len(prefix):];name=tail.split('/')[0];children[name]={'name':name,'type':'dir' if '/' in tail else 'file'}
            r.fulfill(status=200 if children else 404,json=list(children.values()) if children else {'message':'Not found'});return
        r.fulfill(status=405,json={})
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
with tempfile.TemporaryDirectory() as temp:
    folder=Path(temp);shutil.copyfile(args.app,folder/'index.html')
    if args.baseline:shutil.copyfile(args.baseline,folder/'baseline.html')
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=temp))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    with sync_playwright() as pw:
        options={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']}
        if args.browser:options['executable_path']=args.browser
        browser=pw.chromium.launch(**options)
        print('Browser',browser.version,flush=True)
        def page(path='index.html',mock=None,init=None):
            context=browser.new_context(viewport={'width':1280,'height':940},accept_downloads=True,timezone_id='Asia/Dhaka')
            pg=context.new_page()
            pg.route('https://**/*',mock.route if mock else lambda r:r.abort())
            if init:pg.add_init_script(init)
            pg.clock.set_fixed_time(datetime(2026,12,28,6,0,tzinfo=timezone.utc))
            pg.on('pageerror',lambda e:errors.append(str(e)))
            pg.goto(url+path,wait_until='load')
            return pg
        p=page();prepare(p);c=model(p)
        numeric={'totalT':107000,'totalCost':200792,'targetCAD':99896,'target':8690052.936,'ownForTarget':2700000,'currentInvestor':0,'investorForTarget':5000000,'investorListed':5000000,'targetGap':990052.936,'currentGap':5990052.936,'currentDeposit':0,'own':1830090}
        for key,val in numeric.items():check('Fixture '+key,near(c.get(key),val),{'actual':c.get(key),'expected':val})
        check('Fixture tuition array',c['tuition']==[26000,27000,27000,27000])
        check('Class/cutoff/visa opening dates',c['classStart']=='2027-09-01' and c['cutoff']=='2027-06-28' and c['visa']=='2027-07-18' and c['latestOpening']=='2026-12-30')
        print('Fixture passed:',len(checks),flush=True)
        baseline=raw(p)
        if args.baseline:
            old=page('baseline.html');prepare(old)
            check('Raw model, rendered data and serialized assessment identical to verified baseline',raw(old)==baseline)
        # Product branches, deposit timing, auto, gate and work independence.
        field(p,'investorStructure','savings')
        check('Savings only: FDR hidden and disabled',p.locator('#fdrSupportPanel').is_hidden() and p.locator('#fdrAmount').is_disabled() and model(p)['investorListed']==2000000)
        field(p,'investorStructure','fdr');check('FDR only: Savings hidden and disabled',p.locator('#savingsSupportPanel').is_hidden() and p.locator('#savAmount').is_disabled() and model(p)['investorListed']==3000000)
        field(p,'investorStructure','both');field(p,'loanMode','auto')
        check('Auto Both fills gap and retains Savings share',model(p)['investorListed']==5990053 and float(p.locator('#fdrAmount').input_value())==3990053)
        prepare(p);field(p,'fundingMethod','A');check('Method A independent target',near(model(p)['targetCAD'],130448))
        prepare(p);field(p,'depositStatus','paid');check('Paid reduces target once',near(model(p)['targetCAD'],89896) and near(model(p)['ownForTarget'],2700000))
        prepare(p);field(p,'depositStatus','paidBefore');check('PaidBefore own balance once',near(model(p)['ownForTarget'],1830090))
        prepare(p);field(p,'agreement',False);check('Unsigned investor excluded',model(p)['investorForTarget']==0)
        prepare(p);field(p,'investorReceived',True);check('Receipt per product independently counted',model(p)['currentInvestor']==3000000)
        prepare(p);field(p,'wkWage','21');check('Student work does not change sponsor target or need',model(p)['target']==baseline['c']['target'] and model(p)['needYear']==baseline['c']['needYear'])
        prepare(p);field(p,'fx','0');check('Invalid FX uses explicit fallback',model(p)['fx']>0)
        prepare(p)
        for width in (320,390,760,1024,1280,1440):
            p.set_viewport_size({'width':width,'height':920});p.wait_for_timeout(160)
            for mode,highlight in [('ivory','rgb(244, 238, 221)'),('sage','rgb(212, 233, 219)'),('graphite','rgb(235, 217, 206)')]:
                theme(p,mode)
                check(f'{width} {mode}: preference',p.locator('html').get_attribute('data-app-theme')==mode)
                check(f'{width} {mode}: no page overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
                check(f'{width} {mode}: raw model unchanged',raw(p)==baseline)
                check(f'{width} {mode}: themed neutral highlight',p.locator('#sectionWork tr.tot td').first.evaluate('e=>getComputedStyle(e).backgroundColor')==highlight)
        # Desktop/touch help, Escape, focus, list/card accordion navigation.
        p.set_viewport_size({'width':1280,'height':940});theme(p,'graphite')
        check('Contextual help buttons present',p.locator('.ux-info').count()>=20)
        field(p,'savAmount','2500000')
        check('BDT amount-in-words hint still updates beside help-enabled field','25 lakh' in p.locator('#savAmountWrap .amount-words').inner_text())
        prepare(p)
        p.locator('[data-help-for=fdrProfitBasis]').click();p.screenshot(path=args.out/'desktop-help.png');check('Help dialogue shows FDR basis text','Gross margin' in p.locator('#uxHelpText').inner_text())
        p.keyboard.press('Escape');check('Esc closes help and restores focus',p.locator('#uxHelpDialog').is_hidden() and p.evaluate("document.activeElement.dataset.helpFor")=='fdrProfitBasis')
        check('Help does not change financial values or profile schema',raw(p)==baseline)
        p.locator('#floatingCalc').click();p.keyboard.type('12+7');p.keyboard.press('Enter');check('Calculator keyboard result',p.locator('#calcExpression').input_value()=='19')
        p.keyboard.press('Escape');check('Calculator closes with Escape',p.locator('#calculatorDialog').is_hidden())
        p.emulate_media(reduced_motion='reduce');p.locator('#floatingCalc').click()
        check('Reduced-motion disables animation',p.locator('#calculatorDialog').evaluate("e=>getComputedStyle(e).animationName")=='none');p.keyboard.press('Escape');p.emulate_media(reduced_motion='no-preference')
        p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(180)
        p.locator('#mHome [data-m-page=fund]').click();p.locator('[data-ac-fund=sectionBank]').click()
        p.locator('[data-help-for=investorStructure]').click();check('Mobile 03B help opens',p.locator('#uxHelpDialog').is_visible())
        p.locator('#uxHelpDialog button').click();check('Mobile help closes',p.locator('#uxHelpDialog').is_hidden())
        check('Mobile keeps FDR and Savings values',raw(p)==baseline)
        p.screenshot(path=args.out/'mobile.png')
        p.set_viewport_size({'width':1280,'height':940});p.wait_for_timeout(160)
        check('Desktop restores form after mobile navigation',p.locator('#section01').is_visible())
        # Real file download + parse on all three PDF modes, CSV, JSON exports.
        for mode in ('checklist','guide','both'):
            path=downloadable(p,'[data-report-pdf="'+mode+'"]',mode+'.pdf')
            with fitz.open(path) as doc:
                tx=' '.join(page.get_text() for page in doc)
                check('PDF '+mode+' opens with student + pages',doc.page_count>0 and 'Test Subject' in tx,{'pages':doc.page_count})
                check('PDF '+mode+' A4 pages',all(abs(page.rect.width-595.28)<2 and abs(page.rect.height-841.89)<2 for page in doc))
                for i,page_ in enumerate(doc):
                    pix=page_.get_pixmap(matrix=fitz.Matrix(1,1));pix.save(args.out/f'{mode}-{i+1}.png')
            check('PDF notification truthful',get_notice(p,'export','Download requested'))
            if args.baseline:
                oldpath=downloadable(old,'[data-report-pdf="'+mode+'"]','baseline-'+mode+'.pdf')
                with fitz.open(path) as n,fitz.open(oldpath) as o:
                    check('PDF '+mode+' unchanged text and rendered pixels vs baseline',len(n)==len(o) and all(x.get_text()==y.get_text() and x.get_pixmap().samples==y.get_pixmap().samples for x,y in zip(n,o)))
        path=downloadable(p,'#csvBtn','assessment.csv')
        with path.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.reader(f))
        check('CSV parses and contains fixture/product records',len(rows)>40 and any('Test Subject' in row for row in rows) and 'Savings' in path.read_text() and 'FDR' in path.read_text())
        check('CSV notification truthful',get_notice(p,'export','Download requested'))
        p.evaluate("()=>{window.savedObjectUrl=URL.createObjectURL; URL.createObjectURL=()=>{throw Error('mock download generation failure')};return true}")
        p.locator('#csvBtn').click();check('CSV generation failure notification',get_notice(p,'export','Export failed'))
        p.evaluate("()=>{URL.createObjectURL=window.savedObjectUrl;return true}")
        if args.baseline:
            oldpath=downloadable(old,'#csvBtn','baseline.csv');check('CSV bytes identical to baseline',path.read_bytes()==oldpath.read_bytes())
        p.emulate_media(media='print')
        check('Help and notifications hidden in print',p.locator('.ux-info').first.is_hidden() and p.locator('#uxNotices').is_hidden())
        p.emulate_media(media='screen')
        p.evaluate("()=>{window.print=()=>{window.testPrintInvoked=true;window.dispatchEvent(new Event('afterprint'))}}")
        p.locator('#reportActions button',has_text='Print / Save as PDF').click()
        p.locator('#pickDialog [data-ok]').click()
        check('Browser print selector calls print and cleans print state',p.evaluate("window.testPrintInvoked===true && !document.querySelector('.print-skip')") and get_notice(p,'export','Print requested'))
        p.pdf(path=args.out/'browser-print.pdf',format='A4',print_background=True)
        with fitz.open(args.out/'browser-print.pdf') as doc:
            check('Chromium browser-print PDF opens with student data',len(doc)>0 and 'Test Subject' in ''.join(pg.get_text() for pg in doc),{'pages':len(doc)})
        # Save locally, profile switching and JSON round-trip.
        save_dialog(p);check('Local save explicitly distinguished from GitHub',get_notice(p,'save','Saved on this device'))
        local=p.evaluate("JSON.parse(localStorage.getItem('study_permit_students_trial_v1'))")
        check('Saved local synthetic profile fields',local['profiles'][local['current']]['data']['fields']['studentName']=='Test Subject')
        p.reload(wait_until='load');check('Local profile survives same-origin reload',p.locator('#studentName').input_value()=='Test Subject')
        p.locator('.side-nav a[href="#settingsPage"]').click()
        def export_json(master):
            p.locator('[data-a=export]').click()
            val='master' if master else 'test-subject'
            p.locator(f'#pickDialog [value="{val}"]').check()
            return downloadable(p,'#pickDialog [data-ok]','master.json' if master else 'student.json')
        student=json.loads(export_json(False).read_text());master_path=export_json(True);master=json.loads(master_path.read_text())
        check('Single JSON roundtrip schema',student['id']=='test-subject' and student['data']['format']=='TausifStudyPermitAssessment')
        check('Master JSON complete and excludes token',master['format']=='StudyPermitMaster' and any(x['name']=='Test Subject' for x in master['students']) and 'token' not in json.dumps(master).lower())
        # Import into clean browser with no remote configuration.
        restore=page();restore.locator('.side-nav a[href="#settingsPage"]').click()
        restore.locator('[data-k=masterFile]').set_input_files(master_path);restore.locator('#pickDialog [data-ok]').click()
        check('Master restore recreates named profile and amount',restore.locator('#studentName').input_value()=='Test Subject' and restore.locator('#annualTuition').input_value()=='27000')
        restore.reload();check('Restored profile persists reload',restore.locator('#studentName').input_value()=='Test Subject')
        restore.locator('.side-nav a[href="#section01"]').click()
        restore.locator('input[data-k=name]').fill('Second Synthetic')
        restore.locator('input[data-k=dup]').check()
        restore.locator('[data-a=add]').click()
        check('Duplicate profile has distinct name and preserved tuition',restore.locator('#studentName').input_value()=='Second Synthetic' and restore.locator('#annualTuition').input_value()=='27000')
        field(restore,'annualTuition','31000')
        restore.locator('[data-k=pick]').select_option('test-subject')
        check('Original profile isolated after duplicate edited',restore.locator('#annualTuition').input_value()=='27000')
        restore.locator('.side-nav a[href="#settingsPage"]').click()
        restore.locator('[data-a=impSingle]').click()
        restore.locator('#pickDialog [value="second-synthetic"]').check()
        restore.locator('#pickDialog [data-no]').click()
        check('Single import picker cancel leaves selected profile',restore.locator('#studentName').input_value()=='Test Subject')
        restore.locator('[data-a=impSingle]').click()
        restore.locator('#pickDialog [value="second-synthetic"]').check()
        restore.once('dialog',lambda dlg:dlg.accept())
        with restore.expect_file_chooser() as fc:restore.locator('#pickDialog [data-ok]').click()
        fc.value.set_files(args.out/'student.json')
        restore.wait_for_timeout(800)
        check('Single JSON import restores intended profile only',restore.locator('#annualTuition').input_value()=='27000' and restore.locator('[data-k=pick]').input_value()=='second-synthetic')
        # Quota denial: preserve previous data and never claim saved locally.
        q=page();prepare(q)
        q.evaluate("""()=>{const original=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='study_permit_students_trial_v1')throw new DOMException('test quota','QuotaExceededError');return original.call(this,k,v)}}""")
        save_dialog(q);check('Quota failure visible and local save not falsely confirmed',get_notice(q,'storage','Local storage unavailable') and get_notice(q,'save','Save failed'))
        bad=page(init="localStorage.setItem('study_permit_students_trial_v1','not-valid-json')")
        check('Corrupt storage warning and original bytes preserved',get_notice(bad,'storage','not been overwritten') and bad.evaluate("localStorage.getItem('study_permit_students_trial_v1')")=='not-valid-json')
        # Mock remote only; no credentials or student data sent over the network.
        mock=MockGit();m=page(mock=mock);prepare(m)
        m.locator('.side-nav a[href="#settingsPage"]').click()
        for k,v in {'owner':'test-owner','repo':'test-projection','branch':'main','token':'synthetic-test-token'}.items():m.locator('[data-c='+k+']').fill(v)
        m.locator('[data-a=savecfg]').click();m.locator('.side-nav a[href="#section01"]').click()
        save_dialog(m)
        check('Mock GitHub student + master snapshots confirmed',get_notice(m,'save','GitHub save complete') and any(k.startswith('students/') for k in mock.files) and any(k.startswith('master/') for k in mock.files))
        check('Mock snapshots contain no token',all('synthetic-test-token' not in json.dumps(v) for v in mock.files.values()))
        # Change local input, then recover older remote snapshot via explicit Load.
        field(m,'annualTuition','29000');m.locator('.side-nav a[href="#settingsPage"]').click()
        m.locator('[data-load]').click();m.locator('#pickDialog [data-ok]').click()
        check('Mock forced load restored saved value',get_notice(m,'remote','GitHub load complete') and m.locator('#annualTuition').input_value()=='27000')
        m.locator('.side-nav a[href="#section01"]').click();field(m,'annualTuition','28000');mock.fail='master/'
        save_dialog(m);check('Partial remote save honest about master failure',get_notice(m,'save','master snapshot failed'))
        mock.fail='students/';field(m,'annualTuition','28500');save_dialog(m);check('Mock remote failure visible',get_notice(m,'save','GitHub save incomplete'))
        mock.fail=None
        m.locator('#annualTuition').fill('29500')
        m.clock.set_fixed_time(datetime(2026,12,28,6,0,35,tzinfo=timezone.utc))
        check('Mock auto-save after idle with trusted edit',get_notice(m,'save','GitHub auto-save complete') and any(v.get('data',{}).get('fields',{}).get('annualTuition')=='29500' for v in mock.files.values()))
        check('No JavaScript runtime exceptions',not errors,errors)
        # No print/save claims on canceled browser dialogs or physical phone tests.
        browser.close()
    server.shutdown()
result={'app_sha256':hashlib.sha256(args.app.read_bytes()).hexdigest(),'total':len(checks),'pass':sum(x['result']=='PASS' for x in checks),'fail':sum(x['result']=='FAIL' for x in checks),'checks':checks,'exports':exports,'limitations':['Playwright Chromium desktop and responsive viewport emulation; physical Android/iPhone/Safari not tested.','GitHub student data API mock only; no live student-profile writes.','Browser downloads saved and parsed in isolated test workspace; user’s own OS/browser policies not tested.']}
(args.out/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ('checks','exports')},indent=2),flush=True)
if result['fail']:raise SystemExit(1)
