# 115. DB – Design (design input)

> **Unofficial reference translation** of [115_DB_Design.md](../115_DB_Design.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

This chapter covers the **design input DB** that must be entered in the model before running design. It includes a total of **14 endpoints**: RC/steel design codes, rebar input for checking, unbraced length, design member assignment, frame definition, limiting slenderness ratio, member type and mark modification, and rebar data modification for beams/columns/walls/braces.

> **Note 1 — Load Combination (design load combinations):** endpoints for Concrete / Steel / SRC / Composite / Seismic Design load combinations are covered not in this chapter but in **chapter 112 (Load Combinations)**. This chapter describes only the CRUD endpoints that define the "input records (input DB)" needed for design calculation.
>
> **Note 2 — `/db/MEMB` vs `/ope/MEMB`:** `/db/MEMB` (No. 5) in this chapter is a **DB record (CRUD)** that stores and retrieves design member assignment information. In contrast, the **operation** endpoint `/ope/MEMB`, which actually performs member assignment on elements, is covered in **chapter 201 (OPE)**. The two endpoints have similar URIs but are different.

> **Common convention — `"Assign"` wrapping:** POST/PUT requests always put an `"Assign"` object at the top level, and inside it each record is keyed by the target ID (element, section, wall ID, etc.) as a **string key**. In GET responses the top-level key becomes the endpoint's schema name (e.g. `REBB`, `LTSR`) and the same structure is returned.

---

## Endpoint List<a id="endpoints"></a>

| No. | Endpoint | Function | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/DCON`](#db-dcon) | RC design code | POST, GET, PUT, DELETE |
| 2 | [`/db/DSTL`](#db-dstl) | Steel design code | POST, GET, PUT, DELETE |
| 3 | [`/db/RCHK`](#db-rchk) | Rebar input for checking (Beam/Column) | POST, GET, PUT, DELETE |
| 4 | [`/db/LENG`](#db-leng) | Unbraced Length | POST, GET, PUT, DELETE |
| 5 | [`/db/MEMB`](#db-memb) | Member Assignment | POST, GET, PUT, DELETE |
| 6 | [`/db/DCTL`](#db-dctl) | Definition of Frame | POST, GET, PUT, DELETE |
| 7 | [`/db/LTSR`](#db-ltsr) | Limiting Slenderness Ratio | POST, GET, PUT, DELETE |
| 8 | [`/db/MBTP`](#db-mbtp) | Modify Member Type | POST, GET, PUT, DELETE |
| 9 | [`/db/WMAK`](#db-wmak) | Modify Wall Mark | POST, GET, PUT, DELETE |
| 10 | [`/db/REBB`](#db-rebb) | Modify Beam Rebar | POST, GET, PUT, DELETE |
| 11 | [`/db/REBC`](#db-rebc) | Modify Column Rebar | POST, GET, PUT, DELETE |
| 12 | [`/db/REBW`](#db-rebw) | Modify Wall Rebar | POST, GET, PUT, DELETE |
| 13 | [`/db/REBR`](#db-rebr) | Modify Brace Rebar | POST, GET, PUT, DELETE |
| 14 | [`/db/ULCT`](#db-ulct) | Underground Load Combination Type | POST, GET, PUT, DELETE |

> ✅ **The "POST only" note on No. 11 `/db/REBC` was removed because the official revision of 2026-09-28 left it without basis.** The official Active Methods are stated as POST · GET · PUT · DELETE.

---

## 1. `/db/DCON` — RC Design Code<a id="db-dcon"></a>

> **Function:** Specifies the Design Code used for RC (reinforced concrete) member design. Various national codes/versions such as KDS·KCI·ACI·Eurocode·AASHTO are set as strings.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Design Code ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**Main `DGNCODE` values (partial excerpt — 64 in total per the source):**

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

> The table above is only an excerpt of representative values. Many other codes are supported, such as the KSCE-USD·AIK·BS·IRC·TWN·SNiP·SP families. For exact strings, refer to the "Available Design Code" table in the online manual.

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

### Python Example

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

## 2. `/db/DSTL` — Design Steel Code<a id="db-dstl"></a>

> **Function:** Specifies the design code used for Steel member design. KDS·KSSC·AISC·Eurocode3·AASHTO, etc. are set as strings.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Design Code ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**Main `DGNCODE` values (partial excerpt — 66 in total per the source):**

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

> The table above is only an excerpt of representative values. Many other codes are supported, such as the KSCE·AIK·BS5950·JTJ·TWN·NSCP·Japan Road families.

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

### Python Example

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

## 3. `/db/RCHK` — Rebar Input for Checking - Beam/Column<a id="db-rchk"></a>

> **Function:** Enters the actual reinforcement used in design Checking per member (element). Depending on `MEMBTYPE`, either the **BEAM** or **COLUMN** tree is filled, containing detailed main rebar layer and sub-rebar (shear/torsion/bundled) information.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Member Type · Beam: "BEAM" · Column: "COLUMN" | `"MEMBTYPE"` | String | — | **Required** |
| 2 | Crack Checking · Class 1 Exposure Condition: 0 · Class 2 Exposuse Condition: 1 | `"ENVTYPE"` | Integer | — | **Required** |

**When MEMBTYPE == `"BEAM"` — `"BEAM"` object**

| No. | Description | Key | Value Type | Default | Required |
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
| vi | Whether torsion rebar is used | `"bTORSIONAL_BAR"` | Boolean | — | Optional |
| vii | Torsion rebar size | `"sTRTORBARNA"` | String | — | Optional |
| viii | Torsion rebar spacing | `"dTORBAR_SPACING"` | Number | — | Optional |
| ix | Whether bundled rebar is used | `"bBUNDLEDBAR"` | Boolean | — | Optional |
| x | Number of bundled bars | `"dBUNDLEDBARNUM"` | Number | — | Optional |
| xi | Longitudinal rebar size | `"LONGIBARNA"` | String | — | Optional |
| xii | Number of longitudinal bars | `"dLONGIBARNUM"` | Number | — | Optional |

> ⚠️ Checked 2026-08-26 (article id `35993850335897`): `vi`~`xii` (7 fields related to torsion, bundled and longitudinal rebar) exist in the official JSON Schema but do not appear at all in the official Specifications table (the table jumps from `dSUB_BARANGLE` straight to the `COLM` object). They are not in any Required array either, so they are listed as Optional.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `POS_TOP_LAYERS` type (document `Array[Object]`, official table `Array [Obejct]`) — the official Value type has a misspelling or mismatched brackets. Attached based on the Schema and request example of the same article.
> - `POS_BOT_LAYERS` type (document `Array[Object]`, official table `Array [Obejct]`) — the official Value type has a misspelling or mismatched brackets. Attached based on the Schema and request example of the same article.
> - `vPOSITION` type (document `Array[Object]`, official table `Array [Obejct]`) — the official Value type has a misspelling or mismatched brackets. Attached based on the Schema and request example of the same article.
> - `SUB_BAR` type (document `Object`, official table `Array [Object]`) — the JSON Schema of official article 35993850335897 explicitly gives `type: object` for `RCHK.properties.COLM.SUB_BAR`.
> - `POSITION` type (document `String`, official table `Integer`) — the request example “Rebar Input for Checking” in official article 35993850335897 uses `"P1"` (string) for `Assign.1.COLM.vLAYER.vPOSITION.POSITION`.

**When MEMBTYPE == `"COLUMN"` — `"COLM"` object**

| No. | Description | Key | Value Type | Default | Required |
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

**¹⁾ Beam rebar layers (`POS_TOP_LAYERS` / `POS_BOT_LAYERS` item structure)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| (1) | Number of Layers | `"LAYER"` | Integer | — | **Required** |
| (2) | Cover Distance from Surface to Center of Rebars | `"dD"` | Number | — | **Required** |
| (3) | Number of Rebars | `"BAR_NUM"` | Integer | — | **Required** |
| (4) | Size of Rebar 1 | `"BAR_NAME1"` | String | — | **Required** |
| (5) | Size of Rebar 2 | `"BAR_NAME2"` | String | Blank | Optional |

**²⁾ Column rebar layers (`vPOSITION` item structure)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| (1) | Surface Positions · Circle: "P1" · Rectangle: "P1"/"P2" | `"POSITION"` | String | — | **Required** |
| (2) | Number of Rebars | `"BAR_NUM"` | Number | — | **Required** |
| (3) | Size of Rebar 1 | `"BAR_NAME1"` | String | — | **Required** |
| (4) | Size of Rebar 2 | `"BAR_NAME2"` | String | Blank | Optional |

### Request / Response JSON

**POST / PUT Request Body (column + beam mixed)**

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

### Python Example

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
**Additional fields from the official text — Rebar Input for Checking - Beam/Column ([35993850335897](https://support.midasuser.com/hc/en-us/articles/35993850335897))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos in the source): `OPTION_IMJSAME`

<!-- /om-fields -->


---

## 4. `/db/LENG` — Unbraced Length<a id="db-leng"></a>

> **Function:** Enters, per element, the Unbraced Length used in member buckling checks. You can specify the strong/weak axis lengths (Ly, Lz) and lateral-torsional buckling lengths (Lb, Lt), or set automatic calculation by code.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

### Python Example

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

## 5. `/db/MEMB` — Member Assignment<a id="db-memb"></a>

> **Function:** Groups multiple elements into one Design Member. Put the array of element numbers in `AELEM`, and reverse the local axis direction (`bREVERSE`) if needed.
>
> ⚠️ This is a **DB record (CRUD)**. Do not confuse it with the operation endpoint `/ope/MEMB` (chapter 201), which actually performs the assignment.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

### Python Example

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

## 6. `/db/DCTL` — Definition of Frame<a id="db-dctl"></a>

> **Function:** Defines the frame's buckling behavior for design (braced/unbraced), whether the effective length factor (K) is calculated automatically, and the design plane (Design Type).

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

### Python Example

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

## 7. `/db/LTSR` — Limiting Slenderness Ratio<a id="db-ltsr"></a>

> **Function:** Specifies the compression/tension Limiting Slenderness Ratio per element, or skips the check (`bNOTCHECK`).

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Do not check for Slenderness Ratio | `"bNOTCHECK"` | Boolean | `false` | Optional |
| 2 | Limiting Slenderness Ratio for Compression | `"COMP"` | Number | — | **Required** |
| 3 | Limiting Slenderness Ratio for Tension | `"TENS"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

> The official example uses `"LTSR"` as the top-level key, but using `"Assign"` wrapping is recommended, consistent with this chapter's common convention (and other endpoints). Below is an example in the `"Assign"` format.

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

### Python Example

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

## 8. `/db/MBTP` — Modify Member Type<a id="db-mbtp"></a>

> **Function:** Specifies/changes the design member type (Column / Beam / Brace) of elements.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

### Python Example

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

## 9. `/db/WMAK` — Modify Wall Mark Design<a id="db-wmak"></a>

> **Function:** Defines Wall Marks for design. Specifies the mark name and the list of wall IDs belonging to the mark.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

### Python Example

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

## 10. `/db/REBB` — Modify Beam Rebar Data<a id="db-rebb"></a>

> **Function:** Modifies concrete beam rebar data per section (`KEY`) number. Each `ITEMS` item contains, for each of the three zones I·M·J (`BAR_SECTOR_I/M/J`), top/bottom main rebar (`vMAIN_BAR_TOP`/`vMAIN_BAR_BOT`), shear rebar (`SHEAR_BAR`), skin rebar (`SKIN_BAR_NAME`/`SKIN_BAR_NUM`) and cover distance (`MAIN_BAR_DC_TOP`/`MAIN_BAR_DC_BOT`).
>
> ✅ **Reflects the official revision of 2026-09-28.** The official English article (`49513985245849`) updated its body in this revision, and the Korean page now has the same key set. This section follows the revised official body; the previous generation (`CREATE_SUB_SECTION`·`ELEMS`·`LAYER1`/`LAYER2`·`DT`/`DB` family) is no longer in the official documents.

### Input URI

```
{base url}/db/REBB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> The size enum (`D4`~`D57`) is accepted as a `NAME` string, as in the source. The top level of the official JSON Schema is an `Argument` wrapper, but the official example and actual requests use the `Assign` wrapper, so the notation below follows the example.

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

### Parameter

**Root / Item**

| No. | Description | Key | Value Type | Default | Required |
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

**`BAR_SECTOR_I/M/J` zone object**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| a | Top rebar list | `"vMAIN_BAR_TOP"` | Array[Object] | — | **Required** |
| b | Bottom rebar list | `"vMAIN_BAR_BOT"` | Array[Object] | — | **Required** |
| c | Shear rebar list | `"SHEAR_BAR"` | Object | — | **Required** |
| d | Skin Bar Name | `"SKIN_BAR_NAME"` | String | — | **Required** |
| e | Number of Skin Bar | `"SKIN_BAR_NUM"` | Integer | — | **Required** |

**Main rebar list element (`vMAIN_BAR_TOP` / `vMAIN_BAR_BOT`)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| i | Rebar size (name) | `"NAME"` | String | — | **Required** |
| ii | Number of rebar | `"NUM"` | Integer | — | **Required** |

**`SHEAR_BAR` object**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| i | Rebar size (name) | `"NAME"` | String | — | **Required** |
| ii | Number of leg | `"LEG"` | Integer | — | **Required** |
| iii | distance between rebars | `"DIST"` | Number | — | **Required** |

> ⚠️ **Official notation mismatch (checked 2026-10-04).** The official Specifications table gives `DIST` as Integer and the skin rebar count key as `"SKIN_BAR"NUM"` (misplaced quote), but the official JSON Schema and example use number for `DIST` (e.g. `0.15`) and `SKIN_BAR_NUM` as the key. The table above follows the schema and example.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `BAR_SECTOR_I` type (document `Object`, official table `Array [Object]`) — the request example “Modify Beam Rebar Data” in official article 49513985245849 uses `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}` (object) for `Assign.211.ITEMS.BAR_SECTOR_I`.
> - `BAR_SECTOR_M` type (document `Object`, official table `Array [Object]`) — the request example “Modify Beam Rebar Data” in official article 49513985245849 uses `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":4}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}` (object) for `Assign.211.ITEMS.BAR_SECTOR_M`.
> - `BAR_SECTOR_J` type (document `Object`, official table `Array [Object]`) — the request example “Modify Beam Rebar Data” in official article 49513985245849 uses `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}` (object) for `Assign.211.ITEMS.BAR_SECTOR_J`.
> - `SHEAR_BAR` type (document `Object`, official table `Array [Object]`) — the request example “Modify Beam Rebar Data” in official article 49513985245849 uses `{"NAME":"D13","LEG":3,"DIST":0.15}` (object) for `Assign.211.ITEMS.BAR_SECTOR_I.SHEAR_BAR`.

### Request / Response JSON

**POST / PUT Request Body** (official example)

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

### Python Example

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
**Additional fields from the official text — Modify Beam Rebar Data ([59358984494233](https://support.midasuser.com/hc/en-us/articles/59358984494233))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

## 11. `/db/REBC` — Modify Column Rebar Data<a id="db-rebc"></a>

> **Function:** Modifies concrete column rebar data per section (`KEY`) number. Includes main rebar (`vMAIN_BAR`), end/center shear rebar (`SHEAR_BAR_END`/`SHEAR_BAR_CEN`), hoop type (`HOOP_TYPE`) and the number of bars at the beam-column joint (`NUM_BAR_BC_JOINT`).
>
> ✅ **Reflects the official revision of 2026-09-28.** The official English article (`49513980544793`) was revised to state that `GET`/`PUT`/`DELETE` are also supported. The "POST only" note in the previous edition was removed because this revision left it without official basis.

### Input URI

```
{base url}/db/REBC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> The size enum (`D4`~`D57`) is accepted as a `NAME` string.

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

### Parameter

**Root / Item**

| No. | Description | Key | Value Type | Default | Required |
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

**`vMAIN_BAR` element**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| a | Rebar size (name) | `"NAME"` | String | — | **Required** |
| b | Total number of rebar | `"NUM"` | Integer | — | **Required** |
| c | Number of column row for rebar | `"ROW"` | Integer | — | **Required** |
| d | Distance from Concrete Face to Center of Rebar | `"D0"` | Number | — | **Required** |
| e | Use Corner rebar | `"bUSE_CORNER"` | Boolean | — | **Required** |
| f | Corner rebar name | `"NAME_CORNER"` | String | — | **Required** |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` object (common structure)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| a | Rebar size (name) | `"NAME"` | String | — | **Required** |
| b | Number of Leg (local Y dir.) | `"LEG_Y"` | Integer | — | **Required** |
| c | Number of Leg (local Z dir.) | `"LEG_Z"` | Integer | — | **Required** |
| d | Distance between rebars | `"DIST"` | Number | — | **Required** |

> ⚠️ **Official notation mismatch (checked 2026-10-04).** The official table gives the concrete face distance key as `"DO"` (letter O) and the hoop type key as `"HOOP TYPE"` (with a space), but the official JSON Schema and example use `"D0"` (digit 0, inside the `vMAIN_BAR` element) and `"HOOP_TYPE"`. The table above follows the schema and example.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `SHEAR_BAR_END` type (document `Object`, official table `Array [Object]`) — the request example “Modify Column Rebar Data” in official article 49513980544793 uses `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}` (object) for `Assign.101.ITEMS.SHEAR_BAR_END`.
> - `SHEAR_BAR_CEN` type (document `Object`, official table `Array [Object]`) — the request example “Modify Column Rebar Data” in official article 49513980544793 uses `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}` (object) for `Assign.101.ITEMS.SHEAR_BAR_CEN`.

### Request / Response JSON

**POST Request Body** (official example)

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

### Python Example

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
**Additional fields from the official text — Modify Column Rebar Data ([59359088215065](https://support.midasuser.com/hc/en-us/articles/59359088215065))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1.1 | [General] Create Sub Section | `"CREATE_SUB_SECTION"` | boolean | false | Optional |
| 1.2 | Main Rebar | `"MAIN_BAR"` | object | - | **Required** |
| 1.8 | [When "CREATE_SUB_SECTION" is true] Element List | `"ELEMS"` | object | - | **Required** |
| 1.8.1 | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array [integer] | - | Optional |
| 1.8.2 | Specify ID Range | `"TO"` | string | - | Optional |
| 1.8.3 | Structure Group Name | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |

<!-- /om-fields -->


---

## 12. `/db/REBW` — Modify Wall Rebar Data<a id="db-rebw"></a>

> **Function:** Modifies rebar data per wall number. Includes vertical/horizontal rebar (`VER_BAR`/`HOR_BAR`), end rebar (`END_BAR`/`NUM_END_BAR`), boundary element horizontal rebar (`BE_HOR_BAR`) and its length (`BE_LENGTH`), cover distances (`DW`/`DE`), thickness and the list of applicable stories (`vSTORY_KEY`).
>
> ✅ **Reflects the official revision of 2026-09-28.** The official English article (`49514033006745`) updated its body in this revision, and the Korean page now has the same key set. The previous edition's `CREATE_SUB_WALL_ID`·`STORY`·`VERTICAL_REBAR`·`HORIZONTAL_REBAR`·`END_REBAR` family is not in the official documents and was removed.

### Input URI

```
{base url}/db/REBW
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> The size enum (`D4`~`D57`) is accepted as a `NAME` string.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

> ⚠️ **Official notation mismatch (checked 2026-10-04).** The official table gives the size key of vertical, horizontal, end and boundary element rebar as `"NUM"` (String), but the official JSON Schema and example use `"NAME"`. The table above follows the schema and example.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `VER_BAR` type (document `Object`, official table `Array [Object]`) — the request example “Modify Wall Rebar Data” in official article 49514033006745 uses `{"NAME":"D13","DIST":0.35}` (object) for `Assign.1.ITEMS.VER_BAR`.
> - `HOR_BAR` type (document `Object`, official table `Array [Object]`) — the request example “Modify Wall Rebar Data” in official article 49514033006745 uses `{"NAME":"D10","DIST":0.28}` (object) for `Assign.1.ITEMS.HOR_BAR`.
> - `END_BAR` type (document `Object`, official table `Array [Object]`) — the request example “Modify Wall Rebar Data” in official article 49514033006745 uses `{"NAME":"D13","DIST":0.1}` (object) for `Assign.1.ITEMS.END_BAR`.
> - `BE_HOR_BAR` type (document `Object`, official table `Array [Object]`) — the request example “Modify Wall Rebar Data” in official article 49514033006745 uses `{"NAME":"","DIST":0.2}` (object) for `Assign.1.ITEMS.BE_HOR_BAR`.

### Request / Response JSON

**POST Request Body** (official example)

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

### Python Example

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
**Additional fields from the official text — Modify Wall Rebar Data ([49514033006745](https://support.midasuser.com/hc/en-us/articles/49514033006745))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Section No. | `"KEY"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:59359110968345 -->
**Additional fields from the official text — Modify Wall Rebar Data ([59359110968345](https://support.midasuser.com/hc/en-us/articles/59359110968345))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

## 13. `/db/REBR` — Modify Brace Rebar Data<a id="db-rebr"></a>

> **Function:** Modifies concrete Brace rebar data per section number. The structure is similar to columns (REBC) but without `USE_CORNER`/`HOOK_TYPE`, consisting of main rebar (`MAIN_BAR`), end/center shear rebar, cover (`DO`) and hoop type (`HOOP_TYPE`).

### Input URI

```
{base url}/db/REBR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> The size enum (`D4`~`D57`) is abbreviated.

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

### Parameter

| No. | Description | Key | Value Type | Default | Required |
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

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` object (common structure)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| a | [General] End Hoop Rebar Size / Center Hoop Rebar Size · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| b | [General] End(I & J) y / Center(M) y | `"LEG_Y"` | Integer | — | **Required** |
| c | [General] End(I & J) z / Center(M) z | `"LEG_Z"` | Integer | — | **Required** |
| d | [General] Distance between rebars End(I & J) @ / Distance between rebars. Center(M) @ | `"DIST"` | Number | — | **Required** |

**When `CREATE_SUB_SECTION == true` — `ELEMS` (choose 1 of KEYS / TO / STRUCTURE_GROUP_NAME)**

| No. | Description | Key | Value Type | Default | Required |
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

### Python Example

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

## 14. `/db/ULCT` — Underground Load Combination Type<a id="db-ulct"></a>

> **Function:** Specifies per member whether Underground Loads combinations are applied.
>
> On 2026-12-07 the Input URI in the official text was corrected to `db/ULCT`, matching the address of this section (article id `49513792356505`). Previously the body read `db/LTSR` in en-us, ko and ja alike (the address of the [Limiting Slenderness Ratio ↗](https://support.midasuser.com/hc/en-us/articles/49513681377689) article in the row just above), and this repository had written `/db/ULCT` based on the official TOC (Design row 8) and the fields. The same feature in the design code namespace (`DESIGN/STEEL/KDS-41-30-2022/ULCT`, `DESIGN/RC/KDS-41-20-2022/ULCT`) is a separate article.

### Input URI

```
{base url}/db/ULCT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Parameter

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Assign Member · For Underground Loads : true · For None-underground Loads : false | `"bUNDERLOADTYPE"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT Request Body** (keys are member numbers)

```json
{"Assign": {"2": {"bUNDERLOADTYPE": true}, "397": {"bUNDERLOADTYPE": false}}}
```

### Python Example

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

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The script below shows the typical flow of building the design input DB in order: **set RC design code (DCON) → set steel design code (DSTL) → assign design members (MEMB) → set unbraced length (LENG) → assign column rebar (REBC)**, then retrieves one item again (GET) to verify. A simple CRUD helper is included at the end.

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
#    ※ 실제 배정 '작업'은 /ope/MEMB (201장). 여기서는 DB 레코드 저장.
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
