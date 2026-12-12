# 24. DB – Design (설계 입력)

> **대상 제품:** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **인증 헤더:** `MAPI-Key: <발급된 키>`  
> **출처:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

이 장은 설계 실행에 앞서 모델에 입력해야 하는 **설계 입력 DB**를 다룹니다. RC/강재 설계 코드, 검토용 철근 입력, 비지지 길이, 설계 부재 배정, 프레임 정의, 세장비 제한, 부재 타입 및 마크 수정, 그리고 보/기둥/벽체/가새의 철근 데이터 수정까지 총 **14개 엔드포인트**를 포함합니다.

> **참고 1 — Load Combination(설계용 하중조합):** Concrete / Steel / SRC / Composite / Seismic Design 하중조합 관련 엔드포인트는 이 장이 아니라 **13장(Load Combinations)** 에서 다룹니다. 이 장은 설계 계산에 필요한 "입력 레코드(input DB)" 를 정의하는 CRUD 엔드포인트만 설명합니다.
>
> **참고 2 — `/db/MEMB` vs `/ope/MEMB`:** 이 장의 `/db/MEMB`(5번)는 설계 부재 배정 정보를 저장·조회하는 **DB 레코드(CRUD)** 입니다. 반면 요소에 대해 부재 배정을 실제로 실행하는 **작업(operation)** 엔드포인트 `/ope/MEMB`는 **15장(OPE)** 에서 다룹니다. 두 엔드포인트는 URI가 비슷하지만 서로 다릅니다.

> **공통 규약 — `"Assign"` 래핑:** POST/PUT 요청은 항상 최상위에 `"Assign"` 객체를 두고, 그 안에서 대상 ID(요소·단면·벽체 ID 등)를 **문자열 키**로 사용하여 각 레코드를 담습니다. GET 응답은 최상위 키가 해당 엔드포인트의 스키마 이름(예: `REBB`, `LTSR`)으로 바뀌어 동일한 구조로 반환됩니다.

---

## Endpoint 목록

| No. | Endpoint | 기능 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/DCON`](#1-dbdcon--rc-design-code-rc-설계-코드) | RC 설계 코드 | POST, GET, PUT, DELETE |
| 2 | [`/db/DSTL`](#2-dbdstl--design-steel-code-강재-설계-코드) | 강재(Steel) 설계 코드 | POST, GET, PUT, DELETE |
| 3 | [`/db/RCHK`](#3-dbrchk--rebar-input-for-checking---beamcolumn-검토용-철근-입력) | 검토용 철근 입력 (Beam/Column) | POST, GET, PUT, DELETE |
| 4 | [`/db/LENG`](#4-dbleng--unbraced-length-비지지-길이) | 비지지 길이 (Unbraced Length) | POST, GET, PUT, DELETE |
| 5 | [`/db/MEMB`](#5-dbmemb--member-assignment-설계-부재-배정) | 설계 부재 배정 (Member Assignment) | POST, GET, PUT, DELETE |
| 6 | [`/db/DCTL`](#6-dbdctl--definition-of-frame-프레임-정의) | 프레임 정의 (Definition of Frame) | POST, GET, PUT, DELETE |
| 7 | [`/db/LTSR`](#7-dbltsr--limiting-slenderness-ratio-세장비-제한) | 세장비 제한 (Limiting Slenderness Ratio) | POST, GET, PUT, DELETE |
| 8 | [`/db/MBTP`](#8-dbmbtp--modify-member-type-부재-타입-수정) | 부재 타입 수정 (Modify Member Type) | POST, GET, PUT, DELETE |
| 9 | [`/db/WMAK`](#9-dbwmak--modify-wall-mark-design-벽체-마크-설계-수정) | 벽체 마크 설계 수정 (Modify Wall Mark) | POST, GET, PUT, DELETE |
| 10 | [`/db/REBB`](#10-dbrebb--modify-beam-rebar-data-보-철근-데이터-수정) | 보 철근 데이터 수정 (Modify Beam Rebar) | POST, GET, PUT, DELETE |
| 11 | [`/db/REBC`](#11-dbrebc--modify-column-rebar-data-기둥-철근-데이터-수정) | 기둥 철근 데이터 수정 (Modify Column Rebar) | POST, GET, PUT, DELETE |
| 12 | [`/db/REBW`](#12-dbrebw--modify-wall-rebar-data-벽체-철근-데이터-수정) | 벽체 철근 데이터 수정 (Modify Wall Rebar) | POST, GET, PUT, DELETE |
| 13 | [`/db/REBR`](#13-dbrebr--modify-brace-rebar-data-가새-철근-데이터-수정) | 가새 철근 데이터 수정 (Modify Brace Rebar) | POST, GET, PUT, DELETE |
| 14 | [`/db/ULCT`](#14-dbulct--underground-load-combination-type-지하-하중조합-타입) | 지하 하중조합 타입 (Underground Load Combination Type) | POST, GET, PUT, DELETE |

> ✅ **11번 `/db/REBC`의 "POST 전용" 표기는 2026-09-28 공식 개정으로 근거가 없어져 삭제했습니다.** 공식 Active Methods가 POST · GET · PUT · DELETE로 명시되어 있습니다.

---

## 1. `/db/DCON` — RC Design Code (RC 설계 코드)

> **기능:** RC(철근콘크리트) 부재 설계에 사용할 설계 기준(Design Code)을 지정합니다. KDS·KCI·ACI·Eurocode·AASHTO 등 다양한 국가/버전 코드를 문자열로 설정합니다.

### Input URI

```
{base url}/db/DCON
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "DCON": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "DGNCODE": { "description": "Design Code", "type": "string" }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Design Code ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**주요 `DGNCODE` 값 (일부 발췌 — 원문 기준 총 64종):**

| Design Code | DGNCODE |
|-------------|---------|
| KDS 24 14 21 : 2021 | `"KDS 24 14 21 : 2021"` |
| KDS 41 30 : 2018 | `"KDS 41 30 : 2018"` |
| KSCE-LSD15 | `"KSCE-LSD15"` |
| KCI-USD12 | `"KCI-USD12"` |
| KCI-USD07 | `"KCI-USD07"` |
| ACI318-19 / ACI318M-19 | `"ACI318-19"` / `"ACI318M-19"` |
| ACI318-14 / ACI318M-14 | `"ACI318-14"` / `"ACI318M-14"` |
| Eurocode2-2:05 / Eurocode2:04 / Eurocode2 | `"Eurocode2-2:05"` / `"Eurocode2:04"` / `"Eurocode2"` |
| AASHTO-LRFD20(US) | `"AASHTO-LRFD20"` |
| CSA-S6-19 | `"CSA-S6-19"` |
| GB/T50010-10 | `"GB/T50010-10"` |
| IS456:2000 | `"IS456:2000"` |
| NSCP 2015 | `"NSCP 2015"` |
| AREMA-2023 | `"AREMA-2023"` |

