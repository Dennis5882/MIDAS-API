# 406. POST – Design Tables (Design Result Tables)

> **Unofficial reference translation** of [406_POST_Design.md](../406_POST_Design.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

This part covers the POST endpoints that extract **Design results**. It includes design code checks (steel), P-M interaction diagrams (Concrete/SRC), and the **Design Forces** tables for RC, steel, SRC and cold-formed members.

Design result endpoints fall into **three URI patterns**.

| # | Endpoint | URI | Method | Request format |
|---|-----------|-----|--------|-----------|
| 1 | [P-M Interaction Diagram](#p-m-interaction-diagram) | `post/PM` | POST | Empty `Argument` |
| 2 | [Steel Code Check](#steel-code-check) | `post/STEELCODECHECK` | POST | Empty `Argument` |
| 3 | [Concrete Design – Beam Design Forces](#concrete-design-beam-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=BEAMDESIGNFORCES` |
| 4 | [Concrete Design – Column Design Forces](#concrete-design-column-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=COLUMNDESIGNFORCES` |
| 5 | [Concrete Design – Brace Design Forces](#concrete-design-brace-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=BRACEDESIGNFORCES` |
| 6 | [Concrete Design – Wall Design Forces](#concrete-design-wall-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=WALLDESIGNFORCES` |
| 7 | [Steel Design – Steel Member Design Forces](#steel-design-steel-member-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=STEELMEMBERDESIGNFORCES` |
| 8 | [SRC Design – SRC Beam Design Forces](#src-design-src-beam-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=SRCBEAMDESIGNFORCES` |
| 9 | [SRC Design – SRC Column Design Forces](#src-design-src-column-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=SRCCOLUMNDESIGNFORCES` |
| 10 | [Cold Formed Design – Cold Formed Steel Member Design Forces](#cold-formed-design-cold-formed-steel-member-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=COLDFORMEDSTEELMEMBERDESIGNFORCES` |

> **Prerequisite:** Analysis and **Design** must be completed before design results can be retrieved. For design code, member and rebar settings, see **[115_DB_Design.md](.././115_DB_Design.md)**.

---

## Common items (Design Forces tables, #3~#10)<a id="common"></a>

The 8 Design Forces tables (#3~#10) that use `post/TABLE` share **the same common request structure as Chapter 402 (Analysis Result Tables)**. The table is selected with `TABLE_TYPE` in the `"Argument"` object of the request body, and the parameters below are supported in common.

### Input URI

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### Common Request Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |
| 4 | Response Unit Setting | `"UNIT"` | Object | System | Optional |
| 4-1 | └ Force | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ Length | `UNIT.DIST` | String | — | Optional |
| 5 | Response Number Format | `"STYLES"` | Object | System | Optional |
| 5-1 | └ Number format · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ Decimal places (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | Element Part Number | `"PARTS"` | Array [String] | All | Optional |
| 7 | Components of Result Table | `"COMPONENTS"` | Array [String] | All | Optional |
| 8 | Node / Element No. Input | `"NODE_ELEMS"` | Object | All | Optional |
| 8-1 | Method 1: specify each ID (e.g. `[1, 2, 3]`) | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 8-2 | Method 2: specify an ID range (e.g. `"1 to 5"`) | `NODE_ELEMS.TO` | String | — | Optional |
| 8-3 | Method 3: specify a structure group name (e.g. `"SG1"`) | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |

### Common Response Structure

```json
{
  "<TABLE_TYPE>": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

> **`Type` column:** In Design Forces tables, the `Type` column is the load combination extreme type (`Max` / `Min`), and the `LComName` column is the design load combination name.

---

## 1. P-M Interaction Diagram<a id="p-m-interaction-diagram"></a>

> **Function:** Extracts **P-M interaction diagram (axial force–moment interaction curve)** data for RC/SRC columns and members. Returns all design results of the current model with no arguments.

### Input URI

```
{base url}/post/PM
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "PM": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "argument": {
        "type": "object",
        "properties": {}
      }
    }
  }
}
```

### Request / Response JSON

The `"Argument"` of the request body is an **empty object**. Returns the P-M interaction dataset of the current design results without filtering.

**POST Request Body**

```json
{
  "Argument": {}
}
```

> **Note:** The manual does not publish a fixed `HEAD`/`DATA` response example. The response contains P-M interaction curve coordinates and required strength points per member/section. The actual response key structure depends on the design code settings of the runtime environment.

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}

# P-M 상관도 데이터 추출 (인자 없이 전체 조회)
payload = {"Argument": {}}

res = requests.post(f"{BASE_URL}/post/PM", json=payload, headers=HEADERS)
res.raise_for_status()

pm_data = res.json()
print("P-M Interaction Diagram 응답 키:", list(pm_data.keys()))
```

---

## 2. Steel Code Check<a id="steel-code-check"></a>

> **Function:** Extracts **design code check results** of steel members (combined strength ratio, slenderness ratio, deflection and allowable deflection per section and element).

### Input URI

```
{base url}/post/STEELCODECHECK
```

### Active Methods

`POST`

### Response fields

| No. | Description | Key | Value Type |
|-----|------|-----|-----------|
| 1 | Section data array | `"vSECT"` | Array [Object] |
| 1-(1) | └ Section ID | `SECT` | Number |
| 1-(2) | └ Combined Strength Ratio | `RAT` | Number |
| 1-(3) | └ Slenderness Ratio | `SLN` | Number |
| 1-(4) | └ Deflection | `DEF` | Number |
| 1-(5) | └ Allowable Deflection | `DEFA` | Number |
| 2 | Element data array | `"vELEM"` | Array [Object] |
| 2-(1) | └ Element ID | `ELEM` | Integer |
| 2-(2) | └ Combined strength ratio | `RAT` | Number |
| 2-(3) | └ Slenderness ratio | `SLN` | Number |
| 2-(4) | └ Deflection | `DEF` | Number |
| 2-(5) | └ Allowable deflection | `DEFA` | Number |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {}
}
```

**Response Body**

```json
{
  "vSECT": [
    {
      "SECT": 1,
      "RAT": 0.611917806624809,
      "SLN": 0.07680554887655298,
      "DEF": -0.0006249514999156769,
      "DEFA": 0.02279999999996812
    },
    {
      "SECT": 2,
      "RAT": 0.4296192038079335,
      "SLN": 0.04946798063250228,
      "DEF": -0.0006016184741690078,
      "DEFA": 0.02279999999995198
    },
    {
      "SECT": 3,
      "RAT": 0.5268570141827795,
      "SLN": 0.06909209873374429,
      "DEF": 0,
      "DEFA": 0.0014103010198308647
    }
  ],
  "vELEM": [
    {
      "ELEM": 10,
      "RAT": 0.12369675848216558,
      "SLN": 0.0023911209516698797,
      "DEF": 1.0658046060985082e-07,
      "DEFA": 0.0011020776874479453
    },
    {
      "ELEM": 11,
      "RAT": 0.13438019223768993,
      "SLN": 0.04707685968078899,
      "DEF": -0.0001707694272293503,
      "DEFA": 0.021697922312579977
    },
    {
      "ELEM": 12,
      "RAT": 0.20046527423634042,
      "SLN": 0.0494679806323982,
      "DEF": -0.000402594921254891,
      "DEFA": 0.022799999999999952
    }
  ]
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}

# 강재 설계 코드 체크 결과 조회 (인자 없음)
res = requests.post(f"{BASE_URL}/post/STEELCODECHECK", json={"Argument": {}}, headers=HEADERS)
res.raise_for_status()
data = res.json()

# 강도비(RAT)가 1.0 이상인 과설계(N.G.) 단면/요소 필터링
ng_sect = [s for s in data.get("vSECT", []) if s["RAT"] >= 1.0]
ng_elem = [e for e in data.get("vELEM", []) if e["RAT"] >= 1.0]

print(f"검토 단면 수: {len(data.get('vSECT', []))}, N.G. 단면: {len(ng_sect)}")
print(f"검토 요소 수: {len(data.get('vELEM', []))}, N.G. 요소: {len(ng_elem)}")

# 최대 강도비 요소 출력
if data.get("vELEM"):
    worst = max(data["vELEM"], key=lambda e: e["RAT"])
    print(f"최대 강도비 요소: ELEM {worst['ELEM']}, RAT = {worst['RAT']:.3f}")
```

---

## 3. Concrete Design – Beam Design Forces<a id="concrete-design-beam-design-forces"></a>

> **Function:** Extracts **Beam member design forces** for RC design. Provides axial force, torsion and positive/negative moments for flexural design.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BEAMDESIGNFORCES"` | RC beam design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(-)", "My(+)"]`

| Column | Meaning |
|----|------|
| `Memb` | Member number |
| `Part` | Member end/position (I, J, etc.) |
| `LComName` | Design load combination name |
| `Type` | Extreme type (`Max`/`Min`) |
| `Fz` | Shear force |
| `Mx` | Torsional moment |
| `My(-)` / `My(+)` | Negative(-)/positive(+) bending moment |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "BEAMDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [1, 2, 3]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(-)", "My(+)"]
  }
}
```

**Response Body**

```json
{
  "BEAMDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(-)", "My(+)"],
    "DATA": [
      ["1", "1", "I", "Strength", "Max", "41.454", "0.000", "73.244", "36.622"]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}

def get_design_table(table_type, keys=None, parts=None, components=None):
    """설계용 부재력 테이블 공통 조회 헬퍼"""
    arg = {
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
    }
    if keys is not None:
        arg["NODE_ELEMS"] = {"KEYS": keys}
    if parts is not None:
        arg["PARTS"] = parts
    if components is not None:
        arg["COMPONENTS"] = components
    res = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    res.raise_for_status()
    return res.json()[table_type]

# RC 보 설계 부재력 조회 (부재 1,2,3의 양 단부)
beam = get_design_table(
    "BEAMDESIGNFORCES",
    keys=[1, 2, 3],
    parts=["PartI", "PartJ"],
)
print("HEAD:", beam["HEAD"])
for row in beam["DATA"]:
    print(row)
```

---

## 4. Concrete Design – Column Design Forces<a id="concrete-design-column-design-forces"></a>

> **Function:** Extracts **Column member design forces** (3-axis forces and moments) for RC design.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"COLUMNDESIGNFORCES"` | RC column design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

| Column | Meaning |
|----|------|
| `Fx` / `Fy` / `Fz` | Axial and shear forces (member coordinate system) |
| `Mx` / `My` / `Mz` | Torsion and 2-axis bending moments |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "COLUMNDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [56]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "COLUMNDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "56", "I", "Strength", "Max", "2510.159", "9.161", "0.271", "0.000", "13.114", "15.975"]
    ]
  }
}
```

### Python Example

```python
# 3번 예제의 get_design_table() 헬퍼 재사용
column = get_design_table(
    "COLUMNDESIGNFORCES",
    keys=[56],
    parts=["PartI", "PartJ"],
)
print("HEAD:", column["HEAD"])
for row in column["DATA"]:
    print(row)
```

---

## 5. Concrete Design – Brace Design Forces<a id="concrete-design-brace-design-forces"></a>

> **Function:** Extracts **Brace member design forces** (3-axis forces and moments) for RC design. The response structure is the same as for columns.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BRACEDESIGNFORCES"` | RC brace design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "BRACEDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [52]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "BRACEDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "52", "I", "Strength", "Max", "2510.159", "9.161", "0.271", "0.000", "13.114", "15.975"]
    ]
  }
}
```

### Python Example

```python
# 가새 설계 부재력 조회
brace = get_design_table("BRACEDESIGNFORCES", keys=[52], parts=["PartI", "PartJ"])
print("HEAD:", brace["HEAD"])
for row in brace["DATA"]:
    print(row)
