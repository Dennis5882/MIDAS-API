# 402. POST – Analysis Result Tables (Part 1)

> **Unofficial reference translation** of [402_POST_AnalysisResult_1.md](../402_POST_AnalysisResult_1.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

This part covers the **reaction, displacement, truss, cable, beam and Concurrent Joint Force** results among the analysis result tables. All endpoints use the **common URI `{base url}/post/TABLE`** and support only the `POST` method. The `TABLE_TYPE` value in the `"Argument"` object of the request body determines the table kind.

---

## Common Items<a id="common"></a>

### Input URI (common to analysis result tables)

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### Common Request Structure and Parameters<a id="common-request"></a>

This structure extends that of the pre-processing tables (chapter 401) and supports `UNIT`, `STYLES`, `COMPONENTS`, `NODE_ELEMS`, `LOAD_CASE_NAMES`, `OPT_CS` and `STAGE_STEP`. **The parameter table below applies in common to all 13 tables**; each section describes only the `TABLE_TYPE` enum, the response `HEAD` columns and representative examples.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |
| 4 | Response Unit Setting | `"UNIT"` | Object | System | Optional |
| 4-1 | └ Force | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ Length | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ Heat | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ Temperature | `UNIT.TEMP` | String | — | Optional |
| 5 | Response Number Format | `"STYLES"` | Object | System | Optional |
| 5-1 | └ Number format · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ Decimal places (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | Components of Result Table | `"COMPONENTS"` | Array [String] | All | Optional |
| 7 | Node / Element No. Input | `"NODE_ELEMS"` | Object | All | Optional |
| 7-1 | Method 1: specify each ID (e.g. `[101, 102, 103]`) | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 7-2 | Method 2: specify an ID range (e.g. `"101 to 105"`) | `NODE_ELEMS.TO` | String | — | Optional |
| 7-3 | Method 3: specify a structure group name (e.g. `"SG1"`) | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |
| 8 | Load Name & Type | `"LOAD_CASE_NAMES"` | Array [String] | All | Optional |
| 9 | Activation - Construction Stage Step | `"OPT_CS"` | Boolean | `false` (as listed) | Optional |
| 10 | Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |

**`LOAD_CASE_NAMES` Suffix Rules**

| Load type | Notation |
|-----------|------|
| Static load case | `NAME(ST)` |
| General combination | `NAME(CB)` / `NAME(CB:all)` / `NAME(CB:max)` / `NAME(CB:min)` |
| Construction stage | `NAME(CS)` |
| Response spectrum | `NAME(RS)` |
| Moving load | `NAME(MV:all)` / `NAME(MV:max)` / `NAME(MV:min)` |
| Settlement load | `NAME(SM:all)` / `NAME(SM:max)` / `NAME(SM:min)` |

> **Note:** `OPT_CS` and `STAGE_STEP` are used when querying construction stage results (the Local–Surface Spring variant of Reaction, Beam Force (Static Prestress) and Concurrent Joint Force do not support these two fields — see each section). `STAGE_STEP` items are in the form `"CS1:001(first)"`, `"CS1:002(last)"`.

> ⚠️ **`OPT_CS` has 3 states — omitting it and `false` behave differently (checked 2026-09-15).** A source update on 2026-09-11 added per-value behavior descriptions to the Specifications table of the Reaction article (`36009349748249`).
>
> | Value sent | Behavior |
> | --- | --- |
> | `true` | Switches to Construction Stage (**first stage**) and returns CS results |
> | `false` | Switches to PostCS (**final stage**) and returns Post results |
> | **Field omitted** | **Keeps the current view mode** and returns the matching Post/CS results |
>
> In other words, explicitly sending `"OPT_CS": false` does not mean "do not use construction stages" but is an instruction to **switch the view to the final stage**, and the result may differ from not sending it at all.
>
> However, the Default column of the same table still says `false`, which contradicts the description. Since the behavior when omitted is described separately, the Default can hardly be regarded as `false`, so `(표기상)` ("as listed") was appended to the default cell in the table above.
>
> As of 2026-09-15 this description exists **only in the Reaction article**. Sibling articles of the same `post/TABLE` endpoint (Displacements `36009638400281`, Beam Stress `36011455813273`, etc.) still have only the single line "Activation - Construction Stage Step". Since it is the same field it is natural to assume the same behavior, but note that the only source evidence is the Reaction article.

### Common Response Structure

```json
{
  "<TABLE_NAME>": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

---

## Table List<a id="tables"></a>

| No. | Table | `TABLE_TYPE` |
|-----|--------|--------------|
| 1 | [Reaction](#reaction) | `REACTIONG` / `REACTIONL` / `REACTIONSURFACESPRING` |
| 2 | [Displacements](#displacements) | `DISPLACEMENTG` / `DISPLACEMENTL` |
| 3 | [Truss Force](#truss-force) | `TRUSSFORCE` |
| 4 | [Truss Stress](#truss-stress) | `TRUSSSTRESS` |
| 5 | [Cable Force](#cable-force) | `CABLEFORCE` |
| 6 | [Cable Configuration](#cable-configuration) | `CABLECONFIG` |
| 7 | [Cable Efficiency](#cable-efficiency) | `CABLEEFFIENCY` |
| 8 | [Beam Force](#beam-force) | `BEAMFORCE` / `BEAMFORCEVBM` |
| 9 | [Beam Force (Static Prestress)](#beam-force-static-prestress) | `BEAMFORCESTP` |
| 10 | [Beam Stress](#beam-stress) | `BEAMSTRESS` / `BEAMSTRESS7DOF` / `BEAMSTRESSVBM` |
| 11 | [Beam Stress (Equivalent)](#beam-stress-equivalent) | `BEAMSTRESSDETAIL` |
| 12 | [Beam Stress (PSC)](#beam-stress-psc) | `BEAMSTRESSPSC` / `BEAMSTRESS7DOFPSC` |
| 13 | [Concurrent Joint Force](#concurrent-joint-force) | `CONCURRENT_JOINT_FORCE` |
| 14 | [Castellated Beam Force](#castellated-beam-force) | `CASTELLATEDBEAMFORCE` |

---

## 1. Reaction<a id="reaction"></a>

> **Function:** Extracts support reactions (global/local/surface spring local).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"REACTIONG"` | Global (global coordinate system) |
| `"REACTIONL"` | Local (local coordinate system) |
| `"REACTIONSURFACESPRING"` | Local – Surface Spring (surface spring local) |

> ⚠️ Checked 2026-08-26 (article id `36009349748249`): The official Specifications table and JSON Schema enum both consistently use `"REACTIONSURFACESPRING"`, but only the single "Reaction(Local-Surface Spring)" Request Example uses `"REACTIONLSURFACESPRING"` (extra L). The value on which the 2 places, the table and schema, agree was adopted, and the example was judged to have a one-off typo.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `REACTIONSURFACESPRING`: The Schema enum in both locales differs from `REACTIONLSURFACESPRING` in the request example, so the existing notation is kept.

### Response HEAD

The response column layout differs depending on the `TABLE_TYPE` value.

- `REACTIONG` (Global): `["Index", "Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"]` (for construction stage queries, `Stage`/`Step` are added after `Load`)
- `REACTIONL` (Local): `["Index", "Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"]` (same structure as Global but with lowercase field names)
- `REACTIONSURFACESPRING` (Local-Surface Spring): `["Index", "ElementType", "SurfaceSpringType", "Element", "Load", "Node&Part", "Reaction/Area", "Reaction/Length", "Displacement"]` (a completely different structure)

> ⚠️ Checked 2026-08-26: The `REACTIONG` response adds a top-level `SUB_TABLES` array separate from the `DATA` array, containing the `SUMMATIONOFREACTIONFORCESPRINTOUT` sub-table (`HEAD`: `["Load", "FX(kN)", "FY(kN)", "FZ(kN)"]`, with `Stage`/`Step` added for construction stage queries). This was not reflected in the earlier version of this document and was added to the example below. `REACTIONL`/`REACTIONSURFACESPRING` have no `SUB_TABLES`.

### Request / Response JSON

**POST Request Body — Global Reaction (General/Post CS)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Global)",
    "TABLE_TYPE": "REACTIONG",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Request Body — Global Reaction (Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Global)",
    "TABLE_TYPE": "REACTIONG",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Node", "Load", "Stage", "Step", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS1:001(first)", "CS1:002(last)"]
  }
}
```

**POST Response Body — Global Reaction (General/Post CS)**

```json
{
  "Reaction(Global)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"],
    "DATA": [
      ["1", "1", "DL", "3.082169679668", "0.536339553582", "160.905188552207", "-0.531870057302", "3.112177384191", "0.000000000000", "0.000000000000"]
    ],
    "SUB_TABLES": [
      {
        "SUMMATIONOFREACTIONFORCESPRINTOUT": {
          "HEAD": ["Load", "FX(kN)", "FY(kN)", "FZ(kN)"],
          "DATA": [
            ["DL", "0.000000000000", "0.000000000000", "686.683352297500"]
          ]
        }
      }
    ]
  }
}
```

**POST Request Body — Local Reaction (Local)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Local)",
    "TABLE_TYPE": "REACTIONL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"],
    "NODE_ELEMS": { "KEYS": [9] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body — Local Reaction (Local)**

```json
{
  "Reaction(Local)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"],
    "DATA": [
      ["1", "9", "DL", "-9.528467668945", "108.534577627514", "105.577135693819", "-2.014716071930", "-6.655711206332", "6.655708849960", "0.000000000000"]
    ]
  }
}
```

**POST Request Body — Surface Spring Local Reaction (Local-Surface Spring)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Local-SurfaceSpring)",
    "TABLE_TYPE": "REACTIONSURFACESPRING",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 }
  }
}
```

