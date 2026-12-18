# 109. DB – Construction Stage / Heat of Hydration

> **Unofficial reference translation** of [109_DB_Construction_Stage.md](../109_DB_Construction_Stage.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

Database APIs for Construction Stage and Heat of Hydration.

> **Base URL**
> - MIDAS CIVIL NX : `https://moa-engineers.midasit.com:443/civil`
> - MIDAS GEN NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **Authentication** : include `MAPI-Key: <your-api-key>` in every request header

---

## Contents<a id="contents"></a>

### Construction Stage Loads

| # | Endpoint | Description |
|---|----------|------|
| 1 | [/db/STAG](#db-stag) | Construction stage definition |
| 2 | [/db/CSCS](#db-cscs) | Composite section for construction stage |
| 3 | [/db/TMLD](#db-tmld) | Time loads for construction stage |
| 4 | [/db/STBK](#db-stbk) | Set-Back loads for nonlinear construction stage |
| 5 | [/db/CMCS](#db-cmcs) | Construction stage camber |
| 6 | [/db/CRPC](#db-crpc) | Construction stage creep coefficient |

### Heat of Hydration Loads

| # | Endpoint | Description |
|---|----------|------|
| 7 | [/db/ETFC](#db-etfc) | Ambient temperature functions |
| 8 | [/db/CCFC](#db-ccfc) | Convection coefficient functions |
| 9 | [/db/HECB](#db-hecb) | Element convection boundary |
| 10 | [/db/HSPT](#db-hspt) | Prescribed temperature |
| 11 | [/db/HSFC](#db-hsfc) | Heat source functions |
| 12 | [/db/HAHS](#db-hahs) | Assign heat source |
| 13 | [/db/HPCE](#db-hpce) | Pipe cooling |
| 14 | [/db/HSTG](#db-hstg) | Heat of hydration construction stage definition |
| 15 | [/db/SLER](#db-sler) | Long-term modular ratio of slab for construction stage |

---

## 1. /db/STAG – Define Construction Stage<a id="db-stag"></a>

Defines construction stages. Activation/deactivation of structure groups, boundary groups and load groups is set per stage.

### 1-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/STAG` | Get all construction stages |
| `GET` | `{base_url}/db/STAG/{id}` | Get the construction stage with a specific ID |
| `POST` | `{base_url}/db/STAG` | Create a construction stage |
| `PUT` | `{base_url}/db/STAG` | Modify all construction stages |
| `PUT` | `{base_url}/db/STAG/{id}` | Modify the construction stage with a specific ID |
| `DELETE` | `{base_url}/db/STAG` | Delete all construction stages |
| `DELETE` | `{base_url}/db/STAG/{id}` | Delete the construction stage with a specific ID |

### 1-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Construction stage name | `NAME` | String | - | Required |
| 2 | Construction stage duration (days) | `DURATION` | Number | - | Required |
| 3 | Save results – stage | `bSV_RSLT` | Boolean | false | Optional |
| 4 | Save results – additional steps | `bSV_STEP` | Boolean | false | Optional |
| 5 | Use load increment steps for material nonlinear analysis | `bLOAD_STEP` | Boolean | false | Optional |
| 6 | Number of load increment steps (when bLOAD_STEP=true) | `INCRE_STEP` | Integer | - | Required |
| 7 | Additional step list | `ADD_STEP` | Array[Number] | Empty | Optional |
| 8 | Structure group activation list | `ACT_ELEM` | Array[Object] | Empty | Optional |
| (1) | Name of the structure group to activate | `GRUP_NAME` | String | - | Required |
| (2) | Material age (days) | `AGE` | Number | 0 | Optional |
| 9 | Structure group deactivation list | `DACT_ELEM` | Array[Object] | Empty | Optional |
| (1) | Name of the structure group to deactivate | `GRUP_NAME` | String | - | Required |
| (2) | Element force redistribution (%) | `REDIST` | Number | 0 | Optional |
| 10 | Boundary group activation list | `ACT_BNGR` | Array[Object] | Empty | Optional |
| (1) | Name of the boundary group to activate | `BNGR_NAME` | String | - | Required |
| (2) | Support/spring position (`"DEFORMED"` / `"ORIGINAL"`) | `POS` | String | - | Required |
| 11 | List of boundary group names to deactivate | `DACT_BNGR` | Array[String] | Empty | Optional |
| 12 | Load group activation list | `ACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | Name of the load group to activate | `LOAD_NAME` | String | - | Required |
| (2) | Active day (`"FIRST"` / `"LAST"` / numeric string) | `DAY` | String | `"FIRST"` | Optional |
| 13 | Load group deactivation list | `DACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | Name of the load group to deactivate | `LOAD_NAME` | String | - | Required |
| (2) | Inactive day (`"FIRST"` / `"LAST"` / numeric string) | `DAY` | String | `"FIRST"` | Optional |

### 1-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "NAME": "CS01",
      "DURATION": 10,
      "bSV_RSLT": true,
      "bSV_STEP": true,
      "bLOAD_STEP": true,
      "INCRE_STEP": 5,
      "ADD_STEP": [5, 8],
      "ACT_ELEM": [
        {"GRUP_NAME": "SG_01", "AGE": 10}
      ],
      "ACT_BNGR": [
        {"BNGR_NAME": "BG_01", "POS": "DEFORMED"}
      ],
      "ACT_LOAD": [
        {"LOAD_NAME": "LG_01", "DAY": "5.000000"}
      ]
    },
    "2": {
      "NAME": "CS02",
      "DURATION": 20,
      "bSV_RSLT": true,
      "bSV_STEP": false,
      "bLOAD_STEP": false,
      "ADD_STEP": [],
      "ACT_ELEM": [
        {"GRUP_NAME": "SG_02", "AGE": 20}
      ],
      "ACT_BNGR": [
        {"BNGR_NAME": "BG_02", "POS": "DEFORMED"}
      ],
      "ACT_LOAD": [
        {"LOAD_NAME": "LG_02", "DAY": "FIRST"}
      ]
    },
    "3": {
      "NAME": "CS03",
      "DURATION": 10,
      "bSV_RSLT": true,
      "bSV_STEP": false,
      "bLOAD_STEP": false,
      "ADD_STEP": [],
      "DACT_ELEM": [
        {"GRUP_NAME": "SG_02", "REDIST": 100}
      ],
      "DACT_BNGR": ["BG_02"],
      "DACT_LOAD": [
        {"LOAD_NAME": "LG_02", "DAY": "FIRST"}
      ]
    }
  }
}
```

### 1-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 3단계 생성 ──────────────────────────────────────────────────────
stages = {
    "Assign": {
        "1": {
            "NAME": "CS01",
            "DURATION": 14,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "PIER_01", "AGE": 14}],
            "ACT_BNGR": [{"BNGR_NAME": "FND_01", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_01", "DAY": "FIRST"}]
        },
        "2": {
            "NAME": "CS02",
            "DURATION": 28,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "GIRDER_01", "AGE": 28}],
            "ACT_BNGR": [{"BNGR_NAME": "BRG_01", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_02", "DAY": "FIRST"}]
        },
        "3": {
            "NAME": "CS03",
            "DURATION": 60,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_LOAD": [{"LOAD_NAME": "SDL", "DAY": "FIRST"}]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/STAG", json=stages, headers=HEADERS)
print("STAG POST:", resp.status_code)

# ── 전체 시공단계 조회 ───────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/STAG", headers=HEADERS)
print("STAG GET:", resp.status_code)

# ── 특정 단계 수정 ───────────────────────────────────────────────────────────
update = {
    "Assign": {
        "1": {
            "NAME": "CS01",
            "DURATION": 21,    # 14일 → 21일로 변경
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "PIER_01", "AGE": 21}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_01", "DAY": "FIRST"}]
        }
    }
}
resp = requests.put(f"{BASE_URL}/db/STAG/1", json=update, headers=HEADERS)
print("STAG PUT/1:", resp.status_code)
```

---

## 2. /db/CSCS – Composite Section for Construction Stage<a id="db-cscs"></a>

Defines composite sections per construction stage. Material, age and stiffness information is set for each part.

### 2-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/CSCS` | Get all |
| `GET` | `{base_url}/db/CSCS/{id}` | Get by ID |
| `POST` | `{base_url}/db/CSCS` | Create |
| `PUT` | `{base_url}/db/CSCS` | Modify all |
| `PUT` | `{base_url}/db/CSCS/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/CSCS` | Delete all |
| `DELETE` | `{base_url}/db/CSCS/{id}` | Delete by ID |

### 2-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Section ID | `SEC` | Integer | - | Required |
| 2 | Active construction stage name | `ASTAGE` | String | - | Required |
| 3 | Composite type (`"GENERAL"` / `"USER"`) | `TYPE` | String | - | Required |
| 4 | Tapered type | `bTAP` | Boolean | false | Optional |
| 5 | Part information list | `vPARTINFO` | Array[Object] | - | Required |
| (1) | Composite section part number | `PART` | Integer | - | Required |
| (2) | Material type (`"ELEM"` / `"MATL"`) | `MTYPE` | String | - | Required |
| (3) | Material ID (MATL type: material number string, ELEM type: empty string) | `MAT` | String | - | Optional |
| (4) | Composite stage (active stage: empty string, target stage: construction stage name) | `CSTAGE` | String | Blank | Optional |
| (5) | Material age (days) | `AGE` | Number | 0 | Optional |
| (6) | Notional size of member (h) | `PARTINFO_H` | Number | AUTO | Optional |
| (7) | Volume-to-surface ratio (v/s) | `PARTINFO_VS` | Number | 0 | Optional |
| (8) | Module of exposed surface (M) | `PARTINFO_M` | Number | 0 | Optional |
| (9) | Stiffness scale factor for cross-sectional area | `AREA` | Number | 1 | Optional |
| (10) | Stiffness scale factor for effective shear area (y-axis) | `ASY` | Number | 1 | Optional |
| (11) | Stiffness scale factor for effective shear area (z-axis) | `ASZ` | Number | 1 | Optional |
| (12) | Stiffness scale factor for torsional resistance | `IXX` | Number | 1 | Optional |
| (13) | Stiffness scale factor for moment of inertia (y-axis) | `IYY` | Number | 1 | Optional |
| (14) | Stiffness scale factor for moment of inertia (z-axis) | `IZZ` | Number | 1 | Optional |
| (15) | Stiffness scale factor for self-weight | `WAREA` | Number | 1 | Optional |
| (16) | Stiffness scale factor for warping constant | `IW` | Number | 1 | Optional |
| 6 | Option to calculate notional size (h) automatically | `OPT_UPDATE_ALL_H` | Boolean | - | Optional |

> ⚠️ **Checked 2026-08-25:** `WAREA` (self-weight scale factor) is missing altogether from the source Specifications table, where item (14) `IZZ` is followed directly by (15) `IW`, but it is stated between `IZZ` and `IW` in the JSON Schema and the Request Example (`"WAREA": 1` in each part of example 2-3 below) — this is an omission in the source table itself, and since examples take precedence over the table (CLAUDE.md principle) it was added (article id `35987625234201`). `OPT_UPDATE_ALL_H` is also absent from both the source table and the examples and exists only in the JSON Schema — noted here as a schema-only field not confirmed by any example.

Each part in `vPARTINFO` also has the fields below, which exist only in the JSON Schema and appear nowhere in the source table or examples. Their purpose (presumed: the distances to the neutral axis are calculated results in GET responses, and the 3 `STIFF_USER*` fields are user-defined stiffness inputs when `TYPE="USER"`) is inferred from field names and descriptions; the official documentation gives no explanation, so this is not confirmed.

| Description | Key | Value Type | Remarks |
| --- | --- | --- | --- |
| Distance to the Y-axis neutral axis | `CY` | Number | (Presumed) value returned when querying results |
| Distance to the Z-axis neutral axis | `CZ` | Number | (Presumed) value returned when querying results |
| Distance to the Y-axis neutral axis – I-end (tapered) | `CYI` | Number | (Presumed) value returned when querying results |
| Distance to the Z-axis neutral axis – I-end (tapered) | `CZI` | Number | (Presumed) value returned when querying results |
| Distance to the Y-axis neutral axis – J-end (tapered) | `CYJ` | Number | (Presumed) value returned when querying results |
| Distance to the Z-axis neutral axis – J-end (tapered) | `CZJ` | Number | (Presumed) value returned when querying results |
| User-defined stiffness (general) | `STIFF_USER` | Object | (Presumed) used when `TYPE="USER"` |
| User-defined stiffness – I-end (tapered) | `STIFF_USER_TAPERED_I` | Object | (Presumed) used when `TYPE="USER"`+tapered |
| User-defined stiffness – J-end (tapered) | `STIFF_USER_TAPERED_J` | Object | (Presumed) used when `TYPE="USER"`+tapered |

All 3 of `STIFF_USER`/`STIFF_USER_TAPERED_I`/`STIFF_USER_TAPERED_J` have the same sub-structure (`AREA`/`ASY`/`ASZ`/`IXX`/`IYY`/`IZZ`/`CYP`/`CYM`/`CZP`/`CZM`/`QYB`/`QZB`/`X1`–`X4`/`Y1`–`Y4`/`IW`, all Number, with descriptions given in the schema only as "Partial stiffness").

### 2-3. Request Body examples

```json
{
  "Assign": {
    "1": {
      "SEC": 1,
      "ASTAGE": "CS01",
      "TYPE": "GENERAL",
      "bTAP": false,
      "vPARTINFO": [
        {
          "PART": 1,
          "MTYPE": "ELEM",
          "MAT": "",
          "CSTAGE": "",
          "AGE": 2,
          "PARTINFO_H": 1.5,
          "PARTINFO_VS": 1.5,
          "PARTINFO_M": 1.5,
          "AREA": 1,
          "ASY": 1,
          "ASZ": 1,
          "IXX": 1,
          "IYY": 1,
          "IZZ": 1,
          "WAREA": 1,
          "IW": 1
        },
        {
          "PART": 2,
          "MTYPE": "MATL",
          "MAT": "3",
          "CSTAGE": "CS02",
          "AGE": 5,
          "PARTINFO_H": 0.245,
          "PARTINFO_VS": 0,
          "PARTINFO_M": 0,
          "AREA": 1,
          "ASY": 1,
          "ASZ": 1,
          "IXX": 1,
          "IYY": 1,
          "IZZ": 1,
          "WAREA": 1,
          "IW": 1
        }
      ]
    }
  }
}
```

### 2-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 합성 단면 생성 ──────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "SEC": 1,
            "ASTAGE": "CS01",
            "TYPE": "GENERAL",
            "bTAP": False,
            "vPARTINFO": [
                {
                    "PART": 1,
                    "MTYPE": "ELEM",     # 요소 재료 사용
                    "MAT": "",
                    "CSTAGE": "",        # 활성 단계
                    "AGE": 3,
                    "PARTINFO_H": 1.2,
                    "PARTINFO_VS": 1.0,
                    "PARTINFO_M": 0.0,
                    "AREA": 1, "ASY": 1, "ASZ": 1,
                    "IXX": 1, "IYY": 1, "IZZ": 1,
                    "WAREA": 1, "IW": 1
                },
                {
                    "PART": 2,
                    "MTYPE": "MATL",     # 특정 재료 사용
                    "MAT": "2",          # 재료 번호 2번
                    "CSTAGE": "CS02",    # CS02 단계에서 합성
                    "AGE": 7,
                    "PARTINFO_H": 0.3,
                    "PARTINFO_VS": 0.0,
                    "PARTINFO_M": 0.0,
                    "AREA": 1, "ASY": 1, "ASZ": 1,
                    "IXX": 1, "IYY": 1, "IZZ": 1,
                    "WAREA": 1, "IW": 1
                }
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/CSCS", json=payload, headers=HEADERS)
print("CSCS POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CSCS", headers=HEADERS)
print("CSCS GET:", resp.status_code)
```

<!-- om-fields:35987625234201 -->
**Additional fields from the OM source — Composite Section for Construction Stage ([35987625234201](https://support.midasuser.com/hc/en-us/articles/35987625234201))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `X2`, `X3`, `Y2`, `Y3`

<!-- /om-fields -->


---

## 3. /db/TMLD – Time Loads for Construction Stage<a id="db-tmld"></a>

Defines time loads in construction stages. A load group and application day are assigned to a specific construction stage (ID).

### 3-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/TMLD` | Get all |
| `GET` | `{base_url}/db/TMLD/{id}` | Get by ID |
| `POST` | `{base_url}/db/TMLD` | Create |
| `PUT` | `{base_url}/db/TMLD` | Modify all |
| `PUT` | `{base_url}/db/TMLD/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/TMLD` | Delete all |
| `DELETE` | `{base_url}/db/TMLD/{id}` | Delete by ID |

### 3-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Construction stage time load list | `ITEMS` | Array[Object] | - | Required |
| (1) | Sequence number | `ID` | Integer | 0 | Optional |
| (2) | Load group name | `GROUP_NAME` | String | Blank | Optional |
| (3) | Time load (days) | `DAY` | Number | - | Required |

> **Caution**: The key (ID) of Assign is the construction stage number. The time load is applied to that construction stage.

### 3-3. Request Body example

```json
{
  "Assign": {
    "10": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "DL_BC_2", "DAY": 35}
      ]
    },
    "11": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "DL_BC_2", "DAY": 25}
      ]
    }
  }
}
```

### 3-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 시간 하중 생성 ──────────────────────────────────────────────────
# Assign 키는 시공단계 번호 (STAG의 ID)
payload = {
    "Assign": {
        "1": {    # 시공단계 1번에 적용
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SDL", "DAY": 30}
            ]
        },
        "2": {    # 시공단계 2번에 적용
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SDL",  "DAY": 45},
                {"ID": 2, "GROUP_NAME": "LIVE", "DAY": 60}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/TMLD", json=payload, headers=HEADERS)
print("TMLD POST:", resp.status_code)

# ── 특정 시공단계 시간 하중 조회 ─────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/TMLD/1", headers=HEADERS)
print("TMLD GET/1:", resp.json())
```

---

## 4. /db/STBK – Set-Back Loads for Nonlinear Construction Stage<a id="db-stbk"></a>

Defines Set-Back loads (based on nodal displacements) for nonlinear construction stage analysis.

### 4-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/STBK` | Get all |
| `GET` | `{base_url}/db/STBK/{id}` | Get by ID |
| `POST` | `{base_url}/db/STBK` | Create |
| `PUT` | `{base_url}/db/STBK` | Modify all |
| `PUT` | `{base_url}/db/STBK/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/STBK` | Delete all |
| `DELETE` | `{base_url}/db/STBK/{id}` | Delete by ID |

### 4-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Node 1 | `NODE1` | Integer | - | Required |
| 2 | Node 2 | `NODE2` | Integer | - | Required |
| 3 | X-direction displacement | `DX` | Number | 0 | Optional |
| 4 | Y-direction displacement | `DY` | Number | 0 | Optional |
| 5 | Z-direction displacement | `DZ` | Number | 0 | Optional |
| 6 | Load case name | `LCNAME` | String | - | Required |
| 7 | Load group name | `GROUP_NAME` | String | Blank | Optional |

### 4-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "NODE1": 39,
      "NODE2": 22,
      "DX": 0.1,
      "DY": 0.2,
      "DZ": 0.3,
      "LCNAME": "LiveLoad",
      "GROUP_NAME": ""
    },
    "2": {
      "NODE1": 28,
      "NODE2": 21,
      "DX": 0.6,
      "DY": 0.1,
      "DZ": 0.1,
      "LCNAME": "DeadLoad",
      "GROUP_NAME": ""
    }
  }
}
```

### 4-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── Set-Back 하중 생성 ───────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NODE1": 10,
            "NODE2": 20,
            "DX": 0.0,
            "DY": 0.005,   # Y 방향 5mm 변위
            "DZ": 0.0,
            "LCNAME": "DL",
            "GROUP_NAME": "LG_CS01"
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/STBK", json=payload, headers=HEADERS)
print("STBK POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/STBK", headers=HEADERS)
print("STBK GET:", resp.status_code)
```

---

## 5. /db/CMCS – Camber for Construction Stage<a id="db-cmcs"></a>

Defines nodal camber (initial deformation) per construction stage.

### 5-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/CMCS` | Get all |
| `GET` | `{base_url}/db/CMCS/{id}` | Get by ID |
| `POST` | `{base_url}/db/CMCS` | Create |
| `PUT` | `{base_url}/db/CMCS` | Modify all |
| `PUT` | `{base_url}/db/CMCS/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/CMCS` | Delete all |
| `DELETE` | `{base_url}/db/CMCS/{id}` | Delete by ID |

### 5-2. Parameters

> The key (ID) of Assign is the node number.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Deformation camber | `DEFORM` | Number | - | Required |
| 2 | User-defined camber | `USER` | Number | - | Required |

### 5-3. Request Body example

```json
{
  "Assign": {
    "23": {"DEFORM": 0.0,  "USER": 0.00 },
    "25": {"DEFORM": 0.1,  "USER": 0.17 },
    "27": {"DEFORM": 0.0,  "USER": 0.28 },
    "28": {"DEFORM": 0.0,  "USER": 0.34 },
    "29": {"DEFORM": 0.0,  "USER": 0.39 },
    "31": {"DEFORM": 0.0,  "USER": 0.46 },
    "33": {"DEFORM": 0.0,  "USER": 0.49 }
  }
}
```

### 5-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 절점 캠버 생성 ───────────────────────────────────────────────────────────
# Assign 키는 절점 번호
camber_data = {}
node_cambers = {
    25: (0.10, 0.17),
    27: (0.00, 0.28),
    29: (0.00, 0.39),
    31: (0.00, 0.46),
    33: (0.00, 0.49),
}
for node_id, (deform, user) in node_cambers.items():
    camber_data[str(node_id)] = {"DEFORM": deform, "USER": user}

payload = {"Assign": camber_data}

resp = requests.post(f"{BASE_URL}/db/CMCS", json=payload, headers=HEADERS)
print("CMCS POST:", resp.status_code)

# ── 특정 절점 캠버 조회 ──────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CMCS/25", headers=HEADERS)
print("CMCS GET/25:", resp.json())
```

---

## 6. /db/CRPC – Creep Coefficient for Construction Stage<a id="db-crpc"></a>

Defines creep coefficients per construction stage.

### 6-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/CRPC` | Get all |
| `GET` | `{base_url}/db/CRPC/{id}` | Get by ID |
| `POST` | `{base_url}/db/CRPC` | Create |
| `PUT` | `{base_url}/db/CRPC` | Modify all |
| `PUT` | `{base_url}/db/CRPC/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/CRPC` | Delete all |
| `DELETE` | `{base_url}/db/CRPC/{id}` | Delete by ID |

### 6-2. Parameters

> The key (ID) of Assign is the construction stage number.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Creep coefficient list | `ITEMS` | Array[Object] | - | Required |
| (1) | Sequence number | `ID` | Integer | 0 | Optional |
| (2) | Load group name | `GROUP_NAME` | String | Blank | Optional |
| (3) | Creep coefficient | `CREEP` | Number | - | Required |

### 6-3. Request Body example

```json
{
  "Assign": {
    "25": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "2ndDeadLoad", "CREEP": 1.2}
      ]
    },
    "26": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "Selfweight", "CREEP": 1.5}
      ]
    }
  }
}
```

### 6-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 크리프 계수 생성 ────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SW",  "CREEP": 1.5},
                {"ID": 2, "GROUP_NAME": "SDL", "CREEP": 1.2}
            ]
        },
        "2": {    # 시공단계 2번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SW",  "CREEP": 2.0}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/CRPC", json=payload, headers=HEADERS)
print("CRPC POST:", resp.status_code)
```

---

## 7. /db/ETFC – Ambient Temperature Functions<a id="db-etfc"></a>

Defines ambient temperature functions used in heat of hydration analysis.

### 7-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/ETFC` | Get all |
| `GET` | `{base_url}/db/ETFC/{id}` | Get by ID |
| `POST` | `{base_url}/db/ETFC` | Create |
| `PUT` | `{base_url}/db/ETFC` | Modify all |
| `PUT` | `{base_url}/db/ETFC/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/ETFC` | Delete all |
| `DELETE` | `{base_url}/db/ETFC/{id}` | Delete by ID |

### 7-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Function name | `NAME` | String | - | Required |
| 2 | Function type (`"CONST"` / `"SINE"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant type (TYPE="CONST") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Temperature | `TEMP` | Number | 0 | Optional |

**Sine Function type (TYPE="SINE") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Maximum temperature (T) | `MAX_TEMP` | Number | 0 | Optional |
| Mean temperature (To) | `MEAN_TEMP` | Number | 0 | Optional |
| Time lag (to) | `DELAY_TIME` | Number | 0 | Optional |

**User type (TYPE="USER") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Scale factor | `SCALE_FACTOR` | Number | - | Required |
| Function data list | `ITEM` | Array[Object] | - | Required |
| - Time | `TIME` | Number | - | Required |
| - Temperature | `VALUE` | Number | - | Required |

### 7-3. Request Body examples

```json
{
  "Assign": {
    "1": {
      "NAME": "AmbientTemp_Const",
      "TYPE": "CONST",
      "TEMP": 30
    },
    "2": {
      "NAME": "AmbientTemp_User",
      "TYPE": "USER",
      "SCALE_FACTOR": 1,
      "ITEM": [
        {"TIME": 0, "VALUE": 20},
        {"TIME": 1, "VALUE": 30},
        {"TIME": 2, "VALUE": 40}
      ]
    },
    "3": {
      "NAME": "AmbientTemp_Sine",
      "TYPE": "SINE",
      "MAX_TEMP": 20,
      "MEAN_TEMP": 0,
      "DELAY_TIME": 1
    }
  }
}
```

### 7-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 외기 온도 함수 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "AT_Summer",
            "TYPE": "SINE",
            "MAX_TEMP": 35.0,    # 최대 온도 35°C
            "MEAN_TEMP": 20.0,   # 평균 온도 20°C
            "DELAY_TIME": 6.0    # 지연 시간 6시간
        },
        "2": {
            "NAME": "AT_Winter",
            "TYPE": "CONST",
            "TEMP": 5.0          # 일정 온도 5°C
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/ETFC", json=payload, headers=HEADERS)
print("ETFC POST:", resp.status_code)
```

---

## 8. /db/CCFC – Convection Coefficient Functions<a id="db-ccfc"></a>

Defines convection coefficient functions used in heat of hydration analysis.

### 8-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/CCFC` | Get all |
| `GET` | `{base_url}/db/CCFC/{id}` | Get by ID |
| `POST` | `{base_url}/db/CCFC` | Create |
| `PUT` | `{base_url}/db/CCFC` | Modify all |
| `PUT` | `{base_url}/db/CCFC/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/CCFC` | Delete all |
| `DELETE` | `{base_url}/db/CCFC/{id}` | Delete by ID |

### 8-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Function name | `NAME` | String | - | Required |
| 2 | Function type (`"CONST"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant type (TYPE="CONST") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Convection coefficient | `COEF` | Number | - | Required |

**User type (TYPE="USER") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Scale factor | `SCALE_FACTOR` | Number | - | Required |
| Function data list | `ITEM` | Array[Object] | - | Required |
| - Time | `TIME` | Number | - | Required |
| - Convection coefficient | `VALUE` | Number | - | Required |

### 8-3. Request Body examples

```json
{
  "Assign": {
    "1": {
      "NAME": "CC_Const",
      "TYPE": "CONST",
      "COEF": 15
    },
    "2": {
      "NAME": "CC_User",
      "TYPE": "USER",
      "SCALE_FACTOR": 1.2,
      "ITEM": [
        {"TIME": 0, "VALUE": 25},
        {"TIME": 1, "VALUE": 35}
      ]
    }
  }
}
```

### 8-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 대류 계수 함수 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "CC_Standard",
            "TYPE": "CONST",
            "COEF": 12.0    # 대류 계수 12 W/(m²·K)
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/CCFC", json=payload, headers=HEADERS)
print("CCFC POST:", resp.status_code)
```

---

## 9. /db/HECB – Element Convection Boundary<a id="db-hecb"></a>

Defines element convection boundary conditions in heat of hydration analysis.

### 9-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/HECB` | Get all |
| `GET` | `{base_url}/db/HECB/{id}` | Get by ID |
| `POST` | `{base_url}/db/HECB` | Create |
| `PUT` | `{base_url}/db/HECB` | Modify all |
| `PUT` | `{base_url}/db/HECB/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/HECB` | Delete all |
| `DELETE` | `{base_url}/db/HECB/{id}` | Delete by ID |

### 9-2. Parameters

> The key (ID) of Assign is the construction stage number.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Element convection boundary list | `ITEMS` | Array[Object] | - | Required |
| (1) | Sequence number | `ID` | Integer | 0 | Optional |
| (2) | Boundary group name | `GROUP_NAME` | String | Blank | Optional |
| (3) | Face number (Face#1 – Face#6) | `FACE_NO` | Integer | - | Required |
| (4) | Convection coefficient function name | `CCFC_NAME` | String | - | Required |
| (5) | Ambient temperature function name | `ETFC_NAME` | String | - | Required |

### 9-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "GROUP_NAME": "",
          "FACE_NO": 1,
          "CCFC_NAME": "CC_Standard",
          "ETFC_NAME": "AT_Summer"
        },
        {
          "ID": 2,
          "GROUP_NAME": "",
          "FACE_NO": 2,
          "CCFC_NAME": "CC_Standard",
          "ETFC_NAME": "AT_Summer"
        }
      ]
    }
  }
}
```

### 9-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 요소 대류 경계 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {
                    "ID": 1,
                    "GROUP_NAME": "BG_SURF",
                    "FACE_NO": 1,              # 상면 (Face #1)
                    "CCFC_NAME": "CC_Standard",
                    "ETFC_NAME": "AT_Summer"
                },
                {
                    "ID": 2,
                    "GROUP_NAME": "BG_SIDE",
                    "FACE_NO": 2,              # 측면 (Face #2)
                    "CCFC_NAME": "CC_Standard",
                    "ETFC_NAME": "AT_Summer"
                }
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HECB", json=payload, headers=HEADERS)
print("HECB POST:", resp.status_code)
```

---

## 10. /db/HSPT – Prescribed Temperature<a id="db-hspt"></a>

Defines prescribed temperatures at nodes in heat of hydration analysis.

### 10-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/HSPT` | Get all |
| `GET` | `{base_url}/db/HSPT/{id}` | Get by ID |
| `POST` | `{base_url}/db/HSPT` | Create |
| `PUT` | `{base_url}/db/HSPT` | Modify all |
| `PUT` | `{base_url}/db/HSPT/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/HSPT` | Delete all |
| `DELETE` | `{base_url}/db/HSPT/{id}` | Delete by ID |

### 10-2. Parameters

> The key (ID) of Assign is the construction stage number.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Prescribed temperature list | `ITEMS` | Array[Object] | - | Required |
| (1) | Sequence number | `ID` | Integer | 0 | Optional |
| (2) | Boundary group name | `GROUP_NAME` | String | Blank | Optional |
| (3) | Temperature | `TEMPER` | Number | - | Required |

### 10-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "", "TEMPER": 25}
      ]
    },
    "2": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "", "TEMPER": 25}
      ]
    },
    "3": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "", "TEMPER": 20}
      ]
    }
  }
}
```

### 10-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 지정 온도 생성 ───────────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "BG_BASE", "TEMPER": 15.0}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HSPT", json=payload, headers=HEADERS)
print("HSPT POST:", resp.status_code)
```

