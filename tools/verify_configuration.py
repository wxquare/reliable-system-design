#!/usr/bin/env python3
"""Extract chapter 15 SQL and verify it on an explicitly designated local MySQL.

No business SQL is copied here: DDL and management routines come from Markdown.
The harness supplies fixture rows, calls, fault injection and assertions only.
"""
import argparse
import concurrent.futures
import importlib.util
import json
import re
import subprocess
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / 'src/01-foundations/08-configuration-and-access.md'
SPEC = importlib.util.spec_from_file_location('rsd_checker', ROOT / 'tools/check_book.py')
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)
NAMES = ('ddl', 'bootstrap', 'save', 'publish', 'member', 'authorize', 'agent-ddl')


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def extract(text):
    found = {}
    json_count = 0

    def pairs(items):
        obj = {}
        for key, value in items:
            require(key not in obj, 'duplicate JSON key: ' + key)
            obj[key] = value
        return obj

    def invalid_constant(value):
        raise ValueError('nonstandard JSON constant: ' + value)

    for kind, lang, content, line, closed in CHECKER.markdown_blocks(text):
        if kind != 'fence':
            continue
        require(closed, f'unclosed fence at {line}')
        if lang == 'json':
            json.loads(content, object_pairs_hook=pairs, parse_constant=invalid_constant)
            json_count += 1
        if lang != 'sql':
            continue
        markers = re.findall(r'^-- rsd-config: ([\w-]+)$', content, re.M)
        for name in markers:
            require(name not in found, 'duplicate SQL example: ' + name)
            found[name] = content
    require(set(found) == set(NAMES), 'missing or unknown SQL examples')
    require(len(re.findall(r'CREATE TABLE ', found['ddl'])) == 7, 'expected seven generic tables')
    require(len(re.findall(r'CREATE TABLE ', found['agent-ddl'])) == 2, 'expected two execution tables')
    agent_heading = re.search(r'^## 8\.\d+ 多团队 Agent 的配置与权限设计\s*$', text, re.M)
    require(agent_heading is not None, 'missing Agent section boundary')
    generic = text[:agent_heading.start()]
    total = CHECKER.count_core_chinese_chars(text)
    generic_count = CHECKER.count_core_chinese_chars(generic)
    require(25000 <= total <= 32000, f'core character count out of range: {total}')
    require(0.28 <= generic_count / total <= 0.32, 'generic/case ratio must be approximately 3:7')
    require('auth_epoch' not in text, 'obsolete authorization epoch')
    print(json.dumps({'core_chinese': total, 'generic_chinese': generic_count,
                      'case_governance_chinese': total - generic_count,
                      'generic_ratio': round(generic_count / total, 4),
                      'json_blocks': json_count, 'sql_blocks': len(found)}, ensure_ascii=False))
    return found


def agent_mapping(sql):
    for old, new in [('cfg_scope', 'team'), ('cfg_member', 'team_member'), ('scope_id', 'team_id')]:
        sql = re.sub(r'\b' + old + r'\b', new, sql)
    return sql