> 위 표는 대표 값만 발췌한 것입니다. 이 외에도 KSCE-USD·AIK·BS·IRC·TWN·SNiP·SP 계열 등 다수의 코드가 지원됩니다. 정확한 문자열은 온라인 매뉴얼의 "Available Design Code" 표를 참고하세요.

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "KCI-USD12"
    }
  }
}
```

**GET Response Body**

```json
{
  "DCON": {
    "1": {
      "DGNCODE": "KCI-USD12"
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 1) RC 설계 코드 설정 (생성/설정)
payload = {
    "Assign": {
        "1": {"DGNCODE": "KCI-USD12"}   # RC 설계 기준
    }
}
res = requests.post(f"{BASE_URL}/db/DCON", headers=HEADERS, json=payload)
print("POST 결과:", res.status_code, res.json())

# 2) 설정된 RC 설계 코드 조회
res = requests.get(f"{BASE_URL}/db/DCON", headers=HEADERS)
print("현재 설계 코드:", res.json())

# 3) 코드 변경 (PUT) / 삭제 (DELETE)
# requests.put(f"{BASE_URL}/db/DCON", headers=HEADERS,
#              json={"Assign": {"1": {"DGNCODE": "ACI318-19"}}})
# requests.delete(f"{BASE_URL}/db/DCON", headers=HEADERS)
```

---

## 2. `/db/DSTL` — Design Steel Code (강재 설계 코드)

> **기능:** 강재(Steel) 부재 설계에 사용할 설계 기준을 지정합니다. KDS·KSSC·AISC·Eurocode3·AASHTO 등을 문자열로 설정합니다.

### Input URI

```
{base url}/db/DSTL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "DGNCODE": { "description": "Design Code", "type": "string" }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Design Code ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**주요 `DGNCODE` 값 (일부 발췌 — 원문 기준 총 66종):**

| Design Code | DGNCODE |
|-------------|---------|
| KDS 41 30 : 2022 | `"KDS 41 30 : 2022"` |
| KDS 24 14 31 : 2018 | `"KDS 24 14 31 : 2018"` |
| KSSC-LSD16 | `"KSSC-LSD16"` |
| KSSC-ASD03 | `"KSSC-ASD03"` |
| AISC(16th)-LRFD22 / AISC(16th)-ASD22 | `"AISC(16th)-LRFD22"` / `"AISC(16th)-ASD22"` |
| AISC(15th)-LRFD16 / AISC(15th)-ASD16 | `"AISC(15th)-LRFD16"` / `"AISC(15th)-ASD16"` |
| AISC-LRFD93 / AISC-ASD89 | `"AISC-LRFD93"` / `"AISC-ASD89"` |
| Eurocode3-2:05 / Eurocode3:05 / Eurocode3 | `"Eurocode3-2:05"` / `"Eurocode3:05"` / `"Eurocode3"` |
| AASHTO-LRFD20(US) | `"AASHTO-LRFD20(US)"` |
| CSA-S6-19 | `"CSA-S6-19"` |
| GB50017-03 | `"GB50017-03"` |
| IS:800-2007 | `"IS:800-2007"` |
| SP 16.13330.2017 | `"SP 16.13330.2017"` |

> 위 표는 대표 값만 발췌한 것입니다. 이 외에도 KSCE·AIK·BS5950·JTJ·TWN·NSCP·Japan Road 계열 등 다수의 코드가 지원됩니다.

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "Eurocode3-2:05"
    }
  }
}
```

**GET Response Body**

```json
{
  "DSTL": {
    "1": {
      "DGNCODE": "Eurocode3-2:05"
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 강재 설계 코드 설정
payload = {"Assign": {"1": {"DGNCODE": "AISC(16th)-LRFD22"}}}
res = requests.post(f"{BASE_URL}/db/DSTL", headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 조회
print("현재 강재 코드:", requests.get(f"{BASE_URL}/db/DSTL", headers=HEADERS).json())
```

---

## 3. `/db/RCHK` — Rebar Input for Checking - Beam/Column (검토용 철근 입력)

> **기능:** 설계 검토(Checking) 시 사용할 실제 배근 정보를 부재(요소)별로 입력합니다. `MEMBTYPE`에 따라 **BEAM(보)** 또는 **COLUMN(기둥)** 트리 중 하나를 채우며, 주철근 레이어·부철근(전단/비틀림/다발 철근) 정보를 상세히 담습니다.

### Input URI

```
{base url}/db/RCHK
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "RCHK": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "MEMBTYPE": { "description": "MEMBTYPE (BEAM / COLUMN)", "type": "string" },
      "ENVTYPE":  { "description": "Environment Type (crack checking)", "type": "integer" },
      "BEAM": {
        "description": "BEAM (MEMBTYPE == BEAM 일 때)",
        "type": "object",
        "properties": {
          "vMAIN": {
            "description": "Main Rebar Datas [I, M, J]",
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "SECTOR": { "type": "string" },
                "POS_TOP_LAYERS": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "LAYER":     { "type": "integer" },
                      "dD":        { "type": "number" },
                      "BAR_NUM":   { "type": "integer" },
                      "BAR_NAME1": { "type": "string" },
                      "BAR_NAME2": { "type": "string" }
                    }
                  }
                },
                "POS_BOT_LAYERS": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "LAYER":     { "type": "integer" },
                      "dD":        { "type": "number" },
                      "BAR_NUM":   { "type": "integer" },
                      "BAR_NAME1": { "type": "string" },
                      "BAR_NAME2": { "type": "string" }
                    }
                  }
                }
              }
            }
          },
          "vSUB_BAR": {
            "description": "Sub Rebar Data [I, M, J]",
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "SECTOR":          { "type": "string" },
                "dSUB_BARNUM":     { "type": "number" },
                "SUB_BARNAME":     { "type": "string" },
                "dSUB_BARDIST":    { "type": "number" },
                "dSUB_BARANGLE":   { "type": "number" },
                "bTORSIONAL_BAR":  { "type": "boolean" },
                "sTRTORBARNA":     { "type": "string" },
                "dTORBAR_SPACING": { "type": "number" },
                "bBUNDLEDBAR":     { "type": "boolean" },
                "dBUNDLEDBARNUM":  { "type": "number" },
                "LONGIBARNA":      { "type": "string" },
                "dLONGIBARNUM":    { "type": "number" }
              }
            }
          }
        }
      },
      "COLM": {
        "description": "COLM (MEMBTYPE == COLUMN 일 때)",
        "type": "object",
        "properties": {
          "vLAYER": {
            "description": "Main Rebar Layers",
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "INDEX": { "type": "integer" },
                "dDc":   { "type": "number" },
                "vPOSITION": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "POSITION":  { "type": "string" },
                      "BAR_NUM":   { "type": "integer" },
                      "BAR_NAME1": { "type": "string" },
                      "BAR_NAME2": { "type": "string" }
                    }
                  }
                }
              }
            }
          },
          "SUB_BAR": {
            "type": "object",
            "properties": {
              "SUBBAR_NAME":   { "type": "string" },
              "SUBBAR_DIST":   { "type": "number" },
              "SUBBAR_NUM":    { "type": "number" },
              "SUBBAR_NAME_Y": { "type": "string" },
              "SUBBAR_NAME_Z": { "type": "string" },
              "SUBBAR_NUM_Y":  { "type": "number" },
              "SUBBAR_NUM_Z":  { "type": "number" }
            }
          }
        }
      }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Member Type · Beam: "BEAM" · Column: "COLUMN" | `"MEMBTYPE"` | String | — | **Required** |
| 2 | Crack Checking · Class 1 Exposure Condition: 0 · Class 2 Exposuse Condition: 1 | `"ENVTYPE"` | Integer | — | **Required** |

**MEMBTYPE == `"BEAM"` 일 때 — `"BEAM"` 객체**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| (1) | [When Member Type is Beam] Longitudinal Rebar · Insert the data as an object · [I, J, M] | `"vMAIN"` | Array[Object] | — | **Required** |
| i | [When Member Type is Beam] Sector · I-End: "I" · J-End: "J" · Mid: "M" | `"SECTOR"` | String | — | **Required** |
| ii | [When Member Type is Beam] Top Layer ¹⁾ · Rebar Information for Top Surface¹⁾ | `"POS_TOP_LAYERS"` | Array[Object] | — | **Required** |
| iii | [When Member Type is Beam] Bottom Layer ¹⁾ · Rebar Information for Top Surface¹⁾ | `"POS_BOT_LAYERS"` | Array[Object] | — | **Required** |
| (2) | [When Member Type is Beam] Transverse Rebar · Insert the data as an Obejct · [I, J, M] | `"vSUB_BAR"` | Array[Object] | — | **Required** |
| i | [When Member Type is Beam] Sector · I-End: "I" · J-End: "J" · Mid: "M" | `"SECTOR"` | String | — | **Required** |
| ii | [When Member Type is Beam] Number of Rebars | `"dSUB_BARNUM"` | Integer | — | **Required** |
| iii | [When Member Type is Beam] Rebar Size | `"SUB_BARNAME"` | String | — | **Required** |
| iv | [When Member Type is Beam] Spacing of Rebars | `"dSUB_BARDIST"` | Number | — | **Required** |
| v | [When Member Type is Beam] Angle with Member | `"dSUB_BARANGLE"` | Number | — | **Required** |
| vi | 비틀림 철근 사용 여부 | `"bTORSIONAL_BAR"` | Boolean | — | Optional |
| vii | 비틀림 철근 규격 | `"sTRTORBARNA"` | String | — | Optional |
| viii | 비틀림 철근 간격 | `"dTORBAR_SPACING"` | Number | — | Optional |
| ix | 다발철근(Bundled) 사용 여부 | `"bBUNDLEDBAR"` | Boolean | — | Optional |
| x | 다발철근 개수 | `"dBUNDLEDBARNUM"` | Number | — | Optional |
| xi | 종방향 철근 규격 | `"LONGIBARNA"` | String | — | Optional |
| xii | 종방향 철근 개수 | `"dLONGIBARNUM"` | Number | — | Optional |

> ⚠️ 2026-08-26 확인 (article id `35993850335897`): `vi`~`xii`(비틀림·다발·종방향 철근 관련
> 7개 필드)는 공식 JSON Schema에는 존재하지만 공식 Specifications 표에는 전혀 실려 있지
> 않습니다(표가 `dSUB_BARANGLE`에서 바로 `COLM` 객체로 건너뜀). Required 배열 지정도 없어
> Optional로 간주해 기재했습니다.
>
> 공식 표와 영문·한국어 원문을 함께 대조해 다음 표기를 유지합니다.
> - `POS_TOP_LAYERS` 타입(문서 `Array[Object]`, 공식 표 `Array [Obejct]`) — 공식 Value 타입 철자나 괄호가 어긋남. 같은 글의 Schema와 요청 예제를 근거로 첨부함.
> - `POS_BOT_LAYERS` 타입(문서 `Array[Object]`, 공식 표 `Array [Obejct]`) — 공식 Value 타입 철자나 괄호가 어긋남. 같은 글의 Schema와 요청 예제를 근거로 첨부함.
> - `vPOSITION` 타입(문서 `Array[Object]`, 공식 표 `Array [Obejct]`) — 공식 Value 타입 철자나 괄호가 어긋남. 같은 글의 Schema와 요청 예제를 근거로 첨부함.
> - `SUB_BAR` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 35993850335897 JSON Schema의 `RCHK.properties.COLM.SUB_BAR`에 `type: object`가 명시됨.
> - `POSITION` 타입(문서 `String`, 공식 표 `Integer`) — 공식 글 35993850335897 요청 예제 「Rebar Input for Checking」의 `Assign.1.COLM.vLAYER.vPOSITION.POSITION`가 `"P1"`(string)를 사용함.