**POST Response Body — Surface Spring Local Reaction (Local-Surface Spring)**

```json
{
  "Reaction(Local-SurfaceSpring)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "ElementType", "SurfaceSpringType", "Element", "Load", "Node&Part", "Reaction/Area", "Reaction/Length", "Displacement"],
    "DATA": [
      ["1", "PLATE", "Planar(Face)", "9", "UL", "5", "1.768850000000", "-", "-0.000901864"]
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

# ── POST: 1번 노드의 DL 하중케이스 전역 반력 추출 ──────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Reaction",
        "TABLE_TYPE": "REACTIONG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Reaction", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Node {d['Node']} ({d['Load']}): FZ={d['FZ']}")
```

<!-- om-fields:50694365571993 -->
**Additional fields from the OM source — Concurrent Reaction - Analysis Result Table ([50694365571993](https://support.midasuser.com/hc/ko/articles/50694365571993))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9 | [Method 3: Specify Structure Group Name] Additional Input | `"ADDITIONAL"` | Object | - | **Required** |
| (1) | Set Concurrent Reation Group | `"SET_REACTION_PARAMS"` | Array [Integer] | - | **Required** |
| - | Concurrent Reation Group Name | `"GROUP_NAME"` | String | - | **Required** |
| - | Components of Result Table · [FX,FY,FZ,MX,MY,MZ] / Active : 1 / Inactive : 0 | `"COMPONENT"` | String | - | **Required** |

<!-- /om-fields -->


---

## 2. Displacements<a id="displacements"></a>

> **Function:** Extracts nodal displacements (global/local).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"DISPLACEMENTG"` | Global (global coordinate system) |
| `"DISPLACEMENTL"` | Local (local coordinate system) |

### Response HEAD

`["Index", "Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"]` (for construction stage queries, `Stage`/`Step` are added after `Load`)

### Construction Stage-only parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Activation - Construction Stage Step | `"OPT_CS"` | Boolean | `false` (as listed) | Optional |
| 2 | [Construction Stage] Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |
| 3 | [Construction Stage] Displacement Option · "Accumulative" · "Current" · "Real" | `"DISP_OPT"` | String | `"Accumulative"` | Optional |

> ⚠️ Checked 2026-08-26 (article id `36009638400281`): `DISP_OPT` was missing from the earlier version of this document — it is a field meaningful only when `OPT_CS=true` (construction stage query) and exists in both the official Specifications table and the JSON Schema.

### Request / Response JSON

**POST Request Body — Global Displacement (General/Post CS)**

```json
{
  "Argument": {
    "TABLE_NAME": "Displacement",
    "TABLE_TYPE": "DISPLACEMENTG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 3 },
    "COMPONENTS": ["Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "LOAD_CASE_NAMES": ["Self(ST)"]
  }
}
```

**POST Response Body — Global Displacement (General/Post CS)**

```json
{
  "Displacement": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "43", "Self", "5.047e+00", "5.234e-10", "-6.718e-07", "0.000e+00", "-5.108e-03", "1.903e-07"]
    ]
  }
}
```

**POST Request Body — Global Displacement (Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "Displacement",
    "TABLE_TYPE": "DISPLACEMENTG",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 6 },
    "COMPONENTS": ["Node", "Load", "Stage", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": { "KEYS": [43] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS16:001(first)", "CS16:002(last)"],
    "DISP_OPT": "Accumulative"
  }
}
```

**POST Response Body — Global Displacement (Construction Stage)**

```json
{
  "Displacement": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Load", "Stage", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "43", "Summation", "CS16", "001(first)", "-1.950282e+01", "-5.770649e-09", "-5.955365e-07", "0.000000e+00", "1.629373e-03", "2.975638e-06"],
      ["2", "43", "Summation", "CS16", "002(last)", "-7.132734e+01", "2.112468e-08", "-6.235268e-07", "0.000000e+00", "1.215839e-03", "8.756069e-06"]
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

# ── POST: 전역 변위 테이블 추출 ────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Displacement",
        "TABLE_TYPE": "DISPLACEMENTG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 3},
        "LOAD_CASE_NAMES": ["Self(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Displacement", {})
print(f"변위 결과 {len(table.get('DATA', []))}행")
```

---

## 3. Truss Force<a id="truss-force"></a>

> **Function:** Extracts the member forces (I-end/J-end axial forces) of truss elements.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"TRUSSFORCE"` | Truss force |

### Response HEAD

`["Index", "Elem", "Load", "Force-I", "Force-J"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TrussForce",
    "TABLE_TYPE": "TRUSSFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Force-I", "Force-J"],
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "TrussForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Force-I", "Force-J"],
    "DATA": [
      ["1", "33", "DL", "788.459634387094", "772.759634387094"]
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

# ── POST: 트러스 부재력 추출 ───────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TrussForce",
        "TABLE_TYPE": "TRUSSFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TrussForce", {})
