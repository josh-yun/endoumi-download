import test from 'node:test';
import assert from 'node:assert/strict';
import { hospitalCode, internalWebUrl, resolveHospital } from '../site/connect-api.js';

test('normalizes a hospital code without accepting URL fragments or arbitrary queries', () => {
  assert.equal(hospitalCode(' HOPYEONG '), 'hopyeong');
  for (const value of ['', '../hopyeong', 'a&hospital=b', 'a'.repeat(49)]) assert.throws(() => hospitalCode(value));
});
test('only allows private IPv4 web entry points, with no embedded credentials or payloads', () => {
  for (const ip of ['10.1.2.3','172.16.0.1','172.31.255.254','192.168.0.44']) assert.equal(internalWebUrl(`http://${ip}:8080/web/`), `http://${ip}:8080/web/`);
  for (const url of ['https://evil.example/web/','javascript:alert(1)','http://127.0.0.1/web/','http://169.254.1.1/web/','http://172.32.1.1/web/','http://user:pass@192.168.0.44/web/','http://192.168.0.44/web/?token=x','http://192.168.0.44/web/#x','http://192.168.0.44/admin/']) assert.throws(() => internalWebUrl(url));
});
test('lookup uses public RPC without a user session and returns the validated local entry point', async () => {
  const result = await resolveHospital('hopyeong', { fetchImpl: async (url, options) => {
    assert.equal(new URL(url).pathname, '/rest/v1/rpc/resolve_hospital_server');
    assert.deepEqual(JSON.parse(options.body), { p_hospital_code:'hopyeong' });
    assert.equal(options.credentials,'omit');
    assert.equal(options.cache,'no-store');
    assert.equal(options.headers.Authorization, undefined);
    return Response.json({ web_url:'http://192.168.0.44:8080/web/',updated_at:'2026-12-04T00:00:00Z' });
  }});
  assert.equal(result.webUrl,'http://192.168.0.44:8080/web/');
});
test('missing hospital, API failure and malicious returned URL never produce a redirect target', async () => {
  for (const response of [Response.json(null), Response.json({}, {status:500}), Response.json({web_url:'https://evil.example/web/'})]) {
    await assert.rejects(resolveHospital('hopyeong',{fetchImpl:async()=>response}));
  }
});
test('deployed public lookup returns the hopyeong seed address and denies anonymous writes', {skip: !process.env.LIVE_DIRECTORY_TEST}, async () => {
  const result = await resolveHospital('hopyeong');
  assert.equal(result.webUrl, 'http://192.168.0.44:8080/web/');
  const {SUPABASE_URL,PUBLISHABLE_KEY} = await import('../site/signup-api.js');
  const headers = {apikey:PUBLISHABLE_KEY,'Content-Type':'application/json'};
  const update = await fetch(`${SUPABASE_URL}/rest/v1/rpc/register_hospital_server`, {method:'POST',headers,body:JSON.stringify({p_hospital_code:'hopyeong',p_server_id:'00000000-0000-0000-0000-000000000001',p_lan_ip:'192.168.0.45'})});
  assert.equal(update.ok,false);
  const table = await fetch(`${SUPABASE_URL}/rest/v1/hospital_server_directory?select=*`, {headers});
  assert.equal(table.ok,false);
  await assert.rejects(resolveHospital('does-not-exist'));
});
