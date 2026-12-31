from pathlib import Path
import os,subprocess,shutil,sys,argparse
ROOT=Path(__file__).resolve().parents[1]
REMOTE=os.environ.get('RSD_PAGES_REMOTE','https://github.com/wxquare/reliable-system-design-pages.git')
if REMOTE not in ('https://github.com/wxquare/reliable-system-design-pages.git','git@github.com:wxquare/reliable-system-design-pages.git'):
 raise SystemExit('Unexpected deployment repository')
def run(*args,**kw):
 return subprocess.run(args,cwd=kw.pop('cwd',ROOT),check=True,**kw)
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--skip-build',action='store_true',help='Publish the artifact already validated by CI')
 args=parser.parse_args()
 if not args.skip_build:run('make','check','test','build','PYTHON='+sys.executable)
 output=ROOT/'book'
 if not (output/'index.html').is_file():raise SystemExit('Missing built index')
 work=ROOT/'.agents/work/pages-publish'
 if not work.exists():run('git','clone',REMOTE,str(work))
 if subprocess.check_output(['git','remote','get-url','origin'],cwd=work,text=True).strip()!=REMOTE:
  raise SystemExit('Unexpected deployment remote')
 for p in work.iterdir():
  if p.name=='.git':continue
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
 for p in output.iterdir():
  if p.is_dir():shutil.copytree(p,work/p.name)
  else:shutil.copy2(p,work/p.name)
 (work/'.nojekyll').touch()
 sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 (work/'build-info.json').write_text('{"source_commit":"'+sha+'"}\n')
 run('git','add','--all',cwd=work)
 if subprocess.run(['git','diff','--cached','--quiet'],cwd=work).returncode:
  run('git','commit','-m','Publish book from '+sha[:12],cwd=work)
 run('git','-c','http.version=HTTP/1.1','-c','http.postBuffer=524288000','push','origin','HEAD:main',cwd=work)
if __name__=='__main__':main()
