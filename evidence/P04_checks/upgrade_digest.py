"""A digest of every table with the columns it had before P04. usage: upgrade_digest.py <database> [columns file to write or read]"""
import json,subprocess,sys,os
DB,F=sys.argv[1:3]
q=lambda s:subprocess.run(["psql","-U","pbadmin",DB,"-Atc",s],check=True,capture_output=True,text=True).stdout.strip()
if not os.path.exists(F):
    cols={}
    for l in q("select table_name||' '||column_name from information_schema.columns where table_schema='public' and table_name in (select tablename from pg_tables where schemaname='public') and table_name<>'__EFMigrationsHistory' order by 1,ordinal_position").split("\n"): t,c=l.split(" "); cols.setdefault(t,[]).append(c)
    json.dump(dict(cols=cols,sum={}),open(F,"w"))
d=json.load(open(F)); now={t:q(f"select count(*)||' '||coalesce(md5(string_agg(x,'|' order by x)),'') from (select md5(row({','.join(map(chr(34).__add__,[y+chr(34) for y in c]))})::text) x from {t}) s") for t,c in d["cols"].items()}
if d["sum"]: bad=[t for t in now if now[t]!=d["sum"][t]]; print(f"  {len(now)-len(bad)} of {len(now)} P03 tables: all rows and P03 columns unchanged; changed: {bad}; tables now",q("select count(*) from pg_tables where schemaname='public'"))
else: d["sum"]=now; json.dump(d,open(F,"w"))
