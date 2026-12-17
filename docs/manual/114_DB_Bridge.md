# 114. DB – Bridge Specialization Results

> **대상 제품:** MIDAS Civil NX (교량 특화)  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **인증 헤더:** `MAPI-Key: <발급된 키>`  
> **출처:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

이 파트는 교량 특화 결과 설정을 다룹니다. 공식 목차의 **Bridge Specialization Results** 묶음과 같으며, 거더 다이어그램(Girder Diagram) 정의, 캠버 제어(General / FCM Camber), 케이블 미지하중계수 제약(Unknown Load Factor Constraints), 시간이력 스마트 그래프(`db/THR*`), 수화열 결과 그래프(`db/HHND`)를 포함합니다.

---

## Endpoint 목록

| No. | Endpoint | 기능 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/GSBG`](#1-dbgsbg--bridge-girder-diagrams) | 교량 거더 다이어그램 | POST, GET, PUT, DELETE |
| 2 | [`/db/GCMB`](#2-dbgcmb--general-camber-control) | 일반 캠버 제어 | POST, GET, PUT, DELETE |
| 3 | [`/db/CAMB`](#3-dbcamb--fcm-camber-control) | FCM 캠버 제어 | POST, GET, PUT, DELETE |
| 4 | [`/db/ULFC`](#4-dbulfc--cable-control--unknown-load-factor-constraints) | 케이블 제어 – 미지하중계수 제약 | POST, GET, PUT, DELETE |
| 5 | [`/db/THRE`](#5-dbthre--element-force-smart-graph) | 시간이력 스마트 그래프 – 요소 부재력 | POST, GET, PUT, DELETE |
| 6 | [`/db/THRG`](#6-dbthrg--general-link-smart-graph) | 시간이력 스마트 그래프 – 일반링크 | POST, GET, PUT, DELETE |
| 7 | [`/db/THRI`](#7-dbthri--inelastic-hinge-smart-graph) | 시간이력 스마트 그래프 – 비탄성 힌지 | POST, GET, PUT, DELETE |
| 8 | [`/db/THRS`](#8-dbthrs--seismic-devices-smart-graph) | 시간이력 스마트 그래프 – 지진 장치 | POST, GET, PUT, DELETE |
| 9 | [`/db/HHND`](#9-dbhhnd--heat-of-hydration-result-graph) | 수화열 해석 결과 그래프 | POST, GET, PUT, DELETE |

> 거더 다이어그램 **이미지 생성** 명령 `/ope/GSBG`는 OPE 엔드포인트이므로 [201장 19절](./201_OPE.md#19-opegsbg--bridge-girder-diagram-image-generation)에 있습니다.

---

## 1. `/db/GSBG` — Bridge Girder Diagrams

> **기능:** 교량 거더(Bridge Girder) 요소 그룹에 대한 결과 다이어그램(보 응력 또는 보 부재력/모멘트)을 정의합니다. 결과 타입에 따라 응력 성분(`BSTRSCOMP`) 또는 부재력 성분(`MOMENT_COMP`)을 지정합니다.

### Input URI

```
{base url}/db/GSBG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "GSBG": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "Name", "type": "string" },
      "BATCH": { "description": "Is Batch Boolean", "type": "boolean" },
      "BODY_ELEM_GRUP_K": { "description": "Body Element Group_K", "type": "integer" },
      "ALLSTAGE": { "description": "Is All Stage Boolean", "type": "boolean" },
      "BSTRSCOMP": { "description": "TODO: BSTRSCOMP", "type": "integer" },
      "BSTRSCOMP_SUB": { "description": "TODO: BSTRSCOMP_SUB", "type": "integer" },
      "MOMENT_COMP": { "description": "TODO: MOMENT_COMP", "type": "integer" },
      "_7TH_DOF_TYPE": { "description": "TODO: 7TH_DOF_TYPE", "type": "integer" },
      "DGRM_TYPE": { "description": "TODO: DGRM_TYPE", "type": "integer" },
      "SCALEFACTOR": { "description": "Scale", "type": "number" }
    }
  }
}
```

### Parameters

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Group Name | `"NAME"` | String | — | **Required** |
| 2 | Batch | `"BATCH"` | Boolean | `true` | **Required** |
| 3 | Bridge Girder Element Group | `"BODY_ELEM_GRUP_K"` | Integer | — | **Required** |
| 4 | Generation Option · Current Stage-Step: false · Stages(Last Step): true | `"ALLSTAGE"` | Boolean | `false` | Optional |
| 5 | Type of Result · Beam Stresses: 0 · Beam Forces/Moments: 1 | `"DGRM_TYPE"` | Integer | `0` | Optional |
| 6 | [When Type of Result is Beam Stresses] Beam Stresses Components · Sax: 0 · +Sby: 1 · -Sby: 2 · +Sbz: 3 · -Sbz: 4 · Combined: 5 · 7th DOF: 6 | `"BSTRSCOMP"` | Integer | `0` | Optional |
| 7 | [When Type of Result is Beam Stresses] Location for the Display of Stress · When Beam Stresses Components is 7th DOF · Maximum: 0 · 1(-y, +z): 1 · 2(+y, +z): 2 · 3(+y, -z): 3 · 4(-y, -z): 4 | `"BSTRSCOMP_SUB"` | Integer | `0` | Optional |
| 8 | [When Type of Result is Beam Stresses] 7th DOF Type · When Beam Stresses Components is 7th DOF · Sax(Warping): 0 · Ssy(Mt): 1 · Ssy(Mw): 2 · Ssz(Mt): 3 · Ssz(Mw): 4 · Combined(Ssy): 5 · Combined(Ssz): 6 | `"_7TH_DOF_TYPE"` | Integer | `0` | Optional |
| 9 | [When Type of Result is Beam Forces/Moments] Beam Forces/Moments Components · Fx: 0 · Fy: 1 · Fz: 2 · Mx: 3 · My: 4 · Mz: 5 · Mb: 6 · Mt: 7 · Mw: 8 | `"MOMENT_COMP"` | Integer | `0` | Optional |
| 10 | [When Type of Result is Beam Forces/Moments] Scale | `"SCALEFACTOR"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body — 보 응력(Beam Stresses)**

