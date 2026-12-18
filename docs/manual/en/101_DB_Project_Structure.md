# 101. DB – Project / View / Structure Endpoints

> **Unofficial reference translation** of [101_DB_Project_Structure.md](../101_DB_Project_Structure.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)  
> **Last official edit:** 2025.11.04 · **This file synced:** 2026-06-29  
> **Target products:** MIDAS Civil NX · MIDAS Gen NX

---

## Overview<a id="overview"></a>

Endpoints for project information, unit system, structure type, groups, view colors, and span and Story data.

**Common rules:**
- **Request body:** starts with the `"Assign"` key, numeric key (ID) → data structure
- Data required in a new file, such as units (`/db/UNIT`) and structure type (`/db/STYP`), **supports only `GET` / `PUT`**
- All other general data supports `POST / GET / PUT / DELETE`

| No. | Endpoint | Function | Method |
|-----|----------|------|--------|
| 1 | [`/db/PJCF`](#db-pjcf) | Project Information | POST, GET, PUT, DELETE |
| 2 | [`/db/UNIT`](#db-unit) | Unit System | **GET, PUT** |
| 3 | [`/db/STYP`](#db-styp) | Structure Type | **GET, PUT** |
| 4 | [`/db/STYP-M1`](#db-styp-m1) | Structure Type (Hyper-S) | **GET, PUT, DELETE** |
| 5 | [`/db/GRUP`](#db-grup) | Structure Group | POST, GET, PUT |
| 6 | [`/db/BNGR`](#db-bngr) | Boundary Group | POST, GET, PUT |
| 7 | [`/db/LDGR`](#db-ldgr) | Load Group | POST, GET, PUT, DELETE |
| 8 | [`/db/TDGR`](#db-tdgr) | Tendon Group | POST, GET, PUT, DELETE |
| 9 | [`/db/NPLN`](#db-npln) | Named Plane | POST, GET, PUT, DELETE |
| 10 | [`/db/CO_M`](#db-co_m) | Material Color | **GET, PUT** |
| 11 | [`/db/CO_S`](#db-co_s) | Section Color | **GET, PUT** |
| 12 | [`/db/CO_T`](#db-co_t) | Thickness Color | **GET, PUT** |
| 13 | [`/db/CO_F`](#db-co_f) | Floor Load Color | **GET, PUT** |
| 14 | [`/db/SPAN`](#db-span) | Span Information | POST, GET, PUT, DELETE |
| 15 | [`/db/STOR`](#db-stor) | Story Data | POST, GET, PUT, DELETE |

---

## Common helper function (Python)<a id="python-helpers"></a>

```python
import requests
import os

BASE_URL = os.getenv("MIDAS_BASE_URL", "https://moa-engineers.midasit.com:443/gen")
MAPI_KEY = os.getenv("MIDAS_MAPI_KEY", "your-mapi-key-here")

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {
        "Content-Type": "application/json",
        "MAPI-Key": MAPI_KEY,
    }
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. `/db/PJCF` — Project Information<a id="db-pjcf"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/PJCF` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Project Information ↗](https://support.midasuser.com/hc/en-us/articles/35801869341337) |

### JSON Schema

```json
{
  "PJCF": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "PROJECT":  { "description": "ProjectName",   "type": "string" },
      "REVISION": { "description": "RevisionInfo",  "type": "string" },
      "USER":     { "description": "User",           "type": "string" },
      "EMAIL":    { "description": "E-mail",         "type": "string" },
      "ADDRESS":  { "description": "Address",        "type": "string" },
      "TEL":      { "description": "Telephone",      "type": "string" },
      "FAX":      { "description": "Fax",            "type": "string" },
      "CLIENT":   { "description": "Client",         "type": "string" },
      "TITLE":    { "description": "Title",          "type": "string" },
      "ENGINEER": { "description": "ReviewName",     "type": "string" },
      "EDATE":    { "description": "ReviewDate",     "type": "string" },
      "CHECK1":   { "description": "ReviewName",     "type": "string" },
      "CDATE1":   { "description": "ReviewDate",     "type": "string" },
      "CHECK2":   { "description": "ReviewName",     "type": "string" },
      "CDATE2":   { "description": "ReviewDate",     "type": "string" },
      "CHECK3":   { "description": "ReviewName",     "type": "string" },
      "CDATE3":   { "description": "ReviewDate",     "type": "string" },
      "APPROVE":  { "description": "ReviewName",     "type": "string" },
      "ADATE":    { "description": "ReviewDate",     "type": "string" },
      "COMMENT":  { "description": "Comments",       "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "PROJECT":  "Cable",
      "REVISION": "940",
      "USER":     "LJW",
      "EMAIL":    "cle1123",
      "ADDRESS":  "MIDASIT",
      "TEL":      "031789",
      "FAX":      "031789",
      "CLIENT":   "MIDASIT",
      "TITLE":    "CableBridge",
      "ENGINEER": "A",
      "EDATE":    "23.11",
      "CHECK1":   "B",
      "CDATE1":   "24.11",
      "CHECK2":   "C",
      "CDATE2":   "24.12",
      "CHECK3":   "D",
      "CDATE3":   "24.12",
      "APPROVE":  "E",
      "ADATE":    "14.2",
      "COMMENT":  "Good"
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Project Name | `"PROJECT"` | String | - | Optional |
| 2 | Revision Info | `"REVISION"` | String | - | Optional |
| 3 | Username | `"USER"` | String | - | Optional |
| 4 | E-mail | `"EMAIL"` | String | - | Optional |
| 5 | Address | `"ADDRESS"` | String | - | Optional |
| 6 | Telephone Numbers | `"TEL"` | String | - | Optional |
| 7 | Fax Numbers | `"FAX"` | String | - | Optional |
| 8 | Client Information | `"CLIENT"` | String | - | Optional |
| 9 | Title | `"TITLE"` | String | - | Optional |
| 10 | Reviewer Name 1 | `"ENGINEER"` | String | - | Optional |
| 11 | Reviewed Date 1 | `"EDATE"` | String | - | Optional |
| 12 | Reviewer Name 2 | `"CHECK1"` | String | - | Optional |
| 13 | Reviewed Data 2 | `"CDATE1"` | String | - | Optional |
| 14 | Reviewer Name 3 | `"CHECK2"` | String | - | Optional |
| 15 | Reviewed Data 3 | `"CDATE2"` | String | - | Optional |
| 16 | Reviewer Name 4 | `"CHECK3"` | String | - | Optional |
| 17 | Reviewed Data 4 | `"CDATE3"` | String | - | Optional |
| 18 | Reviewer Name 5 | `"APPROVE"` | String | - | Optional |
| 19 | Reviewed Data 5 | `"ADATE"` | String | - | Optional |
| 20 | Comments | `"COMMENT"` | String | - | Optional |

> ✅ **Resolved, confirmed 2026-09-06:** Key No. 18 in the official Specifications table was the typo `"APROVE"` (1 P); the 2026-09-01 update of the official text corrected it to `"APPROVE"` (2 P) (article id `35801869341337`; on recheck `APPROVE` appears 3 times, `APROVE` 0 times). This document used the correct spelling from the start, so no table change was needed.

### Python Example

```python
# 프로젝트 정보 설정
result = midas_api("POST", "/db/pjcf", {
    "Assign": {
        "1": {
            "PROJECT":  "My Building Project",
            "USER":     "Dennis",
            "CLIENT":   "ABC Corp",
            "TITLE":    "10-Story RC Frame",
            "ENGINEER": "Dennis",
            "EDATE":    "2026-06-29",
            "COMMENT":  "Initial modeling"
        }
    }
})

# 프로젝트 정보 조회
result = midas_api("GET", "/db/pjcf")
print(result)
```

---

## 2. `/db/UNIT` — Unit System<a id="db-unit"></a>

> ⚠️ **Data required in a new file:** only `GET` / `PUT` work.

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/UNIT` |
| **Methods** | `GET`, `PUT` |
| **Official documentation** | [Unit System ↗](https://support.midasuser.com/hc/en-us/articles/35802155483801) |

### JSON Schema

```json
{
  "UNIT": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "FORCE":  { "description": "Force",       "type": "string" },
      "DIST":   { "description": "Distance",    "type": "string" },
      "HEAT":   { "description": "Heat",        "type": "string" },
      "TEMPER": { "description": "TemperUnit",  "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "FORCE":  "KN",
      "DIST":   "M",
      "HEAT":   "KJ",
      "TEMPER": "C"
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Force (Mass) · N (kg): "N" · kN (ton): "KN" · kgf (kg): "KGF" · tonf (ton): "TONF" · lbf (lb): "LBF" · kips (kips/g): "KIPS" | `"FORCE"` | String | - | Optional |
| 2 | Length · m: "M" · cm: "CM" · mm: "MM" · ft: "FT" · in: "IN" | `"DIST"` | String | - | Optional |
| 3 | Heat · cal: "CAL" · kcal: "KCAL" · J: "J" · kJ: "KJ" · Btu: "BTU" | `"HEAT"` | String | - | Optional |
| 4 | Temperature Unit · Celsius: "C" · Fahrenheit: "F" | `"TEMPER"` | String | - | Optional |

#### Force unit details

| Value | Force unit | Mass unit |
|----|---------|----------|
| `"N"` | N | kg |
| `"KN"` | kN | ton |
| `"KGF"` | kgf | kg |
| `"TONF"` | tonf | ton |
| `"LBF"` | lbf | lb |
| `"KIPS"` | kips | kips/g |

#### Length unit details

| Value | Length unit |
|----|----------|
| `"M"` | m |
| `"CM"` | cm |
| `"MM"` | mm |
| `"FT"` | ft |
| `"IN"` | in |

### Python Example

```python
# 단위 설정 (SI: kN, m — 한국 건축구조 기준)
result = midas_api("PUT", "/db/unit", {
    "Assign": {
        "1": {
            "FORCE":  "KN",
            "DIST":   "M",
            "HEAT":   "KJ",
            "TEMPER": "C"
        }
    }
})

# 단위 설정 (tonf, m — 대만 RC 설계 기준)
result = midas_api("PUT", "/db/unit", {
    "Assign": {
        "1": {
            "FORCE":  "TONF",
            "DIST":   "M",
            "HEAT":   "KCAL",
            "TEMPER": "C"
        }
    }
})

# 현재 단위 조회
result = midas_api("GET", "/db/unit")
print(result)
```

---

## 3. `/db/STYP` — Structure Type<a id="db-styp"></a>

> ⚠️ **Data required in a new file:** only `GET` / `PUT` work.

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/STYP` |
| **Methods** | `GET`, `PUT` |
| **Official documentation** | [Structure Type ↗](https://support.midasuser.com/hc/en-us/articles/35802404495257) |

### JSON Schema

```json
{
  "STYP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "STYP":        { "description": "StructureType",            "type": "integer" },
      "MASS":        { "description": "MassType",                 "type": "integer" },
      "bMASSOFFSET": { "description": "ConsiderOffset",           "type": "boolean" },
      "bSELFWEIGHT": { "description": "ConvertSelfWeight",        "type": "boolean" },
      "SMASS":       { "description": "StructureMassType",        "type": "integer" },
      "GRAV":        { "description": "Gravity",                  "type": "number"  },
      "TEMP":        { "description": "InitialTemperature",       "type": "number"  },
      "bALIGNBEAM":  { "description": "AlignTopofBeamSection",    "type": "boolean" },
      "bALIGNSLAB":  { "description": "AlignTopofSlab(Plate)",    "type": "boolean" },
      "bROTRIGID":   { "description": "ConsideringRotationalRigid","type": "boolean" }
    }
  }
}
```

### Request Examples

**Basic 3-D structure (no self-weight conversion)**

```json
{
  "Assign": {
    "1": {
      "STYP":        0,
      "MASS":        1,
      "bMASSOFFSET": false,
      "bSELFWEIGHT": false,
      "GRAV":        9.806,
      "TEMP":        0,
      "bALIGNBEAM":  false,
      "bALIGNSLAB":  false,
      "bROTRIGID":   false
    }
  }
}
```

**3-D structure (self-weight → mass conversion, rotational rigid body considered)**

```json
{
  "Assign": {
    "1": {
      "STYP":        0,
      "MASS":        2,
      "bMASSOFFSET": false,
      "bSELFWEIGHT": true,
      "SMASS":       2,
      "GRAV":        9.806,
      "TEMP":        0,
      "bALIGNBEAM":  false,
      "bALIGNSLAB":  false,
      "bROTRIGID":   true
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Structure Type · 3-D: 0 · X-Z Plane: 1 · Y-Z Plane: 2 · X-Y Plane: 3 · Constraint RZ: 4 | `"STYP"` | Integer | System | Optional |
| 2 | Mass Type · Lumped Mass: 1 · Consistent Mass: 2 | `"MASS"` | Integer | - | Optional |
| 3 | Consider Off-diagonal Masses | `"bMASSOFFSET"` | Boolean | `false` | Optional |
| 4 | Convert Self-Weight to Mass | `"bSELFWEIGHT"` | Boolean | `false` | Optional |
| 5 | [When Convert Self-weight into Masses, "bSELFWEIGHT" is True] Structure Mass Type · Convert to X, Y, Z: 1 · Convert to X, Y: 2 · Convert to Z: 3 | `"SMASS"` | Integer | `1` | Optional |
| 6 | Gravity Acceleration | `"GRAV"` | Number | System | Optional |
| 7 | Initial Temperature | `"TEMP"` | Number | 0 | Optional |
| 8 | Align Top of Beam Section | `"bALIGNBEAM"` | Boolean | `false` | Optional |
| 9 | Align Top of Slab (Plate) | `"bALIGNSLAB"` | Boolean | `false` | Optional |
| 10 | Considering Rotational Rigid | `"bROTRIGID"` | Boolean | `false` | Optional |

> ⚠️ **Correction after recheck, 2026-08-25:** the defaults of `bMASSOFFSET`/`bSELFWEIGHT`/`bALIGNBEAM`/`bALIGNSLAB`/`bROTRIGID` were previously `-` (not stated), but the official Specifications table (article id `35802404495257`) states `false` for all of them, so they were corrected. `SMASS` also has an explicit default of `1`, applied as well.

#### Structure Type (`STYP`) details

| Value | Structure type |
|----|----------|
| `0` | 3-D (default) |
| `1` | X-Z Plane |
| `2` | Y-Z Plane |
| `3` | X-Y Plane |
| `4` | Constraint RZ |

### Python Example

```python
# 구조 타입 설정 (3-D, Lumped Mass, 자중 변환 없음)
result = midas_api("PUT", "/db/styp", {
    "Assign": {
        "1": {
            "STYP":        0,       # 3-D
            "MASS":        1,       # Lumped Mass
            "bMASSOFFSET": False,
            "bSELFWEIGHT": False,
            "GRAV":        9.806,
            "TEMP":        0,
            "bALIGNBEAM":  False,
            "bALIGNSLAB":  False,
            "bROTRIGID":   False
        }
    }
})

# 현재 구조 타입 조회
result = midas_api("GET", "/db/styp")
print(result)
```

---

## 4. `/db/STYP-M1` — Structure Type (Hyper-S)<a id="db-styp-m1"></a>

> ⚠️ **Hyper-S (MEC) solver only.** This endpoint has its own article and schema, separate from the classic `/db/STYP`. **Active Methods:** `GET`, `PUT`, `DELETE` (POST not supported). The official text does not explain why POST is missing or what DELETE actually does (e.g. whether it resets to defaults or leaves it completely empty), so this is unconfirmed — given that, like the classic `/db/UNIT`·`/db/STYP`, this data must exist in a new file, the combination is odd; check the response with GET before using it.

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/STYP-M1` |
| **Methods** | `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Structure Type (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56375311138201) |

### JSON Schema

```json
{
  "STYP-M1": {
    "Assign": {
      "<ID>": {
        "STYPE": { "description": "Structure Type", "type": "string (enum)" },
        "MASS_CONTROL": {
          "description": "Mass Control Parameter (Required)",
          "type": "object",
          "properties": {
            "MASS_TYPE":  { "description": "Lumped Mass(LUMPED) / Consistent Mass(CONSISTENT)", "type": "string (enum)" },
            "MASS_POS":   { "description": "MASS_TYPE=LUMPED일 때 필수 — Centroid(CENTROID) / Offset(OFFSET). MASS_TYPE=CONSISTENT면 불가", "type": "string (enum)" },
            "SELFWEIGHT": { "description": "자중을 질량으로 변환할지 여부", "type": "boolean" },
            "MASS_AXIS":  { "description": "SELFWEIGHT=true일 때 필수 — XYZ / XY / Z (SELFWEIGHT=false면 불가. MASS_TYPE=CONSISTENT & SELFWEIGHT=true면 XYZ만 허용)", "type": "string (enum)" }
          }
        },
        "GRAV":      { "description": "Gravity Acceleration", "type": "number" },
        "TEMP":      { "description": "Initial Temperature", "type": "number" },
        "ALIGNBEAM": { "description": "Align Top of Beam Section with Center Line (X-Y Plane) for Display", "type": "boolean" },
        "ALIGNSLAB": { "description": "Align Top of Slab(Plate) Section with Center Line (X-Y Plane) for Display", "type": "boolean" }
      }
    }
  }
}
```

> ⚠️ The official JSON Schema defines the `STYPE` enum as `["_3D", "XZ", "YZ", "XY", "RZ"]` (with a leading underscore), but the Request Examples and Specifications table of the same article consistently use `"3D"` (no underscore). Following this repository's rule (examples take precedence over the table), the examples and table below use `"3D"`.

### Request Examples

**Lumped Mass**

```json
{
  "Assign": {
    "1": {
      "STYPE": "3D",
      "MASS_CONTROL": {
        "MASS_TYPE": "LUMPED",
        "MASS_POS": "CENTROID",
        "SELFWEIGHT": true,
        "MASS_AXIS": "XYZ"
      },
      "GRAV": 9.806,
      "TEMP": 0,
      "ALIGNBEAM": false,
      "ALIGNSLAB": false
    }
  }
}
```

**Consistent Mass**

```json
{
  "Assign": {
    "1": {
      "STYPE": "3D",
      "MASS_CONTROL": {
        "MASS_TYPE": "CONSISTENT",
        "SELFWEIGHT": true,
        "MASS_AXIS": "XYZ"
      },
      "GRAV": 9.806,
      "TEMP": 0,
      "ALIGNBEAM": false,
      "ALIGNSLAB": false
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Structure Type · 3-D: `3D` / X-Z Plane: `XZ` / Y-Z Plane: `YZ` / X-Y Plane: `XY` / Constraint RZ: `RZ` | `"STYPE"` | String (enum) | `"3D"` | Optional |
| 2 | Mass Control Parameter | `"MASS_CONTROL"` | Object | – | Required |
| 2-(1) | └ Mass Type · Lumped Mass: LUMPED · Consistent Mass: CONSISTENT | `"MASS_TYPE"` | String (enum) | – | **Required** |
| 2-(2) | └ [When MASS_TYPE = "LUMPED"] Mass Position · Consider Mass at the Centroid of Section: CENTROID · Consider Mass at the Offset Position: OFFSET | `"MASS_POS"` | String (enum) | – | **Required** |
| 2-(3) | └ Convert Self-weight into Masses | `"SELFWEIGHT"` | Boolean | – | Required |
| 2-(4) | └ [When SELFWEIGHT = true] Convert to X, Y, Z / Convert to X, Y / Convert to Z · X, Y, Z: XYZ · X, Y: XY · Z: Z When MASS_TYPE = "CONSISTENT", only XZY | `"MASS_AXIS"` | String (enum) | – | **Required** |
| 3 | Gravity Acceleration | `"GRAV"` | Number | System | Optional |
| 4 | Initial Temperature | `"TEMP"` | Number | `0` | Optional |
| 5 | Align Top of Beam Section with Center Line (X-Y Plane) for Display | `"ALIGNBEAM"` | Boolean | `false` | Optional |
| 6 | Align Top of Slab(Plate) Section with Center Line (X-Y Plane) for Display | `"ALIGNSLAB"` | Boolean | `false` | Optional |

### Python Example

```python
# 구조 타입 설정 (Hyper-S, 3-D, Lumped Mass, 자중 변환 있음)
payload = {
    "Assign": {
        "1": {
            "STYPE": "3D",
            "MASS_CONTROL": {
                "MASS_TYPE": "LUMPED",
                "MASS_POS": "CENTROID",
                "SELFWEIGHT": True,
                "MASS_AXIS": "XYZ"
            },
            "GRAV": 9.806,
            "TEMP": 0,
            "ALIGNBEAM": False,
            "ALIGNSLAB": False
        }
    }
}
result = midas_api("PUT", "/db/STYP-M1", payload)

# 현재 구조 타입(Hyper-S) 조회
result = midas_api("GET", "/db/STYP-M1")
print(result)
```

---

## 5. `/db/GRUP` — Structure Group<a id="db-grup"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/GRUP` |
| **Methods** | `POST`, `GET`, `PUT` |
| **Official documentation** | [Structure Group ↗](https://support.midasuser.com/hc/en-us/articles/35802441712921) |

### JSON Schema

```json
{
  "GRUP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":   { "description": "GroupName",    "type": "string" },
      "P_TYPE": { "description": "PlaneType",    "type": "integer" },
      "N_LIST": {
        "description": "NodeList",
        "type": "array",
        "items": { "type": "integer" }
      },
      "E_LIST": {
        "description": "ElementList",
        "type": "array",
        "items": { "type": "integer" }
      }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "NAME":   "CENTER_",
      "P_TYPE": 0,
      "N_LIST": [1, 2, 3, 4, 5],
      "E_LIST": [1, 2, 3, 4, 5]
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Structure Group Name | `"NAME"` | String | - | **Required** |
| 2 | Plane Type | `"P_TYPE"` | Integer | 0 | Optional |
| 3 | Node List | `"N_LIST"` | Array [Integer] | - | Optional |
| 4 | Element List | `"E_LIST"` | Array [Integer] | - | Optional |

### Python Example

```python
# 구조 그룹 생성 (노드·요소 포함)
result = midas_api("POST", "/db/grup", {
    "Assign": {
        "1": {
            "NAME":   "Column_Group",
            "P_TYPE": 0,
            "N_LIST": [1, 2, 3, 4],
            "E_LIST": [1, 2, 3, 4]
        },
        "2": {
            "NAME":   "Beam_Group",
            "P_TYPE": 0,
            "N_LIST": [5, 6, 7, 8],
            "E_LIST": [5, 6, 7, 8]
        }
    }
})

# 전체 그룹 조회
result = midas_api("GET", "/db/grup")
print(result)
```

---

## 6. `/db/BNGR` — Boundary Group<a id="db-bngr"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/BNGR` |
| **Methods** | `POST`, `GET`, `PUT` |
| **Official documentation** | [Boundary Group ↗](https://support.midasuser.com/hc/en-us/articles/35804937452313) |

### JSON Schema

```json
{
  "BNGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":     { "description": "BoundaryGroupName", "type": "string" },
      "AUTOTYPE": { "description": "AutoType",          "type": "integer" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": { "NAME": "fix1", "AUTOTYPE": 0 },
    "2": { "NAME": "fix2", "AUTOTYPE": 0 },
    "3": { "NAME": "fix3", "AUTOTYPE": 0 }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Boundary Group Name | `"NAME"` | String | - | **Required** |
| 2 | The Autogenerated boundary groups for CR/SH in a Composite Section ¹⁾ · Creep Boundary Group: 0 · Shrinkage Boundary Group: 1 | `"AUTOTYPE"` | Integer | Auto | Optional |

> ¹⁾ Automatic boundary group for Creep/Shrinkage of a Composite Section

### Python Example

```python
# 경계 그룹 생성
result = midas_api("POST", "/db/bngr", {
    "Assign": {
        "1": { "NAME": "Foundation_BG", "AUTOTYPE": 0 },
        "2": { "NAME": "Stage1_BG",     "AUTOTYPE": 0 }
    }
})
print(result)
```

---

## 7. `/db/LDGR` — Load Group<a id="db-ldgr"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/LDGR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Load Group ↗](https://support.midasuser.com/hc/en-us/articles/35804975346841) |

### JSON Schema

```json
{
  "LDGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "LoadGroupName", "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": { "NAME": "SW" },
    "2": { "NAME": "WetConcrete" }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Load Group Name | `"NAME"` | String | - | **Required** |

### Python Example

```python
# 하중 그룹 생성
result = midas_api("POST", "/db/ldgr", {
    "Assign": {
        "1": { "NAME": "Dead_Load_Group" },
        "2": { "NAME": "Live_Load_Group" },
        "3": { "NAME": "Wind_Load_Group" }
    }
})

# 특정 하중 그룹 삭제
result = midas_api("DELETE", "/db/ldgr", {
    "Assign": { "3": {} }
})
print(result)
```

---

## 8. `/db/TDGR` — Tendon Group<a id="db-tdgr"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/TDGR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Tendon Group ↗](https://support.midasuser.com/hc/en-us/articles/35805198736793) |

### JSON Schema

```json
{
  "TDGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "Name", "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": { "NAME": "TGR1" },
    "2": { "NAME": "TGR2" }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Tendon Group Name | `"NAME"` | String | - | **Required** |

### Python Example

```python
# 텐던 그룹 생성 (PSC 교량 등에서 사용)
result = midas_api("POST", "/db/tdgr", {
    "Assign": {
        "1": { "NAME": "Tendon_Span1" },
        "2": { "NAME": "Tendon_Span2" }
    }
})
print(result)
```

---

## 9. `/db/NPLN` — Named Plane<a id="db-npln"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/NPLN` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Named Plane ↗](https://support.midasuser.com/hc/en-us/articles/35805287066649) |

### JSON Schema

```json
{
  "NPLN": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "PlaneName", "type": "string" },
      "TYPE": { "description": "PlaneType", "type": "integer" },
      "TOL":  { "description": "Tolerance", "type": "number" },
      "POINT": {
        "description": "Point",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ITEM": {
              "description": "PointItem",
              "type": "array",
              "items": { "type": "number" }
            }
          }
        }
      },
      "COORD": { "description": "Coord", "type": "number" }
    }
  }
}
```

### Request Example

```json
{
  "NPLN": {
    "1": {
      "NAME": "NP11",
      "TYPE": 1,
      "TOL":  1,
      "POINT": [
        { "ITEM": [0,     235,  0] },
        { "ITEM": [0,     9710, 0] },
        { "ITEM": [15250, 9710, 0] }
      ]
    },
    "2": {
      "NAME":  "NP12",
      "TYPE":  2,
      "TOL":   1,
      "COORD": -12000
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Plane Name | `"NAME"` | String | - | **Required** |
| 2 | Plane Type · `1`=3 Points / `2`=X-Y Plane / `3`=X-Z Plane / `4`=Y-Z Plane | `"TYPE"` | Integer | - | **Required** |
| 3 | Tolerance | `"TOL"` | Number | `0` | Optional |
| 4 | [When Plane Type, "TYPE" is 1] Point Data | `"POINT"[].ITEM"` | Array [Number] | - | Required (TYPE=1) |
| 5 | [When Plane Type, "TYPE" is 2 to 4] Coordinates | `"COORD"` | Number | `0` | Optional |

> ⚠️ **Correction after recheck, 2026-08-25:** `TOL` default `-`→`0`; `COORD` is stated in the official Specifications table as **Optional (default 0)**, not Required, and was corrected (article id `35805287066649`). Since the value is unused only when TYPE=1, it looks "conditionally required" in practice, but the official text says Optional.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `POINT` type (document `Array [Number]`, official table `Object`) — `NPLN.1.POINT` in the request example "Named Plane" of official article 35805287066649 uses `[{"ITEM":[0,235,0]},{"ITEM":[0,9710,0]},{"ITEM":[15250,9710,0]}]` (array).

#### Plane Type details

| Value | Type | Required data |
|----|------|------------|
| `1` | 3 Points | `POINT` (coordinates of 3 points) |
| `2` | X-Y Plane | `COORD` (Z position) |
| `3` | X-Z Plane | `COORD` (Y position) |
| `4` | Y-Z Plane | `COORD` (X position) |

### Python Example

```python
# 3점으로 정의하는 평면
result = midas_api("POST", "/db/npln", {
    "NPLN": {
        "1": {
            "NAME": "FloorPlane_1F",
            "TYPE": 2,       # X-Y Plane
            "TOL":  1,
            "COORD": 0       # Z = 0 (1층 바닥)
        },
        "2": {
            "NAME": "FloorPlane_2F",
            "TYPE": 2,
            "TOL":  1,
            "COORD": 3200    # Z = 3200mm (2층 바닥)
        }
    }
})
print(result)
```

---

## 10. `/db/CO_M` — Material Color<a id="db-co_m"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/CO_M` |
| **Methods** | `GET`, `PUT` |
| **Official documentation** | [Material Color ↗](https://support.midasuser.com/hc/en-us/articles/35805703171353) |

### JSON Schema

```json
{
  "CO_M": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "W_R":    { "description": "WireFrameRed",    "type": "integer" },
      "W_G":    { "description": "WireFrameGreen",  "type": "integer" },
      "W_B":    { "description": "WireFrameBlue",   "type": "integer" },
      "HF_R":   { "description": "HiddenFillRed",   "type": "integer" },
      "HF_G":   { "description": "HiddenFillGreen", "type": "integer" },
      "HF_B":   { "description": "HiddenFillBlue",  "type": "integer" },
      "HE_R":   { "description": "HiddenEdgeRed",   "type": "integer" },
      "HE_G":   { "description": "HiddenEdgeGreen", "type": "integer" },
      "HE_B":   { "description": "HiddenEdgeBlue",  "type": "integer" },
      "bBLEMD": { "description": "OpacityBoolean",  "type": "boolean" },
      "FACT":   { "description": "OpacityValue",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "W_R": 131, "W_G": 131, "W_B": 131,
      "HF_R": 178, "HF_G": 178, "HF_B": 178,
      "HE_R": 131, "HE_G": 131, "HE_B": 131,
      "bBLEMD": false,
      "FACT": 0.5
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Wire Frame Red | `"W_R"` | Integer | - | Optional |
| 2 | Wire Frame Green | `"W_G"` | Integer | - | Optional |
| 3 | Wire Frame Blue | `"W_B"` | Integer | - | Optional |
| 4 | Hidden Fill Red | `"HF_R"` | Integer | - | Optional |
| 5 | Hidden Fill Green | `"HF_G"` | Integer | - | Optional |
| 6 | Hidden Fill Blue | `"HF_B"` | Integer | - | Optional |
| 7 | Hidden Edge Red | `"HE_R"` | Integer | - | Optional |
| 8 | Hidden Edge Green | `"HE_G"` | Integer | - | Optional |
| 9 | Hidden Edge Blue | `"HE_B"` | Integer | - | Optional |
| 10 | Opacity Option | `"bBLEMD"` | Boolean | - | Optional |
| 11 | Opacity Value · When Opacity Option, "bBLEMD" is True | `"FACT"` | Number | - | Optional |

### Python Example

```python
# 재료 색상 설정 (재료 ID 1번 = 회색 계열)
result = midas_api("PUT", "/db/co_m", {
    "Assign": {
        "1": {
            "W_R": 131, "W_G": 131, "W_B": 131,
            "HF_R": 178, "HF_G": 178, "HF_B": 178,
            "HE_R": 131, "HE_G": 131, "HE_B": 131,
            "bBLEMD": False,
            "FACT": 0.5
        }
    }
})
print(result)
```

---

## 11. `/db/CO_S` — Section Color<a id="db-co_s"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/CO_S` |
| **Methods** | `GET`, `PUT` |
| **Official documentation** | [Section Color ↗](https://support.midasuser.com/hc/en-us/articles/35805763514393) |

### JSON Schema

```json
{
  "CO_S": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "W_R":    { "description": "WireFrameRed",    "type": "integer" },
      "W_G":    { "description": "WireFrameGreen",  "type": "integer" },
      "W_B":    { "description": "WireFrameBlue",   "type": "integer" },
      "HF_R":   { "description": "HiddenFillRed",   "type": "integer" },
      "HF_G":   { "description": "HiddenFillGreen", "type": "integer" },
      "HF_B":   { "description": "HiddenFillBlue",  "type": "integer" },
      "HE_R":   { "description": "HiddenEdgeRed",   "type": "integer" },
      "HE_G":   { "description": "HiddenEdgeGreen", "type": "integer" },
      "HE_B":   { "description": "HiddenEdgeBlue",  "type": "integer" },
      "bBLEMD": { "description": "OpacityBoolean",  "type": "boolean" },
      "FACT":   { "description": "OpacityValue",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "2": {
      "W_R": 111, "W_G": 142, "W_B": 91,
      "HF_R": 159, "HF_G": 205, "HF_B": 131,
      "HE_R": 111, "HE_G": 142, "HE_B": 91,
      "bBLEMD": false,
      "FACT": 0.5
    }
  }
}
```

### Specifications

Same field structure as CO_M (same key names). Color assigned per Section ID.

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1–9 | Wire Frame / Hidden Fill / Hidden Edge RGB (0–255) | `"W_R"` ~ `"HE_B"` | Integer | - | Optional |
| 10 | Opacity Option | `"bBLEMD"` | Boolean | - | Optional |
| 11 | Opacity Value · When Opacity Option, "bBLEMD" is True | `"FACT"` | Number | - | Optional |

### Python Example

```python
# 단면 색상 설정 (단면 ID 2번 = 녹색 계열)
result = midas_api("PUT", "/db/co_s", {
    "Assign": {
        "2": {
            "W_R": 111, "W_G": 142, "W_B": 91,
            "HF_R": 159, "HF_G": 205, "HF_B": 131,
            "HE_R": 111, "HE_G": 142, "HE_B": 91,
            "bBLEMD": False,
            "FACT": 0.5
        }
    }
})
print(result)
```

---

## 12. `/db/CO_T` — Thickness Color<a id="db-co_t"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/CO_T` |
| **Methods** | `GET`, `PUT` |
| **Official documentation** | [Thickness Color ↗](https://support.midasuser.com/hc/en-us/articles/35805833925785) |

### JSON Schema

Same field structure as CO_M and CO_S.

```json
{
  "CO_T": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "W_R":    { "description": "WireFrameRed",    "type": "integer" },
      "W_G":    { "description": "WireFrameGreen",  "type": "integer" },
      "W_B":    { "description": "WireFrameBlue",   "type": "integer" },
      "HF_R":   { "description": "HiddenFillRed",   "type": "integer" },
      "HF_G":   { "description": "HiddenFillGreen", "type": "integer" },
      "HF_B":   { "description": "HiddenFillBlue",  "type": "integer" },
      "HE_R":   { "description": "HiddenEdgeRed",   "type": "integer" },
      "HE_G":   { "description": "HiddenEdgeGreen", "type": "integer" },
      "HE_B":   { "description": "HiddenEdgeBlue",  "type": "integer" },
      "bBLEMD": { "description": "OpacityBoolean",  "type": "boolean" },
      "FACT":   { "description": "OpacityValue",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "W_R": 111, "W_G": 142, "W_B": 91,
      "HF_R": 159, "HF_G": 205, "HF_B": 131,
      "HE_R": 111, "HE_G": 142, "HE_B": 91,
      "bBLEMD": false,
      "FACT": 0.5
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1–9 | Wire Frame / Hidden Fill / Hidden Edge RGB (0–255) | `"W_R"` ~ `"HE_B"` | Integer | - | Optional |
| 10 | Opacity Option | `"bBLEMD"` | Boolean | - | Optional |
| 11 | Opacity Value · When Opacity Option, "bBLEMD" is True | `"FACT"` | Number | - | Optional |

### Python Example

```python
# 두께 색상 설정 (두께 ID 1번)
result = midas_api("PUT", "/db/co_t", {
    "Assign": {
        "1": {
            "W_R": 111, "W_G": 142, "W_B": 91,
            "HF_R": 159, "HF_G": 205, "HF_B": 131,
            "HE_R": 111, "HE_G": 142, "HE_B": 91,
            "bBLEMD": False, "FACT": 0.5
        }
    }
})
print(result)
```

---

## 13. `/db/CO_F` — Floor Load Color<a id="db-co_f"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/CO_F` |
| **Methods** | `GET`, `PUT` |
| **Official documentation** | [Floor Load Color ↗](https://support.midasuser.com/hc/en-us/articles/35805846236441) |

### JSON Schema

```json
{
  "CO_F": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":         { "description": "FloorLoadTypeName", "type": "string"  },
      "WF_R":         { "description": "WireFrame_Red",     "type": "integer" },
      "WF_G":         { "description": "WireFrame_Green",   "type": "integer" },
      "WF_B":         { "description": "WireFrame_Blue",    "type": "integer" },
      "HF_R":         { "description": "HiddenFill_Red",    "type": "integer" },
      "HF_G":         { "description": "HiddenFill_Green",  "type": "integer" },
      "HF_B":         { "description": "HiddenFill_Blue",   "type": "integer" },
      "HE_R":         { "description": "HiddenEdge_Red",    "type": "integer" },
      "HE_G":         { "description": "HiddenEdge_Green",  "type": "integer" },
      "HE_B":         { "description": "HiddenEdge_Blue",   "type": "integer" },
      "OPT_BLEND":    { "description": "Blending",          "type": "boolean" },
      "BLEND_FACTOR": { "description": "BlendingFactor",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "NAME": "FL",
      "WF_R": 166, "WF_G": 202, "WF_B": 240,
      "HF_R": 166, "HF_G": 202, "HF_B": 240,
      "HE_R": 166, "HE_G": 202, "HE_B": 240,
      "OPT_BLEND":    true,
      "BLEND_FACTOR": 0.25
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Floor Load Type Name | `"NAME"` | String | - | **Required** |
| 2 | Wire Frame Red (0–255) | `"WF_R"` | Integer | - | Optional |
| 3 | Wire Frame Green (0–255) | `"WF_G"` | Integer | - | Optional |
| 4 | Wire Frame Blue (0–255) | `"WF_B"` | Integer | - | Optional |
| 5 | Hidden Fill Red | `"HF_R"` | Integer | - | Optional |
| 6 | Hidden Fill Green | `"HF_G"` | Integer | - | Optional |
| 7 | Hidden Fill Blue | `"HF_B"` | Integer | - | Optional |
| 8 | Hidden Edge Red | `"HE_R"` | Integer | - | Optional |
| 9 | Hidden Edge Green | `"HE_G"` | Integer | - | Optional |
| 10 | Hidden Edge Blue | `"HE_B"` | Integer | - | Optional |
| 11 | Blending Option | `"OPT_BLEND"` | Boolean | - | Optional |
| 12 | Blending Factor · When Blending Option, "OPT_BLEND" is True | `"BLEND_FACTOR"` | Number | - | Optional |

### Python Example

```python
# 바닥하중 타입 색상 설정
result = midas_api("PUT", "/db/co_f", {
    "Assign": {
        "1": {
            "NAME": "Residential_Floor",
            "WF_R": 166, "WF_G": 202, "WF_B": 240,
            "HF_R": 166, "HF_G": 202, "HF_B": 240,
            "HE_R": 166, "HE_G": 202, "HE_B": 240,
            "OPT_BLEND": True,
            "BLEND_FACTOR": 0.25
        }
    }
})
print(result)
```

<!-- om-fields:35805846236441 -->
**Additional fields from the OM source — Floor Load Color ([35805846236441](https://support.midasuser.com/hc/en-us/articles/35805846236441))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 2 | Wire Frame Red | `"W_R"` | Integer | - | Optional |
| 3 | Wire Frame Green | `"W_G"` | Integer | - | Optional |
| 4 | Wire Frame Blue | `"W_B"` | Integer | - | Optional |

<!-- /om-fields -->


---

## 14. `/db/SPAN` — Span Information<a id="db-span"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `SPAN_LIST` type (document `Array [Number]`, official table `Number`) — `Assign.1.SPAN_LIST` in the request example "Span Information" of official article 35805957502233 uses `[2.5,5,32.5]` (array).
> - `SPAN_BASE_ITEMS` type (document `Integer`, official table `Object`) — SPAN_BASE_ITEMS in the official example is an array, and this row describes the integer ELEM_KEY of an array element. The parent Object notation cannot apply.
> - `SPAN_BASE_ITEMS` type (document `Integer`, official table `Object`) — SPAN_BASE_ITEMS in the official example is an array, and this row describes the integer SUPPORT of an array element. The parent Object notation cannot apply.

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/SPAN` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Span Information ↗](https://support.midasuser.com/hc/en-us/articles/35805957502233) |

### JSON Schema

```json
{
  "SPAN": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":       { "description": "Name",       "type": "string"  },
      "bEXACTSPAN": { "description": "bExactSpan", "type": "boolean" },
      "DIRECTION":  { "description": "nDirection", "type": "integer" },
      "SECTTYPE":   { "description": "nSectType",  "type": "integer" },
      "SPAN_LIST":  {
        "description": "Span",
        "type": "array",
        "items": { "type": "number" }
      },
      "SPAN_BASE_ITEMS": {
        "description": "SpanBaseItems",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ELEM_KEY": { "description": "Element", "type": "integer" },
            "SUPPORT":  { "description": "Support", "type": "integer" }
          }
        }
      }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "NAME":       "s1",
      "bEXACTSPAN": true,
      "DIRECTION":  0,
      "SECTTYPE":   0,
      "SPAN_LIST":  [2.5, 5, 32.5],
      "SPAN_BASE_ITEMS": [
        { "ELEM_KEY": 1,  "SUPPORT": 1 },
        { "ELEM_KEY": 2,  "SUPPORT": 1 },
        { "ELEM_KEY": 3,  "SUPPORT": 2 },
        { "ELEM_KEY": 4,  "SUPPORT": 0 }
      ]
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Span Name | `"NAME"` | String | - | **Required** |
| 2 | Exact Span Option | `"bEXACTSPAN"` | Boolean | - | **Required** |
| 3 | Inner Direction of Multiple Girders · (-) Local y: 0 · (+) Local y: 1 · Both: 2 · None: 3 | `"DIRECTION"` | Integer | - | **Required** |
| 4 | Assign Elements · By Selection: 0 · Number: 1 | `"SECTTYPE"` | Integer | - | **Required** |
| 5 | [When Exact Span Option, "bEXACTSPAN" is True] Span by Element Length | `"SPAN_LIST"` | Array [Number] | - | **Required** |
| 6 | [When Exact Span Option, "bEXACTSPAN" is True] Element Number | `"SPAN_BASE_ITEMS"[].ELEM_KEY"` | Integer | - | Required (bEXACTSPAN=true) |
| 7 | Span Base Items · Support type · `0`=None / `1`=Start / `2`=End | `"SPAN_BASE_ITEMS"[].SUPPORT"` | Integer | - | Required (bEXACTSPAN=true) |

### Python Example

```python
# 스팬 정보 설정 (교량 등)
result = midas_api("POST", "/db/span", {
    "Assign": {
        "1": {
            "NAME":       "Main_Span",
            "bEXACTSPAN": True,
            "DIRECTION":  0,
            "SECTTYPE":   0,
            "SPAN_LIST":  [40.0, 60.0, 40.0],
            "SPAN_BASE_ITEMS": [
                {"ELEM_KEY": 1, "SUPPORT": 1},
                {"ELEM_KEY": 5, "SUPPORT": 2},
            ]
        }
    }
})
print(result)
```

---

## 15. `/db/STOR` — Story Data<a id="db-stor"></a>

### Basic information

| Item | Value |
|------|----|
| **Input URI** | `{base url}/db/STOR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **Official documentation** | [Story Data ↗](https://support.midasuser.com/hc/en-us/articles/49513466793113) |

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "STORY_NAME":               { "description": "StoryName",                            "type": "string"  },
      "STORY_LEVEL":              { "description": "StoryLevel",                           "type": "number"  },
      "bFLOOR_DIAPHRAGM":         { "description": "FloorDiaphragm",                      "type": "boolean" },
      "WIND_FLOOR_WIDTH_X":       { "description": "WindFloorWidthX-Dir",                 "type": "number"  },
      "WIND_FLOOR_WIDTH_Y":       { "description": "WindFloorWidthY-Dir",                 "type": "number"  },
      "WIND_CENTER_X":            { "description": "WindFloorCenterXc",                   "type": "number"  },
      "WIND_CENTER_Y":            { "description": "WindFloorCenterYc",                   "type": "number"  },
      "WIND_ECCENT_X":            { "description": "WindEccentricityX-Dir",               "type": "number"  },
      "WIND_ECCENT_Y":            { "description": "WindEccentricityY-Dir",               "type": "number"  },
      "SEIS_ACC_ECCENT_X":        { "description": "SeismicAccidentalEccentricityX-Dir",  "type": "number"  },
      "SEIS_ACC_ECCENT_Y":        { "description": "SeismicAccidentalEccentricityY-Dir",  "type": "number"  },
      "SEIS_INHERENT_ECCENT_X":   { "description": "SeismicInherentEccentricityX-Dir",    "type": "number"  },
      "SEIS_INHERENT_ECCENT_Y":   { "description": "SeismicInherentEccentricityY-Dir",    "type": "number"  },
      "SEIS_TORSIONAL_AMP_FACTOR_X": { "description": "SeismicTorsionalAmpFactorX-Dir",  "type": "number"  },
      "SEIS_TORSIONAL_AMP_FACTOR_Y": { "description": "SeismicTorsionalAmpFactorY-Dir",  "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "STORY_NAME":               "1F",
      "STORY_LEVEL":              0,
      "bFLOOR_DIAPHRAGM":         false,
      "WIND_FLOOR_WIDTH_X":       36,
      "WIND_FLOOR_WIDTH_Y":       27.6,
      "WIND_CENTER_X":            18,
      "WIND_CENTER_Y":            13.8,
      "WIND_ECCENT_X":            5.4,
      "WIND_ECCENT_Y":            4.14,
      "SEIS_ACC_ECCENT_X":        1.8,
      "SEIS_ACC_ECCENT_Y":        1.38,
      "SEIS_INHERENT_ECCENT_X":   0,
      "SEIS_INHERENT_ECCENT_Y":   0,
      "SEIS_TORSIONAL_AMP_FACTOR_X": 1,
      "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
    },
    "2": {
      "STORY_NAME":               "2F",
      "STORY_LEVEL":              5,
      "bFLOOR_DIAPHRAGM":         true,
      "WIND_FLOOR_WIDTH_X":       36,
      "WIND_FLOOR_WIDTH_Y":       29.1,
      "WIND_CENTER_X":            18,
      "WIND_CENTER_Y":            14.55,
      "WIND_ECCENT_X":            5.4,
      "WIND_ECCENT_Y":            4.365,
      "SEIS_ACC_ECCENT_X":        1.8,
      "SEIS_ACC_ECCENT_Y":        1.455,
      "SEIS_INHERENT_ECCENT_X":   0,
      "SEIS_INHERENT_ECCENT_Y":   0,
      "SEIS_TORSIONAL_AMP_FACTOR_X": 1,
      "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
    }
  }
}
```

### Specifications

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Story Name | `"STORY_NAME"` | String | - | **Required** |
| 2 | Story height (elevation) | `"STORY_LEVEL"` | Number | - | **Required** |
| 3 | whether a floor at a given story level is assumed to act as a rigid diaphragm in lateral load distribution. | `"bFLOOR_DIAPHRAGM"` | Boolean | false | **Required** |
| 4 | Effective width of the building in X-axis, subjected to GCS Y-direction wind load | `"WIND_FLOOR_WIDTH_X"` | Number | - | **Required** |
| 5 | Effective width of the building in Y-axis, subjected to GCS X-direction wind load | `"WIND_FLOOR_WIDTH_Y"` | Number | - | **Required** |
| 6 | Coordinate of the position in GCS X-direction, to which the wind load is applied | `"WIND_CENTER_X"` | Number | - | **Required** |
| 7 | Coordinate of the position in GCS Y-direction, to which the wind load is applied | `"WIND_CENTER_Y"` | Number | - | **Required** |
| 8 | Eccentricity distance in X-direction at each story in GCS Y-direction wind load | `"WIND_ECCENT_X"` | Number | - | **Required** |
| 9 | Eccentricity distance in Y-direction at each story in GCS X-direction wind load | `"WIND_ECCENT_Y"` | Number | - | **Required** |
| 10 | Accidental eccentricity distance in X-direction due to the seismic loads at each story in GCS Y-direction | `"SEIS_ACC_ECCENT_X"` | Number | - | **Required** |
| 11 | Accidental eccentricity distance in Y-direction due to the seismic loads at each story in GCS X-direction | `"SEIS_ACC_ECCENT_Y"` | Number | - | **Required** |
| 12 | Inherent eccentricity distance in X-direction due to the seismic loads at each story in GCS Y-direction | `"SEIS_INHERENT_ECCENT_X"` | Number | - | **Required** |
| 13 | Inherent eccentricity distance in Y-direction due to the seismic loads at each story in GCS X-direction | `"SEIS_INHERENT_ECCENT_Y"` | Number | - | **Required** |
| 14 | Seismic Torsional Amplification Factor in X-direction | `"SEIS_TORSIONAL_AMP_FACTOR_X"` | Number | - | **Required** |
| 15 | Seismic Torsional Amplification Factor in Y-direction | `"SEIS_TORSIONAL_AMP_FACTOR_Y"` | Number | - | **Required** |

### Python Example — auto-generating Story data for a multi-story building

```python
def create_story_data(story_heights: list, floor_width_x: float, floor_width_y: float,
                       eccentricity_ratio: float = 0.05) -> dict:
    """
    다층 건물 층 데이터를 자동 생성합니다.

    Args:
        story_heights  : 각 층의 절대 높이(elevation) 리스트. 예: [0, 4, 8, 12]
        floor_width_x  : 바닥판 X 방향 폭 (m)
        floor_width_y  : 바닥판 Y 방향 폭 (m)
        eccentricity_ratio: 편심률 (기본 5%)

    Returns:
        dict: /db/STOR에 전달할 Assign 딕셔너리
    """
    story_names = ["B1F", "1F"] + [f"{i}F" for i in range(2, len(story_heights))]
    story_names[-1] = "Roof"

    assign = {}
    for i, (name, level) in enumerate(zip(story_names, story_heights), start=1):
        eccent_x = floor_width_x * eccentricity_ratio
        eccent_y = floor_width_y * eccentricity_ratio
        assign[str(i)] = {
            "STORY_NAME":               name,
            "STORY_LEVEL":              level,
            "bFLOOR_DIAPHRAGM":         (i > 1),   # 지상층부터 강성 다이아프램 적용
            "WIND_FLOOR_WIDTH_X":       floor_width_x,
            "WIND_FLOOR_WIDTH_Y":       floor_width_y,
            "WIND_CENTER_X":            floor_width_x / 2,
            "WIND_CENTER_Y":            floor_width_y / 2,
            "WIND_ECCENT_X":            eccent_x,
            "WIND_ECCENT_Y":            eccent_y,
            "SEIS_ACC_ECCENT_X":        eccent_x * 0.333,
            "SEIS_ACC_ECCENT_Y":        eccent_y * 0.333,
            "SEIS_INHERENT_ECCENT_X":   0,
            "SEIS_INHERENT_ECCENT_Y":   0,
            "SEIS_TORSIONAL_AMP_FACTOR_X": 1,
            "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
        }
    return assign


# 10층 건물 (층고 4m), 바닥판 36m × 27.6m
story_heights = [i * 4 for i in range(11)]  # [0, 4, 8, ..., 40]
story_heights[0] = 0  # 1F = GL

assign_data = create_story_data(
    story_heights=story_heights,
    floor_width_x=36.0,
    floor_width_y=27.6
)
result = midas_api("POST", "/db/stor", {"Assign": assign_data})
print(result)
```

---

## Full project initial setup workflow<a id="project-setup-workflow"></a>

```python
import requests, os

BASE_URL = os.getenv("MIDAS_BASE_URL", "https://moa-engineers.midasit.com:443/gen")
MAPI_KEY = os.getenv("MIDAS_MAPI_KEY", "your-mapi-key-here")

def midas_api(method, endpoint, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    res = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{res.status_code}] {method.upper()} {endpoint}")
    return res.json() if res.text else {}


# ── Step 1: 새 프로젝트 ──────────────────────────────────
midas_api("POST", "/doc/new", {"Argument": {}})

# ── Step 2: 단위 설정 (kN, m) ───────────────────────────
midas_api("PUT", "/db/unit", {
    "Assign": {"1": {"FORCE": "KN", "DIST": "M", "HEAT": "KJ", "TEMPER": "C"}}
})

# ── Step 3: 구조 타입 (3-D, Lumped Mass) ─────────────────
midas_api("PUT", "/db/styp", {
    "Assign": {"1": {
        "STYP": 0, "MASS": 1, "bMASSOFFSET": False,
        "bSELFWEIGHT": False, "GRAV": 9.806, "TEMP": 0,
        "bALIGNBEAM": False, "bALIGNSLAB": False, "bROTRIGID": False
    }}
})

# ── Step 4: 프로젝트 정보 ───────────────────────────────
midas_api("POST", "/db/pjcf", {
    "Assign": {"1": {
        "PROJECT": "10F RC Frame", "USER": "Dennis",
        "CLIENT": "ABC Corp", "TITLE": "Structural Analysis"
    }}
})

# ── Step 5: 층 데이터 (10층 @ 4m) ──────────────────────
story_names = [f"{i}F" for i in range(1, 11)] + ["Roof"]
assign = {}
for i, name in enumerate(story_names, start=1):
    assign[str(i)] = {
        "STORY_NAME": name, "STORY_LEVEL": (i - 1) * 4,
        "bFLOOR_DIAPHRAGM": (i > 1),
        "WIND_FLOOR_WIDTH_X": 36, "WIND_FLOOR_WIDTH_Y": 27.6,
        "WIND_CENTER_X": 18, "WIND_CENTER_Y": 13.8,
        "WIND_ECCENT_X": 1.8, "WIND_ECCENT_Y": 1.38,
        "SEIS_ACC_ECCENT_X": 1.8, "SEIS_ACC_ECCENT_Y": 1.38,
        "SEIS_INHERENT_ECCENT_X": 0, "SEIS_INHERENT_ECCENT_Y": 0,
        "SEIS_TORSIONAL_AMP_FACTOR_X": 1, "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
    }
midas_api("POST", "/db/stor", {"Assign": assign})

# ── Step 6: 저장 ─────────────────────────────────────────
midas_api("POST", "/doc/save", {"Argument": {}})
```

---

## Related documents<a id="related-docs"></a>

- [INDEX.md](.././INDEX.md) — full endpoint index
- [001_DOC.md](.././001_DOC.md) — document management
- [102_DB_Node_Element.md](.././102_DB_Node_Element.md) — nodes and elements
- [MIDAS API Online Manual (official)](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)
