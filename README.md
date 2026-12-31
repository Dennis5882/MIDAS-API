# MIDAS-API

**MIDAS NX Open API**(MIDAS Gen NX · Civil NX) 공식 온라인 매뉴얼을 **빠짐없이, 원문에 충실하게,
개발자와 AI가 읽기 좋게** 옮긴 참조본입니다.

**웹 페이지:** <https://dennis5882.github.io/MIDAS-API/> — 소개(한국어·English·繁體中文·简体中文)와 엔드포인트 검색

> **이 저장소는 공식 문서가 아닙니다.** 정본은
> [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937-MIDAS-API-Online-Manual)이며,
> 원문의 권리는 원 저작자(MIDASIT)에 있습니다. 내용이 다르면 공식 매뉴얼이 우선합니다.

---

## 범위

| 맡는 것 | 맡지 않는 것 |
| --- | --- |
| 공식 온라인 매뉴얼에 공개된 내용 | 공식 매뉴얼에 없는 내용 |
| 원문 충실성 — 원문과 다르게 적은 곳은 그 자리에 ⚠️와 근거 | 실제 API 동작의 보증 |
| 공식 글 번호(article id)로 출처 추적 | 코드 라이브러리 제공 |
| 원문 안의 누락·오탈자·자기모순 표시 | |

## 현재 상태 (2026-12-02 기준)

| 항목 | 상태 |
| --- | --- |
| 공식 JSON Manual | 공식 글 874건(en-us 800 + ko 전용 74), 참조 챕터 33개 |
| 공식 목차의 경로 281개 (`db` 234 · `ope` 19 · `doc` 11 · `post` 10 · `view` 7) | 모두 해당 섹션 있음 (표기가 목차와 다른 9건 포함) |
| 교량 설계·평가 하위 목차 | 6개 목차의 고유 URI 181개를 504~508장에 반영 |
| 설계·평가 챕터 | STEEL KDS 41 30:2022 · RC KDS 41 20:2022 · SRC AIK-SRC2K · 교량 설계·평가 504~508장 |
| 결과 표시 모드 (`view/RESULTGRAPHIC`) | [302장](./docs/manual/302_VIEW_ResultGraphic.md)에 개별 글 33건 (수화열 결과 모드 5건 포함) |
| Plug-in 문서 | 85건 중 63건 작성 ([목록](./docs/plugin/INDEX.md)) |
| 교량 설계·평가 (2026-12-03 공식 목차 갱신) | [RC AASHTO-LRFD24/20 102건](./docs/manual/504_Design_RC_AASHTO_LRFD.md) · [PSC AASHTO-LRFD24 설계 42건](./docs/manual/505_Design_PSC_AASHTO_LRFD24.md) · [PSC AASHTO-LRFR19 평가 34건](./docs/manual/506_Rating_PSC_AASHTO_LRFR19.md) · [RC KDS 24 14 21:2021 설계 19건](./docs/manual/507_Design_RC_KDS241421.md) · [PSC KDS 24 14 21:2021 설계 37건](./docs/manual/508_Design_PSC_KDS241421.md) |
| 필드 단위 완전성 | 문서화된 공식 글 852건의 요청 Key 13,614개에서 누락 0건 |
| 글별 스펙 대조 | 기본값·Value 타입·필수·Response HEAD 29,792개 비교. 실제 차이 0건, 등록 보류 91건, 모호 1,006건 |
| AI 검색용 색인 | `docs/index/`의 엔드포인트 583개, 문서화 583개, 청크 2,583개. 최신 검색 시험은 [llms.txt](./llms.txt) 참고 |

## 문서 읽는 법

- [docs/manual/INDEX.md](./docs/manual/INDEX.md)가 전체 목차입니다. 파일 번호는 API 영역 코드입니다(`001` DOC · `1xx` DB · `2xx` OPE · `3xx` VIEW · `4xx` POST · `5xx` 설계·평가). 2026-12-17 이전의 2자리 파일명은 [chapter_renames.json](./docs/manual/chapter_renames.json), 옮긴 섹션은 [section_moves.json](./docs/manual/section_moves.json)에서 찾을 수 있습니다.
- **파라미터 설명**은 원문 언어 그대로 옮깁니다. 기존 표도 공식 Specifications 행과 짝이 확인된 설명을 복원했습니다. 보류 사유는 [description_holds.json](./scripts/manual_sync/description_holds.json)에서 확인할 수 있습니다. 108·109·503장의 별도 표에는 기존 번역이 남아 있습니다.
- **⚠️ 표시**는 원문의 오탈자·모순, 또는 원문과 다르게 적은 이유입니다.
- **`ᴶ⁾` 표시**는 MIDAS Civil NX JP 버전 전용입니다. 목록은 [jp_only.json](./docs/manual/jp_only.json)에 있습니다.
- **midas Civil Designer**(별도 제품)의 API 매뉴얼은 [docs/civil-designer/INDEX.md](./docs/civil-designer/INDEX.md)에 따로 있습니다. 간체 중국어 원문에 제공자가 확인한 정정을 반영했습니다.
- **예제의 출처:** JSON 예제는 원문을 옮긴 것이며 일부는 발췌·재구성했습니다. 매뉴얼 챕터의 **Python 예제는 원문에 없는 것으로, 원문 스키마를 바탕으로 이 저장소에서 작성**했습니다.

