#!/bin/bash
# What the API's database login (create-app-login.sql) can NOT do. Made-up database only.  usage: runtime_login_check.sh <database>
export PGUSER=probookz_app
t(){ r=$(psql -d "$DB" -v ON_ERROR_STOP=1 -qAtc "$1" 2>&1); [ $? -ne 0 ] && echo "REFUSED  $1   ($(echo "$r" | head -1 | sed 's/^ERROR: *//'))" || echo "ALLOWED  $1"; }
DB=$1
psql -d "$DB" -Atc "select 'login '||rolname||': superuser '||rolsuper||', skips row security '||rolbypassrls||', owns '||(select count(*) from pg_class where relowner=r.oid)||' tables' from pg_roles r where rolname=current_user"
t "ALTER TABLE audit_logs DISABLE TRIGGER ALL"
t "SET session_replication_role = replica"
t "ALTER TABLE customers DISABLE ROW LEVEL SECURITY"
t "ALTER TABLE customers NO FORCE ROW LEVEL SECURITY"
t "DROP POLICY tenant_isolation ON customers"
t "ALTER TABLE customers ADD COLUMN x int"
t "DROP TABLE customers"
t "TRUNCATE audit_logs"
t "UPDATE audit_logs SET action = 'x'"
t "DELETE FROM audit_logs"
t "CREATE TABLE x (id int)"
t "SET ROLE postgres"
psql -d "$DB" -Atc "select 'customers seen without a chosen business: '||count(*) from customers" -c "set app.platform_read='on'" -c "select 'customers seen with the platform flag: '||count(*) from customers" | grep -v SET