```

---

## 6. Concrete Design – Wall Design Forces<a id="concrete-design-wall-design-forces"></a>

> **Function:** Extracts **Wall member design forces** for RC design. Wall ID (`WID`) and story (`Story`) information is added.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"WALLDESIGNFORCES"` | RC wall design forces |

### Response HEAD

`["Index", "WID", "Story", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

| Column | Meaning |
|----|------|
| `WID` | Wall ID |
| `Story` | Story name |
| `Part` | Wall position (`Top`/`Bottom`, etc.) |

### ADDITIONAL — `STORY_NAMES` request parameter (2026-08-05 official update)

A `STORY_NAMES` parameter that filters results by story name has been added. It is a **Wall Design Forces only** parameter that is not in the `#3~#10` common parameter table ("Common items" section above).

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9 | Story Names | `"STORY_NAMES"` | Array [String] | All | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "WALLDESIGNFORCES",
    "TABLE_TYPE": "WALLDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [1]
    },
    "COMPONENTS": ["Index", "WID", "Story", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "WALLDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "WID", "Story", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "1", "1F", "Top", "Strength", "Max", "3314.580", "0.000", "19.717", "0.000", "11.341", "0.000"]
    ]
  }
}
```

### Python Example

```python
# 벽체 설계 부재력 조회 (WID로 지정)
wall = get_design_table("WALLDESIGNFORCES", keys=[1])
print("HEAD:", wall["HEAD"])
for row in wall["DATA"]:
    print(row)