```json
{
  "Assign": {
    "1": {
      "NAME": "Dgrm Group1",
      "BATCH": true,
      "BODY_ELEM_GRUP_K": 1,
      "ALLSTAGE": false,
      "DGRM_TYPE": 0,
      "BSTRSCOMP": 6,
      "BSTRSCOMP_SUB": 3,
      "_7TH_DOF_TYPE": 0,
      "SCALEFACTOR": 1
    }
  }
}
```

**POST / PUT Request Body — 보 부재력/모멘트(Beam Forces/Moments)**

```json
{
  "Assign": {
    "2": {
      "NAME": "Dgrm Group2",
      "BATCH": true,
      "BODY_ELEM_GRUP_K": 2,
      "ALLSTAGE": true,
      "DGRM_TYPE": 1,
      "MOMENT_COMP": 4,
      "SCALEFACTOR": 1
    }
  }
}
```

**GET Response Body**

```json
{
  "GSBG": {
    "1": {
      "NAME": "Dgrm Group1",
      "BATCH": true,
      "BODY_ELEM_GRUP_K": 1,
      "ALLSTAGE": false,
      "DGRM_TYPE": 0,
      "BSTRSCOMP": 6,
      "BSTRSCOMP_SUB": 3,
      "_7TH_DOF_TYPE": 0,
      "SCALEFACTOR": 1
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 거더 다이어그램 2종 생성 (응력 / 부재력) ─────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "Dgrm Group1",
            "BATCH": True,
            "BODY_ELEM_GRUP_K": 1,
            "ALLSTAGE": False,
            "DGRM_TYPE": 0,          # 보 응력
            "BSTRSCOMP": 6,          # 7th DOF
            "BSTRSCOMP_SUB": 3,      # 응력 위치 3(+y,-z)
            "_7TH_DOF_TYPE": 0,      # Sax(Warping)
            "SCALEFACTOR": 1
        },
        "2": {
            "NAME": "Dgrm Group2",
            "BATCH": True,
            "BODY_ELEM_GRUP_K": 2,
            "ALLSTAGE": True,        # 전체 단계(마지막 스텝)
            "DGRM_TYPE": 1,          # 보 부재력/모멘트
            "MOMENT_COMP": 4,        # My
            "SCALEFACTOR": 1
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/GSBG", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 거더 다이어그램 조회 ──────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/GSBG", headers=HEADERS)
for key, val in resp.json().get("GSBG", {}).items():
    dtype = "응력" if val["DGRM_TYPE"] == 0 else "부재력"
    print(f"  [{key}] {val['NAME']} ({dtype})")
```

---

## 2. `/db/GCMB` — General Camber Control

> **기능:** 시공단계 그룹별 캠버(Camber) 기준을 정의합니다. 각 구조 그룹에 대해 캠버 방향(±DX/±DY)을 지정하며, 시작점을 0으로 설정하는 옵션을 제공합니다.

### Input URI

```
{base url}/db/GCMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "GCMB": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "bSTART_PT_ZERO": { "description": "StartPtZero", "type": "boolean" },
      "GCMB_BASE_ITEMS": {
        "description": "GcmbBaseItems",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "GRUP_NAME": { "description": "GroupName", "type": "string" },
            "DIRECTION": { "description": "Dir", "type": "string" }
          }
        }
      }
    }
  }
}
```

