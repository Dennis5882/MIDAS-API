# 112. DB – Load Combinations / Results

> **Unofficial reference translation** of [112_DB_Load_Combinations.md](../112_DB_Load_Combinations.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## Endpoint List<a id="endpoints"></a>

| No. | Endpoint | Function | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/LCOM-GEN`](#db-lcom-gen) | Load Combinations – General | POST, GET, PUT, DELETE |
| 2 | [`/db/LCOM-CONC`](#db-lcom-conc) | Load Combinations – Concrete Design | POST, GET, PUT, DELETE |
| 3 | [`/db/LCOM-STEEL`](#db-lcom-steel) | Load Combinations – Steel Design | POST, GET, PUT, DELETE |
| 4 | [`/db/LCOM-SRC`](#db-lcom-src) | Load Combinations – SRC Design | POST, GET, PUT, DELETE |
| 5 | [`/db/LCOM-STLCOMP`](#db-lcom-stlcomp) | Load Combinations – Composite Steel Girder Design | POST, GET, PUT, DELETE |
| 6 | [`/db/LCOM-SEISMIC`](#db-lcom-seismic) | Load Combinations – Seismic Design | POST, GET, PUT, DELETE |
| 7 | [`/db/CUTL`](#db-cutl) | Cutting Line | POST, GET, PUT, DELETE |
| 8 | [`/db/CLWP`](#db-clwp) | Plate Cutting Line Diagram | POST, GET, PUT, DELETE |

---

## Common Concepts<a id="common-concepts"></a>

### `vCOMB` array — ANAL type values

Analysis types used in the combination item array (`vCOMB`) of all LCOM-family endpoints:

| `ANAL` value | Description |
|-----------|------|
| `"ST"` | Static Load Case |
| `"CS"` | Construction Stage Case |
| `"MV"` | Moving Load Case |
| `"SM"` | Settlement Case |
| `"RS"` | Response Spectrum Case |
| `"TH"` | Time History Case |
| `"CB"` | General Combination |

### `iTYPE` — combination method

| Value | Method | LCOM-GEN | LCOM-CONC | LCOM-STEEL/SRC/STLCOMP | LCOM-SEISMIC |
|----|------|:--------:|:---------:|:----------------------:|:------------:|
| `0` | Add | ✔ | ✔ | ✔ | ✔ |
| `1` | Envelope | ✔ | ✔ | ✔ | ✔ |
| `2` | ABS (absolute value) | ✔ | ✔ | — | — |
| `3` | SRSS | ✔ | ✔ | ✔ | ✔ |

---

## 1. `/db/LCOM-GEN` — Load Combinations – General<a id="db-lcom-gen"></a>

> **Function:** Defines general load combinations. Combines static, moving, response spectrum, time history, construction stage and settlement cases to create load combinations for structural analysis results.

### Input URI

```
{base url}/db/LCOM-GEN
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "LCOM-GEN": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NO":     { "description": "CombinationNumber", "type": "integer" },
      "NAME":   { "description": "CombinationName",   "type": "string" },
      "ACTIVE": { "description": "ActiveType",         "type": "string" },
      "bCB":    { "description": "(ReadOnly) min/max cb type", "type": "boolean" },
      "iTYPE":  { "description": "Sum.method",         "type": "integer" },
      "DESC":   { "description": "Description",        "type": "string" },
      "vCOMB":  {
        "description": "CombinationList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ANAL":   { "description": "AnalysisType",  "type": "string" },
            "LCNAME": { "description": "LoadCaseName",  "type": "string" },
            "FACTOR": { "description": "Factor",        "type": "number" }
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
| 1 | Combination Number | `"NO"` | Integer | — | Read Only |
| 2 | Combination Name | `"NAME"` | String | — | **Required** |
| 3 | Active Type · Inactive: "INACTIVE" · Active: "ACTIVE" | `"ACTIVE"` | String | `"ACTIVE"` | Optional |
| 4 | Summation method · Add: 0 · Envelope: 1 · ABS: 2 · SRSS: 3 | `"iTYPE"` | Integer | `0` | Optional |
| 5 | Description | `"DESC"` | String | `""` | Optional |
| 6 | Result Type · General: false · Min/Max/All: true | `"bCB"` | Boolean | — | Read Only |
| 7 | Combinations List | `"vCOMB"` | Array [Object] | — | **Required** |
| — | └ Static Load Case: "ST" · Construction Stage Case: "CS" · Moving Load Case: "MV" · Settlement Case: "SM" · Response Spectrum Case: "RS" · Time History Cases: "TH" · General Comb.: "CB" | `"ANAL"` | String | — | **Required** |
| — | └ Load Case Name | `"LCNAME"` | String | — | **Required** |
| — | └ Factor | `"FACTOR"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NO": 1,
      "NAME": "LC1",
      "ACTIVE": "ACTIVE",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.2D + 1.0L + 1.0RS",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad",   "FACTOR": 1.2 },
        { "ANAL": "ST", "LCNAME": "LiveLoad",   "FACTOR": 1.0 },
        { "ANAL": "RS", "LCNAME": "SeismicX",   "FACTOR": 1.0 }
      ]
    },
    "2": {
      "NO": 2,
      "NAME": "LC2",
      "ACTIVE": "ACTIVE",
      "bCB": false,
      "iTYPE": 1,
      "DESC": "Envelope: Dead + Live",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.0 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "LCOM-GEN": {
    "1": {
      "NO": 1,
      "NAME": "LC1",
      "ACTIVE": "ACTIVE",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.2D + 1.0L + 1.0RS",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.2 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.0 },
        { "ANAL": "RS", "LCNAME": "SeismicX", "FACTOR": 1.0 }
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

# ── POST: 일반 하중조합 생성 ──────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "COMB_GEN_1",
            "ACTIVE": "ACTIVE",
            "bCB": False,
            "iTYPE": 0,          # 0=Add
            "DESC": "1.2D + 1.6L",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.2},
                {"ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.6}
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/LCOM-GEN", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 전체 조회 ─────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/LCOM-GEN", headers=HEADERS)
combos = resp.json().get("LCOM-GEN", {})
print(f"일반 하중조합 수: {len(combos)}")
for key, val in combos.items():
    print(f"  [{key}] {val['NAME']} ({val['ACTIVE']}) iTYPE={val['iTYPE']}")

# ── DELETE: 특정 조합 삭제 ─────────────────────────────────────────
resp = requests.delete(f"{BASE_URL}/db/LCOM-GEN", json={"Assign": {"1": {}}}, headers=HEADERS)
print("DELETE:", resp.status_code)
```

---

## 2. `/db/LCOM-CONC` — Load Combinations – Concrete Design<a id="db-lcom-conc"></a>

> **Function:** Defines load combinations for concrete design. Strength and Service design can be distinguished, and a concrete design option (`bES`) is added.  
> **Applicable products:** The endpoint itself is shared by Civil NX and Gen NX. Only the `bES` (Concrete Design Option) field is MIDAS Civil NX only — in the source, the "MIDAS CIVIL NX only" icon is attached only to this field, not to other fields or the endpoint as a whole (⚠️ checked 2026-08-26; previously listed wrongly as if the whole endpoint were Civil NX only)

### Input URI

```
{base url}/db/LCOM-CONC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "LCOM-CONC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NO":     { "description": "CombinationNumber",          "type": "integer" },
      "NAME":   { "description": "CombinationName",            "type": "string" },
      "ACTIVE": { "description": "ActiveType",                  "type": "string" },
      "bES":    { "description": "E (Concrete design only)",   "type": "boolean" },
      "bCB":    { "description": "(ReadOnly) min/max cb type", "type": "boolean" },
      "iTYPE":  { "description": "Sum.method",                 "type": "integer" },
      "DESC":   { "description": "Description",                "type": "string" },
      "vCOMB":  {
        "description": "CombinationList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ANAL":   { "description": "AnalysisType", "type": "string" },
            "LCNAME": { "description": "LoadCaseName", "type": "string" },
            "FACTOR": { "description": "Factor",       "type": "number" }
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
| 1 | Combination Number | `"NO"` | Integer | — | Read Only |
| 2 | Combination Name | `"NAME"` | String | — | **Required** |
| 3 | Active Type · Inactive: "INACTIVE" · Active: "ACTIVE" | `"ACTIVE"` | String | `"ACTIVE"` | Optional |
| 4 | Concrete Design Option | `"bES"` | Boolean | `false` | Optional |
| 5 | Summation method · Add: 0 · Envelope: 1 · ABS: 2 · SRSS: 3 | `"iTYPE"` | Integer | `0` | Optional |
| 6 | Description | `"DESC"` | String | `""` | Optional |
| 7 | Result Type · General: false · Min/Max/All: true | `"bCB"` | Boolean | — | Read Only |
| 8 | Combinations List | `"vCOMB"` | Array [Object] | — | **Required** |
| — | └ Static Load Case: "ST" · Construction Stage Case: "CS" · Moving Load Case: "MV" · Settlement Case: "SM" · Response Spectrum Case: "RS" · Time History Cases: "TH" · General Comb.: "CB" | `"ANAL"` | String | — | **Required** |
| — | └ Load Case Name | `"LCNAME"` | String | — | **Required** |
| — | └ Factor | `"FACTOR"` | Number | — | **Required** |

> ⚠️ The official Specifications table (both ko and en) gives the `ACTIVE` values as `"INACTIVE"`/`"ACTIVE"`, but the request example in the same article uses `"STRENGTH"`·`"SERVICE"`, and the tables of other design combination articles such as LCOM-STEEL·SRC use `"INACTIVE"`/`"STRENGTH"`/`"SERVICE"`. The table is transcribed as in the source.

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NO": 1,
      "NAME": "cLCB1",
      "ACTIVE": "STRENGTH",
      "bES": false,
      "bCB": true,
      "iTYPE": 0,
      "DESC": "1.25D + 1.5L (Strength)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.25 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.5  }
      ]
    },
    "6": {
      "NO": 6,
      "NAME": "cLCB2",
      "ACTIVE": "SERVICE",
      "bES": false,
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.0D + 1.0L (Service)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.0 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "LCOM-CONC": {
    "1": {
      "NO": 1,
      "NAME": "cLCB1",
      "ACTIVE": "STRENGTH",
      "bES": false,
      "bCB": true,
      "iTYPE": 0,
      "DESC": "1.25D + 1.5L (Strength)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.25 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.5  }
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

# ── POST: 콘크리트 설계용 하중조합 생성 ──────────────────────────
payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "CONC_STR_1",
            "ACTIVE": "STRENGTH",     # 강도설계
            "bES": False,
            "bCB": False,
            "iTYPE": 0,               # Add
            "DESC": "KDS 41 20:2022 강도조합",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad",  "FACTOR": 1.25},
                {"ANAL": "ST", "LCNAME": "LiveLoad",  "FACTOR": 1.8},
                {"ANAL": "RS", "LCNAME": "SeismicX",  "FACTOR": 1.0}
            ]
        },
        "2": {
            "NO": 2,
            "NAME": "CONC_SRV_1",
            "ACTIVE": "SERVICE",      # 사용성 설계
            "bES": False,
            "bCB": False,
            "iTYPE": 0,
            "DESC": "KDS 41 20:2022 사용조합",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0},
                {"ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.0}
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/LCOM-CONC", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 조합 목록 조회 ────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/LCOM-CONC", headers=HEADERS)
for key, val in resp.json().get("LCOM-CONC", {}).items():
    print(f"  [{key}] {val['NAME']} ({val['ACTIVE']})")
```

---

## 3. `/db/LCOM-STEEL` — Load Combinations – Steel Design<a id="db-lcom-steel"></a>

> **Function:** Defines load combinations for steel design. Same structure as LCOM-GEN, but the ACTIVE type is split into STRENGTH / SERVICE and the ABS combination method is not supported.

### Input URI

```
{base url}/db/LCOM-STEEL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "LCOM-STEEL": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NO":     { "description": "CombinationNumber",          "type": "integer" },
      "NAME":   { "description": "CombinationName",            "type": "string" },
      "ACTIVE": { "description": "ActiveType",                  "type": "string" },
      "bCB":    { "description": "(ReadOnly) min/max cb type", "type": "boolean" },
      "iTYPE":  { "description": "Sum.method",                 "type": "integer" },
      "DESC":   { "description": "Description",                "type": "string" },
      "vCOMB":  {
        "description": "CombinationList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ANAL":   { "description": "AnalysisType", "type": "string" },
            "LCNAME": { "description": "LoadCaseName", "type": "string" },
            "FACTOR": { "description": "Factor",       "type": "number" }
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
| 1 | Combination Number | `"NO"` | Integer | — | Read Only |
| 2 | Combination Name | `"NAME"` | String | — | **Required** |
| 3 | Active Type · Inactive: "INACTIVE" · Strength/Stress: "STRENGTH" · Serviceability: "SERVICE" | `"ACTIVE"` | String | `"ACTIVE"` | Optional |
| 4 | Summation method · Add: 0 · Envelope: 1 · SRSS: 3 | `"iTYPE"` | Integer | `0` | Optional |
| 5 | Description | `"DESC"` | String | `""` | Optional |
| 6 | Result Type · General: false · Min/Max/All: true | `"bCB"` | Boolean | — | Read Only |
| 7 | Combinations List | `"vCOMB"` | Array [Object] | — | **Required** |
| — | └ Static Load Case: "ST" · Construction Stage Case: "CS" · Moving Load Case: "MV" · Settlement Case: "SM" · Response Spectrum Case: "RS" · Time History Cases: "TH" · General Comb.: "CB" | `"ANAL"` | String | — | **Required** |
| — | └ Load Case Name | `"LCNAME"` | String | — | **Required** |
| — | └ Factor | `"FACTOR"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NO": 1,
      "NAME": "sLCB1",
      "ACTIVE": "STRENGTH",
      "bCB": true,
      "iTYPE": 0,
      "DESC": "1.2D + 1.6L (강도)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.2 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.6 }
      ]
    },
    "2": {
      "NO": 2,
      "NAME": "sLCB2",
      "ACTIVE": "SERVICE",
      "bCB": true,
      "iTYPE": 0,
      "DESC": "1.0D + 1.0L (사용성)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.0 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "LCOM-STEEL": {
    "1": {
      "NO": 1,
      "NAME": "sLCB1",
      "ACTIVE": "STRENGTH",
      "bCB": true,
      "iTYPE": 0,
      "DESC": "1.2D + 1.6L (강도)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.2 },
        { "ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.6 }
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

# ── POST: 강재 설계용 하중조합 생성 ───────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "STEEL_STR_1",
            "ACTIVE": "STRENGTH",
            "bCB": False,
            "iTYPE": 0,            # Add
            "DESC": "KDS 41 30:2022 강도조합",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.2},
                {"ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.6}
            ]
        },
        "2": {
            "NO": 2,
            "NAME": "STEEL_STR_2",
            "ACTIVE": "STRENGTH",
            "bCB": False,
            "iTYPE": 3,            # SRSS
            "DESC": "지진조합 SRSS",
            "vCOMB": [
                {"ANAL": "RS", "LCNAME": "RX", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RY", "FACTOR": 1.0}
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/LCOM-STEEL", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())
```

---

## 4. `/db/LCOM-SRC` — Load Combinations – SRC Design<a id="db-lcom-src"></a>

> **Function:** Load combinations for SRC (steel reinforced concrete composite) design. Same structure as LCOM-STEEL.

### Input URI

```
{base url}/db/LCOM-SRC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "LCOM-SRC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NO":     { "description": "CombinationNumber",          "type": "integer" },
      "NAME":   { "description": "CombinationName",            "type": "string" },
      "ACTIVE": { "description": "ActiveType",                  "type": "string" },
      "bCB":    { "description": "(ReadOnly) min/max cb type", "type": "boolean" },
      "iTYPE":  { "description": "Sum.method",                 "type": "integer" },
      "DESC":   { "description": "Description",                "type": "string" },
      "vCOMB":  {
        "description": "CombinationList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ANAL":   { "description": "AnalysisType", "type": "string" },
            "LCNAME": { "description": "LoadCaseName", "type": "string" },
            "FACTOR": { "description": "Factor",       "type": "number" }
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
| 1 | Combination Number | `"NO"` | Integer | — | Read Only |
| 2 | Combination Name | `"NAME"` | String | — | **Required** |
| 3 | Active Type · Inactive: "INACTIVE" · Strength/Stress: "STRENGTH" · Serviceability: "SERVICE" | `"ACTIVE"` | String | `"ACTIVE"` | Optional |
| 4 | Summation method · Add: 0 · Envelope: 1 · SRSS: 3 | `"iTYPE"` | Integer | `0` | Optional |
| 5 | Description | `"DESC"` | String | `""` | Optional |
| 6 | Result Type · General: false · Min/Max/All: true | `"bCB"` | Boolean | — | Read Only |
| 7 | Combinations List | `"vCOMB"` | Array [Object] | — | **Required** |
| — | └ Static Load Case: "ST" · Construction Stage Case: "CS" · Moving Load Case: "MV" · Settlement Case: "SM" · Response Spectrum Case: "RS" · Time History Cases: "TH" · General Comb.: "CB" | `"ANAL"` | String | — | **Required** |
| — | └ Load Case Name | `"LCNAME"` | String | — | **Required** |
| — | └ Factor | `"FACTOR"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NO": 1,
      "NAME": "rLCB1",
      "ACTIVE": "STRENGTH",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.4(cD)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.4 }
      ]
    },
    "2": {
      "NO": 2,
      "NAME": "rLCB2",
      "ACTIVE": "SERVICE",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "SERV:(cD)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "LCOM-SRC": {
    "1": {
      "NO": 1,
      "NAME": "rLCB1",
      "ACTIVE": "STRENGTH",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.4(cD)",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.4 }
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

# ── POST: SRC 설계용 하중조합 생성 ────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "SRC_STR_1",
            "ACTIVE": "STRENGTH",
            "bCB": False,
            "iTYPE": 0,
            "DESC": "AIK-SRC2K 강도조합",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad",  "FACTOR": 1.4},
                {"ANAL": "ST", "LCNAME": "LiveLoad",  "FACTOR": 1.7}
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/LCOM-SRC", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── PUT: 특정 조합 수정 ────────────────────────────────────────────
update_payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "SRC_STR_1_UPD",
            "ACTIVE": "STRENGTH",
            "bCB": False,
            "iTYPE": 0,
            "DESC": "수정된 SRC 강도조합",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.25},
                {"ANAL": "ST", "LCNAME": "LiveLoad", "FACTOR": 1.5}
            ]
        }
    }
}
resp = requests.put(f"{BASE_URL}/db/LCOM-SRC", json=update_payload, headers=HEADERS)
print("PUT:", resp.status_code, resp.json())
```

---

## 5. `/db/LCOM-STLCOMP` — Load Combinations – Composite Steel Girder Design<a id="db-lcom-stlcomp"></a>

> **Function:** Load combinations for Composite Steel Girder design. Same structure as LCOM-STEEL.  
> **Applicable products:** MIDAS Civil NX only (bridge design) — ⚠️ checked 2026-08-26: the source article has no evidence (icon or wording) supporting this product restriction. It is an assumption based on the general knowledge that composite steel girder design is a bridge-only feature, not a fact confirmed in this article.

### Input URI

```
{base url}/db/LCOM-STLCOMP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "LCOM-STLCOMP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NO":     { "description": "CombinationNumber",          "type": "integer" },
      "NAME":   { "description": "CombinationName",            "type": "string" },
      "ACTIVE": { "description": "ActiveType",                  "type": "string" },
      "bCB":    { "description": "(ReadOnly) min/max cb type", "type": "boolean" },
      "iTYPE":  { "description": "Sum.method",                 "type": "integer" },
      "DESC":   { "description": "Description",                "type": "string" },
      "vCOMB":  {
        "description": "CombinationList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ANAL":   { "description": "AnalysisType", "type": "string" },
            "LCNAME": { "description": "LoadCaseName", "type": "string" },
            "FACTOR": { "description": "Factor",       "type": "number" }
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
| 1 | Combination Number | `"NO"` | Integer | — | Read Only |
| 2 | Combination Name | `"NAME"` | String | — | **Required** |
| 3 | Active Type · Inactive: "INACTIVE" · Strength/Stress: "STRENGTH" · Serviceability: "SERVICE" | `"ACTIVE"` | String | `"ACTIVE"` | Optional |
| 4 | Summation method · Add: 0 · Envelope: 1 · SRSS: 3 | `"iTYPE"` | Integer | `0` | Optional |
| 5 | Description | `"DESC"` | String | `""` | Optional |
| 6 | Result Type · General: false · Min/Max/All: true | `"bCB"` | Boolean | — | Read Only |
| 7 | Combinations List | `"vCOMB"` | Array [Object] | — | **Required** |
| — | └ Static Load Case: "ST" · Construction Stage Case: "CS" · Moving Load Case: "MV" · Settlement Case: "SM" · Response Spectrum Case: "RS" · Time History Cases: "TH" · General Comb.: "CB" | `"ANAL"` | String | — | **Required** |
| — | └ Load Case Name | `"LCNAME"` | String | — | **Required** |
| — | └ Factor | `"FACTOR"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NO": 1,
      "NAME": "scLCB1",
      "ACTIVE": "STRENGTH",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.25D + 1.75L",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.25 },
        { "ANAL": "MV", "LCNAME": "LiveLoad", "FACTOR": 1.75 }
      ]
    },
    "2": {
      "NO": 2,
      "NAME": "scLCB2",
      "ACTIVE": "SERVICE",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.0D + 1.0L",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 },
        { "ANAL": "MV", "LCNAME": "LiveLoad", "FACTOR": 1.0 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "LCOM-STLCOMP": {
    "1": {
      "NO": 1,
      "NAME": "scLCB1",
      "ACTIVE": "STRENGTH",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.25D + 1.75L",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.25 },
        { "ANAL": "MV", "LCNAME": "LiveLoad", "FACTOR": 1.75 }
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

# ── POST: 강합성 거더 설계용 하중조합 생성 ────────────────────────
payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "COMP_STR_1",
            "ACTIVE": "STRENGTH",
            "bCB": False,
            "iTYPE": 0,
            "DESC": "교량 강도조합 Ⅰ",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad",  "FACTOR": 1.25},
                {"ANAL": "MV", "LCNAME": "TruckLoad", "FACTOR": 1.75}
            ]
        },
        "2": {
            "NO": 2,
            "NAME": "COMP_SRV_1",
            "ACTIVE": "SERVICE",
            "bCB": False,
            "iTYPE": 0,
            "DESC": "교량 사용조합 Ⅱ",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad",  "FACTOR": 1.0},
                {"ANAL": "MV", "LCNAME": "TruckLoad", "FACTOR": 1.0}
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/LCOM-STLCOMP", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 강합성 거더 조합 목록 조회 ──────────────────────────────
resp = requests.get(f"{BASE_URL}/db/LCOM-STLCOMP", headers=HEADERS)
for key, val in resp.json().get("LCOM-STLCOMP", {}).items():
    print(f"  [{key}] {val['NAME']} ({val['ACTIVE']}) iTYPE={val['iTYPE']}")
```

---

## 6. `/db/LCOM-SEISMIC` — Load Combinations – Seismic Design<a id="db-lcom-seismic"></a>

> **Function:** Defines load combinations for seismic design. The ACTIVE type is the same as LCOM-GEN (INACTIVE/ACTIVE), and the ABS combination method is not supported. Response spectrum cases are used in SRSS or CQC combinations.

### Input URI

```
{base url}/db/LCOM-SEISMIC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "LCOM-SEISMIC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NO":     { "description": "CombinationNumber",          "type": "integer" },
      "NAME":   { "description": "CombinationName",            "type": "string" },
      "ACTIVE": { "description": "ActiveType",                  "type": "string" },
      "bCB":    { "description": "(ReadOnly) min/max cb type", "type": "boolean" },
      "iTYPE":  { "description": "Sum.method",                 "type": "integer" },
      "DESC":   { "description": "Description",                "type": "string" },
      "vCOMB":  {
        "description": "CombinationList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ANAL":   { "description": "AnalysisType", "type": "string" },
            "LCNAME": { "description": "LoadCaseName", "type": "string" },
            "FACTOR": { "description": "Factor",       "type": "number" }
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
| 1 | Combination Number | `"NO"` | Integer | — | Read Only |
| 2 | Combination Name | `"NAME"` | String | — | **Required** |
| 3 | Active Type · Inactive: "INACTIVE" · Active: "ACTIVE" | `"ACTIVE"` | String | `"ACTIVE"` | Optional |
| 4 | Summation method · Add: 0 · Envelope: 1 · SRSS: 3 | `"iTYPE"` | Integer | `0` | Optional |
| 5 | Description | `"DESC"` | String | `""` | Optional |
| 6 | Result Type · General: false · Min/Max/All: true | `"bCB"` | Boolean | — | Read Only |
| 7 | Combinations List | `"vCOMB"` | Array [Object] | — | **Required** |
| — | └ Static Load Case: "ST" · Construction Stage Case: "CS" · Moving Load Case: "MV" · Settlement Case: "SM" · Response Spectrum Case: "RS" · Time History Cases: "TH" · General Comb.: "CB" | `"ANAL"` | String | — | **Required** |
| — | └ Load Case Name | `"LCNAME"` | String | — | **Required** |
| — | └ Factor | `"FACTOR"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NO": 1,
      "NAME": "S1",
      "ACTIVE": "ACTIVE",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.0D + 1.0RS_X",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 },
        { "ANAL": "RS", "LCNAME": "RX",       "FACTOR": 1.0 }
      ]
    },
    "2": {
      "NO": 2,
      "NAME": "S2",
      "ACTIVE": "ACTIVE",
      "bCB": false,
      "iTYPE": 3,
      "DESC": "SRSS: RX + RY",
      "vCOMB": [
        { "ANAL": "RS", "LCNAME": "RX", "FACTOR": 1.0 },
        { "ANAL": "RS", "LCNAME": "RY", "FACTOR": 1.0 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "LCOM-SEISMIC": {
    "1": {
      "NO": 1,
      "NAME": "S1",
      "ACTIVE": "ACTIVE",
      "bCB": false,
      "iTYPE": 0,
      "DESC": "1.0D + 1.0RS_X",
      "vCOMB": [
        { "ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0 },
        { "ANAL": "RS", "LCNAME": "RX",       "FACTOR": 1.0 }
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

# ── POST: 내진 설계용 하중조합 생성 ───────────────────────────────
# KDS 17:2022 기준 내진조합: 1.0D ± 1.0RS_X ± 0.3RS_Y
payload = {
    "Assign": {
        "1": {
            "NO": 1,
            "NAME": "SEIS_1",
            "ACTIVE": "ACTIVE",
            "bCB": False,
            "iTYPE": 0,            # Add
            "DESC": "1.0D + 1.0RX + 0.3RY",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RX",       "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RY",       "FACTOR": 0.3}
            ]
        },
        "2": {
            "NO": 2,
            "NAME": "SEIS_2",
            "ACTIVE": "ACTIVE",
            "bCB": False,
            "iTYPE": 3,            # SRSS
            "DESC": "SRSS(RX, RY, RZ)",
            "vCOMB": [
                {"ANAL": "RS", "LCNAME": "RX", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RY", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RZ", "FACTOR": 1.0}
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/LCOM-SEISMIC", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 내진 조합 조회 ────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/LCOM-SEISMIC", headers=HEADERS)
seismic_combos = resp.json().get("LCOM-SEISMIC", {})
print(f"내진 하중조합 수: {len(seismic_combos)}")
```

---

## 7. `/db/CUTL` — Cutting Line<a id="db-cutl"></a>

> **Function:** Defines a Cutting Line for extracting Sectional Force results of the structural model. Two points (PT1, PT2) set the cutting direction and position.

### Input URI

```
{base url}/db/CUTL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "CUTL": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "Name",         "type": "string"  },
      "DIR":  { "description": "Direction",    "type": "string"  },
      "PT1X": { "description": "Point1X",      "type": "number"  },
      "PT1Y": { "description": "Point1Y",      "type": "number"  },
      "PT1Z": { "description": "Point1Z",      "type": "number"  },
      "PT2X": { "description": "Point2X",      "type": "number"  },
      "PT2Y": { "description": "Point2Y",      "type": "number"  },
      "PT2Z": { "description": "Point2Z",      "type": "number"  },
      "R":    { "description": "ColorRValue",  "type": "integer" },
      "G":    { "description": "ColorGValue",  "type": "integer" },
      "B":    { "description": "ColorBValue",  "type": "integer" },
      "TYPE": { "description": "Type",         "type": "integer" }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Name of Cutting Line | `"NAME"` | String | — | **Required** |
| 2 | Direction · Normal: "NORMAL" · In Plane: "DIR" | `"DIR"` | String | — | **Required** |
| 3 | Point 1 - X | `"PT1X"` | Number | — | **Required** |
| 4 | Point 1 - Y | `"PT1Y"` | Number | — | **Required** |
| 5 | Point 1 - Z | `"PT1Z"` | Number | — | **Required** |
| 6 | Point 2 - X | `"PT2X"` | Number | — | **Required** |
| 7 | Point 2 - Y | `"PT2Y"` | Number | — | **Required** |
| 8 | Point 2 - Z | `"PT2Z"` | Number | — | **Required** |
| 9 | Line Color · Red | `"R"` | Integer | `0` | Optional |
| 10 | Line Color · Green | `"G"` | Integer | `0` | Optional |
| 11 | Line Color · Blue | `"B"` | Integer | `0` | Optional |
| 12 | Type | `"TYPE"` | Integer | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NAME": "Cut-Line#1",
      "DIR":  "NORMAL",
      "PT1X": 8.95,
      "PT1Y": 11.0725,
      "PT1Z": 1.205,
      "PT2X": 8.95,
      "PT2Y": -1.0725,
      "PT2Z": 1.205,
      "R": 255,
      "G": 0,
      "B": 0,
      "TYPE": 0
    },
    "2": {
      "NAME": "Cut-Line#2",
      "DIR":  "DIR",
      "PT1X": 0.0,
      "PT1Y": 5.0,
      "PT1Z": 3.0,
      "PT2X": 10.0,
      "PT2Y": 5.0,
      "PT2Z": 3.0,
      "R": 0,
      "G": 0,
      "B": 255,
      "TYPE": 0
    }
  }
}
```

**GET Response Body**

```json
{
  "CUTL": {
    "1": {
      "NAME": "Cut-Line#1",
      "DIR":  "NORMAL",
      "PT1X": 8.95,  "PT1Y": 11.0725, "PT1Z": 1.205,
      "PT2X": 8.95,  "PT2Y": -1.0725, "PT2Z": 1.205,
      "R": 255, "G": 0, "B": 0,
      "TYPE": 0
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

# ── POST: 절단선 생성 ──────────────────────────────────────────────
cutting_lines = {
    "1": {
        "NAME": "Section_A-A",
        "DIR":  "NORMAL",        # 법선 방향 절단
        "PT1X": 5.0,  "PT1Y": 0.0,  "PT1Z": 0.0,
        "PT2X": 5.0,  "PT2Y": 10.0, "PT2Z": 0.0,
        "R": 255, "G": 0, "B": 0,   # 빨간색
        "TYPE": 0
    },
    "2": {
        "NAME": "Section_B-B",
        "DIR":  "NORMAL",
        "PT1X": 10.0, "PT1Y": 0.0,  "PT1Z": 0.0,
        "PT2X": 10.0, "PT2Y": 10.0, "PT2Z": 0.0,
        "R": 0, "G": 128, "B": 0,   # 초록색
        "TYPE": 0
    }
}
resp = requests.post(
    f"{BASE_URL}/db/CUTL",
    json={"Assign": cutting_lines},
    headers=HEADERS
)
print("POST:", resp.status_code, resp.json())

# ── GET: 전체 절단선 조회 ──────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CUTL", headers=HEADERS)
cutlines = resp.json().get("CUTL", {})
print(f"절단선 수: {len(cutlines)}")
for key, val in cutlines.items():
    print(f"  [{key}] {val['NAME']} DIR={val['DIR']}")
    print(f"       PT1=({val['PT1X']}, {val['PT1Y']}, {val['PT1Z']})")
    print(f"       PT2=({val['PT2X']}, {val['PT2Y']}, {val['PT2Z']})")

# ── DELETE: 절단선 삭제 ────────────────────────────────────────────
resp = requests.delete(
    f"{BASE_URL}/db/CUTL",
    json={"Assign": {"1": {}}},
    headers=HEADERS
)
print("DELETE:", resp.status_code)
```

---

## 8. `/db/CLWP` — Plate Cutting Line Diagram<a id="db-clwp"></a>

> **Function:** Defines a cutting line diagram for Plate elements. Unlike CUTL (1D cutting line), three points (PT1, PT2, PT3) define a Plane to extract the sectional forces of plate elements.

### Input URI

```
{base url}/db/CLWP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "CLWP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "Name",        "type": "string"  },
      "DIR":  { "description": "Direction",   "type": "string"  },
      "PT1X": { "description": "Point1X",     "type": "number"  },
      "PT1Y": { "description": "Point1Y",     "type": "number"  },
      "PT1Z": { "description": "Point1Z",     "type": "number"  },
      "PT2X": { "description": "Point2X",     "type": "number"  },
      "PT2Y": { "description": "Point2Y",     "type": "number"  },
      "PT2Z": { "description": "Point2Z",     "type": "number"  },
      "PT3X": { "description": "Point3X",     "type": "number"  },
      "PT3Y": { "description": "Point3Y",     "type": "number"  },
      "PT3Z": { "description": "Point3Z",     "type": "number"  },
      "R":    { "description": "ColorRValue", "type": "integer" },
      "G":    { "description": "ColorGValue", "type": "integer" },
      "B":    { "description": "ColorBValue", "type": "integer" }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Name of Cutting Line | `"NAME"` | String | — | **Required** |
| 2 | Direction · Normal: "NORMAL" · In Plane: "DIR" | `"DIR"` | String | — | **Required** |
| 3 | Point 1 - X | `"PT1X"` | Number | — | **Required** |
| 4 | Point 1 - Y | `"PT1Y"` | Number | — | **Required** |
| 5 | Point 1 - Z | `"PT1Z"` | Number | — | **Required** |
| 6 | Point 2 - X | `"PT2X"` | Number | — | **Required** |
| 7 | Point 2 - Y | `"PT2Y"` | Number | — | **Required** |
| 8 | Point 2 - Z | `"PT2Z"` | Number | — | **Required** |
| 9 | Point 3 - X | `"PT3X"` | Number | — | **Required** |
| 10 | Point 3 - Y | `"PT3Y"` | Number | — | **Required** |
| 11 | Point 3 - Z | `"PT3Z"` | Number | — | **Required** |
| 12 | Line Color · Red | `"R"` | Integer | `0` | Optional |
| 13 | Line Color · Green | `"G"` | Integer | `0` | Optional |
| 14 | Line Color · Blue | `"B"` | Integer | `0` | Optional |

> ⚠️ The official Specifications table gives only two `DIR` values, `"NORMAL"`/`"DIR"`, but the request example in the same article uses `"DIR": "PLANE"`. The table is transcribed as in the source.

> **Note — CUTL vs CLWP comparison:**
>
> | Item | CUTL | CLWP |
> |------|------|------|
> | Target elements | 1D elements such as beam, truss, link | Plate elements |
> | Number of points | 2 points (PT1, PT2) | 3 points (PT1, PT2, PT3) |
> | DIR values | `NORMAL` / `DIR` | `NORMAL` / `DIR` / `PLANE` |
> | `TYPE` field | Yes | No |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NAME": "CL1",
      "DIR":  "PLANE",
      "PT1X": 0,
      "PT1Y": 10710,
      "PT1Z": -1000,
      "PT2X": 0,
      "PT2Y": 10710,
      "PT2Z": 0,
      "PT3X": 0,
      "PT3Y": 9945,
      "PT3Z": 0,
      "R": 0,
      "G": 0,
      "B": 0
    },
    "2": {
      "NAME": "CL2",
      "DIR":  "NORMAL",
      "PT1X": 5.0,
      "PT1Y": 0.0,
      "PT1Z": 0.0,
      "PT2X": 5.0,
      "PT2Y": 10.0,
      "PT2Z": 0.0,
      "PT3X": 5.0,
      "PT3Y": 5.0,
      "PT3Z": 3.0,
      "R": 255,
      "G": 0,
      "B": 0
    }
  }
}
```

**GET Response Body**

```json
{
  "CLWP": {
    "1": {
      "NAME": "CL1",
      "DIR":  "PLANE",
      "PT1X": 0,    "PT1Y": 10710, "PT1Z": -1000,
      "PT2X": 0,    "PT2Y": 10710, "PT2Z": 0,
      "PT3X": 0,    "PT3Y": 9945,  "PT3Z": 0,
      "R": 0, "G": 0, "B": 0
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

# ── POST: 판 절단선 다이어그램 생성 ───────────────────────────────
# 3점으로 평면(Plane)을 정의하여 판 요소 단면력 추출 위치 설정
payload = {
    "Assign": {
        "1": {
            "NAME": "PLATE_CUT_1",
            "DIR":  "PLANE",        # 평면 절단
            "PT1X": 0.0,  "PT1Y": 10.0, "PT1Z": -2.0,
            "PT2X": 0.0,  "PT2Y": 10.0, "PT2Z":  0.0,
            "PT3X": 0.0,  "PT3Y":  8.0, "PT3Z":  0.0,
            "R": 255, "G": 165, "B": 0   # 주황색
        },
        "2": {
            "NAME": "PLATE_CUT_2",
            "DIR":  "NORMAL",       # 법선 방향 절단
            "PT1X": 5.0, "PT1Y": 0.0,  "PT1Z": 0.0,
            "PT2X": 5.0, "PT2Y": 10.0, "PT2Z": 0.0,
            "PT3X": 5.0, "PT3Y": 5.0,  "PT3Z": 3.0,
            "R": 0, "G": 0, "B": 200
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/CLWP", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 전체 판 절단선 조회 ───────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CLWP", headers=HEADERS)
clwp_data = resp.json().get("CLWP", {})
print(f"판 절단선 수: {len(clwp_data)}")
for key, val in clwp_data.items():
    print(f"  [{key}] {val['NAME']} DIR={val['DIR']}")

# ── PUT: 절단선 위치 수정 ──────────────────────────────────────────
update = {
    "Assign": {
        "1": {
            "NAME": "PLATE_CUT_1_UPD",
            "DIR":  "PLANE",
            "PT1X": 0.0,  "PT1Y": 12.0, "PT1Z": -2.0,
            "PT2X": 0.0,  "PT2Y": 12.0, "PT2Z":  0.0,
            "PT3X": 0.0,  "PT3Y": 10.0, "PT3Z":  0.0,
            "R": 255, "G": 0, "B": 0
        }
    }
}
resp = requests.put(f"{BASE_URL}/db/CLWP", json=update, headers=HEADERS)
print("PUT:", resp.status_code, resp.json())
```

---

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following is the full load combination setup workflow for bridge structure design. Combinations for each design code are defined in sequence.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── STEP 1: 일반 하중조합 (LCOM-GEN) ──────────────────────────────
# 구조해석 결과 확인용 기본 조합
gen_payload = {
    "Assign": {
        "1": {
            "NO": 1, "NAME": "GEN_ULS_1",
            "ACTIVE": "ACTIVE", "bCB": False, "iTYPE": 0,
            "DESC": "ULS: 1.35D + 1.5L",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad",  "FACTOR": 1.35},
                {"ANAL": "MV", "LCNAME": "LiveLoad",  "FACTOR": 1.5}
            ]
        },
        "2": {
            "NO": 2, "NAME": "GEN_SLS_1",
            "ACTIVE": "ACTIVE", "bCB": False, "iTYPE": 0,
            "DESC": "SLS: 1.0D + 1.0L",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0},
                {"ANAL": "MV", "LCNAME": "LiveLoad", "FACTOR": 1.0}
            ]
        }
    }
}
r1 = requests.post(f"{BASE_URL}/db/LCOM-GEN", json=gen_payload, headers=HEADERS)
print(f"STEP1 LCOM-GEN: {r1.status_code}")

# ── STEP 2: 강합성 거더 설계 조합 (LCOM-STLCOMP) ──────────────────
stlcomp_payload = {
    "Assign": {
        "1": {
            "NO": 1, "NAME": "COMP_STR_I",
            "ACTIVE": "STRENGTH", "bCB": False, "iTYPE": 0,
            "DESC": "AASHTO Strength I",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad",  "FACTOR": 1.25},
                {"ANAL": "MV", "LCNAME": "LiveLoad",  "FACTOR": 1.75}
            ]
        },
        "2": {
            "NO": 2, "NAME": "COMP_SRV_I",
            "ACTIVE": "SERVICE", "bCB": False, "iTYPE": 0,
            "DESC": "AASHTO Service I",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0},
                {"ANAL": "MV", "LCNAME": "LiveLoad", "FACTOR": 1.0}
            ]
        }
    }
}
r2 = requests.post(f"{BASE_URL}/db/LCOM-STLCOMP", json=stlcomp_payload, headers=HEADERS)
print(f"STEP2 LCOM-STLCOMP: {r2.status_code}")

# ── STEP 3: 내진 하중조합 (LCOM-SEISMIC) ─────────────────────────
seismic_payload = {
    "Assign": {
        "1": {
            "NO": 1, "NAME": "SEIS_EQ_X",
            "ACTIVE": "ACTIVE", "bCB": False, "iTYPE": 0,
            "DESC": "1.0D + 1.0EQ_X + 0.3EQ_Y",
            "vCOMB": [
                {"ANAL": "CS", "LCNAME": "DeadLoad", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RX",       "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RY",       "FACTOR": 0.3}
            ]
        },
        "2": {
            "NO": 2, "NAME": "SEIS_SRSS",
            "ACTIVE": "ACTIVE", "bCB": False, "iTYPE": 3,  # SRSS
            "DESC": "SRSS(RX, RY, RZ)",
            "vCOMB": [
                {"ANAL": "RS", "LCNAME": "RX", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RY", "FACTOR": 1.0},
                {"ANAL": "RS", "LCNAME": "RZ", "FACTOR": 1.0}
            ]
        }
    }
}
r3 = requests.post(f"{BASE_URL}/db/LCOM-SEISMIC", json=seismic_payload, headers=HEADERS)
print(f"STEP3 LCOM-SEISMIC: {r3.status_code}")

# ── STEP 4: 절단선 정의 (CUTL) ────────────────────────────────────
# 교량 주경간 중앙부와 단부 2개소 절단
cutl_payload = {
    "Assign": {
        "1": {
            "NAME": "MidSpan",  "DIR": "NORMAL",
            "PT1X": 50.0, "PT1Y": 0.0,  "PT1Z": 0.0,
            "PT2X": 50.0, "PT2Y": 15.0, "PT2Z": 0.0,
            "R": 255, "G": 0, "B": 0, "TYPE": 0
        },
        "2": {
            "NAME": "QuarterSpan", "DIR": "NORMAL",
            "PT1X": 25.0, "PT1Y": 0.0,  "PT1Z": 0.0,
            "PT2X": 25.0, "PT2Y": 15.0, "PT2Z": 0.0,
            "R": 0, "G": 0, "B": 255, "TYPE": 0
        }
    }
}
r4 = requests.post(f"{BASE_URL}/db/CUTL", json=cutl_payload, headers=HEADERS)
print(f"STEP4 CUTL: {r4.status_code}")

# ── STEP 5: 판 요소 절단선 (CLWP) ────────────────────────────────
# 교량 바닥판(Deck Plate) 절단선 정의
clwp_payload = {
    "Assign": {
        "1": {
            "NAME": "DeckCut_1", "DIR": "PLANE",
            "PT1X": 50.0, "PT1Y": 0.0,  "PT1Z": -0.5,
            "PT2X": 50.0, "PT2Y": 0.0,  "PT2Z":  0.0,
            "PT3X": 50.0, "PT3Y": 15.0, "PT3Z":  0.0,
            "R": 200, "G": 50, "B": 0
        }
    }
}
r5 = requests.post(f"{BASE_URL}/db/CLWP", json=clwp_payload, headers=HEADERS)
print(f"STEP5 CLWP: {r5.status_code}")

# ── 전체 설정 확인 ─────────────────────────────────────────────────
print("\n=== 하중조합 설정 확인 ===")
endpoints = ["LCOM-GEN", "LCOM-STLCOMP", "LCOM-SEISMIC", "CUTL", "CLWP"]
for ep in endpoints:
    r = requests.get(f"{BASE_URL}/db/{ep}", headers=HEADERS)
    data = r.json().get(ep, {})
    print(f"  {ep}: {len(data)}개")
```

---

## LCOM Type Comparison Summary<a id="lcom-type-comparison"></a>

| Endpoint | ACTIVE values | iTYPE(ABS) | Additional fields | Purpose |
|-----------|-----------|:-----------:|----------|------|
| `LCOM-GEN` | INACTIVE / ACTIVE | ✔(2) | — | General analysis results |
| `LCOM-CONC` | INACTIVE / STRENGTH / SERVICE | ✔(2) | `bES` | Concrete design |
| `LCOM-STEEL` | INACTIVE / STRENGTH / SERVICE | — | — | Steel design |
| `LCOM-SRC` | INACTIVE / STRENGTH / SERVICE | — | — | SRC composite design |
| `LCOM-STLCOMP` | INACTIVE / STRENGTH / SERVICE | — | — | Composite steel girder design |
| `LCOM-SEISMIC` | INACTIVE / ACTIVE | — | — | Seismic design |