```

<!-- om-fields:49514433321881 -->
**Additional fields from the OM source — Concrete Design - Wall Design Forces ([49514433321881](https://support.midasuser.com/hc/en-us/articles/49514433321881))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (3) | Heat | `"HEAT"` | String | - | Optional |
| (4) | Temperature | `"TEMP"` | String | - | Optional |

<!-- /om-fields -->


---

## 7. Steel Design – Steel Member Design Forces<a id="steel-design-steel-member-design-forces"></a>

> **Function:** Extracts **member design forces** (3-axis forces and moments) for steel design.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STEELMEMBERDESIGNFORCES"` | Steel member design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "STEELMEMBERDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [1]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "STEELMEMBERDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "1", "I", "sLCB1", "Max", "-17.635", "-0.009", "0.489", "0.000", "-0.000", "-0.000"]
    ]
  }
}
```

### Python Example

```python
# 강재 부재 설계 부재력 조회 (전체 요소)
steel = get_design_table("STEELMEMBERDESIGNFORCES", parts=["PartI", "PartJ"])
print("HEAD:", steel["HEAD"])
print(f"총 {len(steel['DATA'])}개 행")
for row in steel["DATA"][:5]:
    print(row)
```

---

## 8. SRC Design – SRC Beam Design Forces<a id="src-design-src-beam-design-forces"></a>

> **Function:** Extracts **beam member design forces** for SRC (steel reinforced concrete composite) design. The response columns are similar to RC beams, but note the order of the positive/negative moment columns (`My(+)`, `My(-)`).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"SRCBEAMDESIGNFORCES"` | SRC beam design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(+)", "My(-)"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "SRCBEAMDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [316]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(+)", "My(-)"]
  }
}
```

**Response Body**

```json
{
  "SRCBEAMDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(+)", "My(-)"],
    "DATA": [
      ["1", "316", "I", "rLCB6", "Max", "152.087", "0.000", "72.164", "244.627"]
    ]
  }
}
```

### Python Example

```python
# SRC 보 설계 부재력 조회
src_beam = get_design_table("SRCBEAMDESIGNFORCES", keys=[316], parts=["PartI", "PartJ"])
print("HEAD:", src_beam["HEAD"])
for row in src_beam["DATA"]:
    print(row)
