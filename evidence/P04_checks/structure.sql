-- every column, constraint, index, trigger, policy and row security flag of the database, one per line
select x from (
 select 'column '||table_name||'|'||column_name||'|'||data_type||'|'||is_nullable||'|'||coalesce(column_default,'')||'|'||coalesce(numeric_precision::text,'')||'|'||coalesce(numeric_scale::text,'') x from information_schema.columns where table_schema='public'
 union all select 'constraint '||conrelid::regclass||'|'||conname||'|'||pg_get_constraintdef(oid) from pg_constraint where connamespace='public'::regnamespace
 union all select 'index '||indexdef from pg_indexes where schemaname='public'
 union all select 'trigger '||pg_get_triggerdef(oid) from pg_trigger where not tgisinternal
 union all select 'function '||proname||'|'||md5(prosrc) from pg_proc where pronamespace='public'::regnamespace
 union all select 'policy '||tablename||'|'||policyname||'|'||cmd||'|'||coalesce(qual,'')||'|'||coalesce(with_check,'') from pg_policies where schemaname='public'
 union all select 'rowsecurity '||relname||'|'||relrowsecurity||'|'||relforcerowsecurity from pg_class where relnamespace='public'::regnamespace and relkind='r') s order by 1;