for row in table.get("DATA", []):
    print(f"  Elem {row[1]}: Force-I={row[3]}, Force-J={row[4]}")
```

---

## 4. Truss Stress<a id="truss-stress"></a>

> **Function:** Extracts the stresses (I-end/J-end) of truss elements.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"TRUSSSTRESS"` | Truss stress |

### Response HEAD

`["Index", "Elem", "Load", "Stress-I", "Stress-J"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TrussStress",
    "TABLE_TYPE": "TRUSSSTRESS",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Stress-I", "Stress-J"],
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "TrussStress": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Stress-I", "Stress-J"],
    "DATA": [
      ["1", "33", "DL", "157691.926877418999", "154551.926877418999"]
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

# ── POST: 트러스 응력 추출 ─────────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TrussStress",
        "TABLE_TYPE": "TRUSSSTRESS",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TrussStress", {})
print(f"트러스 응력 {len(table.get('DATA', []))}행")
```

---

## 5. Cable Force<a id="cable-force"></a>

> **Function:** Extracts the tension and component forces (FX/FY/FZ) of cable elements at the I-end and J-end. Queried per construction stage step (`Step`).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"CABLEFORCE"` | Cable force |

### Response HEAD

- General/Post CS: `["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"]` (the last 4, `Tension`, `FX`, `FY`, `FZ`, are J-end components)
- Construction Stage: `["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"]`, with `Stage` added before `Step`

> ⚠️ Checked 2026-08-26 (article id `36010315199001`): The earlier version of this document attached the request `OPT_CS: true`, `STAGE_STEP: ["nl_001"]`, `LOAD_CASE_NAMES: ["SelfWeight(CS)"]` to the General/Post CS response example by mistake, so the request/response pair did not actually match (`nl_001` is not a construction stage step but an automatic label for a Post-CS nonlinear step). Corrected below by separating the two scenarios (General/Post CS and construction stage) into accurate request/response pairs.

### Request / Response JSON

**POST Request Body — General/Post CS**

```json
{
  "Argument": {
    "TABLE_NAME": "CableForce",
    "TABLE_TYPE": "CABLEFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
  }
}
```

**POST Response Body — General/Post CS**

```json
{
  "CableForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "1", "1", "2", "SelfWeight", "nl_001", "27419.266299103001", "-26808.034545985502", "-0.002024057832", "-5757.208365377180", "27431.024313956001", "26808.034545985502", "0.002024057832", "5812.949225142650"]
    ]
  }
}
```

**POST Request Body — Construction Stage**

```json
{
  "Argument": {
    "TABLE_NAME": "CableForce",
    "TABLE_TYPE": "CABLEFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS2:001(last)"]
  }
}
```

**POST Response Body — Construction Stage**

```json
{
  "CableForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "1", "1", "2", "Summation", "CS2", "001(last)", "15538.648867201100", "-15187.887452924801", "-0.000971965905", "-3282.938216819810", "15550.520996389199", "15187.887452924801", "0.000971965905", "3338.679076585290"]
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

# ── POST: 케이블 장력 추출 (일반/Post CS) ──────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "CableForce",
        "TABLE_TYPE": "CABLEFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CableForce", {})
for row in table.get("DATA", []):
    print(f"  Cable {row[1]}: Tension(I)={row[6]}")
```

---

## 6. Cable Configuration<a id="cable-configuration"></a>

> **Function:** Extracts the shape information of cable elements (total length, elongation, unstrained length, sag, horizontal/vertical distance, gradient, skew angle, etc.).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"CABLECONFIG"` | Cable configuration |

### Response HEAD

- General/Post CS: `["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient", "SkewAngle/IEnd", "SkewAngle/JEnd"]`
- Construction Stage: `Stage` is added before `Step`, and instead the last 2 columns `SkewAngle/IEnd` and `SkewAngle/JEnd` are dropped from the response — `["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient"]` (14 columns)

> ⚠️ Checked 2026-08-26 (article id `36011013418905`): The earlier version of this document attached the request `OPT_CS: true`, `STAGE_STEP: ["nl_001"]`, `LOAD_CASE_NAMES: ["SelfWeight(CS)"]` to the General/Post CS response example by mistake, so the request/response pair did not actually match (the same problem as section 5 Cable Force). Corrected below by separating the two scenarios into accurate request/response pairs. The construction stage response omitting the 2 `SkewAngle` columns entirely is a peculiarity of the source itself: a self-contradiction in which the source's construction stage Request Example explicitly requests `"IEnd"`/`"JEnd"` in `COMPONENTS`, yet this is not reflected in the response example.

### Request / Response JSON

**POST Request Body — General/Post CS**

```json
{
  "Argument": {
    "TABLE_NAME": "CableConfig",
    "TABLE_TYPE": "CABLECONFIG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
  }
}
```

**POST Response Body — General/Post CS**

```json
{
  "CableConfig": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient", "SkewAngle/IEnd", "SkewAngle/JEnd"],
    "DATA": [
      ["1", "1", "1", "2", "SelfWeight", "nl_001", "16.511543914801", "0.055076495942", "16.456467418860", "0.004194907068", "16.140012646203", "3.482956316281", "0.215796380872", "12.121120396140", "12.233836223754"]
    ]
  }
}
```

**POST Request Body — Construction Stage**

```json
{
  "Argument": {
    "TABLE_NAME": "CableConfiguration",
    "TABLE_TYPE": "CABLECONFIG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS2:001(last)"]
  }
}
```

**POST Response Body — Construction Stage**

```json
{
  "CableConfiguration": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient"],
    "DATA": [
      ["1", "1", "1", "2", "Summation", "CS2", "001(last)", "16.487684968322", "0.031217549462", "16.456467418860", "0.007390270826", "16.109363292361", "3.511679349731", "0.217989953172"]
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

# ── POST: 케이블 형상 정보 추출 (일반/Post CS) ─────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "CableConfig",
        "TABLE_TYPE": "CABLECONFIG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CableConfig", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Cable {d['Elem']}: 전체길이={d['TotalLength']}, 무변형길이={d['UnstrainedLength']}")
```

---

## 7. Cable Efficiency<a id="cable-efficiency"></a>