---

## 빠른 시작 (Python)

아래 함수는 공식 [Python 예제](https://support.midasuser.com/hc/en-us/articles/30230181806361-Example-Python)의 것입니다.

```python
import requests

# function for MIDAS Open API
def MidasAPI(method, command, body=None):
    base_url = "base_url_here"
    mapi_key = "your_api_key_here"

    url = base_url + command
    headers = {
        "Content-Type": "application/json",
        "MAPI-Key": mapi_key
    }

    if method == "POST":
        response = requests.post(url=url, headers=headers, json=body)
    elif method == "PUT":
        response = requests.put(url=url, headers=headers, json=body)
    elif method == "GET":
        response = requests.get(url=url, headers=headers)
    elif method == "DELETE":
        response = requests.delete(url=url, headers=headers)

    print(method, command, response.status_code)
    return response.json()
```

절점 생성 요청은 공식 [Node](https://support.midasuser.com/hc/en-us/articles/35806845654169) 글의 예제입니다.

```python
node_json = {
    "Assign": {
        "1": {"X": -1, "Y": -1, "Z": -1},
        "2": {"X": -2, "Y": -2, "Z": -2},
        "3": {"X": -3, "Y": -3, "Z": -3}
    }
}
MidasAPI("POST", "/db/node", node_json)
```

| 항목 | 값 |
| --- | --- |
| Base URL | `https://moa-engineers.midasit.com:443/gen` (Gen NX) · `/civil` (Civil NX) |
| 인증 헤더 | `MAPI-Key: <제품에서 발급받은 키>` |
| 자세한 설정 | [docs/AUTHENTICATION.md](./docs/AUTHENTICATION.md) |

`MAPI-Key`는 `.env`로 분리해 관리하고 저장소에 커밋하지 마세요.

---

## AI·RAG용 데이터

AI 에이전트는 루트의 [llms.txt](./llms.txt)부터 읽으면 됩니다. 찾는 순서, 인용해도 되는 출처, 챕터별 URI 지도가 한 파일에 있습니다 (`build_index.py`가 자동 생성). 이 저장소를 고치는 코딩 에이전트(Codex 등)는 [AGENTS.md](./AGENTS.md)를 읽습니다.

`docs/index/`의 URI 색인과 청크는 `build_index.py`로 생성합니다. `validate_manual.py`는 위 색인 수치를 생성 결과와 비교합니다. 평가 질문은 재현을 위해 파일에 고정해 둡니다.

| 파일 | 내용 |
| --- | --- |
| `endpoints.json` | `schema_version: 2`. URI별 메서드·Key는 `current`와 `unlinked`를 합산하고 `legacy_methods`·`legacy_keys`에 이전 글 전용 값을 기록합니다. 글별 상태·판별 값·메서드·Key·공식 URL·문서 위치 및 청크 ID, URI별 JP 전용 여부와 문서화 여부를 확인할 수 있습니다. |
| `chunks.jsonl` | 엔드포인트 섹션 단위 청크(목표 약 3,500자). 큰 JSON 블록은 객체 항목이나 배열 원소 경계에서 나누고 `(일부: N/M)`으로 표시합니다. 각 청크에 파일, 제목 경로, 엔드포인트, 공식 글 출처(`articles`), 콘텐츠 출처 유형(`source`)을 기록합니다. 출처 후보는 `candidate_articles`에 표시합니다. |
| `eval_questions.json` | 공식 영문 제목과 설명을 바탕으로 만든 고정 질문 250개 |
| `eval_tasks_ko.json` | 공식 글에서 정답을 확인한 한국어 실무 질문 50개 |

청크의 `source` 값으로 무엇을 근거로 삼을지 고르세요. 출처 유형별 최신 청크 수는 [llms.txt](./llms.txt)에 있습니다.

| `source` | 내용 |
| --- | --- |
| `om` | 공식 글을 정리한 본문. 파라미터 설명은 공식 원문을 따르며, 보존한 번역이나 ⚠️ 주석을 포함할 수 있음 |
| `om-verbatim` | "OM 원문 추가 필드" 블록. 공식 표를 그대로 옮긴 것 |
| `repo-example` | 이 저장소가 작성한 Python 예제·워크플로. **공식 내용이 아니므로 근거로 인용하지 말 것** |

검색 시험은 `python -X utf8 scripts/manual_sync/eval_retrieval.py`로 다시 잴 수 있습니다. 아래 수치는 2026-12-02 색인(2026-11-30 공식 개정 반영)의 측정 결과입니다.

| 질문 | 건수 | hit@1 / @5 / @10 | 정확 출처 hit@1 / @5 / @10 | 오인용률@1 | URI lookup 정답 |
| --- | ---: | --- | --- | ---: | ---: |
| 엔드포인트 (`endpoint`) | 100 | 72% / 92% / 96% | 71% / 91% / 95% | 해당 없음 | 73/100 (73.0%) |
| Key (`key`) | 150 | 54% / 73.3% / 81.3% | 54% / 72.7% / 78.7% | 16.0% | 91/147 (61.9%) |
| (참고) 한국어 실무 (`task_ko`) | 50 | 22% / 36% / 44% | 22% / 36% / 44% | 해당 없음 | 43/49 (87.8%) |

- 글별로 출처를 부여한 뒤 기존 hit@k가 내려갔고, 정확 출처 hit@5는 엔드포인트 67%→91%, Key 48.7%→72.7%로 올랐습니다.
- Key 오인용률@1은 12.7%→16.0%로 올랐습니다. 이전에는 청크에 여러 글 ID가 붙어 있어, 다른 글의 청크에 정답 ID와 Key가 함께 있으면 오인용을 잡지 못했습니다.

### 시험의 한계

- BM25는 단어가 일치하는지를 보는 기준선입니다. 영어 질문은 공식 제목과 행 설명을 사용하므로 같은 문구를 담은 청크가 유리합니다.
- 공식 한국어 로케일의 제목과 Specifications가 영문이라 한국어 성능은 손으로 쓴 `task_ko`로만 잽니다. 영어 질문과 실무 질문의 난이도도 다릅니다.
- 적중은 청크의 `articles`에 정답 글 ID가 있는지를 봅니다. 정확 출처 적중은 청크의 출처가 모두 정답 글일 때만 셉니다. Key 질문에서는 두 지표 모두 Key가 청크에 있어야 합니다. 오인용률@1은 Key 질문 중 1위에 Key가 있지만 정답 글이 없는 비율입니다. 이 지표들은 답변 내용의 정확성을 평가하지 않습니다.
- URI lookup 수치는 정답 URI가 확정된 질문만 대상으로 합니다. URI만 넣어 받은 후보가 1건이면 그 글을 조회 결과로 집계합니다. 후보가 여럿이면 CLI에서 판별 값이나 글 ID를 추가할 수 있습니다.

## 저장소 구조

```text
docs/
├── manual/              # JSON Manual 참조본 (INDEX.md부터, 33개 챕터: 001 DOC · 1xx DB · 2xx OPE · 3xx VIEW · 4xx POST · 5xx 설계·평가)
├── plugin/              # Plug-in 문서
├── index/               # AI·RAG용 자동 생성 색인과 청크, 웹 페이지 데이터(site.json)
└── AUTHENTICATION.md    # Base URL, MAPI-Key, 언어별 인증 예제
examples/                # 예제 코드 (출처는 examples/README.md)
index.html               # GitHub Pages 랜딩 페이지
scripts/manual_sync/     # 공식 매뉴얼과의 동기화·점검 도구
```

## 동기화·점검 도구

모두 AI 호출 없이 동작합니다. 자세한 사용법은 [scripts/manual_sync/README.md](./scripts/manual_sync/README.md).

| 스크립트 | 확인하는 것 |
| --- | --- |
| `check_diff.py` | 공식 글의 추가·삭제·변경 (GitHub Actions가 매주 실행) |
| `check_coverage.py` | 모든 글에 섹션이 있는지, 공식 목차와 어긋나지 않는지 |
| `check_fields.py` | 공식 글의 요청 Key가 문서에 있는지 |
| `fill_fields.py` | 빠진 Key를 공식 표에서 그대로 옮겨 섹션 끝에 추가 (추가만 함) |
| `build_index.py` · `eval_retrieval.py` | AI용 색인·청크 생성, 검색 시험 |
| `restore_descriptions.py --dry-run` | 문서 파라미터의 설명·필수 표기와 공식 Specifications 비교 |
| `check_specs.py` | 공식 글별 기본값·Value 타입·필수·Response HEAD 비교. 실제 차이가 있으면 종료 1 |
| `validate_manual.py` | JSON 코드블록, 목차 앵커, 섹션 ID |
| `assign_section_ids.py` | 새 섹션에 언어 중립 섹션 ID 부여, 링크를 ID로 변경 |
| `translate_manual.py` | 번역본 생성·점검 (`docs/manual/<lang>/`, 시범 단계) |

## 공식 문서

- [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937-MIDAS-API-Online-Manual)
- [JSON Manual 섹션](https://support.midasuser.com/hc/en-us/sections/30087500371097-JSON-Manual)
- [MIDAS CIVIL NX Open API 동작 원리](https://support.midasuser.com/hc/en-us/articles/30212837484441-How-to-work-MIDAS-CIVIL-NX-Open-API)
- 예제: [Python](https://support.midasuser.com/hc/en-us/articles/30230181806361-Example-Python) · [Excel VBA](https://support.midasuser.com/hc/en-us/articles/30506684736665-Example-Excel-VBA) · [기타 언어](https://support.midasuser.com/hc/en-us/articles/30506872725017-Example-Various-Programming-Languages)