---

## 11. /db/HSFC – Heat Source Functions<a id="db-hsfc"></a>

Defines heat source functions used in heat of hydration analysis. Constant, Code (function) and User types are supported.

### 11-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/HSFC` | Get all |
| `GET` | `{base_url}/db/HSFC/{id}` | Get by ID |
| `POST` | `{base_url}/db/HSFC` | Create |
| `PUT` | `{base_url}/db/HSFC` | Modify all |
| `PUT` | `{base_url}/db/HSFC/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/HSFC` | Delete all |
| `DELETE` | `{base_url}/db/HSFC/{id}` | Delete by ID |

### 11-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Function name | `NAME` | String | - | Required |
| 2 | Function type (`"CONST"` / `"FUNC"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant type (TYPE="CONST") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Heat source temperature | `TEMP_CONST` | Number | 0 | Optional |

**Code type (TYPE="FUNC") – additional parameters without concrete data**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Use concrete data (`false`) | `OPT_USE_CONC_DATA` | Boolean | false | Optional |
| Maximum adiabatic temperature rise (K) | `K` | Number | 0 | Optional |
| Reaction rate coefficient (a) | `ALPHA` | Number | 0 | Optional |

**Code type (TYPE="FUNC") – additional parameters with concrete data**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Use concrete data (`true`) | `OPT_USE_CONC_DATA` | Boolean | false | Optional |
| Cement type (0=normal, 1=moderate heat, 2=high early strength, 3=blast furnace slag, 4=fly ash) | `CEMENT_TYPE` | Integer | 0 | Optional |
| Temperature (0=10°C, 1=20°C, 2=30°C) | `TEMP_FUNC` | Integer | 0 | Optional |
| Cement content | `CEMENT_CONT` | Number | 0 | Optional |

**User type (TYPE="USER") additional parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Data type (false=heat source, true=temperature) | `IS_ADIABATIC_TEMP` | Boolean | true | Optional |
| Scale factor | `SCALE_FACTOR` | Number | - | Required |
| Function data list | `ITEM` | Array[Object] | - | Required |
| - Time | `TIME` | Number | - | Required |
| - Value (temperature or heat source) | `VALUE` | Number | - | Required |

### 11-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "NAME": "HS_User",
      "TYPE": "USER",
      "IS_ADIABATIC_TEMP": false,
      "SCALE_FACTOR": 1,
      "ITEM": [
        {"TIME": 0, "VALUE": 0},
        {"TIME": 1, "VALUE": 5},
        {"TIME": 2, "VALUE": 10}
      ]
    },
    "2": {
      "NAME": "HS_Const",
      "TYPE": "CONST",
      "TEMP_CONST": 10
    },
    "3": {
      "NAME": "HS_Code_NoConc",
      "TYPE": "FUNC",
      "OPT_USE_CONC_DATA": false,
      "K": 20,
      "ALPHA": 0
    },
    "4": {
      "NAME": "HS_Code_Conc",
      "TYPE": "FUNC",
      "OPT_USE_CONC_DATA": true,
      "CEMENT_TYPE": 0,
      "TEMP_FUNC": 1,
      "CEMENT_CONT": 2400
    }
  }
}
```

### 11-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 열원 함수 생성 (3가지 타입) ──────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "HSF_Adiabatic",
            "TYPE": "FUNC",
            "OPT_USE_CONC_DATA": True,
            "CEMENT_TYPE": 0,   # 보통 포틀랜드 시멘트
            "TEMP_FUNC": 1,     # 20°C
            "CEMENT_CONT": 300  # 시멘트 함유량 300 kg/m³
        },
        "2": {
            "NAME": "HSF_UserDefined",
            "TYPE": "USER",
            "IS_ADIABATIC_TEMP": True,   # 단열 온도 데이터
            "SCALE_FACTOR": 1.0,
            "ITEM": [
                {"TIME": 0,  "VALUE":  0.0},
                {"TIME": 1,  "VALUE":  8.5},
                {"TIME": 3,  "VALUE": 18.2},
                {"TIME": 7,  "VALUE": 25.6},
                {"TIME": 14, "VALUE": 30.1},
                {"TIME": 28, "VALUE": 33.5}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HSFC", json=payload, headers=HEADERS)
print("HSFC POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/HSFC", headers=HEADERS)
print("HSFC GET:", resp.status_code)
```

---

## 12. /db/HAHS – Assign Heat Source<a id="db-hahs"></a>

Assigns heat source functions to elements.

### 12-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/HAHS` | Get all |
| `GET` | `{base_url}/db/HAHS/{id}` | Get by ID |
| `POST` | `{base_url}/db/HAHS` | Create |
| `PUT` | `{base_url}/db/HAHS` | Modify all |
| `PUT` | `{base_url}/db/HAHS/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/HAHS` | Delete all |
| `DELETE` | `{base_url}/db/HAHS/{id}` | Delete by ID |

### 12-2. Parameters

> The key (ID) of Assign is the element number.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Heat source function name | `FUNC_NAME` | String | - | Required |

### 12-3. Request Body example

```json
{
  "Assign": {
    "358": {"FUNC_NAME": "HSF_Adiabatic"},
    "359": {"FUNC_NAME": "HSF_Adiabatic"},
    "360": {"FUNC_NAME": "HSF_UserDefined"}
  }
}
```

### 12-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 요소에 열원 함수 지정 ────────────────────────────────────────────────────
# Assign 키는 요소 번호
elem_ids = list(range(100, 150))  # 요소 100 ~ 149번
payload = {
    "Assign": {
        str(eid): {"FUNC_NAME": "HSF_Adiabatic"}
        for eid in elem_ids
    }
}

resp = requests.post(f"{BASE_URL}/db/HAHS", json=payload, headers=HEADERS)
print("HAHS POST:", resp.status_code)

# ── 특정 요소 조회 ───────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/HAHS/100", headers=HEADERS)
print("HAHS GET/100:", resp.json())
```

---

## 13. /db/HPCE – Pipe Cooling<a id="db-hpce"></a>

Defines pipe cooling systems in heat of hydration analysis.

### 13-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/HPCE` | Get all |
| `GET` | `{base_url}/db/HPCE/{id}` | Get by ID |
| `POST` | `{base_url}/db/HPCE` | Create |
| `PUT` | `{base_url}/db/HPCE` | Modify all |
| `PUT` | `{base_url}/db/HPCE/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/HPCE` | Delete all |
| `DELETE` | `{base_url}/db/HPCE/{id}` | Delete by ID |

### 13-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Pipe cooling name | `NAME` | String | - | Required |
| 2 | Pipe diameter | `DIAMETER` | Number | 0 | Optional |
| 3 | Convection coefficient | `COEF` | Number | 0 | Optional |
| 4 | Specific heat | `HEAT` | Number | 0 | Optional |
| 5 | Unit weight density | `DENSITY` | Number | 0 | Optional |
| 6 | Inlet temperature | `TEMPER` | Number | 0 | Optional |
| 7 | Flow rate | `FLOW_RATE` | Number | 0 | Optional |
| 8 | Inflow start time | `START_TIME` | Integer | 0 | Optional |
| 9 | Inflow end time | `END_TIME` | Integer | 0 | Optional |
| 10 | Node list | `ITEMS` | Array[Integer] | - | Required |

### 13-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "NAME": "PC_Row1",
      "DIAMETER": 0.025,
      "COEF": 850,
      "HEAT": 4200,
      "DENSITY": 1000,
      "TEMPER": 15,
      "FLOW_RATE": 20,
      "START_TIME": 0,
      "END_TIME": 168,
      "ITEMS": [1, 2, 3, 4, 5, 6]
    }
  }
}
```

### 13-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 파이프 쿨링 생성 ─────────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "PC_Layer1",
            "DIAMETER": 0.025,    # 파이프 직경 25mm
            "COEF": 850,          # 대류 계수 850 W/(m²·K)
            "HEAT": 4200,         # 비열 4200 J/(kg·K) (물)
            "DENSITY": 1000,      # 밀도 1000 kg/m³ (물)
            "TEMPER": 15.0,       # 유입 온도 15°C
            "FLOW_RATE": 15.0,    # 유량 15 L/min
            "START_TIME": 0,      # 유입 시작 0시간
            "END_TIME": 168,      # 유입 종료 7일(168시간)
            "ITEMS": [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HPCE", json=payload, headers=HEADERS)
print("HPCE POST:", resp.status_code)
```