def integrate(args, blocks):
    require(args.mysql_bin and args.socket, '--integration requires --mysql-bin and --socket')
    require(Path(args.socket).is_absolute(), 'use an explicit absolute local socket path')
    command = [args.mysql_bin, '--no-defaults', '--default-character-set=utf8mb4',
               '--protocol=SOCKET', '--socket=' + args.socket,
               '--user=' + args.user, '--batch', '--skip-column-names']
    databases = ['rsd_cfg_' + uuid.uuid4().hex[:12], 'rsd_agent_' + uuid.uuid4().hex[:12]]
    passed = []

    def sql(statement, db=None, error=None):
        result = subprocess.run(command + ([db] if db else []), input=statement,
                                text=True, capture_output=True, timeout=30)
        if error:
            require(result.returncode != 0 and error in result.stderr,
                    f'expected {error}: {result.stdout} {result.stderr}')
        else:
            require(result.returncode == 0, result.stderr)
        return result.stdout.strip()

    def check(name, query, expected, db=None):
        actual = sql(query, db or databases[0])
        require(actual == str(expected), f'{name}: expected {expected}, got {actual}')
        passed.append(name)

    def save(op, expected, content=1, digest=None, actor=2008):
        digest = digest or f'save:{op}:{expected}:{content}'
        return (f"CALL cfg_save(1001,{actor},10,{expected},'{op}',SHA2('{digest}',256),"
                f"1,JSON_OBJECT('limit',{content}));")

    def publish(op, expected, revision):
        return (f"CALL cfg_publish(1001,2008,10,{revision},{expected},'{op}',"
                f"SHA2('{op}:{expected}:{revision}',256));")

    def member(op, actor, target, role='admin', status='active'):
        return (f"CALL cfg_set_member(1001,{actor},{target},'{role}','{status}','{op}',"
                f"SHA2('{op}:{target}:{role}:{status}',256));")

    try:
        print('MySQL ' + sql('SELECT VERSION();'))
        for db in databases:
            sql(f'CREATE DATABASE `{db}` CHARACTER SET utf8mb4 COLLATE utf8mb4_bin;')
        db = databases[0]
        sql(blocks['ddl'], db)
        sql(blocks['bootstrap'], db)
        check('atomic bootstrap', 'SELECT COUNT(*) FROM cfg_scope s JOIN cfg_member m '
              'USING(scope_id) JOIN cfg_operation o USING(scope_id) '
              "WHERE s.scope_id=1001 AND m.role='admin' AND o.action='scope.create';", 1)
        sql(blocks['bootstrap'], db, error='Duplicate entry')
        check('bootstrap retry preserves administrator', 'SELECT COUNT(*) FROM cfg_member;', 1)
        fault = blocks['bootstrap'].replace('1001', '1009').replace("'admin','active'", "'invalid','active'")
        sql(fault, db, error='Check constraint')
        check('bootstrap failure rolls back scope', 'SELECT COUNT(*) FROM cfg_scope WHERE scope_id=1009;', 0)
        for name in ['save', 'publish', 'member', 'authorize']:
            sql(blocks[name], db)
        sql("INSERT INTO cfg_object(scope_id,object_id,name,environment) VALUES(1001,10,'main','prod');", db)
        sql(save('first', 0), db)
        sql(save('first', 0), db)
        check('same operation has one version', 'SELECT COUNT(*) FROM cfg_version;', 1)
        sql(save('first', 0, 9), db, error='OPERATION_CONFLICT')
        sql(save('stale', 0), db, error='REVISION_CONFLICT')
        check('failed changes leave no receipt', "SELECT COUNT(*) FROM cfg_operation WHERE operation_id='stale';", 0)
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda op: subprocess.run(command + [db], input=save(op, 1, 2),
                         text=True, capture_output=True, timeout=30), ['race-a', 'race-b']))
        require(sum(r.returncode == 0 for r in results) == 1, 'exactly one concurrent save must commit')
        require(any('REVISION_CONFLICT' in r.stderr for r in results), 'loser must report conflict')
        check('concurrent save creates one new revision', 'SELECT latest_revision FROM cfg_object;', 2)
        sql(publish('pub-1', 0, 2), db)
        sql(publish('pub-1', 0, 2), db)
        sql(publish('rollback', 1, 1), db)
        check('rollback advances generation', 'SELECT active_generation FROM cfg_object;', 2)
        check('rollback selects historical content', 'SELECT revision FROM cfg_release WHERE generation=2;', 1)
        sql(publish('stale-pub', 0, 1), db, error='GENERATION_CONFLICT')
        sql(publish('missing-version', 2, 999), db, error='VERSION_NOT_FOUND')
        sql("INSERT INTO cfg_scope(scope_id,name,created_by) VALUES(1002,'other',2008);"
            "INSERT INTO cfg_member VALUES(1002,2008,'admin','active');", db)
        sql('UPDATE cfg_object SET active_generation=999 WHERE scope_id=1001 AND object_id=10;', db,
            error='foreign key constraint fails')
        sql("INSERT INTO cfg_version VALUES(1002,10,1,1,JSON_OBJECT(),2008,NOW(6));", db,
            error='foreign key constraint fails')
        sql("INSERT INTO resource_grant(scope_id,user_id,resource_type,resource_key,action,granted_by) "
            "VALUES(1001,9999,'service','orders','logs.read',2008);", db, error='foreign key constraint fails')
        passed.append('composite foreign keys reject invalid scope/member/release')
        sql(member('viewer', 2008, 2010, 'viewer'), db)
        sql(save('viewer-edit', 2, actor=2010), db, error='EDIT_DENIED')
        sql("CALL cfg_publish(1001,2010,10,1,2,'viewer-pub',SHA2('x',256));", db, error='PUBLISH_DENIED')
        sql(member('second-admin', 2008, 2009), db)
        sql("INSERT INTO resource_grant(scope_id,user_id,resource_type,resource_key,action,granted_by) "
            "VALUES(1001,2010,'service','orders','logs.read',2008);", db)
        check('exact resource grant allows', "CALL cfg_check_grant(1001,2010,'service','orders','logs.read');",
              'allowed_at_check')
        sql("CALL cfg_check_grant(1001,2010,'service','payments','logs.read');", db, error='ACCESS_DENIED')
        sql("CALL cfg_check_grant(1001,2010,'service','orders','logs.write');", db, error='ACCESS_DENIED')
        sql("UPDATE resource_grant SET expires_at=UTC_TIMESTAMP(6)-INTERVAL 1 SECOND;", db)
        sql("CALL cfg_check_grant(1001,2010,'service','orders','logs.read');", db, error='ACCESS_DENIED')
        sql("UPDATE resource_grant SET expires_at=NULL;", db)
        sql(member('disable', 2008, 2010, 'viewer', 'disabled'), db)
        sql("CALL cfg_check_grant(1001,2010,'service','orders','logs.read');", db, error='ACCESS_DENIED')
        passed.append('wrong resource/action, expiry and disabled member deny')
        check('disabled member grants removed', 'SELECT COUNT(*) FROM resource_grant WHERE user_id=2010;', 0)
        sql(member('rejoin', 2008, 2010, 'viewer'), db)
        check('rejoin does not restore grants', 'SELECT COUNT(*) FROM resource_grant WHERE user_id=2010;', 0)
        # Test a real overlapping lock, followed by two independent self-removal requests.
        holder = subprocess.Popen(command + ['--unbuffered', db], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, text=True)
        holder.stdin.write('START TRANSACTION; SELECT scope_id FROM cfg_scope WHERE scope_id=1001 '
                           'FOR UPDATE; SELECT SLEEP(1); COMMIT;\n')
        holder.stdin.flush()
        require(holder.stdout.readline().strip() == '1001', 'scope guard must be acquired before contenders')
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(subprocess.run, command + [db],
                       input=member('leave-' + str(user), user, user, 'viewer', 'disabled'),
                       text=True, capture_output=True, timeout=30) for user in [2008, 2009]]
            results = [future.result() for future in futures]
        holder.stdin.close()
        holder.wait(timeout=10)
        require(holder.returncode == 0, holder.stderr.read())
        require(sum(r.returncode == 0 for r in results) == 1, 'only one administrator may leave')
        require(any('LAST_ADMIN' in r.stderr for r in results), 'last administrator must be protected')
        check('concurrent administrator exits preserve one',
              "SELECT COUNT(*) FROM cfg_member WHERE scope_id=1001 AND role='admin' AND status='active';", 1)
        check('failed administrator exit rolls back receipt',
              "SELECT COUNT(*) FROM cfg_operation WHERE operation_id LIKE 'leave-%';", 1)
        remaining = sql("SELECT user_id FROM cfg_member WHERE scope_id=1001 AND role='admin' AND status='active';", db)
        sql('UPDATE cfg_scope SET status=\'disabled\' WHERE scope_id=1001;', db)
        sql(save('scope-disabled', 2, actor=int(remaining)), db, error='SCOPE_DENIED')
        passed.append('disabled scope blocks writes')
        agent_db = databases[1]
        sql(agent_mapping(blocks['ddl']), agent_db)
        sql(agent_mapping(blocks['bootstrap']), agent_db)
        for name in ['save', 'publish', 'member', 'authorize']:
            sql(agent_mapping(blocks[name]), agent_db)
        sql(blocks['agent-ddl'], agent_db)
        sql('INSERT INTO cfg_object(team_id,object_id,name,environment) VALUES(1001,10,\'agent\',\'prod\');'
            'INSERT INTO cfg_version VALUES(1001,10,1,1,JSON_OBJECT(),2008,NOW(6));'
            'INSERT INTO cfg_release VALUES(1001,10,1,1,2008,NOW(6));', agent_db)
        task = ('INSERT INTO agent_task(team_id,task_id,object_id,generation,initiator_id,request_digest,'
                "snapshot,approved_scope,delivery) VALUES({team},701,10,1,2008,SHA2('x',256),"
                'JSON_OBJECT(),JSON_OBJECT(),JSON_OBJECT());')
        sql(task.format(team=1001), agent_db)
        sql("INSERT INTO team(team_id,name,created_by) VALUES(1002,'other',2008);"
            "INSERT INTO team_member VALUES(1002,2008,'admin','active');", agent_db)
        sql(task.format(team=1002), agent_db, error='foreign key constraint fails')
        sql("INSERT INTO agent_call(team_id,task_id,call_id,agent_id,resource_key,action,arguments_digest,"
            "execution_generation,evidence) VALUES(1001,701,'c1','reader','orders','logs.read',"
            "SHA2('x',256),1,JSON_OBJECT());", agent_db)
        sql("INSERT INTO agent_call(team_id,task_id,call_id,agent_id,resource_key,action,arguments_digest,"
            "execution_generation,evidence) VALUES(1002,701,'c1','reader','orders','logs.read',"
            "SHA2('x',256),1,JSON_OBJECT());", agent_db, error='foreign key constraint fails')
        passed.append('Agent task and call cannot cross team foreign keys')
        print(json.dumps({'integration': 'passed', 'checks': passed, 'count': len(passed)}, ensure_ascii=False))
    finally:
        for db in databases:
            sql(f'DROP DATABASE IF EXISTS `{db}`;')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--integration', action='store_true')
    parser.add_argument('--mysql-bin')
    parser.add_argument('--socket')
    parser.add_argument('--user', default='root')
    args = parser.parse_args()
    blocks = extract(CHAPTER.read_text())
    if args.integration:
        integrate(args, blocks)


if __name__ == '__main__':
    main()