### Parameters

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Set Start Point Zero | `"bSTART_PT_ZERO"` | Boolean | `true` | Optional |
| 2 | General Camber Base Items · Insert data as object | `"GCMB_BASE_ITEMS"` | Array [Object] | — | **Required** |
| 2-1 | └ 구조 그룹 이름 | `GCMB_BASE_ITEMS[].GRUP_NAME` | String | — | **Required** |
| 2-2 | └ 방향 · `"+DX"` / `"-DX"` / `"+DY"` / `"-DY"` | `GCMB_BASE_ITEMS[].DIRECTION` | String | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "bSTART_PT_ZERO": true,
      "GCMB_BASE_ITEMS": [
        { "GRUP_NAME": "CS_0", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_1", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_2", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_3", "DIRECTION": "+DX" }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "GCMB": {
    "1": {
      "bSTART_PT_ZERO": true,
      "GCMB_BASE_ITEMS": [
        { "GRUP_NAME": "CS_0", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_1", "DIRECTION": "+DX" }
      ]
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 시공단계 그룹별 캠버 방향 일괄 설정 ──────────────────────
stage_groups = [f"CS_{i}" for i in range(19)]   # CS_0 ~ CS_18
payload = {
    "Assign": {
        "1": {
            "bSTART_PT_ZERO": True,
            "GCMB_BASE_ITEMS": [
                {"GRUP_NAME": g, "DIRECTION": "+DX"} for g in stage_groups
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/GCMB", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 캠버 기준 조회 ────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/GCMB", headers=HEADERS)
data = resp.json().get("GCMB", {})
for key, val in data.items():
    print(f"  [{key}] StartPtZero={val['bSTART_PT_ZERO']}, 항목수={len(val['GCMB_BASE_ITEMS'])}")
```

---

## 3. `/db/CAMB` — FCM Camber Control

> **기능:** FCM(Free Cantilever Method, 캔틸레버 가설공법) 교량의 캠버를 제어합니다. 거더 요소 그룹, 지점 노드 그룹, 키 세그먼트(Key Segment) 요소 그룹을 지정합니다.

### Input URI

```
{base url}/db/CAMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "CAMB": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "BODY_GROUP_NAME": { "description": "BodyElementGroupName", "type": "string" },
      "SUPP_GROUP_NAME": { "description": "SupportNodeGroup_KName", "type": "string" },
      "KEYSEG_GROUP_NAME": { "description": "KeySegGroupName", "type": "string" }
    }
  }
}
```

### Parameters

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Bridge Girder Element Group | `"BODY_GROUP_NAME"` | String | — | **Required** |
| 2 | Support Node Group | `"SUPP_GROUP_NAME"` | String | — | **Required** |
| 3 | Key Segment Element Group | `"KEYSEG_GROUP_NAME"` | String | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "BODY_GROUP_NAME": "FSM",
      "SUPP_GROUP_NAME": "PSC-BN",
      "KEYSEG_GROUP_NAME": "Key-SegK1~K5"
    }
  }
}
```

**GET Response Body**

```json
{
  "CAMB": {
    "1": {
      "BODY_GROUP_NAME": "FSM",
      "SUPP_GROUP_NAME": "PSC-BN",
      "KEYSEG_GROUP_NAME": "Key-SegK1~K5"
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: FCM 캠버 제어 설정 ───────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "BODY_GROUP_NAME": "FSM",              # 거더 요소 그룹
            "SUPP_GROUP_NAME": "PSC-BN",           # 지점 노드 그룹
            "KEYSEG_GROUP_NAME": "Key-SegK1~K5"    # 키 세그먼트 그룹
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/CAMB", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: FCM 캠버 제어 조회 ────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CAMB", headers=HEADERS)
print("GET:", resp.json())
```

---

## 4. `/db/ULFC` — Cable Control – Unknown Load Factor Constraints

> **기능:** 케이블 교량의 미지하중계수(Unknown Load Factor) 해석에 사용할 제약조건을 정의합니다. 반력·변위·트러스력·보력에 대해 등호(Equality) 또는 부등호(Inequality, 상·하한) 조건을 지정합니다.

### Input URI

```
{base url}/db/ULFC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "ULFC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "ConstraintName", "type": "string" },
      "TYPE": { "description": "ConstraintType", "type": "string" },
      "OBJ_ID": { "description": "ObjectID", "type": "integer" },
      "POINT": { "description": "nPoint", "type": "integer" },
      "COMP": { "description": "Component", "type": "integer" },
      "EQ": { "description": "EqualityConditionBoolean", "type": "boolean" },
      "bVALUE": { "description": "ValueBoolean", "type": "boolean" },
      "VALUE": { "description": "ValueDouble", "type": "number" },
      "OtherObject": { "description": "OtherObject", "type": "integer" },
      "bUB": { "description": "UpperBoundBoolean", "type": "boolean" },
      "UB_VALUE": { "description": "UpperBoundValue", "type": "number" },
      "bLB": { "description": "LowerBoundBoolean", "type": "boolean" },
      "LB_VALUE": { "description": "LowerBoundValue", "type": "number" }
    }
  }
}
```

### Parameters

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Constraint Name | `"NAME"` | String | — | **Required** |
| 2 | Constraint Type · Reaction: "REAC" · Displacement: "DISP" · Truss Force: "TRUSS" · Beam Force: "BEAM" | `"TYPE"` | String | — | **Required** |
| 3 | Element/Node ID | `"OBJ_ID"` | Integer | — | **Required** |
| 4 | Point · When "TYPE" is Beam Force / I-end: 0 / 1/4: 1 / 2/4: 2 / 3/4: 3 / J-end: 4 | `"POINT"` | Integer | — | **Required** |
| 5 | Component · Reaction & Beam Force/Displacement/Truss / FX/DX/I-end: 0 / FY/DY/J-end: 1 / FZ/DZ: 2 / MX/RX: 3 / MY/RY: 4 / MZ/RZ: 5 | `"COMP"` | Integer | — | **Required** |
| 6 | Equality/Inequality Condition · Equality: true · Inequality: false | `"EQ"` | Boolean | `false` | Optional |
| **등호(Equality) 조건 (`EQ=true`)** |
| 7 | [Equality Condition] Check Value | `"bVALUE"` | Boolean | `false` | Optional |
| 8 | [Equality Condition] Value Double | `"VALUE"` | Number | — | **Required** |
| 9 | [Equality Condition] Other Object · When "bValue" is False | `"OtherObject"` | Integer | `0` | Optional |
| **부등호(Inequality) 조건 (`EQ=false`)** |
| 7 | [Inequality Condition] Check Upper Bound | `"bUB"` | Boolean | `false` | Optional |
| 8 | [Inequality Condition] Upper Bound Value | `"UB_VALUE"` | Number | — | **Required** |
| 9 | [Inequality Condition] Check Lower Bound | `"bLB"` | Boolean | `false` | Optional |
| 10 | [Inequality Condition] Lower Bound Value | `"LB_VALUE"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "2": {
      "NAME": "Ele-03",
      "TYPE": "BEAM",
      "OBJ_ID": 3,
      "POINT": 1,
      "COMP": 4,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": -220,
      "bLB": true,
      "LB_VALUE": -230
    },
    "3": {
      "NAME": "Node-07",
      "TYPE": "REAC",
      "OBJ_ID": 7,
      "POINT": 4,
      "COMP": 1,
      "EQ": true,
      "bVALUE": true,
      "VALUE": 500,
      "OtherObject": 0
    },
    "4": {
      "NAME": "Ele-11",
      "TYPE": "DISP",
      "OBJ_ID": 11,
      "POINT": 4,
      "COMP": 2,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": -0.05,
      "bLB": true,
      "LB_VALUE": 0.05
    },
    "7": {
      "NAME": "Node106",
      "TYPE": "DISP",
      "OBJ_ID": 106,
      "POINT": 0,
      "COMP": 0,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": 0.0001,
      "bLB": true,
      "LB_VALUE": -0.0001
    }
  }
}
```

**GET Response Body**

```json
{
  "ULFC": {
    "2": {
      "NAME": "Ele-03",
      "TYPE": "BEAM",
      "OBJ_ID": 3,
      "POINT": 1,
      "COMP": 4,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": -220,
      "bLB": true,
      "LB_VALUE": -230
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 미지하중계수 제약조건 정의 (부등호 + 등호 혼합) ──────────
payload = {
    "Assign": {
        # 부등호: 보 요소 3번 I단 부근 My를 -230 ~ -220 범위로 제약
        "2": {
            "NAME": "Ele-03", "TYPE": "BEAM", "OBJ_ID": 3,
            "POINT": 1, "COMP": 4, "EQ": False,
            "bUB": True, "UB_VALUE": -220,
            "bLB": True, "LB_VALUE": -230
        },
        # 등호: 노드 7번 반력 FY를 500으로 제약
        "3": {
            "NAME": "Node-07", "TYPE": "REAC", "OBJ_ID": 7,
            "POINT": 4, "COMP": 1, "EQ": True,
            "bVALUE": True, "VALUE": 500, "OtherObject": 0
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/ULFC", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 제약조건 조회 ─────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/ULFC", headers=HEADERS)
for key, val in resp.json().get("ULFC", {}).items():
    cond = "등호" if val.get("EQ") else "부등호"
    print(f"  [{key}] {val['NAME']} ({val['TYPE']}) {cond} 제약")
```

---

## 시간이력 스마트 그래프 공통 사항 (5~8절)

시간이력 결과를 **스마트 그래프(Smart Graph)** 로 추출하기 위한 정의 레코드를 생성/조회/수정/삭제하는 **CRUD DB 엔드포인트**입니다. [405장](./405_POST_TH_HY_Pushover.md)의 결과 텍스트·테이블과 달리, 5~8절의 엔드포인트는 "어떤 요소·성분을 그래프로 뽑을지"를 데이터베이스에 등록합니다.

### 공통 사항

| 메서드 | 동작 | URL |
|--------|------|-----|
| `POST` | 생성/갱신 (`"Assign"` 바디, ID 키) | `{base url}/db/THR*` |
| `GET` | 전체 조회 | `{base url}/db/THR*` |
| `GET` | 특정 ID 조회 | `{base url}/db/THR*/{id}` |
| `PUT` | 수정 (`"Assign"` 바디, ID 키) | `{base url}/db/THR*` |
| `DELETE` | 삭제 (특정 ID) | `{base url}/db/THR*/{id}` |

> **참고**
> - 요청 바디는 `"Assign"` 객체 아래에 **레코드 ID(문자열 키)** 로 항목을 정의합니다.
> - `GET` 응답은 URI 이름(`THRE`/`THRG`/`THRI`/`THRS`)을 최상위 키로 하여 ID별 레코드를 반환합니다.
> - `GET`은 URL 경로에 ID를 붙여 개별 조회할 수 있고, `DELETE`는 특정 ID를 삭제합니다.
> - `THIS_NAME`은 대상 **시간이력 하중케이스(Time History Load Case)** 이름입니다.

---

## 5. `/db/THRE` — Element Force Smart Graph

> **기능:** 요소 부재력(Element Force)을 시간이력 스마트 그래프로 추출하기 위한 레코드를 정의합니다.

### Input URI

```
{base url}/db/THRE
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 속성

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Time History Load Cases | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Element · Beam: 0 · Truss: 1 · Wall: 2 | `"TYPE_ELEMENT"` | Integer | — | **Required** |
| 3 | Element No. | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | Name of Story · When "THIS_ELEMENT" is 2 (Wall) | `"STORY_NAME"` | String | Blank | Optional |
| 5 | Type of Result · Force: 0 | `"TYPE_RES"` | Integer | `0` | Optional |
| 6 | Location · I-end/Top: 0 · J-end/Bottom : 1 | `"LOCATION"` | Integer | `0` | Optional |
| 7 | Component · Axial: 0 · Shear-y: 1 · Shear-z: 2 · Torsion: 3 · Moment-y: 4 · Moment-z: 5 | `"COMP"` | Integer | `0` | Optional |

> ⚠️ 2026-12-17 확인 (article id `39236753314073`, en-us·ko 본문 동일): 공식 Specifications 표는 2번 Key와
> 4번 설명의 조건을 `"THIS_ELEMENT"`로 적지만, 같은 글의 JSON Schema와 요청 예제는 `"TYPE_ELEMENT"`를 씁니다.
> 예제 우선 원칙에 따라 Key는 `TYPE_ELEMENT`로 적고, 설명은 원문 문구 그대로 둡니다.

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 102,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    }
  }
}
```

**GET Response Body**

```json
{
  "THRE": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 102,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 보 요소 102번의 축력(Axial, I단) 스마트 그래프 정의 ──────
payload = {
    "Assign": {
        "1": {
            "THIS_NAME": "HIST1",      # 시간이력 하중케이스명
            "TYPE_ELEMENT": 0,          # 0=Beam
            "PROPERTY_KEY": 102,        # 요소 번호
            "STORY_NAME": "",
            "TYPE_RES": 0,              # 0=Force
            "LOCATION": 0,              # 0=I-end/Top
            "COMP": 0,                  # 0=Axial
        }
    }
}
requests.post(f"{BASE_URL}/db/THRE", json=payload, headers=HEADERS)

# ── GET: 정의된 요소 부재력 스마트 그래프 전체 조회 ───────────────
res = requests.get(f"{BASE_URL}/db/THRE", headers=HEADERS).json()
for gid, rec in res.get("THRE", {}).items():
    print(f"  [{gid}] elem {rec['PROPERTY_KEY']} COMP={rec['COMP']}")

# ── DELETE: 1번 레코드 삭제 ───────────────────────────────────────
requests.delete(f"{BASE_URL}/db/THRE/1", headers=HEADERS)
```

---

## 6. `/db/THRG` — General Link Smart Graph

> **기능:** 일반 링크(General Link) 결과를 시간이력 스마트 그래프로 추출하기 위한 레코드를 정의합니다.

### Input URI

```
{base url}/db/THRG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 속성

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Name | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Result · Force-Deformation: 0 · Force: 1 · Deformation: 2 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | Location · i-end: 0 · j-end: 1 | `"LOCATION"` | Integer | `0` | Optional |
| 4 | Component · Force-Deformation/Force/Deformation / Fx-Dx / Fx / Dx: 0 / Fy-Dy / Fy / Dy: 1 / Fz-Dz / Fz / Dz: 2 / Mx-Rx / Mx / Rx: 3 / My-Ry / My / Ry: 4 / Mz-Rz / Mz / Rz: 5 | `"COMP"` | Integer | `0` | Optional |
| 5 | General Link Number | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ 2026-08-26 확인 (article id `35992341376025`): 공식 Specifications 표는 `COMP` enum을
> `Fx(NL): 0 / Fy: 1 / Fz: 2` 3개까지만 기재하고 있으나(표 자체의 누락으로 보임), 동일 구조를
> 쓰는 [7절 Inelastic Hinge Smart Graph](#7-dbthri--inelastic-hinge-smart-graph)의 공식
> Specifications 표에는 `Mx-Rx/Mx/Rx: 3`·`My-Ry/My/Ry: 4`·`Mz-Rz/Mz/Rz: 5`까지 6개 전체가
> 실려 있고, 7절의 Request 예제도 실제로 `COMP: 4`를 사용합니다. 형제 엔드포인트로 교차확인해
> 6개 전체를 유지합니다.

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 4
    }
  }
}
```

**GET Response Body**

```json
{
  "THRG": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 4
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 일반링크 1,4번의 힘-변형(Fx-Dx) 스마트 그래프 정의 ───────
payload = {
    "Assign": {
        "1": {"THIS_NAME": "HIST1", "TYPE_RES": 0, "LOCATION": 0, "COMP": 0, "GENERAL_LINK": 1},
        "2": {"THIS_NAME": "HIST1", "TYPE_RES": 0, "LOCATION": 0, "COMP": 0, "GENERAL_LINK": 4},
    }
}
requests.post(f"{BASE_URL}/db/THRG", json=payload, headers=HEADERS)

# ── PUT: 2번 레코드를 Deformation(Dy)으로 수정 ────────────────────
requests.put(f"{BASE_URL}/db/THRG", headers=HEADERS, json={
    "Assign": {"2": {"THIS_NAME": "HIST1", "TYPE_RES": 2, "LOCATION": 0, "COMP": 1, "GENERAL_LINK": 4}}
})

# ── GET: 특정 ID(1번) 조회 ────────────────────────────────────────
print(requests.get(f"{BASE_URL}/db/THRG/1", headers=HEADERS).json())
```

---

## 7. `/db/THRI` — Inelastic Hinge Smart Graph

> **기능:** 비탄성 힌지(Inelastic Hinge) 결과를 시간이력 스마트 그래프로 추출하기 위한 레코드를 정의합니다.

### Input URI

```
{base url}/db/THRI
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 속성

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Name | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Element · Beam: 0 · Truss: 1 · General Link: 3 | `"TYPE_ELEMENT"` | Integer | `0` | Optional |
| 3 | Select Element | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | Name of Story | `"STORY_NAME"` | String | Blank | Optional |
| 5 | Type of Result · Force-Deformation: 0 · Force: 1 · Deformation: 2 | `"TYPE_RES"` | Integer | `0` | Optional |
| 6 | Location · 1-Pos: 0 · 2-Pos: 1 · 3-Pos: 2 | `"LOCATION"` | Integer | `0` | Optional |
| 7 | Component · Force-Deformation/Force/Deformation / Fx-Dx / Fx / Dx: 0 / Fy-Dy / Fy / Dy: 1 / Fz-Dz / Fz / Dz: 2 / Mx-Rx / Mx / Rx: 3 / My-Ry / My / Ry: 4 / Mz-Rz / Mz / Rz: 5 | `"COMP"` | Integer | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2101,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2137,
      "STORY_NAME": "",
      "TYPE_RES": 1,
      "LOCATION": 1,
      "COMP": 0
    },
    "3": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2184,
      "STORY_NAME": "",
      "TYPE_RES": 2,
      "LOCATION": 1,
      "COMP": 4
    }
  }
}
```

**GET Response Body**

```json
{
  "THRI": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2101,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 비탄성 힌지 3개(힘-변형/힘/변형) 스마트 그래프 정의 ──────
payload = {
    "Assign": {
        "1": {"THIS_NAME": "HIST1", "TYPE_ELEMENT": 0, "PROPERTY_KEY": 2101,
              "STORY_NAME": "", "TYPE_RES": 0, "LOCATION": 0, "COMP": 0},
        "2": {"THIS_NAME": "HIST1", "TYPE_ELEMENT": 0, "PROPERTY_KEY": 2137,
              "STORY_NAME": "", "TYPE_RES": 1, "LOCATION": 1, "COMP": 0},
        "3": {"THIS_NAME": "HIST1", "TYPE_ELEMENT": 0, "PROPERTY_KEY": 2184,
              "STORY_NAME": "", "TYPE_RES": 2, "LOCATION": 1, "COMP": 4},
    }
}
requests.post(f"{BASE_URL}/db/THRI", json=payload, headers=HEADERS)

# ── GET: 전체 조회 ────────────────────────────────────────────────
res = requests.get(f"{BASE_URL}/db/THRI", headers=HEADERS).json()
print("정의된 힌지 그래프 개수:", len(res.get("THRI", {})))
```

---

## 8. `/db/THRS` — Seismic Devices Smart Graph

> **기능:** 지진 보호 장치(Seismic Devices, 감쇠기/면진장치 등)의 결과를 시간이력 스마트 그래프로 추출하기 위한 레코드를 정의합니다.

### Input URI

```
{base url}/db/THRS
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 속성

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
|-----|------|-----|-----------|--------|------|
| 1 | Name | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Result · Force-Deformation: 0 · Force: 2 · Deformation: 3 · Ductility Factor: 5 · Energy: 7 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | Component | `"COMP"` | Integer | `0` | Optional |
| 4 | General Link Number | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ 2026-08-26 확인 (article id `35992460196121`): 공식 Request 예제의 3번째 레코드는
> `"TYPE_RES": 4`를 사용하는데, 이 값은 공식 Specifications 표의 `TYPE_RES` enum(`0`/`2`/`3`/`5`/`7`)
> 어디에도 없습니다(공식 원문 자체의 누락/모순으로 보입니다). 이 저장소는 예제의
> 실제 값(`4`)을 그대로 유지합니다.

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 2,
      "COMP": 1,
      "GENERAL_LINK": 4
    },
    "3": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 4,
      "COMP": 2,
      "GENERAL_LINK": 4
    }
  }
}
```

**GET Response Body**

```json
{
  "THRS": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 지진 장치(일반링크 1,4번) 스마트 그래프 정의 ────────────
payload = {
    "Assign": {
        "1": {"THIS_NAME": "HIST1", "TYPE_RES": 0, "COMP": 0, "GENERAL_LINK": 1},  # 힘-변형
        "2": {"THIS_NAME": "HIST1", "TYPE_RES": 2, "COMP": 1, "GENERAL_LINK": 4},  # 힘
        "3": {"THIS_NAME": "HIST1", "TYPE_RES": 4, "COMP": 2, "GENERAL_LINK": 4},  # 공식 예제 원문 그대로(TYPE_RES enum 표에 없는 값, 위 ⚠️ 참고)
    }
}
requests.post(f"{BASE_URL}/db/THRS", json=payload, headers=HEADERS)

# ── GET: 전체 조회 후 DELETE로 3번 삭제 ──────────────────────────
res = requests.get(f"{BASE_URL}/db/THRS", headers=HEADERS).json()
print("정의된 장치 그래프:", list(res.get("THRS", {}).keys()))
requests.delete(f"{BASE_URL}/db/THRS/3", headers=HEADERS)
```

---

## 9. `/db/HHND` — Heat of Hydration Result Graph

> **기능:** 수화열 해석 결과 그래프로 추출할 대상(절점 또는 요소)과 응력 성분을 정의합니다.
> **원문:** [Heat of Hydaration Result Graph ↗](https://support.midasuser.com/hc/en-us/articles/35992577650841)
>
> ⚠️ 2026-11-26 확인 (article id `35992577650841`, en-us·ko 본문 동일):
> 공식 아티클 제목과 예제 이름은 "Heat of **Hydaration** Result Graph"로 되어 있으며(Hydration의
> 오탈자), 이 문서는 정규화해 적었습니다. 그 밖의 원문 불일치는 아래와 같고 값은 원문 그대로입니다.
>
> - 예제 1번 레코드의 `"COMP": 100`은 표의 `COMP` enum(`0`~`6`)에 없는 값입니다.
> - `NODE_KEY`와 `ELEM_KEY`가 모두 Required이며, `TYPE = 0`(절점) 예제는 `"ELEM_KEY": 0`을 보냅니다.
> - JSON Schema의 `COMP` 설명은 `"TODO:Comp"`로 남아 있습니다.

### Input URI

```
{base url}/db/HHND
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |
| --- | --- | --- | --- | --- | --- |
| 1 | Name | `"NAME"` | String | - | **Required** |
| 2 | Type · Select Node: 0 · Select Element: 1 | `"TYPE"` | Integer | `0` | Optional |
| 3 | Node Number | `"NODE_KEY"` | Integer | - | **Required** |
| 4 | Element Number | `"ELEM_KEY"` | Integer | - | **Required** |
| 5 | Stress Component · Sig-xx: 0 · Sig-yy: 1 · Sig-zz: 2 · Max(P1,P2,P3): 3 · Sig-P1: 4 · Sig-P2: 5 · Sig-P3: 6 | `"COMP"` | Integer | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {"NAME": "N1476-X", "NODE_KEY": 1476, "COMP": 100, "TYPE": 0, "ELEM_KEY": 0},
    "2": {"NAME": "N1988-X", "NODE_KEY": 1988, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0},
    "3": {"NAME": "N2308-X", "NODE_KEY": 2308, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0},
    "4": {"NAME": "N2818-X", "NODE_KEY": 2818, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0}
  }
}
```

> GET 응답의 최상위 키는 공식 JSON Schema 기준 `"HHND"`입니다.

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    "Assign": {
        "1": {"NAME": "N1988-X", "NODE_KEY": 1988, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0}
    }
}
requests.post(f"{BASE_URL}/db/HHND", json=payload, headers=HEADERS)
print(requests.get(f"{BASE_URL}/db/HHND", headers=HEADERS).json())
```

---

## End-to-End Workflow

다음은 케이블 교량 시공단계 해석 후 교량 특화 결과(캠버·거더 다이어그램·미지하중계수)를 설정하는 워크플로우입니다.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── STEP 1: 미지하중계수 제약조건 정의 (케이블 장력 최적화용) ──────
ulfc_payload = {
    "Assign": {
        "1": {
            "NAME": "Deck-Level", "TYPE": "DISP", "OBJ_ID": 106,
            "POINT": 0, "COMP": 2, "EQ": False,
            "bUB": True, "UB_VALUE": 0.01,
            "bLB": True, "LB_VALUE": -0.01
        }
    }
}
r1 = requests.post(f"{BASE_URL}/db/ULFC", json=ulfc_payload, headers=HEADERS)
print(f"STEP1 ULFC: {r1.status_code}")

# ── STEP 2: 일반 캠버 기준 설정 (시공단계 그룹별) ──────────────────
gcmb_payload = {
    "Assign": {
        "1": {
            "bSTART_PT_ZERO": True,
            "GCMB_BASE_ITEMS": [
                {"GRUP_NAME": f"CS_{i}", "DIRECTION": "+DX"} for i in range(10)
            ]
        }
    }
}
r2 = requests.post(f"{BASE_URL}/db/GCMB", json=gcmb_payload, headers=HEADERS)
print(f"STEP2 GCMB: {r2.status_code}")

# ── STEP 3: FCM 캠버 제어 설정 ─────────────────────────────────────
camb_payload = {
    "Assign": {
        "1": {
            "BODY_GROUP_NAME": "FSM",
            "SUPP_GROUP_NAME": "PSC-BN",
            "KEYSEG_GROUP_NAME": "Key-SegK1~K5"
        }
    }
}
r3 = requests.post(f"{BASE_URL}/db/CAMB", json=camb_payload, headers=HEADERS)
print(f"STEP3 CAMB: {r3.status_code}")

# ── STEP 4: 거더 다이어그램 설정 (부재력 My) ───────────────────────
gsbg_payload = {
    "Assign": {
        "1": {
            "NAME": "Girder_My", "BATCH": True, "BODY_ELEM_GRUP_K": 1,
            "ALLSTAGE": True, "DGRM_TYPE": 1, "MOMENT_COMP": 4, "SCALEFACTOR": 1
        }
    }
}
r4 = requests.post(f"{BASE_URL}/db/GSBG", json=gsbg_payload, headers=HEADERS)
print(f"STEP4 GSBG: {r4.status_code}")

# ── 전체 설정 확인 ─────────────────────────────────────────────────
print("\n=== 교량 특화 결과 설정 확인 ===")
for ep in ["ULFC", "GCMB", "CAMB", "GSBG"]:
    r = requests.get(f"{BASE_URL}/db/{ep}", headers=HEADERS)
    data = r.json().get(ep, {})
    print(f"  {ep}: {len(data)}개")
```