---

## 14. /db/HSTG – Define Construction Stage for Hydration<a id="db-hstg"></a>

Defines construction stages dedicated to heat of hydration analysis.

### 14-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/HSTG` | Get all |
| `GET` | `{base_url}/db/HSTG/{id}` | Get by ID |
| `POST` | `{base_url}/db/HSTG` | Create |
| `PUT` | `{base_url}/db/HSTG` | Modify all |
| `PUT` | `{base_url}/db/HSTG/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/HSTG` | Delete all |
| `DELETE` | `{base_url}/db/HSTG/{id}` | Delete by ID |

### 14-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Heat of hydration stage name | `NAME` | String | - | Required |
| 2 | Use initial temperature | `bINITAL_TEMP` | Boolean | false | Optional |
| 3 | Initial temperature | `INITIAL_TEMP` | Number | - | Optional |
| 4 | Additional step list | `ADD_STEP` | Array[Number] | - | Required |
| 5 | Activated structure group list | `ACT_ELEM` | Array[String] | - | Required |
| 6 | Activated boundary group list | `ACT_BNGR` | Array[String] | - | Required |
| 7 | Deactivated boundary group list | `DACT_BNGR` | Array[String] | - | Required |
| 8 | Activated load group list | `ACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | Load case name | `LOAD_NAME` | String | - | Optional |
| (2) | Activation day | `DAY` | String | - | Optional |
| 9 | Deactivated load group list | `DACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | Load case name | `LOAD_NAME` | String | - | Optional |
| (2) | Deactivation day | `DAY` | String | - | Optional |

