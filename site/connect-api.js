import { SUPABASE_URL, PUBLISHABLE_KEY } from './signup-api.js';

export function hospitalCode(value) {
  const code = (value || '').trim().toLowerCase();
  if (!/^[a-z0-9][a-z0-9-]{0,47}$/.test(code)) throw new Error('병원코드를 확인해 주세요.');
  return code;
}

export function internalWebUrl(value) {
  const url = new URL(value);
  const parts = url.hostname.split('.');
  const bytes = parts.map(Number);
  const privateIp = parts.length === 4 && parts.every((p, i) => /^(0|[1-9][0-9]{0,2})$/.test(p) && bytes[i] <= 255) &&
    (bytes[0] === 10 || (bytes[0] === 172 && bytes[1] >= 16 && bytes[1] <= 31) || (bytes[0] === 192 && bytes[1] === 168));
  if (!privateIp || !['http:', 'https:'].includes(url.protocol) || url.username || url.password ||
      url.pathname !== '/web/' || url.search || url.hash) throw new Error('병원 서버 주소를 확인할 수 없습니다.');
  return url.href;
}

export async function resolveHospital(code, { fetchImpl = fetch } = {}) {
  const response = await fetchImpl(`${SUPABASE_URL}/rest/v1/rpc/resolve_hospital_server`, {
    method: 'POST',
    headers: { apikey: PUBLISHABLE_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify({ p_hospital_code: hospitalCode(code) }),
    signal: AbortSignal.timeout(12000), cache: 'no-store', credentials: 'omit',
  });
  if (!response.ok) throw new Error('접속 주소를 조회하지 못했습니다. 잠시 후 다시 시도해 주세요.');
  const data = await response.json();
  if (!data?.web_url) throw new Error('등록된 서버 주소가 없습니다. 병원코드와 서버 프로그램을 확인해 주세요.');
  return { webUrl: internalWebUrl(data.web_url), updatedAt: data.updated_at };
}
