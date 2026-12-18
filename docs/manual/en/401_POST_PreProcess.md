# 401. POST – Pre-Process Tables

> **Unofficial reference translation** of [401_POST_PreProcess.md](../401_POST_PreProcess.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

The `POST` part is used to extract pre-processing and post-processing tables. All endpoints in this part (pre-processing tables) use the **common URI `{base url}/post/TABLE`** and support only the `POST` method. The `TABLE_TYPE` value in the `"Argument"` object of the request body determines which table is extracted.

---

## Common Items<a id="common"></a>

### Input URI (common to pre-processing tables)

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### Common Request Structure

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "<테이블별 고유 값>",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON"
  }
}
```

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name (Output Title) | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path (JSON Format) | `"EXPORT_PATH"` | String | — | Optional |

> **Note:** Some tables (e.g. `ELEMENTWEIGHT` rather than `NODALBODYFORCE`) can specify the target range with `NODE_ELEMS`, and Story tables additionally support `UNIT`, `STYLES` and `COMPONENTS`. See each section for details.

### Common Response Structure

Every response is keyed by `TABLE_NAME` (the name specified in the request) and has the structure `FORCE`/`DIST` (units), `HEAD` (array of column names), and `DATA` (array of rows).

```json
{
  "<TABLE_NAME>": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

---

## Endpoint (Table) List<a id="endpoints"></a>

| No. | Table | `TABLE_TYPE` | Target selection |
|-----|--------|--------------|-----------|
| 1 | [Element Weight Table](#element-weight-table) | `ELEMENTWEIGHT` | `NODE_ELEMS` (3 methods) |
| 2 | [Nodal Body Force Table](#nodal-body-force-table) | `NODALBODYFORCE` | All |
| 3 | [Mass Summary Table](#mass-summary-table) | `MASS_SUMMARY_X/Y/Z` | All |
| 4 | [Load Summary Table](#load-summary-table) | `LOAD_SUMMARY_X/Y/Z` | All |
| 5 | [Material Table](#material-table) | `MATERIAL` | All |
| 6 | [Section Table](#section-table) | `SECTIONALL` and 9 others | All |
| 7 | [Restraint Supports Table](#restraint-supports-table) | `SUPPORTS` | All |
| 8 | [Story Mass Summary Table](#story-mass-summary-table) | `STORY_MASS` / `_X/_Y/_Z` | `UNIT`·`STYLES`·`COMPONENTS` |
| 9 | [Story Load Summary Table](#story-load-summary-table) | `STORY_LOAD_SUMMARY_X/Y/Z` | All |
| 10 | [Story Weight Table](#story-weight-table) | `STORYWEIGHT` | All |

---

## 1. Element Weight Table<a id="element-weight-table"></a>

> **Function:** Extracts the weight of each element (unit weight, total weight, etc.). The target elements can be specified with `NODE_ELEMS` in one of 3 ways; if omitted, all elements are targeted.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "ElementWeightTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" },
          "NODE_ELEMS": {
            "type": "object",
            "properties": {
              "TO": { "type": "string" },
              "KEYS": { "type": "array", "items": { "type": "integer" } },
              "STRUCTURE_GROUP_NAME": { "type": "string" }
            },
            "anyOf": [
              { "required": ["TO"] },
              { "required": ["KEYS"] },
              { "required": ["STRUCTURE_GROUP_NAME"] },
              { "not": { "required": ["TO", "KEYS", "STRUCTURE_GROUP_NAME"] } }
            ]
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
| 1 | Table Name · Response Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "ELEMENTWEIGHT" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |
| 4 | Node / Element No. Input · Use Only One of the Three Methods | `"NODE_ELEMS"` | Object | All | Optional |
| 4-1 | Method 1: specify each ID (e.g. `[101, 102, 103]`) | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 4-2 | Method 2: specify an ID range (e.g. `"101 to 105"`) | `NODE_ELEMS.TO` | String | — | Optional |
| 4-3 | Method 3: specify a structure group name (e.g. `"SG1"`) | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "ELEMENTWEIGHT",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Elementweight_all_Output.JSON",
    "NODE_ELEMS": { "TO": "1to5" }
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "No", "Type", "No", "Name", "No", "Name", "No", "Name", "Type", "Value", "UnitWeight", "TotalWeight"],
    "DATA": [
      ["1", "1", "BEAM", "1", "SS235", "1208", "H300x150x6.5/9", "-", "-", "L", "4.0000", "76980.0000", "1440.4500"],
      ["2", "2", "BEAM", "1", "SS235", "1208", "H300x150x6.5/9", "-", "-", "L", "4.0000", "76980.0000", "1440.4500"],
      ["3", "3", "BEAM", "1", "SS235", "1104", "H300x150x6.5/9", "-", "-", "L", "2.0615", "76980.0000", "742.3910"]
    ]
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

# ── POST: 1~5번 요소의 중량 테이블 추출 ────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "ElemWeight",
        "TABLE_TYPE": "ELEMENTWEIGHT",
        "NODE_ELEMS": {"TO": "1to5"}   # 방식2: 범위 지정
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("ElemWeight", {})
print("HEAD:", table.get("HEAD"))
for row in table.get("DATA", []):
    print(row)

# ── 다른 대상 지정 방식 예시 ───────────────────────────────────────
# 방식1: {"KEYS": [1, 2, 3]}
# 방식3: {"STRUCTURE_GROUP_NAME": "SG1"}
# 생략 시 전체 요소
```

---

## 2. Nodal Body Force Table<a id="nodal-body-force-table"></a>

> **Function:** Extracts the Nodal Body Force (FX/FY/FZ) per load case.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "NodalBodyForceTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Result Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "NODALBODYFORCE" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "NODALBODYFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\NodalBodyForce_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "LoadCase", "Node", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "EX", "1", "26.8158", "0.0000", "0.0000"],
      ["2", "EX", "2", "31.0746", "0.0000", "0.0000"],
      ["3", "EX", "3", "86.5800", "0.0000", "0.0000"]
    ]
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

# ── POST: 절점 체적력 테이블 추출 ──────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "NodalBodyForce",
        "TABLE_TYPE": "NODALBODYFORCE"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("NodalBodyForce", {})
print("HEAD:", table.get("HEAD"))
print(f"총 {len(table.get('DATA', []))}개 행")
```

---

## 3. Mass Summary Table<a id="mass-summary-table"></a>

> **Function:** Extracts the nodal mass summary (nodal mass, load mass, structural mass, total) by X/Y/Z direction.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "MassSummaryTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Result Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "MASS_SUMMARY_X" · "MASS_SUMMARY_Y" · "MASS_SUMMARY_Z" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body (X direction)**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "MASS_SUMMARY_X",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Mass_Summary_X_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "Node", "NodalMass", "LoadToMass", "StructureMass", "Sum"],
    "DATA": [
      ["1", "1", "200.0000", "0.0000", "73.4631", "273.4631"],
      ["2", "2", "200.0000", "0.0000", "116.8933", "316.8933"],
      ["3", "3", "200.0000", "515.4224", "167.5067", "882.9290"]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: X/Y/Z 3방향 질량 요약 테이블을 각각 추출 ─────────────────
for direction in ["X", "Y", "Z"]:
    payload = {
        "Argument": {
            "TABLE_NAME": f"Mass_{direction}",
            "TABLE_TYPE": f"MASS_SUMMARY_{direction}"
        }
    }
    resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
    table = resp.json().get(f"Mass_{direction}", {})
    total = sum(float(row[-1]) for row in table.get("DATA", []))
    print(f"{direction}방향 질량 합계: {total:.4f}")
```

---

## 4. Load Summary Table<a id="load-summary-table"></a>

> **Function:** Extracts the load summary per load case (concentrated, beam, floor, pressure, self weight, total) by X/Y/Z direction.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "LoadSummaryTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Result Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "LOAD_SUMMARY_X" · "LOAD_SUMMARY_Y" · "LOAD_SUMMARY_Z" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body (Z direction)**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "LOAD_SUMMARY_Z",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Load_Summary_Z_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "Load", "Concent", "Beam", "Floor", "Pressure", "SelfWeight", "Sum"],
    "DATA": [
      ["1", "DL", "-9.000e+02", "0.000e+00", "-6.469e+05", "0.000e+00", "-1.005e+05", "-7.483e+05"],
      ["2", "LL", "-7.200e+02", "0.000e+00", "-1.294e+06", "0.000e+00", "0.000e+00", "-1.295e+06"],
      ["9", "DW", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "-1.005e+05", "-1.005e+05"]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: Z방향 하중 요약 테이블 추출 ──────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Load_Z",
        "TABLE_TYPE": "LOAD_SUMMARY_Z"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Load_Z", {})
for row in table.get("DATA", []):
    print(f"  하중케이스 {row[1]}: Sum={row[-1]}")
```

---

## 5. Material Table<a id="material-table"></a>

> **Function:** Extracts the material property table (modulus of elasticity, Poisson's ratio, coefficient of thermal expansion, weight density, mass density, etc.).

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "MaterialTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Result Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "MATERIAL" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "MATERIAL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Material_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "ID", "Name", "Type", "Standard", "Code", "DB", "UseMassDensity", "Elasticity", "Poisson", "Thermal", "Density", "MassDensity", "Standard2", "Code2", "DB2", "Elasticity2", "Poisson2", "Thermal2", "Density2", "MassDensity2", "PlasticMatl.", "Sp.Heat", "HeatCo.", "MaterialType", "ShearMod._xy", "Elasticity_y", "Thermal_y", "ShearMod._xz", "Poisson_xz", "Elasticity_z", "Thermal_z", "ShearMod._yz", "Poisson_yz"],
    "DATA": [
      ["1", "1", "st", "Concrete", "KSCE-LSD15(RC)", "", "C45", "O", "3.1185e+07", "0.18", "1.0000e-05", "2.4517e+01", "2.5000e+00", "", "", "", "", "", "", "", "", "None", "0.0000", "0.0000", "Isotropic", "0.0000", "0.0000", "0.0000", "0.0000", "0", "0.0000", "0.0000", "0.0000", "0"]
    ]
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

# ── POST: 재료 특성 테이블 추출 ────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Materials",
        "TABLE_TYPE": "MATERIAL"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Materials", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    mat = dict(zip(head, row))
    print(f"  [{mat['ID']}] {mat['Name']} ({mat['Type']}) E={mat['Elasticity']}")
```

---

## 6. Section Table<a id="section-table"></a>

> **Function:** Extracts the section property table (area, shear area, moment of inertia, section modulus, perimeter, etc.). The section kind is selected with `TABLE_TYPE`.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "SectionTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Result Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "SECTIONALL" · "SECTIONCOMBINED" · "SECTIONCOMPOSITE" · "SECTIONCONSTRUCTION" · "SECTIONDB/USER" · "SECTIONPSC" · "SECTIONSRC" · "SECTIONSTEELGIRDER" · "SECTIONTAPERED" · "SECTIONVALUE" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |

**`TABLE_TYPE` Values**

| Value | Description |
|----|------|
| `"SECTIONALL"` | All sections |
| `"SECTIONCOMBINED"` | Combined section |
| `"SECTIONCOMPOSITE"` | Composite section |
| `"SECTIONCONSTRUCTION"` | Construction section |
| `"SECTIONDB/USER"` | DB/User section |
| `"SECTIONPSC"` | PSC section |
| `"SECTIONSRC"` | SRC section |
| `"SECTIONSTEELGIRDER"` | Steel Girder section |
| `"SECTIONTAPERED"` | Tapered section |
| `"SECTIONVALUE"` | Value section |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "SECTIONALL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Section_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "ID", "Type", "Shape", "Name", "Area", "Asy", "Asz", "Ixx", "Iyy", "Izz", "Cyp", "Cym", "Czp", "Czm", "Qyb", "Qzb", "Peri.(Out)", "Peri.(In)"],
    "DATA": [
      ["1", "1", "DB/User", "L", "Angle_DB", "0.0002", "0.0001", "0.0001", "0.0000", "0.0000", "0.0000", "0.0216", "0.0084", "0.0086", "0.0214", "0.0002", "0.0002", "0.1200", "0.0000"]
    ]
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

# ── POST: 전체 단면 특성 테이블 추출 ───────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Sections",
        "TABLE_TYPE": "SECTIONALL"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Sections", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    sect = dict(zip(head, row))
    print(f"  [{sect['ID']}] {sect['Name']} ({sect['Shape']}) Area={sect['Area']}")
```

---

## 7. Restraint Supports Table<a id="restraint-supports-table"></a>

> **Function:** Extracts the support restraint table (Dx/Dy/Dz/Rx/Ry/Rz/Rw restraints, boundary group).

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "SupportsTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Result Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "SUPPORTS" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "SUPPORTS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Supports_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz", "Rw", "Group"],
    "DATA": [
      ["1", "2", "0", "0", "1", "0", "0", "0", "0", "Default"],
      ["2", "7", "1", "0", "1", "0", "0", "0", "0", "Default"],
      ["3", "9", "1", "0", "1", "0", "0", "0", "0", "Default"]
    ]
  }
}
```

> **Note:** In the `Dx`~`Rw` values, `1` means restrained (Fixed) and `0` means free (Free).

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 지점 구속 조건 테이블 추출 ───────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Supports",
        "TABLE_TYPE": "SUPPORTS"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Supports", {})
for row in table.get("DATA", []):
    node, dx, dy, dz = row[1], row[2], row[3], row[4]
    print(f"  Node {node}: Dx={dx} Dy={dy} Dz={dz}")
```

---

## 8. Story Mass Summary Table<a id="story-mass-summary-table"></a>

> **Function:** Extracts the story mass summary. Choose `STORY_MASS` (direction sum) or `STORY_MASS_X/Y/Z` (per direction); units, format and displayed columns can be controlled with `UNIT`, `STYLES` and `COMPONENTS`.

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name · Response Table Title | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type · "STORY_MASS" · "STORY_MASS_X" · "STORY_MASS_Y" · "STORY_MASS_Z" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |
| 4 | Response Unit Setting | `"UNIT"` | Object | System | Optional |
| 4-1 | └ Force unit | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ Length unit | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ Heat unit | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ Temperature unit | `UNIT.TEMP` | String | — | Optional |
| 5 | Response Number Format | `"STYLES"` | Object | System | Optional |
| 5-1 | └ Number format · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ Decimal places (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | Components of Result Table | `"COMPONENTS"` | Array [String] | All | Optional |

### Request / Response JSON

**POST Request Body — STORY_MASS (Direction Sum)**

```json
{
  "Argument": {
    "TABLE_NAME": "Story Mass",
    "TABLE_TYPE": "STORY_MASS",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "COMPONENTS": ["Story", "Level", "X-DIR", "Y-DIR", "Rotational Mass", "X-Coord", "Y-Coord"]
  }
}
```

**POST Response Body — STORY_MASS**

```json
{
  "Story Mass": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Story", "Level", "X-DIR", "Y-DIR", "Rotational Mass", "X-Coord", "Y-Coord"],
    "DATA": [
      ["1", "Roof", "9.500", "1056.318", "1056.318", "221794.676", "17.930", "14.172"],
      ["2", "2F", "5.500", "1076.719", "1076.719", "226809.725", "18.021", "14.187"],
      ["3", "1F", "0.000", "0.000", "0.000", "0.000", "0.000", "0.000"],
      ["4", "", "Total", "11322.131", "11322.131", "", "", ""]
    ]
  }
}
```

**POST Request Body — STORY_MASS_X (Per Direction)**

```json
{
  "Argument": {
    "TABLE_NAME": "Story Mass X",
    "TABLE_TYPE": "STORY_MASS_X",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "COMPONENTS": ["Story", "Level", "NodalMass", "LoadToMass", "DiaphragmMass", "StructureMass", "Sum"]
  }
}
```

**POST Response Body — STORY_MASS_X**

```json
{
  "Story Mass X": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Story", "Level", "NodalMass", "LoadToMass", "DiaphragmMass", "StructureMass", "Sum"],
    "DATA": [
      ["1", "Roof", "9.500", "0.000", "541.887", "0.000", "514.431", "1056.318"],
      ["2", "2F", "5.500", "0.000", "541.887", "0.000", "534.832", "1076.719"],
      ["3", "1F", "0.000", "0.000", "0.000", "0.000", "147.850", "147.850"],
      ["4", "", "Total", "0.000", "6047.119", "0.000", "5422.862", "11469.981"]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 층 질량 요약(방향 합산) 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Story Mass",
        "TABLE_TYPE": "STORY_MASS",
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
        "COMPONENTS": ["Story", "Level", "X-DIR", "Y-DIR", "Rotational Mass", "X-Coord", "Y-Coord"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Story Mass", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['Story'] or d['Level']}: X-DIR={d.get('X-DIR')}, Y-DIR={d.get('Y-DIR')}")
```

---

## 9. Story Load Summary Table<a id="story-load-summary-table"></a>

> **Function:** Extracts the story load summary (concentrated, beam, floor, pressure, self weight, total) by X/Y/Z direction.
>
> ⚠️ **Corrected after recheck on 2026-08-25:** The earlier version (written 2026-08-05) confused the source with No. 8 Story Mass Summary Table and incorrectly listed the `UNIT`, `STYLES`, `COMPONENTS` and `LOAD_CASE_NAMES` parameters and the `TABLE_TYPE` values `"STORY_LOAD_X/Y/Z"`. Re-scraping and comparing the source directly (article id `49514148775705`, `updated_at` 2026-08-05T07:40:56Z — the same version as at this recheck) confirmed that the Specifications table has only 3 parameters, `TABLE_NAME`, `TABLE_TYPE` and `EXPORT_PATH`, and that the `TABLE_TYPE` value in all 3 Request examples (X/Y/Z) is `"STORY_LOAD_SUMMARY_X/Y/Z"`, so the content below was fully corrected.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "StoryLoadSummaryTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Table Name (Output Title) | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path (JSON Format) | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body (Z direction)**

```json
{
  "Argument": {
    "TABLE_NAME": "StoryLoadZ",
    "TABLE_TYPE": "STORY_LOAD_SUMMARY_Z",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\story_load_summary_z_Out.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Load", "Story", "Level", "Concent", "Beam", "Floor", "Pressure", "SelfWeight", "Sum"],
    "DATA": [
      ["1", "DL", "Roof", "9.500", "0.000", "-248.400", "-5730.624", "0.000", "-5044.509", "-10358.253"],
      ["2", "DL", "2F", "5.000", "0.000", "-248.400", "-5065.344", "0.000", "-5244.565", "-10558.309"],
      ["3", "DL", "1F", "0.000", "0.000", "0.000", "0.000", "0.000", "-1449.815", "-1449.815"]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: X/Y/Z 3방향 층 하중 요약 테이블을 각각 추출 ──────────────
for direction in ["X", "Y", "Z"]:
    payload = {
        "Argument": {
            "TABLE_NAME": f"StoryLoad_{direction}",
            "TABLE_TYPE": f"STORY_LOAD_SUMMARY_{direction}",
            "EXPORT_PATH": f"C:\\\\MIDAS\\\\Result\\\\story_load_summary_{direction.lower()}_Out.JSON"
        }
    }
    resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
    table = resp.json().get(f"StoryLoad_{direction}", {})
    print(f"{direction}방향: {len(table.get('DATA', []))}개 행")
```

---

## 10. Story Weight Table<a id="story-weight-table"></a>

> **Function:** Extracts the story weight by element kind (truss, beam, membrane, plate, wall, solid, total).
>
> ⚠️ **Reflects the 2026-08-05 source update:** The `UNIT`, `STYLES` and `COMPONENTS` parameters (same structure as No. 8 Story Mass Summary Table) are now additionally exposed. The `TABLE_TYPE` value (`"STORYWEIGHT"`) itself is unchanged.

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "StoryWeightTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" },
          "UNIT": { "type": "object" },
          "STYLES": { "type": "object" },
          "COMPONENTS": { "type": "array" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name (Output Title) | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path (JSON Format) | `"EXPORT_PATH"` | String | — | Optional |
| 4 | Response unit settings | `"UNIT"` | Object | System | Optional |
| 4-1 | └ Force unit | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ Length unit | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ Heat unit | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ Temperature unit | `UNIT.TEMP` | String | — | Optional |
| 5 | Response number format | `"STYLES"` | Object | System | Optional |
| 5-1 | └ Number format · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ Decimal places (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | Columns displayed in the result table | `"COMPONENTS"` | Array [String] | All | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "STORYWEIGHT",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "COMPONENTS": ["Story", "Level", "Truss", "Beam", "Membrane", "Plate", "Wall", "Solid", "Sum"]
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Story", "Level", "Truss", "Beam", "Membrane", "Plate", "Wall", "Solid", "Sum"],
    "DATA": [
      ["1", "Roof", "5.600", "0.000", "56.912", "0.000", "0.000", "104.321", "0.000", "161.233"],
      ["2", "2F", "2.800", "0.000", "70.257", "0.000", "0.000", "208.642", "0.000", "278.898"],
      ["3", "1F", "0.000", "0.000", "13.345", "0.000", "0.000", "104.321", "0.000", "117.666"]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 층 중량 테이블 추출 ──────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_TYPE": "STORYWEIGHT",
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
        "COMPONENTS": ["Story", "Level", "Truss", "Beam", "Membrane", "Plate", "Wall", "Solid", "Sum"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Example", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['Story']} (Lv.{d['Level']}): 합계 중량 = {d['Sum']}")
```

---

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following is the workflow for extracting pre-processing summary tables in bulk after running the analysis.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

def get_table(table_type, name, extra=None):
    """전처리 테이블 추출 공통 함수"""
    arg = {"TABLE_NAME": name, "TABLE_TYPE": table_type}
    if extra:
        arg.update(extra)
    resp = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    return resp.json().get(name, {})

# ── STEP 1: 재료·단면 확인 ─────────────────────────────────────────
mat = get_table("MATERIAL", "Mat")
print(f"STEP1 재료 {len(mat.get('DATA', []))}종")
sect = get_table("SECTIONALL", "Sect")
print(f"      단면 {len(sect.get('DATA', []))}종")

# ── STEP 2: 지점 구속 조건 확인 ────────────────────────────────────
sup = get_table("SUPPORTS", "Sup")
print(f"STEP2 지점 {len(sup.get('DATA', []))}개")

# ── STEP 3: 질량·하중 요약 (X/Y/Z) ─────────────────────────────────
for d in ["X", "Y", "Z"]:
    m = get_table(f"MASS_SUMMARY_{d}", f"Mass{d}")
    l = get_table(f"LOAD_SUMMARY_{d}", f"Load{d}")
    print(f"STEP3 {d}방향: 질량 {len(m.get('DATA', []))}행, 하중 {len(l.get('DATA', []))}행")

# ── STEP 4: 층별 요약 (질량·하중·중량) ─────────────────────────────
story_mass = get_table("STORY_MASS", "StoryMass",
                        extra={"UNIT": {"FORCE": "KN", "DIST": "M"},
                               "STYLES": {"FORMAT": "Fixed", "PLACE": 3}})
print(f"STEP4 층 질량 {len(story_mass.get('DATA', []))}행")
story_weight = get_table("STORYWEIGHT", "StoryWeight")
print(f"      층 중량 {len(story_weight.get('DATA', []))}행")

# ── STEP 5: 요소 중량 (전체) ───────────────────────────────────────
elem_w = get_table("ELEMENTWEIGHT", "ElemW")
print(f"STEP5 요소 중량 {len(elem_w.get('DATA', []))}행")
```