> **Function:** Extracts values related to the efficiency of cable elements (an equivalent stiffness reduction indicator): chord length, ExA, weight, tension, modified ExA, and efficiency.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"CABLEEFFIENCY"` | Cable efficiency (spelling as in the source) |

> **Caution:** The `TABLE_TYPE` value per the source API is `"CABLEEFFIENCY"` — `EFFIENCY`, not `EFFICIENCY` (the typo is carried into the API spec as-is).

### Response HEAD

`["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "ChordLength", "ExA", "Weight", "Tension", "ExA(mod)", "Efficiency"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "CableEfficiency",
    "TABLE_TYPE": "CABLEEFFIENCY",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["SelfWeight(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["nl_001"]
  }
}
```

**POST Response Body**

```json
{
  "CableEfficiency": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "ChordLength", "ExA", "Weight", "Tension", "ExA(mod)", "Efficiency"],
    "DATA": [
      ["1", "1", "1", "2", "SelfWeight", "nl_001", "16.511541203676", "8194436.740000000224", "55.740859765477", "27425.145306529499", "8193631.458022129722", "0.999901728209"]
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

# ── POST: 케이블 효율 추출 ─────────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "CableEfficiency",
        "TABLE_TYPE": "CABLEEFFIENCY",   # 원문 철자 그대로 (EFFIENCY)
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SelfWeight(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["nl_001"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CableEfficiency", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Cable {d['Elem']}: 효율={d['Efficiency']}")
```

---

## 8. Beam Force<a id="beam-force"></a>

> **Function:** Extracts the member forces/moments of beam elements (axial force, shear force, torsion, moment, bimoment, etc.) by member position (Part).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BEAMFORCE"` | Beam force (by member position) |
| `"BEAMFORCEVBM"` | Beam force (View by Max Value) |

> ✅ **Resolution confirmed 2026-09-06** (article id `36011262919705`): The value wrongly written as `"BEAMFORCEBYMAX"` only in the enum of the official JSON Schema (the Request Example and Specifications table always had `"BEAMFORCEVBM"`) was corrected by the 2026-09-01 source update — on recheck, `BEAMFORCEBYMAX` appears 0 times in the source and the enum is `["BEAMFORCE", "BEAMFORCEVBM"]`. The table above was based on the examples and table from the start, so no change was needed.

### Specifying Member Positions (Parts) — Common to Sections 8~12

The 5 tables `Beam Force`/`Beam Force (Static Prestress)`/`Beam Stress`/`Beam Stress (Equivalent)`/ `Beam Stress (PSC)` can specify the member positions to query with the `PARTS` parameter below (all positions if omitted).

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 11 | Element Part Number · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |

> ⚠️ Checked 2026-08-26: The official Specifications table writes the values with spaces, like `"Part I"`/`"Part J"`, and the JSON Schema `enum` writes them like `"Part1"` (the digit 1, not I), but the actual Request Example uses `"PartI"`/`"PartJ"` without spaces, which differs from both. The table above carries over the official table notation as-is, and the examples below follow the official example notation.

### Response HEAD

- `BEAMFORCE`: `["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Bi-Moment", "T-Moment", "W-Moment"]`
- `BEAMFORCEVBM`: A `Component` column indicating which component produced the maximum is added after `Part`, and there is no Bi/T/W-Moment — `["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

### Request / Response JSON

**POST Request Body — BEAMFORCE**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForce",
    "TABLE_TYPE": "BEAMFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "TO": "1 to 10" },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"]
  }
}
```

**POST Response Body — BEAMFORCE**

```json
{
  "BeamForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Bi-Moment", "T-Moment", "W-Moment"],
    "DATA": [
      ["1", "1", "Selfweight", "I", "0.0000", "0.0000", "12.5000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000"],
      ["2", "1", "Selfweight", "J", "0.0000", "0.0000", "-12.5000", "0.0000", "25.0000", "0.0000", "0.0000", "0.0000", "0.0000"]
    ]
  }
}
```

**POST Request Body — BEAMFORCEVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForceViewByMaxValue",
    "TABLE_TYPE": "BEAMFORCEVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [2833] },
    "LOAD_CASE_NAMES": ["STLENV_STR(CB:max)", "STLENV_STR(CB:min)"],
    "PARTS": ["PartI", "PartJ"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]
  }
}
```

**POST Response Body — BEAMFORCEVBM(View by Max Value)**

```json
{
  "BeamForceViewByMaxValue": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "2833", "STLENV_STR(max)", "I[781]", "Axial", "182.614058593750", "0.041735554695", "6.277819091797", "0.006796598315", "21.295148437500", "0.051163814545"],
      ["2", "2833", "STLENV_STR(max)", "I[781]", "Shear-y", "180.999328125000", "0.041774380684", "6.222307861328", "0.006750476599", "21.106847412109", "0.051366916656"]
    ]
  }
}
```

> ⚠️ Checked 2026-08-26: `ITEM_TO_DISPLAY` (`BEAMFORCEVBM` only, enum: `Axial`/`Shear-y`/`Shear-z`/ `Torsion`/`Moment-y`/`Moment-z`) was missing from the earlier version of this document — it specifies the component for which the maximum is calculated and corresponds to the displayed `Component` value.

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 1~10번 보 요소의 부재력 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamForce",
        "TABLE_TYPE": "BEAMFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "NODE_ELEMS": {"TO": "1 to 10"},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamForce", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} ({d['Part']}): Moment-y={d['Moment-y']}")
```

---

## 9. Beam Force (Static Prestress)<a id="beam-force-static-prestress"></a>

> **Function:** Extracts beam forces for Static Prestress loads.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BEAMFORCESTP"` | Beam force (static prestress) |

> ✅ **Resolution confirmed 2026-09-06** (article id `36011373070745`): The value wrongly written as `"BEAMFORCESIP"` only in the official JSON Schema enum (the Request Example and Specifications table always had `"BEAMFORCESTP"`) was corrected by the 2026-09-01 source update — on recheck, `BEAMFORCESIP` appears 0 times and `BEAMFORCESTP` 3 times in the source. No change to the table above. `PARTS` (see the common parameter in section 8, example values: `"PartI"`/`"PartJ"`) also applies to this table but was missing from the earlier version.

### Response HEAD

`["Index", "Elem", "Load", "Part", "Type", "Axial", "Shear-z", "Moment-y"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForcePS",
    "TABLE_TYPE": "BEAMFORCESTP",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "Type", "Axial", "Shear-z", "Moment-y"],
    "LOAD_CASE_NAMES": ["Prestress(ST)"],
    "PARTS": ["PartI", "PartJ"]
  }
}
```

**POST Response Body**

```json
{
  "BeamForcePS": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Type", "Axial", "Shear-z", "Moment-y"],
    "DATA": [
      ["1", "1", "Prestress", "I", "Pre", "-1200.0000", "50.0000", "0.0000"]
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

# ── POST: 정적 프리스트레스 보 부재력 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamForcePS",
        "TABLE_TYPE": "BEAMFORCESTP",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["Prestress(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamForcePS", {})
print(f"프리스트레스 부재력 {len(table.get('DATA', []))}행")
```

---

## 10. Beam Stress<a id="beam-stress"></a>

> **Function:** Extracts the stresses of beam elements (axial, shear, bending and combined stresses). Supports an option to include the 7th DOF (Warping).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BEAMSTRESS"` | Beam stress |
| `"BEAMSTRESS7DOF"` | Beam stress (7th DOF – including Warping) |
| `"BEAMSTRESSVBM"` | Beam stress (View by Max Value) |

> ⚠️ Checked 2026-08-26 (article id `36011455813273`): `BEAMSTRESSVBM` was missing from the earlier version of this document — it is not in the official JSON Schema enum, but the Specifications table and complete Request/Response examples exist, so it was judged a real value and added (a case where the schema lags behind the examples and table).

### Specifying Member Position and Section Position (Parts / Section Position)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 11 | Element Part Number · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | [Beam Stress - 7th DOF] Section Position · "Pos-1" · "Pos-2" · "Pos-3" · "Pos-4" · "Max" | `"SECTION_POSITION"` | Array [String] | All | Optional |
| 13 | Select Component · Beam Stress / "Axial" / "Shear-y" / "Shear-z" / "Bend(+y)" / "Bend(-y)" / "Bend(+z)" / "Bend(-z)" | `"ITEM_TO_DISPLAY"` | Array [String] | All | Optional |

