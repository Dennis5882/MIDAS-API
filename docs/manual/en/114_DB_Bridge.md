# 114. DB – Bridge Specialization Results

> **Unofficial reference translation** of [114_DB_Bridge.md](../114_DB_Bridge.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target product:** MIDAS Civil NX (bridge-specific)  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

This part covers bridge-specific result settings. It matches the **Bridge Specialization Results** group in the official TOC and includes Girder Diagram definitions, camber control (General / FCM Camber), cable Unknown Load Factor Constraints, time history smart graphs (`db/THR*`) and heat of hydration result graphs (`db/HHND`).

---

## Endpoint List<a id="endpoints"></a>

| No. | Endpoint | Function | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/GSBG`](#db-gsbg) | Bridge girder diagram | POST, GET, PUT, DELETE |
| 2 | [`/db/GCMB`](#db-gcmb) | General camber control | POST, GET, PUT, DELETE |
| 3 | [`/db/CAMB`](#db-camb) | FCM camber control | POST, GET, PUT, DELETE |
| 4 | [`/db/ULFC`](#db-ulfc) | Cable control – unknown load factor constraints | POST, GET, PUT, DELETE |
| 5 | [`/db/THRE`](#db-thre) | Time history smart graph – element forces | POST, GET, PUT, DELETE |
| 6 | [`/db/THRG`](#db-thrg) | Time history smart graph – general link | POST, GET, PUT, DELETE |
| 7 | [`/db/THRI`](#db-thri) | Time history smart graph – inelastic hinge | POST, GET, PUT, DELETE |
| 8 | [`/db/THRS`](#db-thrs) | Time history smart graph – seismic devices | POST, GET, PUT, DELETE |
| 9 | [`/db/HHND`](#db-hhnd) | Heat of hydration analysis result graph | POST, GET, PUT, DELETE |

> The girder diagram **image generation** command `/ope/GSBG` is an OPE endpoint, so it is in [chapter 201, section 19](.././201_OPE.md#ope-gsbg).

---

## 1. `/db/GSBG` — Bridge Girder Diagrams<a id="db-gsbg"></a>

> **Function:** Defines result diagrams (beam stresses or beam forces/moments) for Bridge Girder element groups. Depending on the result type, stress components (`BSTRSCOMP`) or force components (`MOMENT_COMP`) are specified.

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

| No. | Description | Key | Value Type | Default | Required |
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

**POST / PUT Request Body — Beam Stresses**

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

**POST / PUT Request Body — Beam Forces/Moments**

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

## 2. `/db/GCMB` — General Camber Control<a id="db-gcmb"></a>

> **Function:** Defines Camber references per construction stage group. Specifies the camber direction (±DX/±DY) for each structure group, with an option to set the start point to 0.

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

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Set Start Point Zero | `"bSTART_PT_ZERO"` | Boolean | `true` | Optional |
| 2 | General Camber Base Items · Insert data as object | `"GCMB_BASE_ITEMS"` | Array [Object] | — | **Required** |
| 2-1 | └ Structure group name | `GCMB_BASE_ITEMS[].GRUP_NAME` | String | — | **Required** |
| 2-2 | └ Direction · `"+DX"` / `"-DX"` / `"+DY"` / `"-DY"` | `GCMB_BASE_ITEMS[].DIRECTION` | String | — | **Required** |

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

## 3. `/db/CAMB` — FCM Camber Control<a id="db-camb"></a>

> **Function:** Controls the camber of FCM (Free Cantilever Method) bridges. Specifies the girder element group, support node group and Key Segment element group.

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

| No. | Description | Key | Value Type | Default | Required |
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

## 4. `/db/ULFC` — Cable Control – Unknown Load Factor Constraints<a id="db-ulfc"></a>

> **Function:** Defines constraints used in Unknown Load Factor analysis of cable bridges. Specifies Equality or Inequality (upper/lower bound) conditions for reactions, displacements, truss forces and beam forces.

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

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Constraint Name | `"NAME"` | String | — | **Required** |
| 2 | Constraint Type · Reaction: "REAC" · Displacement: "DISP" · Truss Force: "TRUSS" · Beam Force: "BEAM" | `"TYPE"` | String | — | **Required** |
| 3 | Element/Node ID | `"OBJ_ID"` | Integer | — | **Required** |
| 4 | Point · When "TYPE" is Beam Force / I-end: 0 / 1/4: 1 / 2/4: 2 / 3/4: 3 / J-end: 4 | `"POINT"` | Integer | — | **Required** |
| 5 | Component · Reaction & Beam Force/Displacement/Truss / FX/DX/I-end: 0 / FY/DY/J-end: 1 / FZ/DZ: 2 / MX/RX: 3 / MY/RY: 4 / MZ/RZ: 5 | `"COMP"` | Integer | — | **Required** |
| 6 | Equality/Inequality Condition · Equality: true · Inequality: false | `"EQ"` | Boolean | `false` | Optional |
| **Equality condition (`EQ=true`)** |
| 7 | [Equality Condition] Check Value | `"bVALUE"` | Boolean | `false` | Optional |
| 8 | [Equality Condition] Value Double | `"VALUE"` | Number | — | **Required** |
| 9 | [Equality Condition] Other Object · When "bValue" is False | `"OtherObject"` | Integer | `0` | Optional |
| **Inequality condition (`EQ=false`)** |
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

## Time History Smart Graph Common Items (sections 5~8)<a id="th-smart-graph-common"></a>

These are **CRUD DB endpoints** that create/read/update/delete definition records for extracting time history results as a **Smart Graph**. Unlike the result text and tables in [chapter 405](.././405_POST_TH_HY_Pushover.md), the endpoints in sections 5~8 register in the database "which elements and components to plot".

### Common Items

| Method | Action | URL |
|--------|------|-----|
| `POST` | Create/update (`"Assign"` body, ID key) | `{base url}/db/THR*` |
| `GET` | Get all | `{base url}/db/THR*` |
| `GET` | Get by ID | `{base url}/db/THR*/{id}` |
| `PUT` | Modify (`"Assign"` body, ID key) | `{base url}/db/THR*` |
| `DELETE` | Delete (specific ID) | `{base url}/db/THR*/{id}` |

> **Note**
> - The request body defines items under the `"Assign"` object keyed by **record ID (string key)**.
> - The `GET` response returns records by ID with the URI name (`THRE`/`THRG`/`THRI`/`THRS`) as the top-level key.
> - `GET` can retrieve a single record by appending the ID to the URL path, and `DELETE` deletes a specific ID.
> - `THIS_NAME` is the name of the target **Time History Load Case**.

---

## 5. `/db/THRE` — Element Force Smart Graph<a id="db-thre"></a>

> **Function:** Defines records for extracting Element Force as a time history smart graph.

### Input URI

```
{base url}/db/THRE
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema properties

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Time History Load Cases | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Element · Beam: 0 · Truss: 1 · Wall: 2 | `"TYPE_ELEMENT"` | Integer | — | **Required** |
| 3 | Element No. | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | Name of Story · When "THIS_ELEMENT" is 2 (Wall) | `"STORY_NAME"` | String | Blank | Optional |
| 5 | Type of Result · Force: 0 | `"TYPE_RES"` | Integer | `0` | Optional |
| 6 | Location · I-end/Top: 0 · J-end/Bottom : 1 | `"LOCATION"` | Integer | `0` | Optional |
| 7 | Component · Axial: 0 · Shear-y: 1 · Shear-z: 2 · Torsion: 3 · Moment-y: 4 · Moment-z: 5 | `"COMP"` | Integer | `0` | Optional |

> ⚠️ Checked 2026-12-17 (article id `39236753314073`, en-us·ko bodies identical): the official Specifications table gives Key No. 2 and the condition in description No. 4 as `"THIS_ELEMENT"`, but the JSON Schema and request example of the same article use `"TYPE_ELEMENT"`. Following the example-first rule, the Key is written as `TYPE_ELEMENT`, and the description keeps the source wording.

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

## 6. `/db/THRG` — General Link Smart Graph<a id="db-thrg"></a>

> **Function:** Defines records for extracting General Link results as a time history smart graph.

### Input URI

```
{base url}/db/THRG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema properties

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Name | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Result · Force-Deformation: 0 · Force: 1 · Deformation: 2 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | Location · i-end: 0 · j-end: 1 | `"LOCATION"` | Integer | `0` | Optional |
| 4 | Component · Force-Deformation/Force/Deformation / Fx-Dx / Fx / Dx: 0 / Fy-Dy / Fy / Dy: 1 / Fz-Dz / Fz / Dz: 2 / Mx-Rx / Mx / Rx: 3 / My-Ry / My / Ry: 4 / Mz-Rz / Mz / Rz: 5 | `"COMP"` | Integer | `0` | Optional |
| 5 | General Link Number | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ Checked 2026-08-26 (article id `35992341376025`): the official Specifications table lists only 3 `COMP` enum values, `Fx(NL): 0 / Fy: 1 / Fz: 2` (apparently an omission in the table itself), but the official Specifications table of [section 7 Inelastic Hinge Smart Graph](#db-thri), which uses the same structure, lists all 6 including `Mx-Rx/Mx/Rx: 3`·`My-Ry/My/Ry: 4`·`Mz-Rz/Mz/Rz: 5`, and the section 7 Request example actually uses `COMP: 4`. Cross-checked with the sibling endpoint, all 6 are kept.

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

## 7. `/db/THRI` — Inelastic Hinge Smart Graph<a id="db-thri"></a>

> **Function:** Defines records for extracting Inelastic Hinge results as a time history smart graph.

### Input URI

```
{base url}/db/THRI
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema properties

| No. | Description | Key | Value Type | Default | Required |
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

## 8. `/db/THRS` — Seismic Devices Smart Graph<a id="db-thrs"></a>

> **Function:** Defines records for extracting results of Seismic Devices (dampers, isolators, etc.) as a time history smart graph.

### Input URI

```
{base url}/db/THRS
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema properties

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Name | `"THIS_NAME"` | String | — | **Required** |
| 2 | Type of Result · Force-Deformation: 0 · Force: 2 · Deformation: 3 · Ductility Factor: 5 · Energy: 7 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | Component | `"COMP"` | Integer | `0` | Optional |
| 4 | General Link Number | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ Checked 2026-08-26 (article id `35992460196121`): the 3rd record of the official Request example uses `"TYPE_RES": 4`, but this value is not in the `TYPE_RES` enum (`0`/`2`/`3`/`5`/`7`) of the official Specifications table (apparently an omission/contradiction in the official text itself). This repository keeps the example's actual value (`4`).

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

## 9. `/db/HHND` — Heat of Hydration Result Graph<a id="db-hhnd"></a>

> **Function:** Defines the targets (nodes or elements) and stress components to extract as heat of hydration analysis result graphs. **Source:** [Heat of Hydaration Result Graph ↗](https://support.midasuser.com/hc/en-us/articles/35992577650841)
>
> ⚠️ Checked 2026-11-26 (article id `35992577650841`, en-us·ko bodies identical): the official article title and example name read "Heat of **Hydaration** Result Graph" (a typo for Hydration); this document normalizes it. Other inconsistencies in the source are listed below, and values are kept as in the source.
>
> - `"COMP": 100` in example record 1 is not in the table's `COMP` enum (`0`~`6`).
> - Both `NODE_KEY` and `ELEM_KEY` are Required, and the `TYPE = 0` (node) example sends `"ELEM_KEY": 0`.
> - The `COMP` description in the JSON Schema is left as `"TODO:Comp"`.

### Input URI

```
{base url}/db/HHND
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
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

> The top-level key of the GET response is `"HHND"` per the official JSON Schema.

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

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following workflow sets up bridge-specific results (camber, girder diagram, unknown load factors) after construction stage analysis of a cable bridge.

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