**MEMBTYPE == `"COLUMN"` 일 때 — `"COLM"` 객체**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| (1) | [When Member Type is Column] Longitudinal Rebar · Insert the data as an object | `"vLAYER"` | Array[Object] | — | **Required** |
| i | [When Member Type is Column] Index of Layers · 1 to 5 | `"INDEX"` | Integer | — | **Required** |
| ii | [When Member Type is Column] Cover Distance from Surface to Center of Rebars | `"dDc"` | Number | — | **Required** |
| iii | [When Member Type is Column] Rebar Layer ²⁾ | `"vPOSITION"` | Array[Object] | — | **Required** |
| (2) | [When Member Type is Column] Transverse Rebar · Insert the data as an Obejct | `"SUB_BAR"` | Object | — | **Required** |
| i | [When Member Type is Column] Rebar Size | `"SUBBAR_NAME"` | String | — | **Required** |
| ii | [When Member Type is Column] Rebar Spacing | `"SUBBAR_DIST"` | Number | — | **Required** |
| iii | [When Member Type is Column] Number of Rebars | `"SUBBAR_NUM"` | Integer | — | **Required** |
| iv | [When Member Type is Column] Rebar Size for Y direction | `"SUBBAR_NAME_Y"` | String | — | **Required** |
| v | [When Member Type is Column] Rebar Size for Z direction | `"SUBBAR_NAME_Z"` | String | — | **Required** |
| vi | [When Member Type is Column] Number of Rebar for Y direction | `"SUBBAR_NUM_Y"` | Integer | — | **Required** |
| vii | [When Member Type is Column] Number of Rebar for Z direction | `"SUBBAR_NUM_Z"` | Integer | — | **Required** |

**¹⁾ 보 철근 레이어 (`POS_TOP_LAYERS` / `POS_BOT_LAYERS` 항목 구조)**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| (1) | Number of Layers | `"LAYER"` | Integer | — | **Required** |
| (2) | Cover Distance from Surface to Center of Rebars | `"dD"` | Number | — | **Required** |
| (3) | Number of Rebars | `"BAR_NUM"` | Integer | — | **Required** |
| (4) | Size of Rebar 1 | `"BAR_NAME1"` | String | — | **Required** |
| (5) | Size of Rebar 2 | `"BAR_NAME2"` | String | Blank | Optional |

**²⁾ 기둥 철근 레이어 (`vPOSITION` 항목 구조)**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| (1) | Surface Positions · Circle: "P1" · Rectangle: "P1"/"P2" | `"POSITION"` | String | — | **Required** |
| (2) | Number of Rebars | `"BAR_NUM"` | Number | — | **Required** |
| (3) | Size of Rebar 1 | `"BAR_NAME1"` | String | — | **Required** |
| (4) | Size of Rebar 2 | `"BAR_NAME2"` | String | Blank | Optional |

### Request / Response JSON

**POST / PUT Request Body (기둥 + 보 혼합)**

```json
{
  "Assign": {
    "1": {
      "MEMBTYPE": "COLUMN",
      "ENVTYPE": 0,
      "COLM": {
        "vLAYER": [
          {
            "INDEX": 1,
            "dDc": 0.1,
            "vPOSITION": [
              { "POSITION": "P1", "BAR_NUM": 24, "BAR_NAME1": "#4", "BAR_NAME2": "" }
            ]
          },
          {
            "INDEX": 2,
            "dDc": 0.2,
            "vPOSITION": [
              { "POSITION": "P1", "BAR_NUM": 24, "BAR_NAME1": "#4", "BAR_NAME2": "" }
            ]
          }
        ],
        "SUB_BAR": {
          "SUBBAR_NAME": "#4",
          "SUBBAR_DIST": 0.1,
          "SUBBAR_NUM": 12,
          "SUBBAR_NAME_Y": "#4",
          "SUBBAR_NAME_Z": "#4",
          "SUBBAR_NUM_Y": 12,
          "SUBBAR_NUM_Z": 12
        }
      }
    },
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 1,
      "BEAM": {
        "vMAIN": [
          {
            "SECTOR": "I",
            "POS_TOP_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": "" }
            ],
            "POS_BOT_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": "" }
            ]
          },
          {
            "SECTOR": "M",
            "POS_TOP_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": "" }
            ],
            "POS_BOT_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": "" }
            ]
          },
          {
            "SECTOR": "J",
            "POS_TOP_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": "" }
            ],
            "POS_BOT_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": "" }
            ]
          }
        ],
        "vSUB_BAR": [
          { "SECTOR": "I", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6", "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90 },
          { "SECTOR": "M", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6", "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90 },
          { "SECTOR": "J", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6", "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90 }
        ]
      }
    }
  }
}
```

**GET Response Body**

```json
{
  "RCHK": {
    "1": {
      "MEMBTYPE": "COLUMN",
      "ENVTYPE": 0,
      "COLM": {
        "vLAYER": [
          {
            "INDEX": 1,
            "dDc": 0.1,
            "vPOSITION": [
              { "POSITION": "P1", "BAR_NUM": 24, "BAR_NAME1": "#4", "BAR_NAME2": "" }
            ]
          }
        ],
        "SUB_BAR": {
          "SUBBAR_NAME": "#4",
          "SUBBAR_DIST": 0.1,
          "SUBBAR_NUM": 12,
          "SUBBAR_NAME_Y": "#4",
          "SUBBAR_NAME_Z": "#4",
          "SUBBAR_NUM_Y": 12,
          "SUBBAR_NUM_Z": 12
        }
      }
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 요소 2(보)에 검토용 철근 입력
beam_rebar = {
    "Assign": {
        "2": {
            "MEMBTYPE": "BEAM",
            "ENVTYPE": 1,
            "BEAM": {
                "vMAIN": [
                    {
                        "SECTOR": "I",
                        "POS_TOP_LAYERS": [
                            {"LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": ""}
                        ],
                        "POS_BOT_LAYERS": [
                            {"LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": ""}
                        ],
                    }
                ],
                "vSUB_BAR": [
                    {"SECTOR": "I", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6",
                     "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90}
                ],
            },
        }
    }
}
res = requests.post(f"{BASE_URL}/db/RCHK", headers=HEADERS, json=beam_rebar)
print("POST:", res.status_code)

# 조회
print(requests.get(f"{BASE_URL}/db/RCHK", headers=HEADERS).json())
```