> ⚠️ Checked 2026-08-26: All 3 parameters above (`PARTS`/`SECTION_POSITION`/`ITEM_TO_DISPLAY`) were missing from the earlier version of this document.

### Construction Stage-only parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Activation - Construction Stage Step | `"OPT_CS"` | Boolean | `false` (as listed) | Optional |
| 2 | [Construction Stage] Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |

> ⚠️ Confirmed in the 2026-08-30 periodic check (article id `36011455813273`, source updated 2026-08-27): Construction stage (CS) query examples for `BEAMSTRESS`· `BEAMSTRESS7DOF` had been added/supplemented in the source but were not reflected in the earlier version of this document — results per construction stage step are queried with `OPT_CS`/`STAGE_STEP` (common parameters); `BEAMSTRESSVBM` has no CS-specific example in the source (only non-CS examples).

### Response HEAD

- `BEAMSTRESS`: `["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"]` (for construction stage queries, `Stage`/`Step` are added after `Load`)
- `BEAMSTRESSVBM`: Same as `BEAMSTRESS` except that a `Component` column is added after `Part` — `["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"]`
- `BEAMSTRESS7DOF`: A completely different structure — `["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"]` (for construction stage queries, `Stage`/`Step` are added after `Load`)

> ⚠️ Checked 2026-08-26: The earlier version of this document listed only a single HEAD, which could mislead readers into thinking `BEAMSTRESS7DOF` uses the same HEAD as `BEAMSTRESS`; it is now stated that it is actually a separate structure using 7th DOF-specific columns (`SectionPosition`, `Sax(Warping)`, `Ssy/Ssz(Mt/Mw)`, `Cb(Ssy/Ssz)`).

### Request / Response JSON