### 14-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "NAME": "HY_CS01",
      "bINITAL_TEMP": true,
      "INITIAL_TEMP": 25,
      "ADD_STEP": [10, 20, 30, 45, 60, 80, 100, 130, 170, 250, 350, 500, 700, 1000],
      "ACT_ELEM": ["GR2", "GR1"],
      "ACT_BNGR": ["BNGR3", "BNGR2", "BNGR1"],
      "DACT_BNGR": ["BNGR4"],
      "ACT_LOAD": [
        {"LOAD_NAME": "LG01", "DAY": "10.000000"}
      ],
      "DACT_LOAD": [
        {"LOAD_NAME": "LG02", "DAY": "80.000000"}
      ]
    }
  }
}
```

### 14-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 수화열 시공단계 생성 ─────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "HY_Pour_01",
            "bINITAL_TEMP": True,
            "INITIAL_TEMP": 20.0,       # 초기 타설 온도 20°C
            "ADD_STEP": [
                1, 3, 7, 14, 28, 60, 90, 180, 365
            ],
            "ACT_ELEM": ["ConcGroup_01"],
            "ACT_BNGR": ["FormWork_01"],
            "DACT_BNGR": [],
            "ACT_LOAD": [
                {"LOAD_NAME": "HeatSrc_01", "DAY": "1.000000"}
            ],
            "DACT_LOAD": [
                {"LOAD_NAME": "FormWork_Load", "DAY": "14.000000"}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HSTG", json=payload, headers=HEADERS)
print("HSTG POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/HSTG", headers=HEADERS)
print("HSTG GET:", resp.status_code)
```