<!-- om-fields:35993850335897 -->
**OM 원문 추가 필드 — Rebar Input for Checking - Beam/Column ([35993850335897](https://support.midasuser.com/hc/en-us/articles/35993850335897))**

공식 글의 Specifications 표 중 위 섹션에 없던 행을 원문 그대로 옮겼습니다.

Schema·요청 예제에만 있는 Key (원문 오탈자 포함 가능): `OPTION_IMJSAME`

<!-- /om-fields -->


---

## 4. `/db/LENG` — Unbraced Length (비지지 길이)

> **기능:** 부재의 좌굴 검토에 사용할 비지지 길이(Unbraced Length)를 요소별로 입력합니다. 강축/약축(Ly, Lz), 횡비틀림 좌굴 길이(Lb, Lt)를 지정하거나 코드에 의한 자동 계산을 설정할 수 있습니다.

### Input URI

```
{base url}/db/LENG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "LY":        { "description": "Unbraced Length Ly", "type": "number" },
      "LZ":        { "description": "Unbraced Length Lz", "type": "number" },
      "LB":        { "description": "Laterally Unbraced Length", "type": "number" },
      "bNOTUSE":   { "description": "Do not consider", "type": "boolean" },
      "bAUTOCALC": { "description": "Calculate by Code", "type": "boolean" },
      "LT":        { "description": "Torsional Unbraced Length", "type": "number" }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Unbraced Length Ly | `"LY"` | Number | `0` | Optional |
| 2 | Unbraced Length Lz | `"LZ"` | Number | `0` | Optional |
| 3 | Laterally Unbraced Length | `"LB"` | Number | `0` | Optional |
| 4 | Do not consider of laterally unbraced length | `"bNOTUSE"` | Boolean | `false` | Optional |
| 5 | Calculate by Code | `"bAUTOCALC"` | Boolean | `false` | Optional |
| 6 | Torsional Unbraced Length | `"LT"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "21": {
      "LY": 9.464111,
      "LZ": 4,
      "LB": 4,
      "bNOTUSE": false,
      "bAUTOCALC": false,
      "LT": 9.464111
    }
  }
}
```

**GET Response Body**

```json
{
  "LENG": {
    "21": {
      "LY": 9.464111,
      "LZ": 4,
      "LB": 4,
      "bNOTUSE": false,
      "bAUTOCALC": false,
      "LT": 9.464111
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 요소 21에 비지지 길이 지정
payload = {
    "Assign": {
        "21": {"LY": 9.464111, "LZ": 4, "LB": 4,
               "bNOTUSE": False, "bAUTOCALC": False, "LT": 9.464111}
    }
}
res = requests.post(f"{BASE_URL}/db/LENG", headers=HEADERS, json=payload)
print("POST:", res.status_code)

# 조회 / 삭제
print(requests.get(f"{BASE_URL}/db/LENG", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/LENG", headers=HEADERS)
```

---

## 5. `/db/MEMB` — Member Assignment (설계 부재 배정)

> **기능:** 여러 요소를 하나의 설계 부재(Design Member)로 묶어 배정합니다. `AELEM`에 요소 번호 배열을 넣고, 필요 시 국부좌표 방향을 반전(`bREVERSE`)합니다.
>
> ⚠️ 이것은 **DB 레코드(CRUD)** 입니다. 배정을 실제로 실행하는 작업 엔드포인트 `/ope/MEMB`(15장)와 혼동하지 마세요.

### Input URI

```
{base url}/db/MEMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "AELEM": {
        "description": "Element Lists",
        "type": "array",
        "items": { "type": "integer" }
      },
      "bREVERSE": {
        "description": "Reverse Local Direction",
        "type": "boolean"
      }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Element Lists | `"AELEM"` | Array[Integer] | — | **Required** |
| 2 | Reverse Local Direction | `"bREVERSE"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "AELEM": [36, 48, 46, 49, 47]
    },
    "2": {
      "AELEM": [32, 43],
      "bREVERSE": true
    }
  }
}
```

**GET Response Body**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [36, 48, 46, 49, 47],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [32, 43],
      "bREVERSE": true
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 설계 부재 배정 (2개 부재)
payload = {
    "Assign": {
        "1": {"AELEM": [36, 48, 46, 49, 47]},
        "2": {"AELEM": [32, 43], "bREVERSE": True},
    }
}
res = requests.post(f"{BASE_URL}/db/MEMB", headers=HEADERS, json=payload)
print("POST:", res.status_code)

# 조회
print(requests.get(f"{BASE_URL}/db/MEMB", headers=HEADERS).json())
```

---

## 6. `/db/DCTL` — Definition of Frame (프레임 정의)

> **기능:** 설계 시 프레임의 좌굴 거동(횡구속/비횡구속) 및 유효좌굴길이계수(K) 자동 계산 여부, 설계 평면(Design Type)을 정의합니다.

### Input URI

```
{base url}/db/DCTL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "FRAMEX": { "description": "X-Direction of Frame", "type": "string" },
      "FRAMEY": { "description": "Y-Direction of Frame", "type": "string" },
      "bAUTOKF": { "description": "Auto Calculate Effective Length Factor", "type": "boolean" },
      "DT": { "description": "Design Type", "type": "string" }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | X-Direction of Frame · Unbraced \| Sway: “Unbraced Sway” · Braced \| Non-sway: “Braced Non-sway” | `"FRAMEX"` | String | “Braced Non-sway” | Optional |
| 2 | Y-Direction of Frame · Unbraced \| Sway: “Unbraced Sway” · Braced \| Non-sway: “Braced Non-sway” | `"FRAMEY"` | String | “Braced Non-sway” | Optional |
| 3 | Auto Calculate Effective Length Factor | `"bAUTOKF"` | Boolean | `false` | Optional |
| 4 | Design Type · 3-D : “3D” · X-Z Plane : “XZ” · Y-Z Plane : “YZ” · X-Y Plane : “XY” | `"DT"` | String | “3D” | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XY"
    }
  }
}
```

**GET Response Body**

```json
{
  "DCTL": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XY"
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "FRAMEX": "Braced Non-sway",
            "FRAMEY": "Unbraced Sway",
            "bAUTOKF": True,
            "DT": "3D",
        }
    }
}
res = requests.post(f"{BASE_URL}/db/DCTL", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/DCTL", headers=HEADERS).json())
```

---

## 7. `/db/LTSR` — Limiting Slenderness Ratio (세장비 제한)

> **기능:** 부재의 압축/인장 한계 세장비(Limiting Slenderness Ratio)를 요소별로 지정하거나 검토를 생략(`bNOTCHECK`)합니다.

### Input URI

```
{base url}/db/LTSR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "bNOTCHECK": { "description": "Do not check", "type": "boolean" },
      "COMP": { "description": "Compression", "type": "number" },
      "TENS": { "description": "Tension", "type": "number" }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Do not check for Slenderness Ratio | `"bNOTCHECK"` | Boolean | `false` | Optional |
| 2 | Limiting Slenderness Ratio for Compression | `"COMP"` | Number | — | **Required** |
| 3 | Limiting Slenderness Ratio for Tension | `"TENS"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

> 원문 예제는 최상위 키를 `"LTSR"`로 사용했으나, 이 장의 공통 규약(및 다른 엔드포인트)과 동일하게 `"Assign"` 래핑을 사용하는 것을 권장합니다. 아래는 `"Assign"` 형식으로 정리한 예입니다.

```json
{
  "Assign": {
    "602": { "bNOTCHECK": false, "COMP": 150, "TENS": 400 },
    "651": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 },
    "734": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 }
  }
}
```

**GET Response Body**

```json
{
  "LTSR": {
    "602": { "bNOTCHECK": false, "COMP": 150, "TENS": 400 },
    "651": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 },
    "734": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "602": {"bNOTCHECK": False, "COMP": 150, "TENS": 400},
        "651": {"bNOTCHECK": False, "COMP": 200, "TENS": 300},
    }
}
res = requests.post(f"{BASE_URL}/db/LTSR", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/LTSR", headers=HEADERS).json())
```

---

## 8. `/db/MBTP` — Modify Member Type (부재 타입 수정)

> **기능:** 요소의 설계 부재 타입(Column / Beam / Brace)을 지정·변경합니다.

### Input URI

```
{base url}/db/MBTP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "Argument": {
      "type": "object",
      "properties": {
        "TYPE": { "description": "Member Type", "type": "string" }
      }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Member Type · Column : "COLUMN" · Beam : "BEAM" · Brace : "BRACE" | `"TYPE"` | String | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "160": { "TYPE": "COLUMN" },
    "174": { "TYPE": "COLUMN" },
    "188": { "TYPE": "BEAM" },
    "306": { "TYPE": "BEAM" },
    "376": { "TYPE": "BRACE" },
    "377": { "TYPE": "BRACE" }
  }
}
```

**GET Response Body**

```json
{
  "MBTP": {
    "160": { "TYPE": "COLUMN" },
    "188": { "TYPE": "BEAM" },
    "376": { "TYPE": "BRACE" }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "160": {"TYPE": "COLUMN"},
        "188": {"TYPE": "BEAM"},
        "376": {"TYPE": "BRACE"},
    }
}
res = requests.post(f"{BASE_URL}/db/MBTP", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/MBTP", headers=HEADERS).json())
```

---

## 9. `/db/WMAK` — Modify Wall Mark Design (벽체 마크 설계 수정)

> **기능:** 설계용 벽체 마크(Wall Mark)를 정의합니다. 마크 이름과 해당 마크에 속하는 벽체 ID 목록을 지정합니다.

### Input URI

```
{base url}/db/WMAK
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "WMAK": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "MARKNAME": { "description": "Wall Mark Name", "type": "string" },
      "WID_LIST": {
        "description": "Wall ID List",
        "type": "array",
        "items": { "type": "integer" }
      }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Wall Mark Name | `"MARKNAME"` | String | — | **Required** |
| 2 | Wall ID List | `"WID_LIST"` | Array[Integer] | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": { "MARKNAME": "W1", "WID_LIST": [1, 5, 8] },
    "2": { "MARKNAME": "W2", "WID_LIST": [2, 3, 4, 6, 7] },
    "3": { "MARKNAME": "W3", "WID_LIST": [9, 10, 11] }
  }
}
```

**GET Response Body**

```json
{
  "WMAK": {
    "1": { "MARKNAME": "W1", "WID_LIST": [1, 5, 8] },
    "2": { "MARKNAME": "W2", "WID_LIST": [2, 3, 4, 6, 7] }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {"MARKNAME": "W1", "WID_LIST": [1, 5, 8]},
        "2": {"MARKNAME": "W2", "WID_LIST": [2, 3, 4, 6, 7]},
    }
}
res = requests.post(f"{BASE_URL}/db/WMAK", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/WMAK", headers=HEADERS).json())
```

---

## 10. `/db/REBB` — Modify Beam Rebar Data (보 철근 데이터 수정)

> **기능:** 섹션(`KEY`) 번호별로 콘크리트 보의 철근 데이터를 수정합니다. 각 `ITEMS` 항목은 I·M·J 세 구간(`BAR_SECTOR_I/M/J`)의 상·하단 주철근(`vMAIN_BAR_TOP`/`vMAIN_BAR_BOT`), 전단철근(`SHEAR_BAR`), 표피철근(`SKIN_BAR_NAME`/`SKIN_BAR_NUM`)과 피복 거리(`MAIN_BAR_DC_TOP`/`MAIN_BAR_DC_BOT`)를 포함합니다.
>
> ✅ **2026-09-28 공식 개정 반영.** 공식 영문 아티클(`49513985245849`)이 이번 개정으로 본문을 갱신했고, 한글 페이지도 같은 키 집합이 되었습니다. 이 절은 개정된 공식 본문 기준이며, 이전 세대(`CREATE_SUB_SECTION`·`ELEMS`·`LAYER1`/`LAYER2`·`DT`/`DB` 계열)는 더 이상 공식 문서에 없습니다.

### Input URI

```
{base url}/db/REBB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 규격 enum(`D4`~`D57`)은 공식 원문대로 `NAME` 문자열로 받습니다. 공식 JSON Schema 최상위는 `Argument` 래퍼이지만, 공식 예제와 실제 요청은 `Assign` 래퍼를 쓰므로 아래는 예제 기준으로 표기합니다.

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 섹션 번호 문자열 (예: \"211\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "ID": { "type": "integer" },
                  "BAR_SECTOR_I": { "$ref": "#/definitions/BarSector" },
                  "BAR_SECTOR_M": { "$ref": "#/definitions/BarSector" },
                  "BAR_SECTOR_J": { "$ref": "#/definitions/BarSector" },
                  "MAIN_BAR_DC_TOP": { "type": "number" },
                  "MAIN_BAR_DC_BOT": { "type": "number" },
                  "bSAME_SIZE_TOP_BOT": { "type": "boolean" },
                  "bSAME_SIZE_IMJ": { "type": "boolean" },
                  "bSAME_SIZE_LAYER": { "type": "boolean" }
                }
              }
            }
          }
        }
      }
    }
  },
  "definitions": {
    "BarSector": {
      "type": "object",
      "properties": {
        "vMAIN_BAR_TOP": { "type": "array", "items": { "$ref": "#/definitions/MainBar" } },
        "vMAIN_BAR_BOT": { "type": "array", "items": { "$ref": "#/definitions/MainBar" } },
        "SHEAR_BAR": { "type": "object", "properties": { "NAME": { "type": "string" }, "LEG": { "type": "integer" }, "DIST": { "type": "number" } } },
        "SKIN_BAR_NAME": { "type": "string" },
        "SKIN_BAR_NUM": { "type": "integer" }
      }
    },
    "MainBar": {
      "type": "object",
      "properties": { "NAME": { "type": "string" }, "NUM": { "type": "integer" } }
    }
  }
}
```

### 파라미터

**Root / Item**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | [Root Object] Keyed object (dictionary). Each property name is a section number string (e.g., "1"). | `"Assign"` | Object | — | **Required** |
| 2 | Concrete Beam Rebar Items | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID (Sub Section number) | `"ID"` | Integer | — | Required |
| 4 | Bar Sector-I (1 or 2 layers for Top & Bot rebar) | `"BAR_SECTOR_I"` | Object | — | **Required** |
| 5 | Bar Sector-M (1 or 2 layers for Top & Bot rebar) | `"BAR_SECTOR_M"` | Object | — | **Required** |
| 6 | Bar Sector-J (1 or 2 layers for Top & Bot rebar) | `"BAR_SECTOR_J"` | Object | — | **Required** |
| 7 | Dc Top : Top bar center~conc. face(Top) | `"MAIN_BAR_DC_TOP"` | Number | — | **Required** |
| 8 | Dc Bottom : Bottom bar center~conc. face(bottom) | `"MAIN_BAR_DC_BOT"` | Number | — | **Required** |
| 9 | Same Main Bar Size at Top & Bottom (check box option) | `"bSAME_SIZE_TOP_BOT"` | Boolean | — | **Required** |
| 10 | Same Main Bar Size at I, M, J (check box option) | `"bSAME_SIZE_IMJ"` | Boolean | — | **Required** |
| 11 | Same Main Bar Size at Each Layer (check box option) | `"bSAME_SIZE_LAYER"` | Boolean | — | **Required** |

**`BAR_SECTOR_I/M/J` 구간 객체**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| a | Top rebar list | `"vMAIN_BAR_TOP"` | Array[Object] | — | **Required** |
| b | Bottom rebar list | `"vMAIN_BAR_BOT"` | Array[Object] | — | **Required** |
| c | Shear rebar list | `"SHEAR_BAR"` | Object | — | **Required** |
| d | Skin Bar Name | `"SKIN_BAR_NAME"` | String | — | **Required** |
| e | Number of Skin Bar | `"SKIN_BAR_NUM"` | Integer | — | **Required** |

**주철근 목록 원소 (`vMAIN_BAR_TOP` / `vMAIN_BAR_BOT`)**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| i | Rebar size (name) | `"NAME"` | String | — | **Required** |
| ii | Number of rebar | `"NUM"` | Integer | — | **Required** |

**`SHEAR_BAR` 객체**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| i | Rebar size (name) | `"NAME"` | String | — | **Required** |
| ii | Number of leg | `"LEG"` | Integer | — | **Required** |
| iii | distance between rebars | `"DIST"` | Number | — | **Required** |

> ⚠️ **공식 표기 불일치 (2026-10-04 확인).** 공식 Specifications 표는 `DIST`를 Integer로, 표피철근 개수 키를 `"SKIN_BAR"NUM"`(따옴표 오기)으로 적었으나, 공식 JSON Schema와 예제는 `DIST`를 number(예: `0.15`), 키를 `SKIN_BAR_NUM`으로 쓴다. 위 표는 스키마·예제를 따랐다.
>
> 공식 표와 영문·한국어 원문을 함께 대조해 다음 표기를 유지합니다.
> - `BAR_SECTOR_I` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49513985245849 요청 예제 「Modify Beam Rebar Data」의 `Assign.211.ITEMS.BAR_SECTOR_I`가 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`(object)를 사용함.
> - `BAR_SECTOR_M` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49513985245849 요청 예제 「Modify Beam Rebar Data」의 `Assign.211.ITEMS.BAR_SECTOR_M`가 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":4}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`(object)를 사용함.
> - `BAR_SECTOR_J` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49513985245849 요청 예제 「Modify Beam Rebar Data」의 `Assign.211.ITEMS.BAR_SECTOR_J`가 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`(object)를 사용함.
> - `SHEAR_BAR` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49513985245849 요청 예제 「Modify Beam Rebar Data」의 `Assign.211.ITEMS.BAR_SECTOR_I.SHEAR_BAR`가 `{"NAME":"D13","LEG":3,"DIST":0.15}`(object)를 사용함.

### Request / Response JSON

**POST / PUT Request Body** (공식 예제)

```json
{
  "Assign": {
    "211": {
      "ITEMS": [
        {
          "ID": 0,
          "BAR_SECTOR_I": {
            "vMAIN_BAR_TOP": [{ "NAME": "D25", "NUM": 3 }, { "NAME": "D25", "NUM": 3 }],
            "vMAIN_BAR_BOT": [{ "NAME": "D25", "NUM": 3 }],
            "SHEAR_BAR": { "NAME": "D13", "LEG": 3, "DIST": 0.15 },
            "SKIN_BAR_NAME": "",
            "SKIN_BAR_NUM": 0
          },
          "BAR_SECTOR_M": {
            "vMAIN_BAR_TOP": [{ "NAME": "D25", "NUM": 3 }],
            "vMAIN_BAR_BOT": [{ "NAME": "D25", "NUM": 4 }],
            "SHEAR_BAR": { "NAME": "D13", "LEG": 3, "DIST": 0.15 },
            "SKIN_BAR_NAME": "",
            "SKIN_BAR_NUM": 0
          },
          "BAR_SECTOR_J": {
            "vMAIN_BAR_TOP": [{ "NAME": "D25", "NUM": 3 }, { "NAME": "D25", "NUM": 3 }],
            "vMAIN_BAR_BOT": [{ "NAME": "D25", "NUM": 3 }],
            "SHEAR_BAR": { "NAME": "D13", "LEG": 3, "DIST": 0.15 },
            "SKIN_BAR_NAME": "",
            "SKIN_BAR_NUM": 0
          },
          "MAIN_BAR_DC_TOP": 0.07,
          "MAIN_BAR_DC_BOT": 0.07,
          "bSAME_SIZE_TOP_BOT": true,
          "bSAME_SIZE_IMJ": true,
          "bSAME_SIZE_LAYER": true
        }
      ]
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

sector_i = {
    "vMAIN_BAR_TOP": [{"NAME": "D25", "NUM": 3}, {"NAME": "D25", "NUM": 3}],
    "vMAIN_BAR_BOT": [{"NAME": "D25", "NUM": 3}],
    "SHEAR_BAR": {"NAME": "D13", "LEG": 3, "DIST": 0.15},
    "SKIN_BAR_NAME": "",
    "SKIN_BAR_NUM": 0,
}
payload = {
    "Assign": {
        "211": {
            "ITEMS": [
                {
                    "ID": 0,
                    "BAR_SECTOR_I": sector_i,
                    "BAR_SECTOR_M": sector_i,
                    "BAR_SECTOR_J": sector_i,
                    "MAIN_BAR_DC_TOP": 0.07,
                    "MAIN_BAR_DC_BOT": 0.07,
                    "bSAME_SIZE_TOP_BOT": True,
                    "bSAME_SIZE_IMJ": True,
                    "bSAME_SIZE_LAYER": True,
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBB", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBB", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBB", headers=HEADERS)
```

<!-- om-fields:59358984494233 -->
**OM 원문 추가 필드 — Modify Beam Rebar Data ([59358984494233](https://support.midasuser.com/hc/en-us/articles/59358984494233))**

공식 글의 Specifications 표 중 위 섹션에 없던 행을 원문 그대로 옮겼습니다.

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
| --- | --- | --- | --- | --- | --- |
| 1.2.1 | [General] Top Rebar | `"MAIN_BAR_TOP"` | object | - | **Required** |
| 1.2.2 | Bottom Rebar | `"MAIN_BAR_BOT"` | object | - | **Required** |
| 1.3.1 | Top Rebar | `"MAIN_BAR_TOP"` | object | - | **Required** |
| 1.3.2 | Bottom Rebar | `"MAIN_BAR_BOT"` | object | - | **Required** |
| 1.4.1 | Top Rebar | `"MAIN_BAR_TOP"` | object | - | **Required** |
| 1.4.2 | Bottom Rebar | `"MAIN_BAR_BOT"` | object | - | **Required** |
| 1.8.1 | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array [integer] | - | Optional |
| 1.8.2 | Specify ID Range | `"TO"` | string | - | Optional |
| 1.8.3 | Structure Group Name | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |

<!-- /om-fields -->


---

## 11. `/db/REBC` — Modify Column Rebar Data (기둥 철근 데이터 수정)

> **기능:** 섹션(`KEY`) 번호별로 콘크리트 기둥의 철근 데이터를 수정합니다. 주철근(`vMAIN_BAR`), 단부/중앙부 전단철근(`SHEAR_BAR_END`/`SHEAR_BAR_CEN`), 띠철근 형식(`HOOP_TYPE`), 보-기둥 접합부 철근 수(`NUM_BAR_BC_JOINT`)를 포함합니다.
>
> ✅ **2026-09-28 공식 개정 반영.** 공식 영문 아티클(`49513980544793`)이 개정되어 `GET`/`PUT`/`DELETE`도 지원하는 것으로 명시되었습니다. 이전 판의 "POST 전용" 표기는 이 개정으로 공식 근거가 없어져 삭제했습니다.

### Input URI

```
{base url}/db/REBC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 규격 enum(`D4`~`D57`)은 `NAME` 문자열로 받습니다.

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 섹션 번호 문자열 (예: \"101\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "ID": { "type": "integer" },
                  "vMAIN_BAR": {
                    "type": "array",
                    "items": {
                      "type": "object",
                      "properties": {
                        "NAME": { "type": "string" },
                        "NUM": { "type": "integer" },
                        "ROW": { "type": "integer" },
                        "D0": { "type": "number" },
                        "bUSE_CORNER": { "type": "boolean" },
                        "NAME_CORNER": { "type": "string" }
                      }
                    }
                  },
                  "SHEAR_BAR_END": { "$ref": "#/definitions/Shear" },
                  "SHEAR_BAR_CEN": { "$ref": "#/definitions/Shear" },
                  "HOOP_TYPE": { "type": "integer", "description": "1=Tied, 2=Spiral" },
                  "bSAME_SPACE_END_CEN": { "type": "boolean" },
                  "NUM_BAR_BC_JOINT": { "type": "integer" }
                }
              }
            }
          }
        }
      }
    }
  },
  "definitions": {
    "Shear": {
      "type": "object",
      "properties": {
        "NAME": { "type": "string" },
        "LEG_Y": { "type": "integer" },
        "LEG_Z": { "type": "integer" },
        "DIST": { "type": "number" }
      }
    }
  }
}
```

### 파라미터

**Root / Item**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | [Root Object] Keyed object (dictionary). Each property name is a section number string (e.g., "1"). | `"Assign"` | Object | — | **Required** |
| 2 | Concrete Column Rebar Items | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID (Sub Section number) | `"ID"` | Integer | — | **Required** |
| 4 | Main rebar list | `"vMAIN_BAR"` | Array[Object] | — | **Required** |
| 5 | Shear rebar list for End Part | `"SHEAR_BAR_END"` | Object | — | **Required** |
| 6 | Shear rebar list for Center Part | `"SHEAR_BAR_CEN"` | Object | — | **Required** |
| 7 | [When "USE_CORNER" is true] Type of Hoop Rebar · Ties: "Ties" · Spirals: "Spirals" | `"HOOP_TYPE"` | Integer (enum) | — | **Required** |
| 8 | Same Rebar Spaces at End and Center (check box option) | `"bSAME_SPACE_END_CEN"` | Boolean | — | **Required** |
| 9 | Number of Rebars for Beam-Column Joint (for specific design code + Special seismic provisions) · Eurocode2:04 · ACI318-14 / ACI318M-14 · ACI318-19 / ACI318M-19 · NSR-10 · NSCP 2015 · KDS41 30 : 2018 · KDS41 20 : 2022 · IS456:2000 | `"NUM_BAR_BC_JOINT"` | Integer | — | **Required** |

**`vMAIN_BAR` 원소**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| a | Rebar size (name) | `"NAME"` | String | — | **Required** |
| b | Total number of rebar | `"NUM"` | Integer | — | **Required** |
| c | Number of column row for rebar | `"ROW"` | Integer | — | **Required** |
| d | Distance from Concrete Face to Center of Rebar | `"D0"` | Number | — | **Required** |
| e | Use Corner rebar | `"bUSE_CORNER"` | Boolean | — | **Required** |
| f | Corner rebar name | `"NAME_CORNER"` | String | — | **Required** |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` 객체 (공통 구조)**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| a | Rebar size (name) | `"NAME"` | String | — | **Required** |
| b | Number of Leg (local Y dir.) | `"LEG_Y"` | Integer | — | **Required** |
| c | Number of Leg (local Z dir.) | `"LEG_Z"` | Integer | — | **Required** |
| d | Distance between rebars | `"DIST"` | Number | — | **Required** |