**POST Request Body — BEAMSTRESS(General)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress",
    "TABLE_TYPE": "BEAMSTRESS",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)"],
    "NODE_ELEMS": { "TO": "1 to 10" },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"]
  }
}
```

**POST Response Body — BEAMSTRESS(General)**

```json
{
  "BeamStress": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "DATA": [
      ["1", "1", "Selfweight", "I", "0.0000", "0.0000", "1250.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS (Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress",
    "TABLE_TYPE": "BEAMSTRESS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Stage", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "PARTS": ["PartI", "PartJ"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS3:001(first)", "CS3:002(last)"]
  }
}
```

**POST Response Body — BEAMSTRESS (Construction Stage)**

```json
{
  "BeamStress": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Stage", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "DATA": [
      ["1", "1", "Summation", "CS3", "001(first)", "I[1]", "-0.774105629705", "0.000000000000", "-0.633378895214", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-0.774105629705", "-0.774105629705", "-0.774105629705", "-0.774105629705", "-0.774105629705"],
      ["2", "1", "Summation", "CS3", "001(first)", "J[2]", "-0.787581597130", "0.000000000000", "-0.510199230117", "0.000000000000", "0.000000000000", "-1.517545803005", "1.519418342486", "-2.328225752254", "-2.282028873379", "-2.328225752254", "0.754933827124", "0.708739639195"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS7DOF(General)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress(7thDOF)",
    "TABLE_TYPE": "BEAMSTRESS7DOF",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["EccentricLoads(ST)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Pos-1", "Max"]
  }
}
```

**POST Response Body — BEAMSTRESS7DOF(General)**

```json
{
  "BeamStress(7thDOF)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "DATA": [
      ["1", "1", "EccentricLoads", "I[1]", "Pos-1", "0.000000000000", "-0.000769832639", "0.014441854460", "-0.000722966974", "0.009767207099", "0.013672021820", "0.009044240125"],
      ["2", "1", "EccentricLoads", "I[1]", "Max", "0.000000000000", "-0.000769832639", "0.014441854460", "-0.000722966974", "0.009767207099", "0.013672021820", "0.009044240125"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS7DOF (Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress(7thDOF)",
    "TABLE_TYPE": "BEAMSTRESS7DOF",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Stage", "Step", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Pos-1", "Max"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS3:001(first)", "CS3:002(last)"]
  }
}
```

**POST Response Body — BEAMSTRESS7DOF (Construction Stage)**

```json
{
  "BeamStress(7thDOF)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Stage", "Step", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "DATA": [
      ["1", "1", "Summation", "CS3", "001(first)", "I[1]", "Pos-1", "0.000000000000", "-0.202862111996", "69.145522875219", "-0.190512326587", "46.763983379006", "68.942660763224", "46.573471052419"],
      ["2", "1", "Summation", "CS3", "001(first)", "I[1]", "Max", "0.000000000000", "-0.202862111996", "69.145522875219", "-0.190512326587", "46.763983379006", "68.942660763224", "46.573471052419"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESSVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStressViewByMaxValue",
    "TABLE_TYPE": "BEAMSTRESSVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "NODE_ELEMS": { "KEYS": [2833] },
    "LOAD_CASE_NAMES": ["STLENV_SER(CB:max)", "STLENV_SER(CB:min)"],
    "PARTS": ["PartI", "PartJ"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)"]
  }
}
```

**POST Response Body — BEAMSTRESSVBM(View by Max Value)**

```json
{
  "BeamStressViewByMaxValue": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "DATA": [
      ["1", "2833", "STLENV_SER(max)", "I[781]", "Axial", "14501.204492710700", "10.364105217203", "1287.477776027480", "-190.557266825830", "190.557266825830", "-12261.744480687799", "32108.382246495301", "46800.144006031900", "2430.017278848780", "2048.902745197120", "46419.029472380200", "46800.144006031900"]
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

# ── POST: 보 응력 추출 (7th DOF 포함 시 TABLE_TYPE=BEAMSTRESS7DOF) ─
payload = {
    "Argument": {
        "TABLE_NAME": "BeamStress",
        "TABLE_TYPE": "BEAMSTRESS",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "NODE_ELEMS": {"TO": "1 to 10"},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamStress", {})
print(f"보 응력 {len(table.get('DATA', []))}행")
```

---

## 11. Beam Stress (Equivalent)<a id="beam-stress-equivalent"></a>

> **Function:** Extracts the equivalent stresses of beam elements (detailed stresses by section position – normal, shear, Von-Mises, maximum shear, principal stresses).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BEAMSTRESSDETAIL"` | Beam equivalent stress (detailed) |

### Specifying Member Position and Section Position (Parts / Section Position)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 11 | Element Part Number · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | Section Position · Beam Stress (Equivalent) / "Maximum" / "1"~"28" | `"SECTION_POSITION"` | Array [String] | All | Optional |

> ⚠️ Checked 2026-08-26 (article id `36011572000153`): Both `PARTS` and `SECTION_POSITION` were missing from the earlier version of this document. Note that the value scheme of `SECTION_POSITION` is this table's own numbering (`"1"`~`"28"`)/`"Maximum"`, which differs from `"Pos-1"`~`"Pos-4"`/`"Max"` of `BEAMSTRESS7DOF` in section 10 (Beam Stress).

### Response HEAD

`["Index", "Elem", "Load", "Part", "SectionPosition", "Normal", "Tau_xy", "Tau_xz", "Von-Mises", "Max-Shear", "Princ.(max)", "Princ.(min)"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStressEq",
    "TABLE_TYPE": "BEAMSTRESSDETAIL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Normal", "Tau_xy", "Tau_xz", "Von-Mises", "Max-Shear", "Princ.(max)", "Princ.(min)"],
    "NODE_ELEMS": { "KEYS": [32] },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Maximum", "12"]
  }
}
```

**POST Response Body**

```json
{
  "BeamStressEq": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Normal", "Tau_xy", "Tau_xz", "Von-Mises", "Max-Shear", "Princ.(max)", "Princ.(min)"],
    "DATA": [
      ["1", "32", "Selfweight", "I", "1", "0.0000", "0.0000", "1250.0000", "2165.0635", "1250.0000", "1250.0000", "-1250.0000"]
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

# ── POST: 보 등가 응력(상세) 추출 ──────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamStressEq",
        "TABLE_TYPE": "BEAMSTRESSDETAIL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [32]},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamStressEq", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} 위치{d['SectionPosition']}: Von-Mises={d['Von-Mises']}")
```

---

## 12. Beam Stress (PSC)<a id="beam-stress-psc"></a>

> **Function:** Extracts the stresses of PSC (prestressed concrete) beam elements in detail by component (axial, moment, tendon, total, shear, torsion, principal stress, etc.). Supports an option to include the 7th DOF.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"BEAMSTRESSPSC"` | PSC beam stress |
| `"BEAMSTRESS7DOFPSC"` | PSC beam stress (7th DOF – including Warping) |

### Specifying Member Position and Section Position (Parts / Section Position)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 11 | Element Part Number · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | Section Position · Beam Stress - PSC / "Pos-1" ~ "Pos-10" / "Max" / "Min" / "All" | `"SECTION_POSITION"` | Array [String] | All | Optional |

> ⚠️ Checked 2026-08-26 (article id `36011704177561`): Both `PARTS` and `SECTION_POSITION` were missing from the earlier version of this document. For `SECTION_POSITION`, the official Specifications table lists `"Pos-1"` ~ `"Pos-10"`, while the JSON Schema `enum` lists `"Pos-1"` ~ `"Pos-16"`. The description in the table above follows the official table as-is.

### Response HEAD

- `BEAMSTRESSPSC`: `["Index", "Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Moment-z)", "Sig-xx(Bar)", "Sig-xx(Summation)", "Sig-zz", "Sig-xz(shear)", "Sig-xz(torsion)", "Sig-xz(bar)", "Sig-Is(shear)", "Sig-Is(shear+torsion)", "Sig-Ps(Max)", "Sig-Ps(Min)"]`
- `BEAMSTRESS7DOFPSC`: A completely different structure — `["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"]`

> ⚠️ Checked 2026-08-26: `BEAMSTRESS7DOFPSC` is conceptually similar to `BEAMSTRESS7DOF` in section 10 (the same Sax/Ssy/Ssz structure), but its last two column names are written differently as `Combined(Ssy)`/ `Combined(Ssz)` instead of `Cb(Ssy)`/`Cb(Ssz)` — judged to be a naming inconsistency between two separately written source articles (an informational record rather than an error).

### Request / Response JSON

**POST Request Body — BEAMSTRESSPSC**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStressPSC",
    "TABLE_TYPE": "BEAMSTRESSPSC",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Summation)", "Sig-Ps(Max)", "Sig-Ps(Min)"],
    "NODE_ELEMS": { "TO": "1 to 5" },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"]
  }
}
```

**POST Response Body — BEAMSTRESSPSC**

```json
{
  "BeamStressPSC": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Moment-z)", "Sig-xx(Bar)", "Sig-xx(Summation)", "Sig-zz", "Sig-xz(shear)", "Sig-xz(torsion)", "Sig-xz(bar)", "Sig-Is(shear)", "Sig-Is(shear+torsion)", "Sig-Ps(Max)", "Sig-Ps(Min)"],
    "DATA": [
      ["1", "1", "Selfweight", "I", "1", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS7DOFPSC**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress(7thDOF)(PSC)",
    "TABLE_TYPE": "BEAMSTRESS7DOFPSC",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["EccentricLoads(ST)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Pos-7", "All"]
  }
}
```

**POST Response Body — BEAMSTRESS7DOFPSC**

```json
{
  "BeamStress(7thDOF)(PSC)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"],
    "DATA": [
      ["1", "1", "EccentricLoads", "I[1]", "Pos-7", "0.000000000000", "-0.000020377582", "-0.000013533950", "-0.023715019562", "-0.006463496296", "-0.000033911532", "-0.030178515858"],
      ["2", "1", "EccentricLoads", "I[1]", "All", "0.000000000000", "-0.023715019562", "-0.023273488440", "0.023715021748", "-0.015750538530", "-0.039465558092", "-0.039465558092"]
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

# ── POST: PSC 보 응력 추출 (7th DOF 포함 시 BEAMSTRESS7DOFPSC) ─────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamStressPSC",
        "TABLE_TYPE": "BEAMSTRESSPSC",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 4},
        "NODE_ELEMS": {"TO": "1 to 5"},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamStressPSC", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} 위치{d['SectionPosition']}: 합계응력={d['Sig-xx(Summation)']}")
```

---

## 13. Concurrent Joint Force<a id="concurrent-joint-force"></a>

> **Function:** For the moments when the reaction components of the specified reaction node (`NODE_KEY`) reach their extreme values (max/min), extracts the nodal forces of the specified load case list as concurrent values. Mainly used with `(MV:max)` / `(MV:min)` load cases in Moving Load analysis.

### `TABLE_TYPE`

| Value | Description |
| --- | --- |
| `"CONCURRENT_JOINT_FORCE"` | Concurrent Joint Force |

> ⚠️ Checked 2026-08-26 (article id `59520540732185`): This table has **its own independent schema** rather than the common parameter table ("Common Request Structure and Parameters" above), and the official JSON Schema sets `"additionalProperties": false`, so among the common items `NODE_ELEMS`/`OPT_CS`/`STAGE_STEP` **do not exist in this table and cannot be used** (they may be rejected if sent). Only 8 fields are allowed: `TABLE_TYPE`/`LOAD_CASE_NAMES`/`TABLE_NAME`/`EXPORT_PATH`/`UNIT`/`STYLES`/`COMPONENTS`/ `ADDITIONAL`. Also, unlike the other 12 tables (where the common table says Optional, default All), `LOAD_CASE_NAMES` is included in `required` of the official schema and is **Required**.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Load Case Names | `"LOAD_CASE_NAMES"` | Array [String] | — | **Required** |
| 2 | [General] ADDITIONAL | `"ADDITIONAL"` | Object | — | **Required** |
| 2-1 | └ Reaction node settings | `ADDITIONAL.SET_REACTION_PARAMS` | Object | — | **Required** |
| 2-1-1 | 　└ Reaction node ID | `SET_REACTION_PARAMS.NODE_KEY` | Integer | — | **Required** |
| 2-1-2 | 　└ 6 digits (0/1) for using each reaction component, in the order Fx·Fy·Fz·Mx·My·Mz | `SET_REACTION_PARAMS.COMPONENT` | String | — | **Required** |

### Response HEAD

The response `HEAD` consists of the basic 3 columns `"Index"`/`"Elem."`/`"Load"`, followed by a 13-column block of `"Elem./Component"` + `9[J]/Fx`~ `10[I]/Mz` (two adjacent elements on either side of the reaction node × 6 components = 12 columns), repeated **once per reaction component (up to 6: Fx/Fy/Fz/Mx/My/Mz)**.

`DATA` has **one row per element** (contrary to the earlier version of this document) — each of the two elements on either side of the node (`9[J]`, `10[I]`) forms one row, and within each row the 13-column block above is repeated once per reaction component (Fx/Fy/Fz/Mx/My/Mz) (the first cell of each block is the `"Fx"`~`"Mz"` label, and the remaining 12 cells are the concurrent nodal forces at the moment that component reaches its extreme value).

> ⚠️ Checked 2026-08-26: The earlier version of this document described this structure the other way around ("one row per component, block repeated per element") — it is actually one row per element with blocks repeated per component, as described above. The example below is carried over from the official example as-is (81 columns with 1 load case × 6 selected reaction components: 3 columns `Index`/`Elem.`/`Load` + 13 columns × 6 blocks).

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "CONCURRENT_JOINT_FORCE",
    "LOAD_CASE_NAMES": ["case_01(MV:max)"],
    "TABLE_NAME": "Concurrent Joint Forces",
    "ADDITIONAL": {
      "SET_REACTION_PARAMS": {
        "NODE_KEY": 10,
        "COMPONENT": "111111"
      }
    },
    "UNIT": { "FORCE": "KN", "DIST": "M" }
  }
}
```

**POST Response Body**

```json
{
  "Concurrent Joint Forces": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index", "Elem.", "Load",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz"
    ],
    "DATA": [
      [
        "1", "9[J]", "case_01(max)",
        "Fx", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fy", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fz", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000",
        "Mx", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000",
        "My", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000",
        "Mz", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"
      ],
      [
        "2", "10[I]", "case_01(max)",
        "Fx", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fy", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fz", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000",
        "Mx", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000",
        "My", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000",
        "Mz", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"
      ]
    ]
  }
}
```

> ⚠️ Checked 2026-08-26: Although the official Response Example pairs with the request above (`TABLE_NAME: "Concurrent Joint Forces"`), the top-level response key is the literal `"empty"` rather than the requested `TABLE_NAME` (`{"empty": {...}}`). This deviates from the convention of all other tables in this chapter and the common Response structure (`{"<TABLE_NAME>": {...}}`), and there is no basis to judge whether it is a copy-paste mistake where the actual value was not substituted when the source was written, or an intended behavior specific to this endpoint, so the example above keeps the `"Concurrent Joint Forces"` key per the convention.

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 반력 절점 10의 극값 시점 동시 절점력 추출 ──────────────────
payload = {
    "Argument": {
        "TABLE_TYPE": "CONCURRENT_JOINT_FORCE",
        "TABLE_NAME": "Concurrent Joint Forces",
        "LOAD_CASE_NAMES": ["case_01(MV:max)"],
        "ADDITIONAL": {
            "SET_REACTION_PARAMS": {"NODE_KEY": 10, "COMPONENT": "111111"}
        },
        "UNIT": {"FORCE": "KN", "DIST": "M"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Concurrent Joint Forces", {})
print(f"동시 절점력 {len(table.get('DATA', []))}행")
```

---

## 14. Castellated Beam Force<a id="castellated-beam-force"></a>

> **Function:** Extracts the shear force (Shear-z) and moment (Moment-y) of castellated beam elements by member position (I-end, web opening, J-end). (Officially added 2026-11-30, [Castellated Beam Force - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/64860454342425))

### `TABLE_TYPE`

| Value | Description |
| --- | --- |
| `"CASTELLATEDBEAMFORCE"` | Castellated Beam - Beam Force |

> This table has no `ADDITIONAL` in the official schema, and its `PARTS` values (`"Part i"`/`"Part n"`/`"Part j"`) and `NODE_ELEMS` default (All castellated elements) differ from the other beam tables, so the official Specifications table below is carried over as-is instead of the common table above. Section groups are defined with [`/db/CSGR`](.././103_DB_Properties.md#db-csgr).

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Request object. Its fields are listed in the table below. | `"Argument"` | object | - | **Required** |
| 1 | Table Name | `"TABLE_NAME"` | string | "empty" | Optional |
| 2 | Result Table Type · Castellated Beam - Beam Force: "CASTELLATEDBEAMFORCE" | `"TABLE_TYPE"` | string (enum) | - | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | string | - | Optional |
| 4 | Response Unit Setting | `"UNIT"` | object | Model unit | Optional |
| (1) | └ Force Match: case-insensitive · kgf: "KGF" · tonf: "TONF" · N: "N" · kN: "KN" · lbf: "LBF" · kips: "KIPS" | `"FORCE"` | string (enum) | - | Optional |
| (2) | └ Length Match: case-insensitive · mm: "MM" · cm: "CM" · m: "M" · in: "IN" · ft: "FT" | `"DIST"` | string (enum) | - | Optional |
| (3) | └ Heat Match: case-insensitive · cal: "CAL" · kcal: "KCAL" · J: "J" · Btu: "BTU" · kJ: "KJ" | `"HEAT"` | string (enum) | - | Optional |
| (4) | └ Temperature Match: case-insensitive · Celsius: "C" · Fahrenheit: "F" | `"TEMP"` | string (enum) | - | Optional |
| 5 | Response Number Format | `"STYLES"` | object | - | Optional |
| (1) | └ Number Format Match: case-insensitive · Default: "Default" · Fixed: "Fixed" · Scientific: "Scientific" · General: "General" | `"FORMAT"` | string (enum) | - | Optional |
| (2) | └ Digit Place | `"PLACE"` | integer | - | Optional |
| 6 | Components of Result Table Match: case-insensitive, spaces ignored · Castellated Section Group: "Section Group" · Element: "Elem" · Load: "Load" · Construction Stage: "Stage" WHEN OPT_CS = true · Step: "Step" WHEN OPT_CS = true, or nonlinear, pushover or time history results exist · Part (I, n/m, J): "Part" · Distance from the member i-end: "Distance" · Shear-z: "Shear-z" · Moment-y: "Moment-y" | `"COMPONENTS"` | array [string] | All | Optional |
| 7 | Element No. Input | `"NODE_ELEMS"` | object | All castellated elements | Optional |
| (1) | └ Specify Each ID WHEN TO and STRUCTURE_GROUP_NAME are not sent | `"KEYS"` | array [integer] | - | Optional |
| (2) | └ Specify ID Range Pattern: \<first\>to\<last\> (e.g. "1to5") WHEN KEYS and STRUCTURE_GROUP_NAME are not sent | `"TO"` | string | - | Optional |
| (3) | └ Specify Structure Group Name WHEN KEYS and TO are not sent | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |
| 8 | Load Name & Type Match: case-insensitive, spaces ignored · Static Load Case: "\<Name\>(ST)" WHEN OPT_CS is not true · Construction Stage Load Case: "\<Name\>(CS)" WHEN OPT_CS = true · Response Spectrum Load Case: "\<Name\>(RS)" · Time History Load Case (All): "\<Name\>(TH:all)" · Time History Load Case (Max): "\<Name\>(TH:max)" · Time History Load Case (Min): "\<Name\>(TH:min)" · Moving Load Case (All): "\<Name\>(MV:all)" · Moving Load Case (Max): "\<Name\>(MV:max)" · Moving Load Case (Min): "\<Name\>(MV:min)" · Settlement Load Case (All): "\<Name\>(SM:all)" · Settlement Load Case (Max): "\<Name\>(SM:max)" · Settlement Load Case (Min): "\<Name\>(SM:min)" · Load Combination: "\<Name\>(CB)" WHEN OPT_CS is not true · Load Combination (All): "\<Name\>(CB:all)" WHEN OPT_CS is not true · Load Combination (Max): "\<Name\>(CB:max)" WHEN OPT_CS is not true · Load Combination (Min): "\<Name\>(CB:min)" WHEN OPT_CS is not true · Envelope (All): "\<Name\>(EN:all)" WHEN OPT_CS is not true · Envelope (Max): "\<Name\>(EN:max)" WHEN OPT_CS is not true · Envelope (Min): "\<Name\>(EN:min)" WHEN OPT_CS is not true · "\<Name\>(CBS)" WHEN OPT_CS is not true · "\<Name\>(CBC)" WHEN OPT_CS is not true · "\<Name\>(CBR)" WHEN OPT_CS is not true · "\<Name\>(CBF)" WHEN OPT_CS is not true · "\<Name\>(CBA)" WHEN OPT_CS is not true · "\<Name\>(CBSC)" WHEN OPT_CS is not true · "\<Name\>(CBCFS)" WHEN OPT_CS is not true · "\<Name\>(CBSM)" WHEN OPT_CS is not true · "\<Name\>(CBLN)" WHEN OPT_CS is not true · "\<Name\>(BF)" · "\<Name\>(ES)" WHEN OPT_CS is not true · "\<Name\>(NES)" WHEN OPT_CS is not true · "\<Name\>(GI)" · "\<Name\>(GI:all)" · "\<Name\>(GI:max)" · "\<Name\>(GI:min)" | `"LOAD_CASE_NAMES"` | array [string] | All | Optional |
| 9 | Part Match: case-insensitive, spaces ignored · Member I-End: "Part i" · Web Openings: "Part n" · Member J-End: "Part j" | `"PARTS"` | array [string] | All | Optional |
| 10 | Activation - Construction Stage Step · First construction stage (construction stage results): true · Final stage (results after construction): false | `"OPT_CS"` | boolean (enum) | Current stage | Optional |
| 11 | Stage Step Name Pattern: \<Stage Name\>:\<Step Name\> (e.g. "CS3:001(first)", "Min/Max:max") Match: case-insensitive, spaces ignored WHEN OPT_CS = true | `"STAGE_STEP"` | array [string] | All | Optional |

### Response HEAD

`["Index", "Section Group", "Elem", "Load", "Part", "Distance", "Shear-z", "Moment-y"]`

### Request / Response JSON

**POST Request Body — Elements, Load Cases and Parts**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "NODE_ELEMS": { "KEYS": [3] },
    "LOAD_CASE_NAMES": ["DEAD(ST)", "HLOAD(ST)"],
    "PARTS": ["Part i", "Part j"]
  }
}
```

**POST Response Body — Elements, Load Cases and Parts**

```json
{
  "empty": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Section Group", "Elem", "Load", "Part", "Distance", "Shear-z", "Moment-y"],
    "DATA": [
      ["1", "-", "3", "DEAD", "I", "0.00", "-14.00", "-5.60"],
      ["2", "-", "3", "DEAD", "J", "2.80", "14.00", "-5.60"],
      ["3", "-", "3", "HLOAD", "I", "0.00", "59.57", "83.40"],
      ["4", "-", "3", "HLOAD", "J", "2.80", "59.57", "-83.40"]
    ]
  }
}
```

**POST Request Body — All Castellated Elements and Groups**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "LOAD_CASE_NAMES": ["DEAD(ST)"],
    "PARTS": ["Part i", "Part j"]
  }
}
```

**POST Request Body — Selected Columns**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "LOAD_CASE_NAMES": ["DEAD(ST)"],
    "PARTS": ["Part i"],
    "COMPONENTS": ["Elem", "Load", "Part", "Moment-y"]
  }
}
```

**POST Request Body — Construction Stage Step**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "OPT_CS": true,
    "NODE_ELEMS": { "KEYS": [3] },
    "STAGE_STEP": ["CS3: 001 (last)"]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "YOUR_API_KEY", "Content-Type": "application/json"}

payload = {
    "Argument": {
        "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
        "NODE_ELEMS": {"KEYS": [3]},
        "LOAD_CASE_NAMES": ["DEAD(ST)", "HLOAD(ST)"],
        "PARTS": ["Part i", "Part j"],
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", headers=HEADERS, json=payload)
table = resp.json().get("empty", {})
print(f"캐스텔레이티드 보 부재력 {len(table.get('DATA', []))}행")
```

---

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following is the workflow for extracting reactions, displacements, member forces and stresses in bulk after running the analysis.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

def get_result(table_type, name, load_cases, extra=None):
    """해석 결과 테이블 추출 공통 함수"""
    arg = {
        "TABLE_NAME": name,
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": load_cases
    }
    if extra:
        arg.update(extra)
    resp = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    return resp.json().get(name, {})

# ── STEP 1: 지점 반력 (전역) ───────────────────────────────────────
reac = get_result("REACTIONG", "Reaction", ["DL(ST)"])
print(f"STEP1 반력 {len(reac.get('DATA', []))}행")

# ── STEP 2: 절점 변위 (전역) ───────────────────────────────────────
disp = get_result("DISPLACEMENTG", "Disp", ["DL(ST)"])
print(f"STEP2 변위 {len(disp.get('DATA', []))}행")

# ── STEP 3: 트러스 부재력·응력 ─────────────────────────────────────
tf = get_result("TRUSSFORCE", "TrussF", ["DL(ST)"])
ts = get_result("TRUSSSTRESS", "TrussS", ["DL(ST)"])
print(f"STEP3 트러스: 부재력 {len(tf.get('DATA', []))}, 응력 {len(ts.get('DATA', []))}")

# ── STEP 4: 보 부재력·응력 (1~10번 요소) ───────────────────────────
bf = get_result("BEAMFORCE", "BeamF", ["DL(ST)"], extra={"NODE_ELEMS": {"TO": "1 to 10"}})
bs = get_result("BEAMSTRESS", "BeamS", ["DL(ST)"], extra={"NODE_ELEMS": {"TO": "1 to 10"}})
print(f"STEP4 보: 부재력 {len(bf.get('DATA', []))}, 응력 {len(bs.get('DATA', []))}")

# ── STEP 5: 케이블 장력 (시공단계) ─────────────────────────────────
cf = get_result("CABLEFORCE", "CableF", ["SelfWeight(CS)"],
                extra={"OPT_CS": True, "STAGE_STEP": ["nl_001"]})
print(f"STEP5 케이블 장력 {len(cf.get('DATA', []))}행")
```