---

## 15. /db/SLER – Slab Long-Term Elastic Modulus Ratio for Construction Stage<a id="db-sler"></a>

Defines the long-term modular ratio of slabs per construction stage by Boundary Group. (Newly added officially 2026-11-30)

**Source:** [Slab Long-Term Elastic Modulus Ratio for Construction Stage ↗](https://support.midasuser.com/hc/en-us/articles/64860357625113)

### 15-1. HTTP methods and URL

| Method | URL |
| --- | --- |
| `POST` | `{base_url}/db/SLER` |
| `GET` | `{base_url}/db/SLER` |
| `PUT` | `{base_url}/db/SLER` |
| `DELETE` | `{base_url}/db/SLER` |

### 15-2. Parameters

> The key (ID) of Assign is the composite section number.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is the number of a composite section as a string (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Slab Long-Term Elastic Modulus Ratio(CS) Range: 1 or more items | `"ITEMS"` | array [object] | - | **Required** |
| (1) | └ Boundary Group Name | `"GROUP_NAME"` | string | - | Optional |
| (2) | └ Ratio Range: \> 0 | `"RATIO"` | number | - | **Required** |

### 15-3. Request Body example

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        { "GROUP_NAME": "Slab ERatio_Short_Term", "RATIO": 1 },
        { "GROUP_NAME": "Slab ERatio_Creep_1", "RATIO": 0.35 }
      ]
    }
  }
}
```

**GET Response**

```json
{
  "SLER": {
    "1": {
      "ITEMS": [
        { "GROUP_NAME": "Slab ERatio_Short_Term", "RATIO": 1 },
        { "GROUP_NAME": "Slab ERatio_Creep_1", "RATIO": 0.35 }
      ]
    }
  }
}
```

### 15-4. Python example code

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 합성 단면 1번: 경계 그룹별 슬래브 장기 탄성계수비 ─────────────────────────
payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {"GROUP_NAME": "Slab ERatio_Short_Term", "RATIO": 1},
                {"GROUP_NAME": "Slab ERatio_Creep_1",    "RATIO": 0.35}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/SLER", json=payload, headers=HEADERS)
print("SLER POST:", resp.status_code)
```

