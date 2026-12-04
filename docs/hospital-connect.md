# 병원 내부 서버 주소 안내

사용자 접속 주소: https://josh-yun.github.io/endoumi-download/connect/?hospital=hopyeong

로그인 없이 최신 내부 주소를 조회하고 기존 엔도우미 `/web/`으로 이동한다. 병원 서버의 기존 연결 코드/비밀번호 인증을 생략하거나 전달하지 않는다. 클라우드에는 서버 연결 정보만 저장한다.

## 배포된 Supabase 계약

프로젝트: `amqhxnpfyqywwvnxfgqu`

초기 병원코드: `hopyeong`, 초기 주소: `http://192.168.0.44:8080/web/`.

DB 원본: `endoscopy-workstation/supabase/migrations/202612040001_hospital_server_directory.sql`.

### 공개 주소 조회

`POST https://amqhxnpfyqywwvnxfgqu.supabase.co/rest/v1/rpc/resolve_hospital_server`

헤더: `apikey: <기존 공개 publishable key>`, `Content-Type: application/json`.
로그인 JWT 불필요. 본문:

```json
{"p_hospital_code":"hopyeong"}
```

성공 응답:

```json
{"web_url":"http://192.168.0.44:8080/web/","updated_at":"2026-12-04T00:00:00Z"}
```

미등록·차단·사용 만료된 병원은 `null`. 공개 테이블 목록 조회 및 직접 읽기/변경은 금지하며, 정확한 병원코드로만 RPC 조회한다. 최신 주소는 등록된 주소를 뜻하며 실제 서버가 응답한다는 보장은 아니다.

### 서버 프로그램이 구현할 주소 등록

`POST https://amqhxnpfyqywwvnxfgqu.supabase.co/rest/v1/rpc/register_hospital_server`

헤더: `apikey: <기존 공개 publishable key>`, `Authorization: Bearer <서버 PC에 로그인한 병원 계정의 access_token>`, `Content-Type: application/json`.

```json
{
  "p_hospital_code":"hopyeong",
  "p_server_id":"영속적인 서버 UUID",
  "p_lan_ip":"192.168.0.44",
  "p_port":8080,
  "p_scheme":"http"
}
```

실제 호출에는 유효한 UUID 사용. 승인된 동일 병원 회원만 등록 가능하며, 병원코드·병원 ID 매핑을 직접 만들거나 바꿀 수 없다. 회원/병원 비활성 또는 병원 만료 시 거부한다. 성공 응답은 `{"registered":true,"updated_at":"..."}`. RFC1918 IPv4 단일 호스트, 포트 1~65535, http/https만 허용한다. UUID는 주소 안내용 메타데이터이며 로컬 서버의 신원을 인증하는 증명은 아니다. 같은 병원의 승인된 계정은 주소를 갱신할 수 있다.

서버 시작·내부 IP 변경 시 등록하고, 실행 중에는 예를 들어 5분 간격으로 갱신한다. JWT 갱신은 기존 로그인 세션을 사용한다. Supabase 오류 시 로컬 서버 실행을 중단하지 말고 지연 재시도한다. 루프백·VPN·가상 어댑터 대신 병원 LAN에서 접근 가능한 주소를 선택한다. service_role 키를 프로그램에 넣지 않는다.

이번 작업은 다운로드 사이트와 Supabase만 변경했다. 서버·클라이언트 프로그램의 자동 등록 구현은 다른 세션에서 해야 한다. 초기 수동 주소에는 만료 제한을 적용하지 않았다. `updated_at`은 등록 시각이며 온라인 상태가 아니다.

## 브라우저 동작

페이지는 Supabase에만 fetch하고, 내부 IP에는 최상위 페이지 이동을 수행한다. 내부 서버에 대한 CORS 검사나 환자 데이터 호출을 추가하지 않는다. 자동 이동이 차단되면 같은 주소의 수동 열기 링크를 제공한다. HTTP 사용 또는 로컬 네트워크 정책으로 브라우저가 이동을 차단할 수 있으므로 병원 실제 브라우저에서 확인해야 한다.

내부 주소로 이동한 후에는 즐겨찾기를 새로 만들지 말고 위 고정 GitHub Pages 주소를 계속 사용한다. 열려 있는 엔도우미 웹 화면의 IP 변경 후 자동 복구는 별도의 프로그램 작업이다.