> ⚠️ **공식 표기 불일치 (2026-10-04 확인).** 공식 표는 콘크리트면 거리 키를 `"DO"`(영문 O), 띠철근 형식 키를 `"HOOP TYPE"`(공백)으로 적었으나, 공식 JSON Schema와 예제는 `"D0"`(숫자 0, `vMAIN_BAR` 원소 안)와 `"HOOP_TYPE"`을 쓴다. 위 표는 스키마·예제를 따랐다.
>
> 공식 표와 영문·한국어 원문을 함께 대조해 다음 표기를 유지합니다.
> - `SHEAR_BAR_END` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49513980544793 요청 예제 「Modify Column Rebar Data」의 `Assign.101.ITEMS.SHEAR_BAR_END`가 `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}`(object)를 사용함.
> - `SHEAR_BAR_CEN` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49513980544793 요청 예제 「Modify Column Rebar Data」의 `Assign.101.ITEMS.SHEAR_BAR_CEN`가 `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}`(object)를 사용함.

### Request / Response JSON

**POST Request Body** (공식 예제)

```json
{
  "Assign": {
    "101": {
      "ITEMS": [
        {
          "ID": 0,
          "vMAIN_BAR": [
            { "NAME": "D22", "NUM": 14, "ROW": 5, "D0": 0.0762, "bUSE_CORNER": false, "NAME_CORNER": "D22" }
          ],
          "SHEAR_BAR_END": { "NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15 },
          "SHEAR_BAR_CEN": { "NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15 },
          "HOOP_TYPE": 1,
          "bSAME_SPACE_END_CEN": true,
          "NUM_BAR_BC_JOINT": 0
        }
      ]
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "101": {
            "ITEMS": [
                {
                    "ID": 0,
                    "vMAIN_BAR": [
                        {"NAME": "D22", "NUM": 14, "ROW": 5, "D0": 0.0762, "bUSE_CORNER": False, "NAME_CORNER": "D22"}
                    ],
                    "SHEAR_BAR_END": {"NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15},
                    "SHEAR_BAR_CEN": {"NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15},
                    "HOOP_TYPE": 1,
                    "bSAME_SPACE_END_CEN": True,
                    "NUM_BAR_BC_JOINT": 0,
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBC", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBC", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBC", headers=HEADERS)
```