---

## End-to-End workflow example<a id="workflow-example"></a>

Typical setup flow for bridge construction stage analysis + heat of hydration analysis.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── STEP 1: 시공단계 정의 (STAG) ────────────────────────────────────────────
stag = {
    "Assign": {
        "1": {
            "NAME": "CS01_Pier",
            "DURATION": 14,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "PIER", "AGE": 14}],
            "ACT_BNGR": [{"BNGR_NAME": "FND", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_PIER", "DAY": "FIRST"}]
        },
        "2": {
            "NAME": "CS02_Girder",
            "DURATION": 28,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "GIRDER", "AGE": 28}],
            "ACT_BNGR": [{"BNGR_NAME": "BRG", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_GIRDER", "DAY": "FIRST"}]
        },
        "3": {
            "NAME": "CS03_SDL",
            "DURATION": 90,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_LOAD": [{"LOAD_NAME": "SDL", "DAY": "FIRST"}]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/STAG", json=stag, headers=HEADERS)
print("STEP 1 - STAG:", r.status_code)

# ── STEP 2: 시공단계별 크리프 계수 (CRPC) ───────────────────────────────────
crpc = {
    "Assign": {
        "2": {    # CS02 단계
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SW_PIER",   "CREEP": 1.5},
                {"ID": 2, "GROUP_NAME": "SW_GIRDER",  "CREEP": 1.2}
            ]
        },
        "3": {    # CS03 단계
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SDL", "CREEP": 2.0}
            ]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/CRPC", json=crpc, headers=HEADERS)
print("STEP 2 - CRPC:", r.status_code)

# ── STEP 3: 수화열 외기 온도 함수 (ETFC) ────────────────────────────────────
etfc = {
    "Assign": {
        "1": {"NAME": "AT_25C", "TYPE": "CONST", "TEMP": 25}
    }
}
r = requests.post(f"{BASE_URL}/db/ETFC", json=etfc, headers=HEADERS)
print("STEP 3 - ETFC:", r.status_code)

# ── STEP 4: 수화열 대류 계수 함수 (CCFC) ────────────────────────────────────
ccfc = {
    "Assign": {
        "1": {"NAME": "CC_12", "TYPE": "CONST", "COEF": 12.0}
    }
}
r = requests.post(f"{BASE_URL}/db/CCFC", json=ccfc, headers=HEADERS)
print("STEP 4 - CCFC:", r.status_code)

# ── STEP 5: 열원 함수 (HSFC) ─────────────────────────────────────────────────
hsfc = {
    "Assign": {
        "1": {
            "NAME": "HS_OPC",
            "TYPE": "FUNC",
            "OPT_USE_CONC_DATA": True,
            "CEMENT_TYPE": 0,    # 보통 포틀랜드
            "TEMP_FUNC": 1,      # 20°C
            "CEMENT_CONT": 320
        }
    }
}
r = requests.post(f"{BASE_URL}/db/HSFC", json=hsfc, headers=HEADERS)
print("STEP 5 - HSFC:", r.status_code)

# ── STEP 6: 요소에 열원 지정 (HAHS) ─────────────────────────────────────────
hahs = {
    "Assign": {
        str(eid): {"FUNC_NAME": "HS_OPC"}
        for eid in range(1, 51)    # 요소 1~50번
    }
}
r = requests.post(f"{BASE_URL}/db/HAHS", json=hahs, headers=HEADERS)
print("STEP 6 - HAHS:", r.status_code)

# ── STEP 7: 요소 대류 경계 (HECB) ───────────────────────────────────────────
hecb = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "", "FACE_NO": 1, "CCFC_NAME": "CC_12", "ETFC_NAME": "AT_25C"},
                {"ID": 2, "GROUP_NAME": "", "FACE_NO": 2, "CCFC_NAME": "CC_12", "ETFC_NAME": "AT_25C"}
            ]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/HECB", json=hecb, headers=HEADERS)
print("STEP 7 - HECB:", r.status_code)

# ── STEP 8: 수화열 시공단계 정의 (HSTG) ─────────────────────────────────────
hstg = {
    "Assign": {
        "1": {
            "NAME": "HY_CS01",
            "bINITAL_TEMP": True,
            "INITIAL_TEMP": 25,
            "ADD_STEP": [1, 3, 7, 14, 28, 60, 90],
            "ACT_ELEM": ["PIER", "GIRDER"],
            "ACT_BNGR": ["FND", "BRG"],
            "DACT_BNGR": [],
            "ACT_LOAD":  [],
            "DACT_LOAD": []
        }
    }
}
r = requests.post(f"{BASE_URL}/db/HSTG", json=hstg, headers=HEADERS)
print("STEP 8 - HSTG:", r.status_code)

print("\n=== 시공단계 / 수화열 설정 완료 ===")
```

---

*Next part: [110_DB_Settlement_Misc_Loads.md](110_DB_Settlement_Misc_Loads.md)*