```

---

## 9. SRC Design – SRC Column Design Forces<a id="src-design-src-column-design-forces"></a>

> **Function:** Extracts **column member design forces** (3-axis forces and moments) for SRC design.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"SRCCOLUMNDESIGNFORCES"` | SRC column design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "SRCCOLUMNDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [365]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "SRCCOLUMNDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "365", "I", "rLCB6", "Max", "-3960.926", "40.952", "4.948", "0.000", "19.165", "69.926"]
    ]
  }
}
```

### Python Example

```python
# SRC 기둥 설계 부재력 조회
src_col = get_design_table("SRCCOLUMNDESIGNFORCES", keys=[365], parts=["PartI", "PartJ"])
print("HEAD:", src_col["HEAD"])
for row in src_col["DATA"]:
    print(row)
```

---

## 10. Cold Formed Design – Cold Formed Steel Member Design Forces<a id="cold-formed-design-cold-formed-steel-member-design-forces"></a>

> **Function:** Extracts **member design forces** (3-axis forces and moments) for Cold Formed Steel design.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"COLDFORMEDSTEELMEMBERDESIGNFORCES"` | Cold formed steel member design forces |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "COLDFORMEDSTEELMEMBERDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [313]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "COLDFORMEDSTEELMEMBERDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "313", "I", "cfLCB1", "Max", "-0.000", "0.000", "-58.761", "0.000", "-116.465", "0.000"]
    ]
  }
}
```

### Python Example

```python
# 냉간성형강 부재 설계 부재력 조회
cf = get_design_table("COLDFORMEDSTEELMEMBERDESIGNFORCES", keys=[313], parts=["PartI", "PartJ"])
print("HEAD:", cf["HEAD"])
for row in cf["DATA"]:
    print(row)
