# 110. DB – Settlement / Miscellaneous Loads

> **Unofficial reference translation** of [110_DB_Settlement_Misc_Loads.md](../110_DB_Settlement_Misc_Loads.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

Database APIs for Settlement Loads and Miscellaneous Loads.

> **Base URL**
> - Civil NX : `https://moa-engineers.midasit.com:443/civil`
> - Gen NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **Authentication header** : every request must include the `MAPI-Key: <your_api_key>` header.

---

## Contents<a id="contents"></a>

### Settlement Loads (2)

| No. | Endpoint | Description |
|-----|----------|------|
| 1 | [/db/SMPT](#db-smpt) | Settlement Group |
| 2 | [/db/SMLC](#db-smlc) | Settlement Load Cases |

### Miscellaneous Loads (7)

| No. | Endpoint | Description |
|-----|----------|------|
| 3 | [/db/PLCB](#db-plcb) | Pre-composite Section |
| 4 | [/db/LDSQ](#db-ldsq) | Load Sequence for Nonlinear |
| 5 | [/db/WVLD](#db-wvld) | Wave Loads |
| 6 | [/db/IELC](#db-ielc) | Ignore Elements for Load Cases |
| 7 | [/db/IFGS](#db-ifgs) | Large Displacement – Initial Forces for Geometric Stiffness |
| 8 | [/db/EFCT](#db-efct) | Small Displacement – Initial Force Control Data |
| 9 | [/db/INMF](#db-inmf) | Small Displacement – Initial Element Force |

### Grid Model Analysis Loads (1)

| No. | Endpoint | Description |
| --- | --- | --- |
| 10 | [/db/GALD](#db-gald) | Grid Analysis Load ᴶ⁾ (Civil NX JP Version only) |

---

## 1. /db/SMPT — Settlement Group<a id="db-smpt"></a>

Defines support settlement groups. Stores the list of nodes to which settlement displacement is applied and the settlement amount.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/SMPT` | Create settlement group |
| GET | `{base_url}/db/SMPT` | Get all settlement groups |
| GET | `{base_url}/db/SMPT/{id}` | Get a specific settlement group |
| PUT | `{base_url}/db/SMPT/{id}` | Update settlement group |
| DELETE | `{base_url}/db/SMPT/{id}` | Delete settlement group |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Settlement Group Name | `"NAME"` | String | - | Required |
| 2 | Settlement Displacement | `"SETTLE"` | Number | - | Required |
| 3 | Node List | `"ITEMS"` | Array [Integer] | - | Required |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "NAME": "SG1",
      "SETTLE": 25,
      "ITEMS": [100, 101]
    },
    "2": {
      "NAME": "SG2",
      "SETTLE": 15,
      "ITEMS": [102, 103]
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# 침하 그룹 생성
def create_settlement_groups():
    payload = {
        "Assign": {
            "1": {
                "NAME": "SG1",   # 침하 그룹 이름
                "SETTLE": 25,    # 침하량 (mm)
                "ITEMS": [100, 101]  # 적용 노드 목록
            },
            "2": {
                "NAME": "SG2",
                "SETTLE": 15,
                "ITEMS": [102, 103]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/SMPT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Settlement Groups created:", resp.json())

# 전체 침하 그룹 조회
def get_all_settlement_groups():
    resp = requests.get(f"{BASE_URL}/db/SMPT", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()

create_settlement_groups()
```

---

## 2. /db/SMLC — Settlement Load Cases<a id="db-smlc"></a>

Defines Settlement Load Cases. References settlement groups and sets the minimum/maximum number of groups and the scale factor.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/SMLC` | Create settlement load case |
| GET | `{base_url}/db/SMLC` | Get all |
| GET | `{base_url}/db/SMLC/{id}` | Get a specific case |
| PUT | `{base_url}/db/SMLC/{id}` | Modify |
| DELETE | `{base_url}/db/SMLC/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Settlement Load Case No. | `"KEY"` | Integer | - | **Required** |
| 2 | Settlement Load Case Name | `"NAME"` | String | - | Required |
| 3 | Description | `"DESC"` | String | - | Required |
| 4 | Settlement Scale Factor | `"FACTOR"` | Number | - | Required |
| 5 | Settlement - Min. Group Nos. | `"MIN"` | Integer | - | **Required** |
| 6 | Settlement - Max. Group Nos. | `"MAX"` | Integer | - | **Required** |
| 7 | Selected Settlement Group Name | `"ST_GROUPS"` | Array [String] | - | **Required** |

> **Note**: `MIN` / `MAX` are the minimum/maximum number of settlement groups included in the load case.

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "NAME": "SMLC1",
      "DESC": "",
      "FACTOR": 1.2,
      "MIN": 1,
      "MAX": 1,
      "ST_GROUPS": ["SG1", "SG2"]
    },
    "2": {
      "NAME": "SMLC2",
      "DESC": "",
      "FACTOR": 1.0,
      "MIN": 1,
      "MAX": 1,
      "ST_GROUPS": ["SG1", "SG2"]
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# 침하 하중 케이스 생성
def create_settlement_load_cases():
    payload = {
        "Assign": {
            "1": {
                "NAME": "SMLC1",
                "DESC": "Settlement Load Case 1",
                "FACTOR": 1.2,      # 스케일 팩터
                "MIN": 1,           # 최소 그룹 수
                "MAX": 1,           # 최대 그룹 수
                "ST_GROUPS": ["SG1", "SG2"]  # 참조 침하 그룹 목록
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/SMLC", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Settlement Load Cases created:", resp.json())

create_settlement_load_cases()
```

---

## 3. /db/PLCB — Pre-composite Section<a id="db-plcb"></a>

Specifies the list of static load cases applied at the pre-composite stage. In composite structure analysis, sets the load cases carried by the girders alone before the slab is cast.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/PLCB` | Set pre-composite load cases |
| GET | `{base_url}/db/PLCB` | Get all |
| GET | `{base_url}/db/PLCB/{id}` | Get a specific item |
| PUT | `{base_url}/db/PLCB/{id}` | Modify |
| DELETE | `{base_url}/db/PLCB/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Static Load Case Name | `"LCNAME_ITEM"` | Array [String] | - | **Required** |

> **Note**: Assign Key `"1"` is the only record; the whole system has a single pre-composite list.

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "LCNAME_ITEM": ["DL(BC)1", "DL(BC)3"]
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# Pre-composite 하중 케이스 설정
def set_precomposite_load_cases():
    payload = {
        "Assign": {
            "1": {
                # 합성 이전 단계 정적 하중 케이스 목록
                "LCNAME_ITEM": ["DL(BC)1", "DL(BC)3"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/PLCB", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Pre-composite Load Cases set:", resp.json())

# 수정 (PUT)
def update_precomposite_load_cases():
    payload = {
        "LCNAME_ITEM": ["DL(BC)1", "DL(BC)2", "DL(BC)3"]
    }
    resp = requests.put(f"{BASE_URL}/db/PLCB/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Updated:", resp.json())

set_precomposite_load_cases()
```

---

## 4. /db/LDSQ — Load Sequence for Nonlinear<a id="db-ldsq"></a>

Defines the Load Sequence applied in nonlinear analysis. Controls the order in which loads are applied in nonlinear analysis.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/LDSQ` | Create nonlinear load sequence |
| GET | `{base_url}/db/LDSQ` | Get all |
| GET | `{base_url}/db/LDSQ/{id}` | Get a specific item |
| PUT | `{base_url}/db/LDSQ/{id}` | Modify |
| DELETE | `{base_url}/db/LDSQ/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Load Case Name | `"LCNAME_ITEM"` | Array [String] | - | **Required** |

> **Note**: The Assign Key is the load sequence set number. The order of the `LCNAME_ITEM` array is the load application order in nonlinear analysis.

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "LCNAME_ITEM": ["DL(BC)4", "DL(AC)"]
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# 비선형 하중 순서 생성
def create_load_sequence():
    payload = {
        "Assign": {
            "1": {
                # 비선형 해석 하중 적용 순서 (배열 순서대로 적용)
                "LCNAME_ITEM": ["DL(BC)4", "DL(AC)"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/LDSQ", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Load Sequence created:", resp.json())

create_load_sequence()
```

---

## 5. /db/WVLD — Wave Loads<a id="db-wvld"></a>

Defines Wave Loads applied to offshore structures. Based on the Morison equation, includes drag/inertia coefficients, wave characteristics, current profile, marine growth, etc.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/WVLD` | Create wave load |
| GET | `{base_url}/db/WVLD` | Get all |
| GET | `{base_url}/db/WVLD/{id}` | Get a specific wave load |
| PUT | `{base_url}/db/WVLD/{id}` | Modify |
| DELETE | `{base_url}/db/WVLD/{id}` | Delete |

### Parameters — Basic Settings

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Wave Load Name | `"NAME"` | String | - | Required |
| 2 | Description | `"DESC"` | String | Blank | Optional |
| 3 | Use Static Load Generation | `"bSTLD"` | Boolean | - | - |
| 4 | Use Time History Load Generation | `"bTHIS"` | Boolean | - | - |
| 5 | Time History Load Case Name | `"NAME_THIS"` | String | - | - |
| 6 | Vertical Coordinate · Global Y: "GLOBAL_Y" · Global Z: "GLOBAL_Z" | `"VERT_COORD"` | String | - | - |
| 7 | Water Weight Density | `"DENSITY"` | Number | - | - |
| 8 | Water Depth | `"DEPTH"` | Number | - | - |
| 9 | Use Self Weight | `"bSELFW"` | Boolean | - | - |
| 10 | Use Buoyancy Load | `"bBUOYANT"` | Boolean | - | - |

> ⚠️ **Checked 2026-08-25:** The official Specifications table lists only 2 options for `VERT_COORD`, `"GLOBAL_Y"`/`"GLOBAL_Z"`, as bullets (no enum list in the JSON Schema or examples either), and `"GLOBAL_X"` has no basis anywhere in the source. Since 2026-12-12 the table description lists only those two values, as in the source (article id `35988728179097`).

### Parameters — COEF Object (Drag/Inertia Coefficients)

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|------------|----------|
| 1 | Type (`"CONST"`(Constant) / ⚠️unverified (Linear Interpolation, literal value not published in the source)) | `"TYPE"` | String | - |
| 2 | Coefficients – Slender Element Array | `"COEF_S"` | Array [Object] | - |
| 3 | Coefficients – Rigid Element Array | `"COEF_R"` | Array [Object] | - |
| 4 | Override Coefficients with Structure Group | `"bOVER"` | Boolean | - |
| 5 | Override Slender Element Array | `"OVER_S"` | Array [Object] | - |
| 6 | Override Rigid Element Array | `"OVER_R"` | Array [Object] | - |

> ⚠️ **Checked 2026-08-25:** The official Specifications table gives only the descriptions "Constant"/"Linear Interpolation" for the two `TYPE` options; the literal strings appear nowhere in the table or JSON Schema. The only value confirmed by the examples is `"CONST"`, so the previous `"GROUP"` entry (presumably confused with `bOVER`, the per-structure-group override) was removed and marked unverified (article id `35988728179097`).

**COEF_S / COEF_R / OVER_S / OVER_R item structure:**

| Key | Value Type | Description |
|-----|------------|-------------|
| `"GRUP"` | String | Structure Group Name |
| `"DIA"` | Number | Diameter |
| `"DRAG_COEF_X"` | Number | Drag Coefficient X |
| `"DRAG_COEF_Y"` | Number | Drag Coefficient Y |
| `"DRAG_COEF_Z"` | Number | Drag Coefficient Z |
| `"INER_COEF_X"` | Number | Inertia Coefficient X |
| `"INER_COEF_Y"` | Number | Inertia Coefficient Y |
| `"INER_COEF_Z"` | Number | Inertia Coefficient Z |

### Parameters — CHAR Object (Wave Characteristics)

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|------------|----------|
| 1 | Theory Type (`"AIRY"` / `"STOKES"` / `"STREAM"`) | `"THEORY"` | String | - |
| 2 | Function Order (used in Stokes/Stream theory) | `"FUNC"` | Integer | - |
| 3 | Wave Direction (degrees) | `"DIR"` | Number | - |
| 4 | Wave Height | `"HEIGHT"` | Number | - |
| 5 | Wave Length / Wave Period selection (`"LENGTH"` / `"PERIOD"`) | `"CHAR_TYPE"` | String | - |
| 6 | Wave Length | `"LENGTH"` | Number | - |
| 7 | Wave Period | `"PERIOD"` | Number | - |
| 8 | Kinematics Factor | `"K_FACTOR"` | Number | - |
| 9 | Current Surface Velocity | `"SURFACE_V"` | Number | - |
| 10 | Current Bottom Velocity | `"BOTTOM_Y"` | Number | - |

### Parameters — PROF Object (Current Profile)

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|------------|----------|
| 1 | Current Direction (degrees) | `"CUR_DIR"` | Number | - |
| 2 | Current Blockage Factor | `"CUR_FACTOR"` | Number | - |
| 3 | Grid Data (elevation × velocity points) | `"GRID_DATA"` | Array [Object] | - |

**GRID_DATA item structure:**

| Key | Value Type | Description |
|-----|------------|-------------|
| `"D"` | Number | Elevation |
| `"V"` | Number | Velocity |

### Parameters — Other Settings

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|------------|----------|
| 1 | Flood Condition (Structure Group Names) | `"FLOOD_GRUP"` | Array [String] | - |
| 2 | Marine Growth Data | `"GROWTH"` | Array [Object] | - |
| 3 | Grid X Size | `"GRID_X"` | Integer | - |
| 4 | Grid Y Size | `"GRID_Z"` | Integer | - |
| 5 | User Defined Grid Data (2D Array) | `"USERGRID"` | Array [Array [Object]] | - |
| 6 | Trajectory Grid Data (2D Array) | `"TRAJ"` | Array [Array [Object]] | Optional |
| 7 | Crest Critical Position (literal value not published in the source; value confirmed by example: `"MXM"`) | `"CREST"` | String | - |
| 8 | Crest Position Unit (literal value not published in the source; value confirmed by example: `"PHASE"`) | `"UNIT"` | String | - |
| 9 | Initial Position | `"INITAL_POS"` | Number | - |
| 10 | Increase Step | `"STEP"` | Number | - |
| 11 | Number of Positions | `"POS"` | Integer | - |

> ⚠️ **Checked 2026-08-25:** The description of Key `"GRID_Z"` is consistently "Grid Y Size" in both the official Specifications table and the JSON Schema (not a typo; the source itself names it so), so it was corrected. `"CREST"`/ `"UNIT"` have no option bullets in the official table, confirming that the previous `"MAX"`/`"MANUAL"`/`"m"` entries were unfounded guesses — the example and Python code below were also corrected to the values actually seen in the official Request Example (`"MXM"`/`"PHASE"`) (article id `35988728179097`).

**GROWTH item structure:**

| Key | Value Type | Description |
|-----|------------|-------------|
| `"Z"` | Number | Elevation |
| `"T"` | Number | Thickness |

**USERGRID / TRAJ item structure (per grid point):**

| Key | Value Type | Description |
|-----|------------|-------------|
| `"X"` | Number | X coordinate |
| `"Z"` | Number | Z coordinate |
| `"ELEV"` | Number | Elevation |
| `"VX"` | Number | Velocity X |
| `"VCX"` | Number | Current Velocity X |
| `"VT"` | Number | Total Velocity |
| `"VZ"` | Number | Velocity Z |
| `"AX"` | Number | Acceleration X |
| `"AZ"` | Number | Acceleration Z |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "NAME": "WV_100Y",
      "DESC": "100-year return period wave",
      "bSTLD": true,
      "bTHIS": false,
      "NAME_THIS": "",
      "VERT_COORD": "GLOBAL_Z",
      "DENSITY": 10.05,
      "DEPTH": 30.0,
      "COEF": {
        "TYPE": "CONST",
        "COEF_S": [
          {
            "GRUP": "",
            "DIA": 0.5,
            "DRAG_COEF_X": 0.0,
            "DRAG_COEF_Y": 0.65,
            "DRAG_COEF_Z": 0.65,
            "INER_COEF_X": 0.0,
            "INER_COEF_Y": 2.0,
            "INER_COEF_Z": 2.0
          }
        ],
        "COEF_R": [],
        "bOVER": false,
        "OVER_S": [],
        "OVER_R": []
      },
      "CHAR": {
        "THEORY": "STOKES",
        "FUNC": 5,
        "DIR": 0.0,
        "HEIGHT": 12.5,
        "CHAR_TYPE": "PERIOD",
        "LENGTH": 0.0,
        "PERIOD": 14.0,
        "K_FACTOR": 1.0,
        "SURFACE_V": 0.5,
        "BOTTOM_Y": 0.1
      },
      "PROF": {
        "CUR_DIR": 0.0,
        "CUR_FACTOR": 0.9,
        "GRID_DATA": [
          {"D": 0.0,   "V": 0.5},
          {"D": -15.0, "V": 0.3},
          {"D": -30.0, "V": 0.1}
        ]
      },
      "FLOOD_GRUP": [],
      "GROWTH": [
        {"Z": 0.0,   "T": 0.05},
        {"Z": -10.0, "T": 0.08}
      ],
      "GRID_X": 10,
      "GRID_Z": 10,
      "bSELFW": true,
      "bBUOYANT": true,
      "CREST": "MXM",
      "UNIT": "PHASE",
      "INITAL_POS": 0.0,
      "STEP": 1.0,
      "POS": 10
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def create_wave_load():
    payload = {
        "Assign": {
            "1": {
                "NAME": "WV_100Y",
                "DESC": "100-year return period wave load",
                "bSTLD": True,          # 정적 하중 생성 사용
                "bTHIS": False,         # 시간이력 하중 생성 미사용
                "NAME_THIS": "",
                "VERT_COORD": "GLOBAL_Z",  # 수직 좌표축
                "DENSITY": 10.05,       # 물 단위중량 (kN/m³)
                "DEPTH": 30.0,          # 수심 (m)
                # 항력·관성력 계수
                "COEF": {
                    "TYPE": "CONST",    # 일정 계수 (CONST) 또는 구조그룹별 (GROUP)
                    "COEF_S": [
                        {
                            "GRUP": "",
                            "DIA": 0.5,           # 부재 직경
                            "DRAG_COEF_X": 0.0,
                            "DRAG_COEF_Y": 0.65,  # 항력 계수 Y
                            "DRAG_COEF_Z": 0.65,  # 항력 계수 Z
                            "INER_COEF_X": 0.0,
                            "INER_COEF_Y": 2.0,   # 관성력 계수 Y
                            "INER_COEF_Z": 2.0    # 관성력 계수 Z
                        }
                    ],
                    "COEF_R": [],
                    "bOVER": False,
                    "OVER_S": [],
                    "OVER_R": []
                },
                # 파랑 특성
                "CHAR": {
                    "THEORY": "STOKES",  # Airy / Stokes / Stream
                    "FUNC": 5,           # Stokes 5차
                    "DIR": 0.0,          # 파랑 진행 방향 (°)
                    "HEIGHT": 12.5,      # 파고 (m)
                    "CHAR_TYPE": "PERIOD",
                    "LENGTH": 0.0,
                    "PERIOD": 14.0,      # 파주기 (s)
                    "K_FACTOR": 1.0,     # 운동학적 계수
                    "SURFACE_V": 0.5,    # 표면 유속
                    "BOTTOM_Y": 0.1      # 저면 유속
                },
                # 조류 프로파일
                "PROF": {
                    "CUR_DIR": 0.0,
                    "CUR_FACTOR": 0.9,
                    "GRID_DATA": [
                        {"D": 0.0,   "V": 0.5},
                        {"D": -15.0, "V": 0.3},
                        {"D": -30.0, "V": 0.1}
                    ]
                },
                "FLOOD_GRUP": [],
                # 해양 성장 (Marine Growth)
                "GROWTH": [
                    {"Z": 0.0,   "T": 0.05},
                    {"Z": -10.0, "T": 0.08}
                ],
                "GRID_X": 10,
                "GRID_Z": 10,
                "bSELFW": True,      # 자중 포함
                "bBUOYANT": True,    # 부력 포함
                "CREST": "MXM",      # Crest Critical Position (원문 예제 확인값)
                "UNIT": "PHASE",     # Crest Position Unit (원문 예제 확인값)
                "INITAL_POS": 0.0,
                "STEP": 1.0,
                "POS": 10
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/WVLD", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Wave Load created:", resp.json())

create_wave_load()
```

---

## 6. /db/IELC — Ignore Elements for Load Cases<a id="db-ielc"></a>

Sets specific elements to be ignored in specified load cases. Controls specific elements so they do not participate in load transfer, e.g. in nonlinear analysis.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/IELC` | Create ignored element setting |
| GET | `{base_url}/db/IELC` | Get all |
| GET | `{base_url}/db/IELC/{id}` | Get a specific item |
| PUT | `{base_url}/db/IELC/{id}` | Modify |
| DELETE | `{base_url}/db/IELC/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Element | `"ELEMENT"` | Integer | - | **Required** |
| 2 | Load Case Name | `"LCNAME"` | String | - | Required |
| 3 | Ignore Option | `"OPT_IGNORE"` | Boolean | - | Required |

> **Note**: Each record represents one (element, load case) combination. To ignore several load cases for the same element, register multiple records.

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ELEMENT": 5,
      "LCNAME": "DL",
      "OPT_IGNORE": true
    },
    "2": {
      "ELEMENT": 5,
      "LCNAME": "LL",
      "OPT_IGNORE": true
    },
    "3": {
      "ELEMENT": 18,
      "LCNAME": "DL",
      "OPT_IGNORE": false
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_ignore_elements():
    payload = {
        "Assign": {
            "1": {
                "ELEMENT": 5,          # 요소 ID
                "LCNAME": "DL",        # 하중 케이스 이름
                "OPT_IGNORE": True     # true: 이 하중케이스에서 해당 요소 무시
            },
            "2": {
                "ELEMENT": 5,
                "LCNAME": "LL",
                "OPT_IGNORE": True
            },
            "3": {
                "ELEMENT": 18,
                "LCNAME": "DL",
                "OPT_IGNORE": False    # false: 무시 해제
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/IELC", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Ignore Elements set:", resp.json())

set_ignore_elements()
```

---

## 7. /db/IFGS — Large Displacement – Initial Forces for Geometric Stiffness<a id="db-ifgs"></a>

Defines, per element, the Initial Force used to compute the geometric stiffness matrix in Large Displacement analysis. The Assign Key is the Element ID.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/IFGS` | Create initial force |
| GET | `{base_url}/db/IFGS` | Get all |
| GET | `{base_url}/db/IFGS/{element_id}` | Get a specific element |
| PUT | `{base_url}/db/IFGS/{element_id}` | Modify |
| DELETE | `{base_url}/db/IFGS/{element_id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Direction | `"DIR"` | String | - | **Required** |
| 2 | Initial Force | `"INIT_FORCE"` | Number | - | Required |

> **Note**: The Assign Key is the Element ID. `"DIR"` is the direction of the initial force; `"AXIAL"` means the axial direction.

### Request Body (POST)

```json
{
  "Assign": {
    "9": {
      "DIR": "GY",
      "INIT_FORCE": 200
    },
    "16": {
      "DIR": "AXIAL",
      "INIT_FORCE": 10
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_initial_forces_geometric_stiffness():
    payload = {
        "Assign": {
            # Key = Element ID
            "9": {
                "DIR": "GY",         # 전체 좌표계 Y 방향
                "INIT_FORCE": 200    # 초기 힘 (kN)
            },
            "16": {
                "DIR": "AXIAL",      # 부재 축방향
                "INIT_FORCE": 10
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/IFGS", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Initial Forces (Geometric Stiffness) set:", resp.json())

set_initial_forces_geometric_stiffness()
```

---

## 8. /db/EFCT — Small Displacement – Initial Force Control Data<a id="db-efct"></a>

Defines initial force control data for Small Displacement analysis. Sets a load case or load combination as the initial force and controls whether it is reflected in the geometric stiffness.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/EFCT` | Create initial force control data |
| GET | `{base_url}/db/EFCT` | Get all |
| GET | `{base_url}/db/EFCT/{id}` | Get a specific item |
| PUT | `{base_url}/db/EFCT/{id}` | Modify |
| DELETE | `{base_url}/db/EFCT/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Use Add Initial Force to Element Force | `"bADDLC"` | Boolean | false | Optional |
| 2 | Load Case Name | `"LCNAME"` | String | - | Required |
| 3 | Use Initial Force Combination | `"bUSECOMB"` | Boolean | false | Optional |
| 4 | Load Cases · Insert the data as an object | `"COMB_LIST"` | Array [Object] | - | **Required** |
| (1) | Load Case Name | `"LCNAME"` | String | - | Required |
| (2) | Scale Factor | `"FACTOR"` | Number | - | Required |
| 5 | Check to Reflect Initial Axial Forces into Geometric Stiffness | `"bCHECK_GEOM_STIFF"` | Boolean | false | Optional |

> **Note**:
> - `bADDLC = true`: adds the initial force to the element forces.
> - `bUSECOMB = true`: uses the combinations in `COMB_LIST` as the initial force instead of a single load case (`LCNAME`).
> - `bCHECK_GEOM_STIFF = true`: reflects the initial axial force in the geometric stiffness matrix.

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "bADDLC": false,
      "LCNAME": "DL",
      "bUSECOMB": true,
      "COMB_LIST": [
        {
          "LCNAME": "DL",
          "FACTOR": 1.2
        },
        {
          "LCNAME": "LL",
          "FACTOR": 1.0
        }
      ],
      "bCHECK_GEOM_STIFF": false
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_initial_force_control():
    payload = {
        "Assign": {
            "1": {
                "bADDLC": False,        # 요소 힘에 초기 힘 추가 여부
                "LCNAME": "DL",         # 기준 하중 케이스
                "bUSECOMB": True,       # 조합 사용 여부
                "COMB_LIST": [
                    {
                        "LCNAME": "DL",
                        "FACTOR": 1.2   # 하중케이스 스케일 팩터
                    },
                    {
                        "LCNAME": "LL",
                        "FACTOR": 1.0
                    }
                ],
                # 초기 축력을 기하학적 강성에 반영
                "bCHECK_GEOM_STIFF": False
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/EFCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Initial Force Control Data set:", resp.json())

set_initial_force_control()
```

---

## 9. /db/INMF — Small Displacement – Initial Element Force<a id="db-inmf"></a>

Directly specifies the Initial Element Force per element for Small Displacement analysis. The size of the force array depends on the element type.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/INMF` | Create initial element force |
| GET | `{base_url}/db/INMF` | Get all |
| GET | `{base_url}/db/INMF/{id}` | Get a specific item |
| PUT | `{base_url}/db/INMF/{id}` | Modify |
| DELETE | `{base_url}/db/INMF/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Element Type | `"ELEM_TYPE"` | String | - | Required |
| 2 | Element ID | `"ELEM_KEY"` | Integer | - | Required |
| 3 | Element Forces | `"ELEMENT_FORCES"` | Array [Number] | - | Required |

**ELEM_TYPE values:**

| Value | Description |
|-------|-------------|
| `"BEAM"` | Beam element |
| `"TRUSS"` | Truss element |
| `"E-LINK"` | Elastic Link element |
| `"G-LINK"` | General Link element |

**ELEMENT_FORCES array structure (by element type):**

| ELEM_TYPE | Array size | Order |
|-----------|-----------|------|
| `"BEAM"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |
| `"TRUSS"` | 2 | Axial-i, Axial-j |
| `"E-LINK"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |
| `"G-LINK"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |

> ⚠️ **Basis for the type notation (checked 2026-09-06).** Row 3 of the official Specifications table gives `"ELEMENT_FORCES"` as `Array [Number, 12]` (fixed length 12), but the second example in the same article sends `"ELEMENT_FORCES": [1, 2]` (2 values) with `"ELEM_TYPE": "TRUSS"`, a contradiction. Following the rule that examples take precedence over the table, the table above uses `Array [Number]` with no length constraint, and the actual size per element type is summarized in this table — do not revert. (The `Axial-i, Axial-j` order for TRUSS is our assumption, since the source describes only the order of the 12 components.)

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ELEM_TYPE": "BEAM",
      "ELEM_KEY": 15,
      "ELEMENT_FORCES": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    },
    "2": {
      "ELEM_TYPE": "TRUSS",
      "ELEM_KEY": 112,
      "ELEMENT_FORCES": [1, 2]
    },
    "3": {
      "ELEM_TYPE": "E-LINK",
      "ELEM_KEY": 1,
      "ELEMENT_FORCES": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    },
    "4": {
      "ELEM_TYPE": "G-LINK",
      "ELEM_KEY": 1,
      "ELEMENT_FORCES": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    }
  }
}
```

### Python Code Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_initial_element_forces():
    payload = {
        "Assign": {
            # Assign Key: 레코드 순번 (요소 ID가 아님)
            "1": {
                "ELEM_TYPE": "BEAM",  # 보 요소
                "ELEM_KEY": 15,       # 요소 ID
                # [Axial-i, Vy-i, Vz-i, T-i, My-i, Mz-i,
                #  Axial-j, Vy-j, Vz-j, T-j, My-j, Mz-j]
                "ELEMENT_FORCES": [100, 0, 50, 0, 200, 0, -100, 0, -50, 0, -200, 0]
            },
            "2": {
                "ELEM_TYPE": "TRUSS",  # 트러스 요소
                "ELEM_KEY": 112,
                # [Axial-i, Axial-j]
                "ELEMENT_FORCES": [150, -150]
            },
            "3": {
                "ELEM_TYPE": "E-LINK",  # Elastic Link
                "ELEM_KEY": 1,
                "ELEMENT_FORCES": [10, 0, 0, 0, 0, 0, -10, 0, 0, 0, 0, 0]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/INMF", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Initial Element Forces set:", resp.json())

# 특정 요소 초기 힘 조회
def get_initial_element_force(record_id: int):
    resp = requests.get(f"{BASE_URL}/db/INMF/{record_id}", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()

set_initial_element_forces()
```

---

## 10. /db/GALD — Grid Analysis Load<a id="db-gald"></a>

> **MIDAS Civil NX JP Version only** (marked `ᴶ⁾` in the official TOC). Defines loads for grid analysis (Grid Model).

- **URL**: `{base url}/db/GALD`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Grid Analysis Load ↗](https://support.midasuser.com/hc/en-us/articles/39236719728281)

> ⚠️ Checked 2026-11-26 (article id `39236719728281`, exists only in en-us and ja; there is no ko translation). The official text has the inconsistencies below, and its notation is kept as is.
>
> - `SUBTYPE` is Required in the table, but its enum description exists only for `LCTYPE = "VLL"`, and the Dead Load (`DL`) and Other Live Load (`OLL`) examples do not have this key.
> - `"SUBTYPE": "JAPANHW"` in the Crowd Live Load (`CLL`) example is not in the table's enum.
> - The description of `LOAD` is "Define Dead Load" for all 4 load types.

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Load Case Name | `"LCNAME"` | String | - | **Required** |
| 2 | Load Case Type · Dead Load : "DL" · Vehicles Live Load : "VLL" · Crowd Live Load : "CLL" · Other Live Load : "OLL" | `"LCTYPE"` | String | - | **Required** |
| 3 | Sub Load Type <strong>· </strong>When Load Case Type = "VLL" / L-Load Type-A (Load Range 6m) : "L-LOAD-A" / L-Load Type-B (Load Range 10m) : "L-LOAD-B" / T-Load Type-A : "T-LOAD-A" / T-Load Type-B : "T-LOAD-B" | `"SUBTYPE"` | String | - | **Required** (see ⚠️ above) |
| 4 | Define Dead Load · Insert data as object | `"LOAD"` | Array[Object] | - | **Required** |

#### `LOAD` item — Dead Load (`LCTYPE = "DL"`)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (1) | └ Dead Load Type · Point : "POINT" · Line : "LINE" · Area : "AREA" | `"LTYPE"` | String | - | **Required** |
| (2) | └ Center Line | `"CLINE"` | String | - | **Required** |
| (3) | └ Main Line Type - Start · Main Girder : "G" · Load Line : "L" | `"SMLTYPE"` | String | - | **Required** |
| (4) | └ Main Line Type - End · Main Girder : "G" · Load Line : "L" | `"EMLTYPE"` | String | - | **Required** |
| (5) | └ Main Line - Start | `"SMLINE"` | String | - | **Required** |
| (6) | └ Main Line - End | `"EMLINE"` | String | - | **Required** |
| (7) | └ Cross Beam - Start | `"SCROSS"` | String | - | **Required** |
| (8) | └ Cross Line - End | `"ECROSS"` | String | - | **Required** |
| (9) | └ Load Value - Start | `"SLOAD"` | Number | - | **Required** |
| (10) | └ Load Value - End | `"ELOAD"` | Number | - | **Required** |

#### `LOAD` item — Vehicle Live Load (`LCTYPE = "VLL"`)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (1) | └ Center Line | `"CLINE"` | String | - | **Required** |
| (2) | └ Main Line Type - Start · Main Girder : "G" · Load Line : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ Main Line Type - End · Main Girder : "G" · Load Line : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ Main Line - Start | `"SMLINE"` | String | - | **Required** |
| (5) | └ Main Line - End | `"EMLINE"` | String | - | **Required** |
| (6) | └ Cross Beam - Start | `"SCROSS"` | String | - | **Required** |
| (7) | └ Cross Line - End | `"ECROSS"` | String | - | **Required** |
| (8) | └ Median - Start · None : "None" · Load Line : Load Line Name | `"SMEDIAN"` | String | - | **Required** |
| (9) | └ Median - End · None : "None" · Load Line : Load Line Name | `"EMEDIAN"` | String | - | **Required** |
| (10) | └ Main Load Width · When Sub Load Type is L-Load Type-A (Load Range 6m) or L-Load Type-B (Load Range 10m) | `"MLRANGE"` | Number | 0 | Optional |

#### `LOAD` item — Crowd Live Load (`LCTYPE = "CLL"`)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (1) | └ Center Line | `"CLINE"` | String | - | **Required** |
| (2) | └ Main Line Type - Start · Main Girder : "G" · Load Line : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ Main Line Type - End · Main Girder : "G" · Load Line : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ Main Line - Start | `"SMLINE"` | String | - | **Required** |
| (5) | └ Main Line - End | `"EMLINE"` | String | - | **Required** |
| (6) | └ Cross Beam - Start | `"SCROSS"` | String | - | **Required** |
| (7) | └ Cross Line - End | `"ECROSS"` | String | - | **Required** |

#### `LOAD` item — Other Live Load (`LCTYPE = "OLL"`)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (1) | └ Center Line | `"CLINE"` | String | - | **Required** |
| (2) | └ Main Line Type - Start · Main Girder : "G" · Load Line : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ Main Line Type - End · Main Girder : "G" · Load Line : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ Main Line - Start | `"SMLINE"` | String | - | **Required** |
| (5) | └ Main Line - End | `"EMLINE"` | String | - | **Required** |
| (6) | └ Cross Beam - Start | `"SCROSS"` | String | - | **Required** |
| (7) | └ Cross Line - End | `"ECROSS"` | String | - | **Required** |
| (8) | └ Load Value | `"LLOAD"` | Number | - | **Required** |

### Request / Response JSON

**Dead Load Type**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "DL",
      "LCTYPE": "DL",
      "LOAD": [
        {
          "LTYPE": "POINT",
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G1",
          "EMLINE": "G1",
          "SCROSS": "C1",
          "ECROSS": "C1",
          "SLOAD": 12,
          "ELOAD": 0
        },
        {
          "LTYPE": "LINE",
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G1",
          "EMLINE": "G2",
          "SCROSS": "C1",
          "ECROSS": "C1",
          "SLOAD": 13,
          "ELOAD": 11
        },
        {
          "LTYPE": "AREA",
          "CLINE": "L1",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L3",
          "SCROSS": "C14",
          "ECROSS": "C18",
          "SLOAD": 21,
          "ELOAD": 24
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_L-Load Type-A (Load Range 6m)**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL01",
      "LCTYPE": "VLL",
      "SUBTYPE": "L-LOAD-A",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "L",
          "SMLINE": "G1",
          "EMLINE": "L2",
          "SCROSS": "C2",
          "ECROSS": "C3",
          "SMEDIAN": "L1",
          "EMEDIAN": "L1",
          "MLRANGE": 5.5
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "G",
          "EMLTYPE": "L",
          "SMLINE": "G2",
          "EMLINE": "L2",
          "SCROSS": "C3",
          "ECROSS": "C4",
          "SMEDIAN": "L2",
          "EMEDIAN": "L2",
          "MLRANGE": 5.5
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_L-Load Type-B (Load Range 10m)**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL02",
      "LCTYPE": "VLL",
      "SUBTYPE": "L-LOAD-B",
      "LOAD": [
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C10",
          "ECROSS": "C12",
          "SMEDIAN": "L1",
          "EMEDIAN": "L3",
          "MLRANGE": 5.5
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C12",
          "ECROSS": "C13",
          "SMEDIAN": "L1",
          "EMEDIAN": "L3",
          "MLRANGE": 5.5
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_T-Load Type-A**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL03",
      "LCTYPE": "VLL",
      "SUBTYPE": "T-LOAD-A",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G1",
          "EMLINE": "G2",
          "SCROSS": "C13",
          "ECROSS": "C11",
          "SMEDIAN": "L1",
          "EMEDIAN": "L2"
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_T-Load Type-B**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL04",
      "LCTYPE": "VLL",
      "SUBTYPE": "T-LOAD-B",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G2",
          "EMLINE": "G3",
          "SCROSS": "C10",
          "ECROSS": "C11",
          "SMEDIAN": "L1",
          "EMEDIAN": "L1"
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G3",
          "EMLINE": "G4",
          "SCROSS": "C11",
          "ECROSS": "C12",
          "SMEDIAN": "L2",
          "EMEDIAN": "L2"
        }
      ]
    }
  }
}
```

**Crowd Live Load Type**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "CL",
      "LCTYPE": "CLL",
      "SUBTYPE": "JAPANHW",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "L",
          "EMLTYPE": "G",
          "SMLINE": "L2",
          "EMLINE": "G2",
          "SCROSS": "C15",
          "ECROSS": "C10"
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C10",
          "ECROSS": "C12"
        }
      ]
    }
  }
}
```

**Other Live Load Type**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "OL",
      "LCTYPE": "OLL",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G2",
          "EMLINE": "G3",
          "SCROSS": "C7",
          "ECROSS": "C9",
          "LLOAD": 12
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C11",
          "ECROSS": "C12",
          "LLOAD": 23
        }
      ]
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<your_api_key>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "LCNAME": "OL",
            "LCTYPE": "OLL",
            "LOAD": [
                {
                    "CLINE": "L1", "SMLTYPE": "G", "EMLTYPE": "G",
                    "SMLINE": "G2", "EMLINE": "G3",
                    "SCROSS": "C7", "ECROSS": "C9", "LLOAD": 12
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/GALD", headers=HEADERS, json=payload)
print(res.status_code, res.json())
```

---

## End-to-End workflow example<a id="workflow-example"></a>

Overall flow of settlement analysis and miscellaneous load setup: **SMPT → SMLC → PLCB → LDSQ → WVLD → IELC → EFCT → INMF**

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def post(endpoint, payload):
    resp = requests.post(f"{BASE_URL}{endpoint}", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print(f"[OK] POST {endpoint}")
    return resp.json()

# Step 1: 침하 그룹 정의
post("/db/SMPT", {"Assign": {
    "1": {"NAME": "SG1", "SETTLE": 25, "ITEMS": [100, 101]},
    "2": {"NAME": "SG2", "SETTLE": 15, "ITEMS": [102, 103]}
}})

# Step 2: 침하 하중 케이스 정의
post("/db/SMLC", {"Assign": {
    "1": {
        "NAME": "SLC1",
        "DESC": "",
        "FACTOR": 1.0,
        "MIN": 1,
        "MAX": 2,
        "ST_GROUPS": ["SG1", "SG2"]
    }
}})

# Step 3: Pre-composite 하중 케이스 설정
post("/db/PLCB", {"Assign": {
    "1": {"LCNAME_ITEM": ["DL(BC)1", "DL(BC)2"]}
}})

# Step 4: 비선형 하중 순서 설정
post("/db/LDSQ", {"Assign": {
    "1": {"LCNAME_ITEM": ["DL", "LL", "SLC1"]}
}})

# Step 5: 파랑 하중 정의
post("/db/WVLD", {"Assign": {
    "1": {
        "NAME": "WV_OPE",
        "DESC": "Operating wave",
        "bSTLD": True,
        "bTHIS": False,
        "NAME_THIS": "",
        "VERT_COORD": "GLOBAL_Z",
        "DENSITY": 10.05,
        "DEPTH": 30.0,
        "COEF": {
            "TYPE": "CONST",
            "COEF_S": [{"GRUP": "", "DIA": 0.5,
                        "DRAG_COEF_X": 0.0, "DRAG_COEF_Y": 0.65, "DRAG_COEF_Z": 0.65,
                        "INER_COEF_X": 0.0, "INER_COEF_Y": 2.0, "INER_COEF_Z": 2.0}],
            "COEF_R": [], "bOVER": False, "OVER_S": [], "OVER_R": []
        },
        "CHAR": {
            "THEORY": "AIRY", "FUNC": 1,
            "DIR": 0.0, "HEIGHT": 5.0,
            "CHAR_TYPE": "PERIOD", "LENGTH": 0.0, "PERIOD": 8.0,
            "K_FACTOR": 1.0, "SURFACE_V": 0.3, "BOTTOM_Y": 0.05
        },
        "PROF": {"CUR_DIR": 0.0, "CUR_FACTOR": 1.0, "GRID_DATA": []},
        "FLOOD_GRUP": [], "GROWTH": [],
        "GRID_X": 5, "GRID_Z": 5,
        "bSELFW": True, "bBUOYANT": True,
        "CREST": "MXM", "UNIT": "PHASE",
        "INITAL_POS": 0.0, "STEP": 1.0, "POS": 5
    }
}})

# Step 6: 특정 요소 하중케이스 무시 설정
post("/db/IELC", {"Assign": {
    "1": {"ELEMENT": 5, "LCNAME": "WV_OPE", "OPT_IGNORE": True}
}})

# Step 7: 소변위 초기 힘 제어 설정
post("/db/EFCT", {"Assign": {
    "1": {
        "bADDLC": False,
        "LCNAME": "DL",
        "bUSECOMB": False,
        "COMB_LIST": [],
        "bCHECK_GEOM_STIFF": True
    }
}})

# Step 8: 초기 요소 힘 지정
post("/db/INMF", {"Assign": {
    "1": {
        "ELEM_TYPE": "BEAM",
        "ELEM_KEY": 15,
        "ELEMENT_FORCES": [100, 0, 50, 0, 200, 0, -100, 0, -50, 0, -200, 0]
    }
}})

print("\nAll Settlement & Miscellaneous Load settings applied successfully.")
```

---

*Next part: [111_DB_Analysis_Control.md](111_DB_Analysis_Control.md)*