<!-- om-fields:59359088215065 -->
**OM 원문 추가 필드 — Modify Column Rebar Data ([59359088215065](https://support.midasuser.com/hc/en-us/articles/59359088215065))**

공식 글의 Specifications 표 중 위 섹션에 없던 행을 원문 그대로 옮겼습니다.

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
| --- | --- | --- | --- | --- | --- |
| 1.1 | [General] Create Sub Section | `"CREATE_SUB_SECTION"` | boolean | false | Optional |
| 1.2 | Main Rebar | `"MAIN_BAR"` | object | - | **Required** |
| 1.2.4 | Corner | `"USE_CORNER"` | boolean | - | **Required** |
| 1.8 | [When "CREATE_SUB_SECTION" is true] Element List | `"ELEMS"` | object | - | **Required** |
| 1.8.1 | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array [integer] | - | Optional |
| 1.8.2 | Specify ID Range | `"TO"` | string | - | Optional |
| 1.8.3 | Structure Group Name | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |

<!-- /om-fields -->


---

## 12. `/db/REBW` — Modify Wall Rebar Data (벽체 철근 데이터 수정)

> **기능:** 벽체 번호별로 철근 데이터를 수정합니다. 수직/수평 철근(`VER_BAR`/`HOR_BAR`), 단부 철근(`END_BAR`/`NUM_END_BAR`), 경계요소 수평 철근(`BE_HOR_BAR`)과 길이(`BE_LENGTH`), 피복 거리(`DW`/`DE`), 두께, 적용 층 목록(`vSTORY_KEY`)을 포함합니다.
>
> ✅ **2026-09-28 공식 개정 반영.** 공식 영문 아티클(`49514033006745`)이 이번 개정으로 본문을 갱신했고, 한글 페이지도 같은 키 집합이 되었습니다. 이전 판의 `CREATE_SUB_WALL_ID`·`STORY`·`VERTICAL_REBAR`·`HORIZONTAL_REBAR`·`END_REBAR` 계열은 공식 문서에 없어 삭제했습니다.

### Input URI

```
{base url}/db/REBW
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 규격 enum(`D4`~`D57`)은 `NAME` 문자열로 받습니다.

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 벽체 번호 문자열 (예: \"1\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "ID": { "type": "integer" },
                  "bUSE_MODEL_THICK": { "type": "boolean" },
                  "THICK": { "type": "number" },
                  "DW": { "type": "number" },
                  "DE": { "type": "number" },
                  "VER_BAR": { "$ref": "#/definitions/Bar" },
                  "HOR_BAR": { "$ref": "#/definitions/Bar" },
                  "END_BAR": { "$ref": "#/definitions/Bar" },
                  "NUM_END_BAR": { "type": "integer" },
                  "BE_HOR_BAR": { "$ref": "#/definitions/Bar" },
                  "BE_LENGTH": { "type": "number" },
                  "vSTORY_KEY": { "type": "array", "items": { "type": "integer" } }
                }
              }
            }
          }
        }
      }
    }
  },
  "definitions": {
    "Bar": {
      "type": "object",
      "properties": {
        "NAME": { "type": "string" },
        "DIST": { "type": "number" }
      }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | [Root Object] Keyed object (dictionary). Each property name is a wall ID string (e.g., "1"). | `"Assign"` | Object | — | **Required** |
| 2 | [General] Wall rebar items. Constraints: · Items: min 1 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID (Sub Section number) | `"ID"` | Integer | — | **Required** |
| 4 | Use Model Thickness | `"bUSE_MODEL_THICK"` | Boolean | — | **Required** |
| 5 | Thickness (Input check-off Use Model Thickness) | `"THICK"` | Number | — | **Required** |
| 6 | Distance from concrete Face to Rebar Center (out of plane) | `"DW"` | Number | — | **Required** |
| 7 | Distance from concrete Face to Rebar Center (In plane) | `"DE"` | Number | — | **Required** |
| 8 | Vertical rebar list | `"VER_BAR"` | Object | — | **Required** |
| 9 | Horizontal rebar list | `"HOR_BAR"` | Object | — | **Required** |
| 10 | End rebar list | `"END_BAR"` | Object | — | **Required** |
| 11 | Number of End rebar | `"NUM_END_BAR"` | Integer | — | **Required** |
| 12 | Boundary Element Hor. Rebar | `"BE_HOR_BAR"` | Object | — | **Required** |
| 13 | Boundary Element Length | `"BE_LENGTH"` | Number | — | **Required** |
| 14 | Story Key List | `"vSTORY_KEY"` | Integer | — | **Required** |

> ⚠️ **공식 표기 불일치 (2026-10-04 확인).** 공식 표는 수직·수평·단부·경계요소 철근의 규격 키를 `"NUM"`(String)으로 적었으나, 공식 JSON Schema와 예제는 `"NAME"`을 쓴다. 위 표는 스키마·예제를 따랐다.
>
> 공식 표와 영문·한국어 원문을 함께 대조해 다음 표기를 유지합니다.
> - `VER_BAR` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49514033006745 요청 예제 「Modify Wall Rebar Data」의 `Assign.1.ITEMS.VER_BAR`가 `{"NAME":"D13","DIST":0.35}`(object)를 사용함.
> - `HOR_BAR` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49514033006745 요청 예제 「Modify Wall Rebar Data」의 `Assign.1.ITEMS.HOR_BAR`가 `{"NAME":"D10","DIST":0.28}`(object)를 사용함.
> - `END_BAR` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49514033006745 요청 예제 「Modify Wall Rebar Data」의 `Assign.1.ITEMS.END_BAR`가 `{"NAME":"D13","DIST":0.1}`(object)를 사용함.
> - `BE_HOR_BAR` 타입(문서 `Object`, 공식 표 `Array [Object]`) — 공식 글 49514033006745 요청 예제 「Modify Wall Rebar Data」의 `Assign.1.ITEMS.BE_HOR_BAR`가 `{"NAME":"","DIST":0.2}`(object)를 사용함.

### Request / Response JSON

**POST Request Body** (공식 예제)

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 0,
          "bUSE_MODEL_THICK": true,
          "THICK": 0,
          "DW": 0.05,
          "DE": 0.05,
          "VER_BAR": { "NAME": "D13", "DIST": 0.35 },
          "HOR_BAR": { "NAME": "D10", "DIST": 0.28 },
          "END_BAR": { "NAME": "D13", "DIST": 0.1 },
          "NUM_END_BAR": 24,
          "BE_HOR_BAR": { "NAME": "", "DIST": 0.2 },
          "BE_LENGTH": 0
        }
      ]
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "ID": 0,
                    "bUSE_MODEL_THICK": True,
                    "THICK": 0,
                    "DW": 0.05,
                    "DE": 0.05,
                    "VER_BAR": {"NAME": "D13", "DIST": 0.35},
                    "HOR_BAR": {"NAME": "D10", "DIST": 0.28},
                    "END_BAR": {"NAME": "D13", "DIST": 0.1},
                    "NUM_END_BAR": 24,
                    "BE_HOR_BAR": {"NAME": "", "DIST": 0.2},
                    "BE_LENGTH": 0,
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBW", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBW", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBW", headers=HEADERS)
```

<!-- om-fields:49514033006745 -->
**OM 원문 추가 필드 — Modify Wall Rebar Data ([49514033006745](https://support.midasuser.com/hc/en-us/articles/49514033006745))**

공식 글의 Specifications 표 중 위 섹션에 없던 행을 원문 그대로 옮겼습니다.

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
| --- | --- | --- | --- | --- | --- |
| 1 | Section No. | `"KEY"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:59359110968345 -->
**OM 원문 추가 필드 — Modify Wall Rebar Data ([59359110968345](https://support.midasuser.com/hc/en-us/articles/59359110968345))**

공식 글의 Specifications 표 중 위 섹션에 없던 행을 원문 그대로 옮겼습니다.

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
| --- | --- | --- | --- | --- | --- |
| 1.4 | [General] End Rebar | `"USE_END_REBAR"` | boolean | false | Optional |
| 1.5 | BE Horizontal Rebar | `"BE_HORIZONTAL_REBAR"` | object | - | Optional |
| 1.6 | Boundary Element Length | `"BOUNDARY_ELEMENT_LENGTH"` | number | 0 | Optional |
| 1.7 | Concrete Face to Center of Rebar (dw, de) | `"CONCRETE_FACE_TO_CENTER_OF_REBAR"` | object | - | **Required** |
| 1.8 | Use Model Thickness | `"USE_MODEL_THICKNESS"` | boolean | true | Optional |
| 1.9 | [When "CREATE_SUB_WALL_ID" is true] Sub Wall ID Read Only | `"SUB_WALL_ID"` | integer | - | **Required** |
| 1.10.1 | Story From | `"FROM"` | string | - | **Required** |
| 1.10.2 | Story To | `"TO"` | string | - | **Required** |
| 1.12 | [When "USE_MODEL_THICKNESS" is false] Thickness | `"THICKNESS"` | number | - | **Required** |

<!-- /om-fields -->


---

## 13. `/db/REBR` — Modify Brace Rebar Data (가새 철근 데이터 수정)

> **기능:** 단면 번호별로 콘크리트 가새(Brace)의 철근 데이터를 수정합니다. 구조는 기둥(REBC)과 유사하나 `USE_CORNER`/`HOOK_TYPE` 없이 주철근(`MAIN_BAR`), 단부/중앙부 전단철근, 피복(`DO`), 후프 타입(`HOOP_TYPE`)으로 구성됩니다.

### Input URI

```
{base url}/db/REBR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 규격 enum(`D4`~`D57`)은 축약.

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 단면 번호 문자열 (예: \"1\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "minItems": 1,
              "items": {
                "type": "object",
                "properties": {
                  "CREATE_SUB_SECTION": { "type": "boolean", "default": false },
                  "ID": { "type": "integer", "description": "read only" },
                  "ELEMS": {
                    "type": "object",
                    "description": "CREATE_SUB_SECTION=true 일 때. KEYS / TO / STRUCTURE_GROUP_NAME 중 택1",
                    "properties": {
                      "KEYS": { "type": "array", "items": { "type": "integer" } },
                      "TO": { "type": "string" },
                      "STRUCTURE_GROUP_NAME": { "type": "string" }
                    }
                  },
                  "MAIN_BAR": {
                    "type": "object",
                    "properties": {
                      "NAME": { "type": "string", "description": "D4~D57" },
                      "NUM": { "type": "integer", "description": "min 4" },
                      "ROW": { "type": "integer" }
                    }
                  },
                  "SHEAR_BAR_END": {
                    "type": "object",
                    "properties": {
                      "NAME": { "type": "string", "description": "D4~D57" },
                      "LEG_Y": { "type": "integer" },
                      "LEG_Z": { "type": "integer" },
                      "DIST": { "type": "number" }
                    }
                  },
                  "SHEAR_BAR_CEN": {
                    "type": "object",
                    "properties": {
                      "NAME": { "type": "string", "description": "D4~D57" },
                      "LEG_Y": { "type": "integer" },
                      "LEG_Z": { "type": "integer" },
                      "DIST": { "type": "number" }
                    }
                  },
                  "DO": { "type": "number", "description": "Concrete face to center of rebar" },
                  "HOOP_TYPE": {
                    "type": "string",
                    "default": "Ties",
                    "oneOf": [
                      { "title": "Ties", "const": "Ties" },
                      { "title": "Spirals", "const": "Spirals" }
                    ]
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | [Root Object] Keyed object (dictionary). Each property name is a section number string (e.g., "1"). | `"Assign"` | Object | — | **Required** |
| 1 | [General] Concrete brace rebar items. Constraints: · Items: min 1 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | [General] Create Sub Section | `"CREATE_SUB_SECTION"` | Boolean | `false` | Optional |
| (2) | [General] Main Rebar | `"MAIN_BAR"` | Object | — | **Required** |
| (2)a | [General] Main Rebar Size · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| (2)b | [General] Numbers | `"NUM"` | Integer | — | **Required** |
| (2)c | [General] Rows | `"ROW"` | Integer | — | **Required** |
| (3) | [General] Shear Bar End | `"SHEAR_BAR_END"` | Object | — | **Required** |
| (4) | [General] Shear Bar Center | `"SHEAR_BAR_CEN"` | Object | — | **Required** |
| (5) | [General] Concrete Face to Center of Rebar (do) | `"DO"` | Number | — | **Required** |
| (6) | [General] Type of Hoop Rebar · Ties: "Ties" · Spirals: "Spirals" | `"HOOP_TYPE"` | String | `"Ties"` | Optional |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` 객체 (공통 구조)**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| a | [General] End Hoop Rebar Size / Center Hoop Rebar Size · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| b | [General] End(I & J) y / Center(M) y | `"LEG_Y"` | Integer | — | **Required** |
| c | [General] End(I & J) z / Center(M) z | `"LEG_Z"` | Integer | — | **Required** |
| d | [General] Distance between rebars End(I & J) @ / Distance between rebars. Center(M) @ | `"DIST"` | Number | — | **Required** |

**`CREATE_SUB_SECTION == true` 일 때 — `ELEMS` (KEYS / TO / STRUCTURE_GROUP_NAME 중 택1)**

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| (1) | [When "CREATE_SUB_SECTION" is true] Sub Section ID Read Only | `"ID"` | Integer | — | Optional |
| a | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array[Integer] | — | Optional |
| b | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify ID Range | `"TO"` | String | — | Optional |
| c | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Structure Group Name | `"STRUCTURE_GROUP_NAME"` | String | — | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "CREATE_SUB_SECTION": false,
          "MAIN_BAR": { "NAME": "D22", "NUM": 4, "ROW": 2 },
          "SHEAR_BAR_END": { "NAME": "D7", "LEG_Y": 2, "LEG_Z": 2, "DIST": 300 },
          "SHEAR_BAR_CEN": { "NAME": "D22", "LEG_Y": 3, "LEG_Z": 3, "DIST": 300 },
          "DO": 0.05,
          "HOOP_TYPE": "Spirals"
        }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "REBR": {
    "1": {
      "ITEMS": [
        {
          "CREATE_SUB_SECTION": false,
          "MAIN_BAR": { "NAME": "D22", "NUM": 4, "ROW": 2 },
          "SHEAR_BAR_END": { "NAME": "D7", "LEG_Y": 2, "LEG_Z": 2, "DIST": 300 },
          "SHEAR_BAR_CEN": { "NAME": "D22", "LEG_Y": 3, "LEG_Z": 3, "DIST": 300 },
          "DO": 0.05,
          "HOOP_TYPE": "Spirals"
        }
      ]
    }
  }
}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "CREATE_SUB_SECTION": False,
                    "MAIN_BAR": {"NAME": "D22", "NUM": 4, "ROW": 2},
                    "SHEAR_BAR_END": {"NAME": "D7", "LEG_Y": 2, "LEG_Z": 2, "DIST": 300},
                    "SHEAR_BAR_CEN": {"NAME": "D22", "LEG_Y": 3, "LEG_Z": 3, "DIST": 300},
                    "DO": 0.05,
                    "HOOP_TYPE": "Spirals",
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBR", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBR", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBR", headers=HEADERS)
```

---

## 14. `/db/ULCT` — Underground Load Combination Type (지하 하중조합 타입)

> **기능:** 부재별로 지하 하중조합(Underground Loads) 적용 여부를 지정합니다.
>
> 2026-12-07 공식 원문의 Input URI가 `db/ULCT`로 정정되어 이 절의 주소와 일치합니다(article id
> `49513792356505`). 이전에는 본문이 en-us·ko·ja 모두 `db/LTSR`이었고(바로 위 행 [Limiting
> Slenderness Ratio ↗](https://support.midasuser.com/hc/en-us/articles/49513681377689) 글의 주소),
> 이 저장소는 공식 목차(Design 8행)와 필드를 근거로 `/db/ULCT`로 적어 두었습니다. 설계코드
> 네임스페이스의 같은 기능(`DESIGN/STEEL/KDS-41-30-2022/ULCT`, `DESIGN/RC/KDS-41-20-2022/ULCT`)은
> 별개 아티클입니다.

### Input URI

```
{base url}/db/ULCT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### 파라미터

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
| --- | --- | --- | --- | --- | --- |
| 1 | Assign Member · For Underground Loads : true · For None-underground Loads : false | `"bUNDERLOADTYPE"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT Request Body** (키는 부재 번호)

```json
{"Assign": {"2": {"bUNDERLOADTYPE": true}, "397": {"bUNDERLOADTYPE": false}}}
```

### Python 예제

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {"Assign": {"2": {"bUNDERLOADTYPE": True}, "397": {"bUNDERLOADTYPE": False}}}
res = requests.post(f"{BASE_URL}/db/ULCT", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/ULCT", headers=HEADERS).json())
```

---

## End-to-End Workflow

아래 스크립트는 설계 입력 DB를 순서대로 구성하는 전형적인 흐름을 보여줍니다:
**RC 설계 코드 설정(DCON) → 강재 설계 코드 설정(DSTL) → 설계 부재 배정(MEMB) → 비지지 길이 설정(LENG) → 기둥 철근 배정(REBC)** 후, 한 항목을 다시 조회(GET)하여 검증합니다. 마지막에 간단한 CRUD 헬퍼도 포함합니다.

```python
import requests

# ─────────────────────────────────────────────
# 공통 설정
# ─────────────────────────────────────────────
BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (교량: /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}


def api(method, uri, body=None):
    """DB 엔드포인트용 간단 CRUD 헬퍼."""
    url = f"{BASE_URL}{uri}"
    res = requests.request(method, url, headers=HEADERS, json=body)
    print(f"[{method:6}] {uri:12} -> {res.status_code}")
    try:
        return res.json()
    except ValueError:
        return res.text


# ─────────────────────────────────────────────
# 1) RC 설계 코드 설정 (DCON)
# ─────────────────────────────────────────────
api("POST", "/db/DCON", {"Assign": {"1": {"DGNCODE": "KCI-USD12"}}})

# ─────────────────────────────────────────────
# 2) 강재 설계 코드 설정 (DSTL)
# ─────────────────────────────────────────────
api("POST", "/db/DSTL", {"Assign": {"1": {"DGNCODE": "AISC(16th)-LRFD22"}}})

# ─────────────────────────────────────────────
# 3) 설계 부재 배정 (MEMB) — 여러 요소를 하나의 설계 부재로 묶음
#    ※ 실제 배정 '작업'은 /ope/MEMB (15장). 여기서는 DB 레코드 저장.
# ─────────────────────────────────────────────
api("POST", "/db/MEMB", {
    "Assign": {
        "1": {"AELEM": [36, 48, 46, 49, 47]},
        "2": {"AELEM": [32, 43], "bREVERSE": True},
    }
})

# ─────────────────────────────────────────────
# 4) 비지지 길이 설정 (LENG)
# ─────────────────────────────────────────────
api("POST", "/db/LENG", {
    "Assign": {
        "1": {"LY": 9.464111, "LZ": 4, "LB": 4,
              "bNOTUSE": False, "bAUTOCALC": False, "LT": 9.464111}
    }
})

# ─────────────────────────────────────────────
# 5) 기둥 철근 배정 (REBC)
# ─────────────────────────────────────────────
api("POST", "/db/REBC", {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "ID": 0,
                    "vMAIN_BAR": [
                        {"NAME": "D19", "NUM": 8, "ROW": 3, "D0": 0.04,
                         "bUSE_CORNER": False, "NAME_CORNER": "D19"}
                    ],
                    "SHEAR_BAR_END": {"NAME": "D10", "LEG_Y": 2, "LEG_Z": 2, "DIST": 0.1},
                    "SHEAR_BAR_CEN": {"NAME": "D10", "LEG_Y": 2, "LEG_Z": 2, "DIST": 0.2},
                    "HOOP_TYPE": 1,
                    "bSAME_SPACE_END_CEN": False,
                    "NUM_BAR_BC_JOINT": 0,
                }
            ]
        }
    }
})

# ─────────────────────────────────────────────
# 6) 검증: 기둥 철근 레코드를 다시 조회
# ─────────────────────────────────────────────
result = api("GET", "/db/REBC")
print("검증 결과 (REBC):", result)

# ─────────────────────────────────────────────
# (선택) CRUD 예시 — 수정/삭제
# ─────────────────────────────────────────────
# api("PUT",    "/db/DCON", {"Assign": {"1": {"DGNCODE": "ACI318-19"}}})
# api("DELETE", "/db/LENG")
```