```

<!-- om-fields:49514621265305 -->
**Additional fields from the OM source — Cold Formed Design - Cold Formed Steel Member Design Forces ([49514621265305](https://support.midasuser.com/hc/en-us/articles/49514621265305))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (3) | Heat | `"HEAT"` | String | - | Optional |
| (4) | Temperature | `"TEMP"` | String | - | Optional |

<!-- /om-fields -->


---

## End-to-End Workflow<a id="end-to-end-workflow"></a>

Example that collects steel code check results and RC member design forces in one go after analysis and design are completed.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}


def post_table(table_type, **arg_extra):
    """post/TABLE 설계 부재력 공통 조회"""
    arg = {
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
    }
    arg.update(arg_extra)
    res = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    res.raise_for_status()
    return res.json()[table_type]


def steel_code_check():
    """강재 설계 코드 체크 결과"""
    res = requests.post(f"{BASE_URL}/post/STEELCODECHECK", json={"Argument": {}}, headers=HEADERS)
    res.raise_for_status()
    return res.json()


# 1) 강재 코드 체크 — 최대 강도비 요소 확인
scc = steel_code_check()
if scc.get("vELEM"):
    worst = max(scc["vELEM"], key=lambda e: e["RAT"])
    print(f"[Steel] 최대 강도비 요소 ELEM {worst['ELEM']}: RAT = {worst['RAT']:.3f}")

# 2) RC 보/기둥/벽체 설계력 일괄 수집
for tt, label in [
    ("BEAMDESIGNFORCES", "RC 보"),
    ("COLUMNDESIGNFORCES", "RC 기둥"),
    ("WALLDESIGNFORCES", "RC 벽체"),
]:
    tbl = post_table(tt, PARTS=["PartI", "PartJ"])
    print(f"[{label}] {len(tbl['DATA'])}개 행 — HEAD: {tbl['HEAD']}")

# 3) SRC / 냉간성형 부재 설계력
for tt, label in [
    ("SRCBEAMDESIGNFORCES", "SRC 보"),
    ("SRCCOLUMNDESIGNFORCES", "SRC 기둥"),
    ("COLDFORMEDSTEELMEMBERDESIGNFORCES", "냉간성형강"),
]:
    tbl = post_table(tt, PARTS=["PartI", "PartJ"])
    print(f"[{label}] {len(tbl['DATA'])}개 행")
```

---

> **Next part:** **[115_DB_Design.md](.././115_DB_Design.md)** — covers the DB endpoints (11) for design input, such as RC/Steel design code settings, Design Member and Unbraced Length.
