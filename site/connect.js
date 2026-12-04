import { hospitalCode, resolveHospital } from './connect-api.js';

const form = document.querySelector('#connect-form');
const input = document.querySelector('#hospital-code');
const status = document.querySelector('#connect-status');
const open = document.querySelector('#open-server');
const submit = document.querySelector('#connect-submit');
let busy = false;
let redirect;

async function connect(code) {
  if (busy) return;
  busy = true;
  clearTimeout(redirect);
  open.hidden = true;
  open.removeAttribute('href');
  submit.disabled = true;
  status.dataset.state = 'loading';
  status.textContent = '병원 서버 주소를 확인하고 있습니다.';
  try {
    const normalized = hospitalCode(code);
    input.value = normalized;
    history.replaceState(null, '', `${location.pathname}?hospital=${encodeURIComponent(normalized)}`);
    const { webUrl } = await resolveHospital(normalized);
    status.textContent = '병원 시스템으로 이동합니다. 이동하지 않으면 아래 버튼을 눌러 주세요. 접속 후 기존 엔도우미 비밀번호를 입력하세요.';
    open.href = webUrl;
    open.hidden = false;
    redirect = setTimeout(() => location.replace(webUrl), 1000);
  } catch (error) {
    status.dataset.state = 'error';
    status.textContent = error.message === 'Failed to fetch'
      ? '인터넷 연결을 확인하고 다시 시도해 주세요.' : error.message;
  } finally {
    busy = false;
    submit.disabled = false;
  }
}
form.addEventListener('submit', (event) => { event.preventDefault(); connect(input.value); });
const initial = new URLSearchParams(location.search).get('hospital');
if (initial) connect(initial);
