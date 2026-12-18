# 105. DB – Static Loads

> **Unofficial reference translation** of [105_DB_Static_Loads.md](../105_DB_Static_Loads.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **Authentication:** every request requires the `MAPI-Key: <key>` header  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## Contents<a id="contents"></a>

| No. | Endpoint | Function |
|-----|----------|------|
| 1 | [/db/STLD](#db-stld) | Static Load Cases |
| 2 | [/db/BODF](#db-bodf) | Self-Weight |
| 3 | [/db/CNLD](#db-cnld) | Nodal Loads |
| 4 | [/db/BMLD](#db-bmld) | Beam Loads |
| 5 | [/db/SDSP](#db-sdsp) | Specified Displacements of Support |
| 6 | [/db/NMAS](#db-nmas) | Nodal Masses |
| 7 | [/db/LTOM](#db-ltom) | Loads to Masses |
| 8 | [/db/NBOF](#db-nbof) | Nodal Body Force |
| 9 | [/db/PSLT](#db-pslt) | Define Pressure Load Type |
| 10 | [/db/PRES](#db-pres) | Assign Pressure Loads |
| 11 | [/db/PNLD](#db-pnld) | Define Plane Load Type |
| 12 | [/db/PNLA](#db-pnla) | Assign Plane Loads |
| 13 | [/db/FBLD](#db-fbld) | Define Floor Load Type |
| 14 | [/db/FBLA](#db-fbla) | Assign Floor Loads |
| 15 | [/db/FMLD](#db-fmld) | Finishing Material Loads |
| 16 | [/db/POSP](#db-posp) | Parameter of Soil Properties |
| 17 | [/db/EPST](#db-epst) | Static Earth Pressure |
| 18 | [/db/EPSE](#db-epse) | Seismic Earth Pressure |
| 19 | [/db/POSL](#db-posl) | Parameter of Seismic Loads |
| 20 | [/db/SWIND](#db-swind) | Static Wind Load (KDS 41-12:2022 / User Type) |
| 21 | [/db/SSEIS](#db-sseis) | Static Seismic Load (KDS 41-17-00:2019 / User Type) |

---

## Common Python helper<a id="python-helpers"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY_HERE"

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. /db/STLD — Static Load Cases<a id="db-stld"></a>

> Defines static Load Cases. All subsequent load data refers to the `NAME` (load case name) defined here.

**Input URI:** `{base url}/db/STLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "NAME": "DL",
      "TYPE": "D",
      "DESC": "DeadLoads"
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Ordering Index in GUI | `"NO"` | Integer | - | Read Only |
| 2 | Load Case Name | `"NAME"` | String | - | Required |
| 3 | Load Type ¹⁾ | `"TYPE"` | String | - | Required |
| 4 | Description | `"DESC"` | String | Blank | Optional |

> ¹⁾ List of Load Type values (67 types):

| No. | Load Type | Value | No. | Load Type | Value |
|-----|-----------|-------|-----|-----------|-------|
| 1 | User Defined Load | `"USER"` | 2 | Dead Load | `"D"` |
| 3 | Dead Load of Component and Attachments | `"DC"` | 4 | Dead Load of Wearing Surfaces and Utilities | `"DW"` |
| 5 | Down Drag | `"DD"` | 6 | Earth Pressure | `"EP"` |
| 7 | Active Earth Pressure – Native Ground / Non-cohesive | `"EANN"` | 8 | Active Earth Pressure – Native Ground / Cohesive | `"EANC"` |
| 9 | Active Earth Pressure – Made Ground / Non-cohesive | `"EAMN"` | 10 | Active Earth Pressure – Made Ground / Cohesive | `"EAMC"` |
| 11 | Passive Earth Pressure – Native Ground / Non-cohesive | `"EPNN"` | 12 | Passive Earth Pressure – Native Ground / Cohesive | `"EPNC"` |
| 13 | Passive Earth Pressure – Made Ground / Non-cohesive | `"EPMN"` | 14 | Passive Earth Pressure – Made Ground / Cohesive | `"EPMC"` |
| 15 | Horizontal Earth Pressure | `"EH"` | 16 | Vertical Earth Pressure | `"EV"` |
| 17 | Earth Surcharge Load | `"ES"` | 18 | Locked in Erection Stresses | `"EL"` |
| 19 | Live Load Surcharge | `"LS"` | 20 | Trailer or Crawler Induced Surcharge | `"LSC"` |
| 21 | Live Load | `"L"` | 22 | Trailer or Crawler Induced Live Load | `"LC"` |
| 23 | Overload Live Load | `"LP"` | 24 | Live Load Impact | `"IL"` |
| 25 | Overload Live Load Impact | `"ILP"` | 26 | Centrifugal Force | `"CF"` |
| 27 | Braking Load | `"BRK"` | 28 | Longitudinal Force from Live Load | `"BK"` |
| 29 | Crowd Load | `"CRL"` | 30 | Prestress | `"PS"` |
| 31 | Buoyancy | `"B"` | 32 | Ground Water Pressure | `"WP"` |
| 33 | Fluid Pressure | `"FP"` | 34 | Stream Flow Pressure | `"SF"` |
| 35 | Wave Pressure | `"WPR"` | 36 | Wind Load on Structure | `"W"` |
| 37 | Wind Load on Live Load | `"WL"` | 38 | Settlement | `"STL"` |
| 39 | Creep | `"CR"` | 40 | Shrinkage | `"SH"` |
| 41 | Temperature | `"T"` | 42 | Temperature Gradient | `"TPG"` |
| 43 | Collision Load | `"CO"` | 44 | Vehicular Collision Force | `"CT"` |
| 45 | Vessel Collision Force | `"CV"` | 46 | Earthquake | `"E"` |
| 47 | Friction | `"FR"` | 48 | Ice Pressure | `"IP"` |
| 49 | Construction Stage Load | `"CS"` | 50 | Erection Load | `"ER"` |
| 51 | Rib Shortening | `"RS"` | 52 | Grade Effect | `"GE"` |
| 53 | Roof Live Load | `"LR"` | 54 | Snow Load | `"S"` |
| 55 | Rain Load | `"R"` | 56 | Longitudinal Force | `"LF"` |
| 57 | Raking Force | `"RF"` | 58 | Movement of Foundation | `"GD"` |
| 59 | Soil Heaving | `"SHV"` | 60 | Derailment Load | `"DRL"` |
| 61 | Across Wind Load | `"WA"` | 62 | Torsional Wind Load | `"WT"` |
| 63 | Vertical Earthquake | `"EVT"` | 64 | Earthquake Earth Pressure | `"EEP"` |
| 65 | Explosion Load | `"EX"` | 66 | Imperfection Load | `"I"` |
| 67 | Earthquake for Elastic | `"EE"` | | | |

### Python Example

```python
# 정적 하중 케이스 생성 (POST)
stld_data = {
    "Assign": {
        "1": {"NAME": "DL",   "TYPE": "D",   "DESC": "Dead Load"},
        "2": {"NAME": "LL",   "TYPE": "L",   "DESC": "Live Load"},
        "3": {"NAME": "WX",   "TYPE": "W",   "DESC": "Wind Load X"},
        "4": {"NAME": "EX",   "TYPE": "E",   "DESC": "Earthquake X"},
        "5": {"NAME": "PS",   "TYPE": "PS",  "DESC": "Prestress"},
    }
}
result = midas_api("POST", "/db/STLD", stld_data)

# 전체 조회 (GET)
all_cases = midas_api("GET", "/db/STLD")

# 특정 케이스 수정 (PUT)
update_data = {
    "Assign": {
        "2": {"NAME": "LL",   "TYPE": "L",   "DESC": "Live Load (Revised)"}
    }
}
midas_api("PUT", "/db/STLD", update_data)

# 특정 케이스 삭제 (DELETE)
midas_api("DELETE", "/db/STLD", {"Assign": {"5": {}}})
```

---

## 2. /db/BODF — Self-Weight<a id="db-bodf"></a>

> Applies Self-Weight to the specified load case. The `FV` array holds the self-weight factors in the [X, Y, Z] directions; `[0, 0, -1]` is typically used.

**Input URI:** `{base url}/db/BODF`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "2": {
      "LCNAME": "D",
      "GROUP_NAME": "",
      "FV": [0, 0, -1]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | - | Required |
| 2 | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| 3 | Self-Weight Factor [X, Y, Z] | `"FV"` | Array \[Number, 3\] | - | Required |

### Python Example

```python
# 자중 적용 (POST) — 구조그룹 없음, -Z 방향 전체 자중
bodf_data = {
    "Assign": {
        "1": {
            "LCNAME": "DL",      # 하중 케이스명 (STLD에서 정의)
            "GROUP_NAME": "",    # 구조그룹 없음 (전체 구조물)
            "FV": [0, 0, -1]     # X=0, Y=0, Z=-1 (중력 방향)
        }
    }
}
result = midas_api("POST", "/db/BODF", bodf_data)

# 조회
all_bodf = midas_api("GET", "/db/BODF")

# 수정 — 특정 구조그룹에만 적용
update_data = {
    "Assign": {
        "1": {
            "LCNAME": "DL",
            "GROUP_NAME": "MainStructure",
            "FV": [0, 0, -1]
        }
    }
}
midas_api("PUT", "/db/BODF", update_data)

# 삭제
midas_api("DELETE", "/db/BODF", {"Assign": {"1": {}}})
```

---

## 3. /db/CNLD — Nodal Loads<a id="db-cnld"></a>

> Applies concentrated forces/moments directly to nodes. The key is the **node number**.

**Input URI:** `{base url}/db/CNLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "8": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "D",
          "GROUP_NAME": "",
          "FX": 10,
          "FY": 20,
          "FZ": 30,
          "MX": -40,
          "MY": -50,
          "MZ": -60
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Nodal Load · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Nodal Load - FX | `"FX"` | Number | 0 | Optional |
| (5) | Nodal Load - FY | `"FY"` | Number | 0 | Optional |
| (6) | Nodal Load - FZ | `"FZ"` | Number | 0 | Optional |
| (7) | Nodal Load - MX | `"MX"` | Number | 0 | Optional |
| (8) | Nodal Load - MY | `"MY"` | Number | 0 | Optional |
| (9) | Nodal Load - MZ | `"MZ"` | Number | 0 | Optional |

### Python Example

```python
# 노드 집중하중 부가 (POST)
# 키 = 노드 번호, ITEMS 배열로 여러 하중 케이스 동시 입력 가능
cnld_data = {
    "Assign": {
        "8": {   # 노드 8번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",   # 활하중 케이스
                    "GROUP_NAME": "",
                    "FX": 0.0,
                    "FY": 0.0,
                    "FZ": -50.0,      # 50 kN (downward)
                    "MX": 0.0,
                    "MY": 0.0,
                    "MZ": 0.0
                }
            ]
        },
        "12": {   # 노드 12번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "WX",
                    "GROUP_NAME": "",
                    "FX": 100.0,      # X방향 풍하중
                    "FY": 0.0,
                    "FZ": 0.0,
                    "MX": 0.0,
                    "MY": 0.0,
                    "MZ": 0.0
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/CNLD", cnld_data)

# 조회
all_cnld = midas_api("GET", "/db/CNLD")

# 삭제 (노드 8번의 집중하중 삭제)
midas_api("DELETE", "/db/CNLD", {"Assign": {"8": {}}})
```

---

## 4. /db/BMLD — Beam Loads<a id="db-bmld"></a>

> Applies distributed, concentrated, pressure and other loads to beam elements. The key is the **element number**.

**Input URI:** `{base url}/db/BMLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure (uniform distributed load example)

```json
{
  "Assign": {
    "115": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "L",
          "GROUP_NAME": "",
          "CMD": "BEAM",
          "TYPE": "UNILOAD",
          "DIRECTION": "GZ",
          "USE_PROJECTION": false,
          "USE_ECCEN": false,
          "D": [0, 1, 0, 0],
          "P": [-50, -50, 0, 0]
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Beam Loads · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Load Classification · Element Beam Loads: "BEAM" · Line Beam Loads: "LINE" · Typical Beam Loads: "TYPICAL" | `"CMD"` | String | - | **Required** |
| (5) | Load Type · Concentrated Forces: "CONLOAD" · Concentrated Moments / Torsions: "CONMOMENT" · Uniform Loads: "UNILOAD" · Uniform Moments / Torsions: "UNIMOMENT" · Trapezoidal Loads: "UNILOAD" · Trapezoidal Moments / Torsions: "UNIMOMENT" · Uniform Pressure: "PRESSURE" · Trapezoidal Pressure: "PRESSURE" | `"TYPE"` | String | - | **Required** |
| (6) | Direction · Local x: "LX" · Local y: "LY" · Local z: "LZ" · Global X: "GX" · Global Y: "GY" · Global Z: "GZ" | `"DIRECTION"` | String | - | **Required** |
| (7) | Projection | `"USE_PROJECTION"` | Boolean | false | Optional |
| (8) | Distance [x1, x2, x3, x4] | `"D"` | Array \[Number, 4\] | 0 | Optional |
| (9) | Load [v1, v2, v3, v4] | `"P"` | Array \[Number, 4\] | 0 | Optional |
| (10) | Eccentricity | `"USE_ECCEN"` | Boolean | false | Optional |
| (11) | Eccentricity Type · Centroid: 0 · Offset: 1 | `"ECCEN_TYPE"` | Integer | 0 | Optional |
| (12) | Eccentricity Direction · Local y: "LY" · Local z: "LZ" · Global X: "GX" · Global Y: "GY" · Global Z: "GZ" | `"ECCEN_DIR"` | String | - | **Required** |
| (13) | Distance I-End | `"I_END"` | Number | 0 | Optional |
| (14) | J-End Option | `"USE_J_END"` | Boolean | false | Optional |
| (15) | Distance J-End | `"J_END"` | Number | 0 | Optional |
| (16) | Additional H from Top Option | `"USE_ADDITIONAL"` | Boolean | false | Optional |
| (17) | Distance I-End | `"ADDITIONAL_I_END"` | Number | 0 | Optional |
| (18) | J-End Option | `"USE_ADDITIONAL_J_END"` | Boolean | false | Optional |
| (19) | Distance J-End | `"ADDITIONAL_J_END"` | Number | 0 | Optional |

### Python Example

```python
# 보 하중 부가 (POST) — 균일 분포하중과 집중하중
bmld_data = {
    "Assign": {
        "115": {   # 요소 115번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",
                    "GROUP_NAME": "",
                    "CMD": "BEAM",           # 일반 보 요소
                    "TYPE": "UNILOAD",       # 균일 분포하중
                    "DIRECTION": "GZ",       # 전체 좌표계 Z방향
                    "USE_PROJECTION": False,
                    "USE_ECCEN": False,
                    "D": [0, 1, 0, 0],       # 전 길이 구간 [0~1 (비율)]
                    "P": [-30.0, -30.0, 0, 0]  # -30 kN/m 균일
                }
            ]
        },
        "120": {   # 요소 120번 — 집중하중
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",
                    "GROUP_NAME": "",
                    "CMD": "BEAM",
                    "TYPE": "CONLOAD",       # 집중하중
                    "DIRECTION": "GZ",
                    "USE_PROJECTION": False,
                    "USE_ECCEN": False,
                    "D": [0.5, 0, 0, 0],    # 요소 중간 지점 (비율 0.5)
                    "P": [-100.0, 0, 0, 0]  # -100 kN
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/BMLD", bmld_data)

# 조회
all_bmld = midas_api("GET", "/db/BMLD")

# 삭제
midas_api("DELETE", "/db/BMLD", {"Assign": {"115": {}}})
```

<!-- om-fields:35952826746521 -->
**Additional fields from the OM source — Beam Loads ([35952826746521](https://support.midasuser.com/hc/en-us/articles/35952826746521))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys only in the Schema or request examples (may include typos in the source): `VX`, `VY`, `VZ`

<!-- /om-fields -->


---

## 5. /db/SDSP — Specified Displacements of Support<a id="db-sdsp"></a>

> Defines support settlement (Settlement/Prescribed displacement). The key is the **node number**.

**Input URI:** `{base url}/db/SDSP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "10": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "LL",
          "GROUP_NAME": "",
          "VALUES": [
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 0.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 0.5}
          ]
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Specified Displacement of Support · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Displacements (Local Direction) · [Dx, Dy, Dz, Rx, Ry, Rz] | `"VALUES"` | Array \[Object, 6\] | Blank | Optional |
| i. | Usage Flag | `"OPT_FLAG"` | Boolean | false | Optional |
| ii. | Displacement Value | `"DISPLACEMENT"` | Real | 0 | Optional |

### Python Example

```python
# 지점 강제 변위 부가 (POST)
# VALUES 배열: 6개 요소 = [Dx, Dy, Dz, Rx, Ry, Rz]
sdsp_data = {
    "Assign": {
        "10": {   # 노드 10번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "STL",        # 침하 하중 케이스
                    "GROUP_NAME": "",
                    "VALUES": [
                        {"OPT_FLAG": True,  "DISPLACEMENT": -0.025},  # Dx = -25mm
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Dy (미사용)
                        {"OPT_FLAG": True,  "DISPLACEMENT": -0.050},  # Dz = -50mm
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Rx (미사용)
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Ry (미사용)
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Rz (미사용)
                    ]
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/SDSP", sdsp_data)

# 조회
all_sdsp = midas_api("GET", "/db/SDSP")

# 삭제
midas_api("DELETE", "/db/SDSP", {"Assign": {"10": {}}})
```

---

## 6. /db/NMAS — Nodal Masses<a id="db-nmas"></a>

> Defines lumped masses at nodes. The key is the **node number**.

**Input URI:** `{base url}/db/NMAS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "mX": 1,
      "mY": 2,
      "mZ": 3,
      "rmX": 4,
      "rmY": 5,
      "rmZ": 6
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Translational Lumped Mass in GCS X-direction | `"mX"` | Number | - | **Required** |
| 2 | Translational Lumped Mass in GCS Y-direction | `"mY"` | Number | 0 | Optional |
| 3 | Translational Lumped Mass in GCS Z-direction | `"mZ"` | Number | 0 | Optional |
| 4 | Rotational Mass Moment of Inertia about GCS X-axis | `"rmX"` | Number | 0 | Optional |
| 5 | Rotational Mass Moment of Inertia about GCS Y-axis | `"rmY"` | Number | 0 | Optional |
| 6 | Rotational Mass Moment of Inertia about GCS Z-axis | `"rmZ"` | Number | 0 | Optional |

### Python Example

```python
# 노드 질량 정의 (POST)
nmas_data = {
    "Assign": {
        "1":  {"mX": 500.0, "mY": 500.0, "mZ": 500.0, "rmX": 0.0, "rmY": 0.0, "rmZ": 0.0},
        "5":  {"mX": 750.0, "mY": 750.0, "mZ": 750.0, "rmX": 0.0, "rmY": 0.0, "rmZ": 0.0},
        "10": {"mX": 1000.0, "mY": 1000.0, "mZ": 1000.0,
               "rmX": 250.0, "rmY": 250.0, "rmZ": 500.0},
    }
}
result = midas_api("POST", "/db/NMAS", nmas_data)

# 조회
all_nmas = midas_api("GET", "/db/NMAS")

# 삭제
midas_api("DELETE", "/db/NMAS", {"Assign": {"5": {}}})
```

---

## 7. /db/LTOM — Loads to Masses<a id="db-ltom"></a>

> Settings for converting the loads of existing load cases to masses.

**Input URI:** `{base url}/db/LTOM`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "DIR": "XYZ",
      "bNODAL": true,
      "bBEAM": true,
      "bFLOOR": true,
      "bPRES": true,
      "GRAV": 9.806,
      "vLC": [
        {"LCNAME": "D",  "FACTOR": 1.0},
        {"LCNAME": "L",  "FACTOR": 0.5}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Mass Direction · X: "X" · Y: "Y" · Z: "Z" · X, Y: "XY" · Y, Z: "YZ" · X, Z: "XZ" · X, Y, Z: "XYZ" | `"DIR"` | String | - | **Required** |
| 2 | Nodal Load | `"bNODAL"` | Boolean | false | Optional |
| 3 | Beam Load | `"bBEAM"` | Boolean | false | Optional |
| 4 | Floor Load | `"bFLOOR"` | Boolean | false | Optional |
| 5 | Pressure (Hydrostatic) | `"bPRES"` | Boolean | false | Optional |
| 6 | Gravity Acceleration | `"GRAV"` | Number | 0 | Optional |
| 7 | Load Case List · Insert the data as an object | `"vLC"` | Array \[Object\] | - | **Required** |
| (1) | Load Case Name | `"LCNAME"` | String | - | Required |
| (2) | Scale Factor | `"FACTOR"` | Number | - | Required |

### Python Example

```python
# 하중→질량 변환 설정 (POST)
ltom_data = {
    "Assign": {
        "1": {
            "DIR": "XYZ",        # 3방향 변환
            "bNODAL": True,      # 노드 집중하중 포함
            "bBEAM": True,       # 보 하중 포함
            "bFLOOR": True,      # 바닥 하중 포함
            "bPRES": False,      # 수압 제외
            "GRAV": 9.806,       # 중력 가속도 (m/s²)
            "vLC": [
                {"LCNAME": "DL", "FACTOR": 1.0},   # 사하중 100%
                {"LCNAME": "LL", "FACTOR": 0.25},  # 활하중 25%
            ]
        }
    }
}
result = midas_api("POST", "/db/LTOM", ltom_data)

# 조회
all_ltom = midas_api("GET", "/db/LTOM")

# 삭제
midas_api("DELETE", "/db/LTOM", {"Assign": {"1": {}}})
```

---

## 8. /db/NBOF — Nodal Body Force<a id="db-nbof"></a>

> Calculates and applies inertia forces (body forces) from nodal masses, load-to-mass conversion and structural mass.

**Input URI:** `{base url}/db/NBOF`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure (node list method)

```json
{
  "Assign": {
    "1": {
      "LCNAME": "E",
      "OPT_USE_GROUP": false,
      "KEY_NODE_ITEMS": [12, 42, 39, 40, 11, 41],
      "OPT_NODAL_MASS": true,
      "OPT_LOAD_TO_MASS": true,
      "OPT_STRUCT_MASS": true,
      "X": 10,
      "Y": 20,
      "Z": 30
    }
  }
}
```

### Request body structure (structure group method)

```json
{
  "Assign": {
    "2": {
      "LCNAME": "E",
      "OPT_USE_GROUP": true,
      "GROUP_NAME": "CrossBeam",
      "OPT_NODAL_MASS": true,
      "OPT_LOAD_TO_MASS": true,
      "OPT_STRUCT_MASS": true,
      "X": 10,
      "Y": 0,
      "Z": 0
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | - | Required |
| 2 | Nodal Mass | `"OPT_NODAL_MASS"` | Boolean | false | Optional |
| 3 | Load to Mass | `"OPT_LOAD_TO_MASS"` | Boolean | false | Optional |
| 4 | Structure Mass | `"OPT_STRUCT_MASS"` | Boolean | false | Optional |
| 5 | X-dir. Force Factor | `"X"` | Number | - | Required |
| 6 | Y-dir. Force Factor | `"Y"` | Number | 0 | Optional |
| 7 | Z-dir. Force Factor | `"Z"` | Number | 0 | Optional |
| 8 | Structure Group Option | `"OPT_USE_GROUP"` | Boolean | false | Optional |
| **OPT_USE_GROUP = true** | | | | | |
| 9 | Structure Group Name | `"GROUP_NAME"` | String | - | - |
| **OPT_USE_GROUP = false** | | | | | |
| 9 | Node No. List | `"KEY_NODE_ITEMS"` | Array \[Integer\] | - | - |

### Python Example

```python
# 노드 체적력 부가 (POST)
nbof_data = {
    "Assign": {
        "1": {
            "LCNAME": "EX",              # 지진 하중 케이스
            "OPT_USE_GROUP": False,
            "KEY_NODE_ITEMS": [1, 2, 3, 4, 5],  # 적용 노드 목록
            "OPT_NODAL_MASS": True,
            "OPT_LOAD_TO_MASS": True,
            "OPT_STRUCT_MASS": True,
            "X": 1.0,    # X방향 계수 (지진 가속도 계수)
            "Y": 0.0,
            "Z": 0.0
        }
    }
}
result = midas_api("POST", "/db/NBOF", nbof_data)

# 조회
all_nbof = midas_api("GET", "/db/NBOF")

# 삭제
midas_api("DELETE", "/db/NBOF", {"Assign": {"1": {}}})
```

---

## 9. /db/PSLT — Define Pressure Load Type<a id="db-pslt"></a>

> Defines pressure load types applied to element faces/edges. They are then assigned to elements with `/db/PRES`.

**Input URI:** `{base url}/db/PSLT`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure (Plate Face – Uniform)

```json
{
  "Assign": {
    "1": {
      "NAME": "PlateUniform",
      "DESC": "Plate/PlaneStress(Face)",
      "ELEM_TYPE": "Plate/PlaneStress(Face)",
      "PRESSURE_LOAD_ITEMS": [
        {"LOADCASENAME": "DC", "LOADTYPE": "Uniform", "LOAD_P1": -20},
        {"LOADCASENAME": "DW", "LOADTYPE": "Linear",
         "LOAD_P1": -1, "LOAD_P2": -2, "LOAD_P3": -3, "LOAD_P4": -4}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Pressure Load Type Name | `"NAME"` | String | - | Required |
| 2 | Description | `"DESC"` | String | - | Required |
| 3 | Element Type · "Plate/Plane Stress (Face)" · "Plate/Plane Stress (Edge)" · "Solid (Face)" · "Plane Strain (Edge)" · "Axisymmetric (Edge)" · "Wall (Edge)" | `"ELEM_TYPE"` | String | - | **Required** |
| 4 | Pressure Load · Insert the data as an object | `"PRESSURE_LOAD_ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Load Case Name | `"LOADCASENAME"` | String | - | Required |
| (2) | Load Type · "Uniform" · "Linear" | `"LOADTYPE"` | String | - | **Required** |
| (3) | Load: P1 ¹⁾ | `"LOAD_P1"` | Number | - | **Required** |
| (4) | Load: P2 ¹⁾ | `"LOAD_P2"` | Number | 0 | Optional |
| (5) | Load: P3 ¹⁾ | `"LOAD_P3"` | Number | 0 | Optional |
| (6) | Load: P4 ¹⁾ | `"LOAD_P4"` | Number | 0 | Optional |

> ¹⁾ Availability of P1~P4 by Element Type (O=used, -=not used):

| Element Type | Load Type | P1 | P2 | P3 | P4 |
|---|---|:---:|:---:|:---:|:---:|
| `"Plate/Plane Stress (Face)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | O | O |
| `"Plate/Plane Stress (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Solid (Face)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | O | O |
| `"Plane Strain (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Axisymmetric (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Wall (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |

### Python Example

```python
# 압력 하중 타입 정의 (POST)
pslt_data = {
    "Assign": {
        "1": {
            "NAME": "WaterPressure",
            "DESC": "Hydrostatic water pressure on wall",
            "ELEM_TYPE": "Plate/PlaneStress(Face)",
            "PRESSURE_LOAD_ITEMS": [
                {
                    "LOADCASENAME": "WP",   # Ground Water Pressure 케이스
                    "LOADTYPE": "Uniform",
                    "LOAD_P1": -25.0        # -25 kN/m²
                }
            ]
        },
        "2": {
            "NAME": "EarthPressureWall",
            "DESC": "Linear earth pressure on retaining wall (edge)",
            "ELEM_TYPE": "Plate/PlaneStress(Edge)",
            "PRESSURE_LOAD_ITEMS": [
                {
                    "LOADCASENAME": "EP",
                    "LOADTYPE": "Linear",
                    "LOAD_P1": 0.0,         # 상단 (top) 압력
                    "LOAD_P2": -40.0        # 하단 (bottom) 압력
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/PSLT", pslt_data)

# 조회
all_pslt = midas_api("GET", "/db/PSLT")

# 삭제
midas_api("DELETE", "/db/PSLT", {"Assign": {"2": {}}})
```

<!-- om-fields:35953165879833 -->
**Additional fields from the OM source — Define Pressure Load Type ([35953165879833](https://support.midasuser.com/hc/en-us/articles/35953165879833))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (1) | Load Case Name | `"CMD"` | String | 0 | **Required** |

<!-- /om-fields -->


---

## 10. /db/PRES — Assign Pressure Loads<a id="db-pres"></a>

> Assigns pressure load types defined in `/db/PSLT` to actual elements. The key is the **element number**.

**Input URI:** `{base url}/db/PRES`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure (Plate Face)

```json
{
  "Assign": {
    "116": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Element_Type1",
          "GROUP_NAME": "",
          "CMD": "PRES",
          "ELEM_TYPE": "PLATE",
          "FACE_EDGE_TYPE": "FACE",
          "DIRECTION": "LZ",
          "FORCES": [-10, 0, 0, 0, 0]
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Pressure Loads · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Command Type · Pressure Loads: "PRES" | `"CMD"` | String | `"PRES"` | Optional |
| (5) | Element Type · Plate/Plane Stress: "PLATE" · Solid: "SOLID" · Plane Strain: "PLANE" · Axisymmetric: "PLANE" · Wall: "PLATE" | `"ELEM_TYPE"` | String | `"PLATE"` | Optional |
| (6) | Pressure Type · Pressure Face: "FACE" · Pressure Edge: "EDGE" · Solid: "PRES" | `"FACE_EDGE_TYPE"` | String | - | **Required** |
| (7) | Direction ¹⁾ · Normal: "NORMAL" · Local x: "LX" · Local y: "LY" · Local z: "LZ" · Global X: "GX" · Global Y: "GY" · Global Z: "GZ" · Vector: "VECTOR" | `"DIRECTION"` | String | `"NORMAL"` | Optional |
| (8) | Vector · if "DIRECTION" is "VECTOR" · [X, Y, Z] | `"VECTORS"` | Array \[Number, 3\] | - | Optional |
| (9) | Projection Option · GX, GY, GZ only | `"OPT_PROJECTION"` | Boolean | false | Optional |
| (10) | Element Type: Solid · Face #1: 1 · Face #2: 2 · Face #3: 3 · Face #4: 4 · Face #5: 5 · Face #6: 6 Element Type: Plate/Plane · Edge #1: 1 · Edge #2: 2 · Edge #3: 3 · Edge #4: 4 | `"EDGE_FACE"` | Integer | - | **Required** |
| **FACE_EDGE_TYPE = "FACE" or "PRES"** | | | | | |
| (11) | [When Pressure Type, "FACE_EDGE_TYPE" is "FACE" or "PRES"] Uniform Load · [PU, 0, 0, 0, 0] Linear Load · [0, P1, P2, P3, P4] | `"FORCES"` | Array \[Number, 5\] | - | **Required** |
| **FACE_EDGE_TYPE = "EDGE"** | | | | | |
| (11) | [When Pressure Type, "FACE_EDGE_TYPE" is "EDGE"] Uniform Load · [EPU, 0, 0] Linear Load · [0, EP1, EP2] | `"EDGE_LOADS"` | Array \[Number, 3\] | - | **Required** |

> Direction support matrix:

| ELEM_TYPE | FACE_EDGE_TYPE | NORMAL | LX | LY | LZ | GX | GY | GZ | VECTOR |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `"PLATE"` | `"FACE"` | - | O | O | O | O | O | O | O |
| `"PLATE"` | `"EDGE"` | O | O | O | O | O | O | O | O |
| `"SOLID"` | `"PRES"` | O | O | O | O | O | O | O | O |
| `"PLANE"` | `"EDGE"` | O | O | O | O | - | - | - | O |

### Python Example

```python
# 압력 하중 할당 (POST)
pres_data = {
    "Assign": {
        "116": {   # 요소 116번 (Plate 요소)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "WP",
                    "GROUP_NAME": "",
                    "CMD": "PRES",
                    "ELEM_TYPE": "PLATE",
                    "FACE_EDGE_TYPE": "FACE",
                    "DIRECTION": "NORMAL",   # 면 법선 방향
                    "EDGE_FACE": 1,
                    "FORCES": [-25.0, 0, 0, 0, 0]  # 균일 -25 kN/m²
                }
            ]
        },
        "320": {   # Solid 요소
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "EP",
                    "GROUP_NAME": "",
                    "CMD": "PRES",
                    "ELEM_TYPE": "SOLID",
                    "FACE_EDGE_TYPE": "PRES",
                    "DIRECTION": "NORMAL",
                    "EDGE_FACE": 1,          # Face #1
                    "FORCES": [0, -10, -30, -30, -10]  # 선형 압력
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/PRES", pres_data)

# 조회
all_pres = midas_api("GET", "/db/PRES")

# 삭제
midas_api("DELETE", "/db/PRES", {"Assign": {"116": {}}})
```

<!-- om-fields:35953322434457 -->
**Additional fields from the OM source — Assign Pressure Loads ([35953322434457](https://support.midasuser.com/hc/en-us/articles/35953322434457))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys only in the Schema or request examples (may include typos in the source): `PSLT_KEY`

<!-- /om-fields -->


---

## 11. /db/PNLD — Define Plane Load Type<a id="db-pnld"></a>

> Defines plane load types (point, line, area). They are then assigned to elements with `/db/PNLA`.

**Input URI:** `{base url}/db/PNLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure (Point Load)

```json
{
  "Assign": {
    "1": {
      "NAME": "Point_examples",
      "DESC": "API_example",
      "LTYPE": "POINT",
      "POINTLOAD": [
        {"X": 0, "Y": 0, "F": -10},
        {"X": 1, "Y": -1, "F": 10.5}
      ],
      "COPY_X": [5, 5, 5],
      "COPY_Y": [3, 3]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Type Name | `"NAME"` | String | - | Required |
| 2 | Description | `"DESC"` | String | Blank | Optional |
| 3 | Load Type · Point: "POINT" · Line: "LINE" · Area: "AREA" | `"LTYPE"` | String | - | **Required** |
| 4 | Copy in X-Direction | `"COPY_X"` | Array \[Number\] | - | Required |
| 5 | Copy in Y-Direction | `"COPY_Y"` | Array \[Number\] | - | Required |
| 6 | Sequence Number (Unique) | `"SEQ"` | Integer | Auto | Optional |
| **LTYPE = "POINT"** | | | | | |
| 7 | [Only for Point Loads] Point Loads · Insert the data as an object | `"POINTLOAD"` | Array \[Object\] | - | **Required** |
| (1) | Point X | `"X"` | Number | 0 | Optional |
| (2) | Point Y | `"Y"` | Number | 0 | Optional |
| (3) | Force | `"F"` | Number | 0 | Optional |
| **LTYPE = "LINE"** | | | | | |
| 7 | Line Loads | `"LINELOAD"` | Object | - | Required |
| (1) | Uniform (true) / Trapezoidal (false) | `"bUNIFORM"` | Boolean | true | Optional |
| (2) | [Only for Line Loads] Coordinates of X1, X2 · [X1, X2] | `"X"` | Array \[Number, 2\] | 0 | Optional |
| (3) | [Only for Line Loads] Coordinates of Y1, Y2 · [Y1, Y2] | `"Y"` | Array \[Number, 2\] | 0 | Optional |
| (4) | [Only for Line Loads] Force · Uniform: [F1] · Trapezoidal: [F1, F2] | `"F"` | Array \[Number, 2\] | 0 | Optional |
| **LTYPE = "AREA"** | | | | | |
| 7 | Area Loads | `"AREALOAD"` | Object | - | Required |
| (1) | Uniform (true) / Trapezoidal (false) | `"bUNIFORM"` | Boolean | false | Optional |
| (2) | [Only for Area Loads] Points · 3 points: true · 4 points: false | `"b3PNT"` | Boolean | false | Optional |
| (3) | [Only for Area Loads] Coordinates of X1, X2, X3, X4 · [X1, X2, X3, X4] | `"X"` | Array \[Number, 4\] | 0 | Optional |
| (4) | [Only for Area Loads] Coordinates of Y1, Y2, Y3, Y4 · [Y1, Y2, Y3, Y4] | `"Y"` | Array \[Number, 4\] | 0 | Optional |
| (5) | [Only for Area Loads] Load · Uniform: [F1] · Trapezoidal: [F1, F2, F3, F4] | `"LOAD"` | Array \[Number, 4\] | 0 | Optional |

### Python Example

```python
# 평면 하중 타입 정의 (POST) — 균일 면 하중
pnld_data = {
    "Assign": {
        "1": {
            "NAME": "UniformAreaLoad",
            "DESC": "Uniform load on floor area",
            "LTYPE": "AREA",
            "COPY_X": [0],    # 복사 없음
            "COPY_Y": [0],
            "AREALOAD": {
                "bUNIFORM": True,    # 균일 하중
                "b3PNT": False,      # 4점 정의
                "X": [0, 5, 5, 0],  # 가로 5m
                "Y": [0, 0, 4, 4],  # 세로 4m
                "LOAD": [-5.0, -5.0, -5.0, -5.0]  # -5 kN/m²
            }
        },
        "2": {
            "NAME": "LineLoadOnEdge",
            "DESC": "Line load along beam edge",
            "LTYPE": "LINE",
            "COPY_X": [0],
            "COPY_Y": [0],
            "LINELOAD": {
                "bUNIFORM": True,
                "X": [0, 6],     # X: 0~6m
                "Y": [0, 0],     # Y: 고정
                "F": [-10.0]     # -10 kN/m 균일
            }
        }
    }
}
result = midas_api("POST", "/db/PNLD", pnld_data)

# 조회
all_pnld = midas_api("GET", "/db/PNLD")

# 삭제
midas_api("DELETE", "/db/PNLD", {"Assign": {"2": {}}})
```

---

## 12. /db/PNLA — Assign Plane Loads<a id="db-pnla"></a>

> Assigns plane load types defined in `/db/PNLD` to actual elements with a coordinate system.

**Input URI:** `{base url}/db/PNLA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "LCNAME": "AssignPlaneExample",
      "PNLD_KEY": 1,
      "ELEM_TYPE": "PLATE",
      "POINT_ORIGIN": [18, 2, 0],
      "AXIS_X": [19, 2, 0],
      "AXIS_Y": [19, 3, 0],
      "TOL": 0.0009144,
      "SELECT_TYPE": "ON_PLANE",
      "LOAD_DIR": "GLOBAL_Z",
      "PROJECT_TYPE": "NO"
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | - | Required |
| 2 | Load Group Name | `"LOAD_GROUP"` | String | - | Required |
| 3 | Defined Plane Load Key | `"PNLD_KEY"` | Integer | - | Required |
| 4 | Element Type (`"PLATE"` / `"SOLID"`) | `"ELEM_TYPE"` | String | - | Required |
| 5 | First Point (Origin) · [x, y, z] | `"POINT_ORIGIN"` | Array \[Number, 3\] | - | **Required** |
| 6 | Second Point (on x Axis) · [x, y, z] | `"AXIS_X"` | Array \[Number, 3\] | - | **Required** |
| 7 | Third Point (on x-y Plane) · [x, y, z] | `"AXIS_Y"` | Array \[Number, 3\] | - | **Required** |
| 8 | Tolerance | `"TOL"` | Number | - | Required |
| 9 | Element Selection (`"ON_PLANE"` / `"IN_GROUP"`) | `"SELECT_TYPE"` | String | - | Required |
| 10 | Load Direction · Normal (Loading Plane): "NORMAL_PLANE" · Normal (Element): "NORMAL_ELEM" · Global X: "GLOBAL_X" · Global Y: "GLOBAL_Y" · Global Z: "GLOBAL_Z" | `"LOAD_DIR"` | String | - | **Required** |
| 11 | Projection Type · No: "NO" · Load Direction: "LOAD_DIR" · Loading Plane: "LOAD_PLANE" | `"PROJECT_TYPE"` | String | - | **Required** |
| 12 | Description | `"DESC"` | String | Blank | Optional |
| **ELEM_TYPE = "PLATE"** | | | | | |
| 13 | Node Defining Loading Area | `"bDEFINE_NODE"` | Boolean | false | Optional |
| 14 | Loading Boundary Connecting Node | `"CONNECT_NODE"` | Array \[Integer, 15\] | - | Optional |
| **SELECT_TYPE = "IN_GROUP"** | | | | | |
| 13 | Element Group Name | `"ELEM_GROUP"` | String | - | Optional |
| **ELEM_TYPE = "SOLID"** | | | | | |
| 14 | [When Element Select Type, "ELEM_TYPE" is "SOLID"] Solid Face No. (1~6) · Face #1: 1 · Face #2: 2 · Face #3: 3 · Face #4: 4 · Face #5: 5 · Face #6: 6 | `"FACE_NO"` | Integer | - | Optional |

> ⚠️ **Recheck, 2026-09-28 — existing error unresolved + new error found.** The 2026-09-01 update corrected the Key typo in the `ELEM_TYPE = "SOLID"` condition row (`"SELECT_TYPE"` → `"ELEM_TYPE"`), but **the description text of the same row still reads `Element Select Type`** (verbatim: `When Element Select Type, "ELEM_TYPE" is "SOLID"`). The first condition row of the same table, `When Element Type, "ELEM_TYPE" is "PLATE"`, is correct, so only this row's wording is still not fully corrected.
>
> **New regression — the Key of the `SELECT_TYPE = "IN_GROUP"` condition row is corrupted.** As of 2026-09-06 it read `When Element Select Type, "SELECT_TYPE" is "IN_GROUP"` with the correct Key `SELECT_TYPE`, but the 2026-09-28 recheck shows **the Key changed to `"ELEM_TYPE"`** (`When Element Select Type, "ELEM_TYPE" is "IN_GROUP"` — `IN_GROUP` is a value of `SELECT_TYPE`, not of `ELEM_TYPE`, so it makes no sense). Both the Korean and English pages are corrupted the same way. The table above is corrected to `SELECT_TYPE` based on the actual schema and the description of No. 9 in the Specifications table (`SELECT_TYPE` = Element Selection Type).

### Python Example

```python
# 평면 하중 할당 (POST)
pnla_data = {
    "Assign": {
        "1": {
            "LCNAME": "LL",
            "LOAD_GROUP": "LiveLoadGroup",
            "PNLD_KEY": 1,                   # PNLD에서 정의한 키
            "ELEM_TYPE": "PLATE",
            "POINT_ORIGIN": [0.0, 0.0, 3.0], # 하중 평면 원점
            "AXIS_X":       [1.0, 0.0, 3.0], # x축 방향 정의점
            "AXIS_Y":       [1.0, 1.0, 3.0], # x-y 평면 정의점
            "TOL": 0.001,
            "SELECT_TYPE": "ON_PLANE",
            "LOAD_DIR": "GLOBAL_Z",
            "PROJECT_TYPE": "NO",
            "DESC": "3층 바닥 활하중"
        }
    }
}
result = midas_api("POST", "/db/PNLA", pnla_data)

# 조회
all_pnla = midas_api("GET", "/db/PNLA")

# 삭제
midas_api("DELETE", "/db/PNLA", {"Assign": {"1": {}}})
```

---

## 13. /db/FBLD — Define Floor Load Type<a id="db-fbld"></a>

> Defines Floor Load Types. Holds area load values per load case.

**Input URI:** `{base url}/db/FBLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "NAME": "Floor_example",
      "DESC": "",
      "ITEM": [
        {"LCNAME": "DC",  "FLOOR_LOAD": 10, "OPT_SUB_BEAM_WEIGHT": true},
        {"LCNAME": "DW",  "FLOOR_LOAD": 20, "OPT_SUB_BEAM_WEIGHT": true}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Floor Load Type Name | `"NAME"` | String | - | Required |
| 2 | Description | `"DESC"` | String | Blank | Optional |
| 3 | Floor Loads · Insert the data as an object | `"ITEM"` | Array \[Object\] | - | **Required** |
| (1) | Load Case Name | `"LCNAME"` | String | - | Required |
| (2) | Floor Load | `"FLOOR_LOAD"` | Number | - | **Required** |
| (3) | Consider Sub Beam Weight | `"OPT_SUB_BEAM_WEIGHT"` | Boolean | false | Optional |

### Python Example

```python
# 바닥 하중 타입 정의 (POST)
fbld_data = {
    "Assign": {
        "1": {
            "NAME": "TypicalFloor",
            "DESC": "일반 층 사하중 + 활하중",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 4.0,  "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 2.5,  "OPT_SUB_BEAM_WEIGHT": False},
            ]
        },
        "2": {
            "NAME": "RoofFloor",
            "DESC": "옥상 하중",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 3.5,  "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 1.0,  "OPT_SUB_BEAM_WEIGHT": False},
                {"LCNAME": "S",  "FLOOR_LOAD": 0.5,  "OPT_SUB_BEAM_WEIGHT": False},
            ]
        }
    }
}
result = midas_api("POST", "/db/FBLD", fbld_data)

# 조회
all_fbld = midas_api("GET", "/db/FBLD")

# 삭제
midas_api("DELETE", "/db/FBLD", {"Assign": {"2": {}}})
```

---

## 14. /db/FBLA — Assign Floor Loads<a id="db-fbla"></a>

> Assigns floor load types defined in `/db/FBLD` to an area made up of nodes.

**Input URI:** `{base url}/db/FBLA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure (One-Way distribution)

```json
{
  "Assign": {
    "1": {
      "FLOOR_LOAD_TYPE_NAME": "Floor_example",
      "FLOOR_DIST_TYPE": 1,
      "LOAD_ANGLE": 0,
      "SUB_BEAM_NUM": 2,
      "SUB_BEAM_ANGLE": 90,
      "UNIT_SELF_WEIGHT": 10,
      "DIR": "GZ",
      "OPT_PROJECTION": false,
      "DESC": "",
      "OPT_EXCLUDE_INNER_ELEM_AREA": true,
      "GROUP_NAME": "LoadGroup2",
      "NODES": [508, 509, 511, 510]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Floor Load Type Name | `"FLOOR_LOAD_TYPE_NAME"` | String | - | Required |
| 2 | Distribution Type · One Way: 1 · Two Way: 2 · Polygon-Centroid: 3 · Polygon-Length: 4 | `"FLOOR_DIST_TYPE"` | Integer | - | **Required** |
| 3 | Load Direction · Local x: "LX" · Local y: "LY" · Local z: "LZ" · Global X: "GX" · Global Y: "GY" · Global Z: "GZ" | `"DIR"` | String | `"LX"` | Optional |
| 4 | Projection Boolean | `"OPT_PROJECTION"` | Boolean | false | Optional |
| 5 | Description | `"DESC"` | String | Blank | Optional |
| 6 | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| 7 | Nodes defining Loading Area | `"NODES"` | Array \[Integer\] | - | Required |
| **FLOOR_DIST_TYPE = 1** | | | | | |
| 8 | [When Distribution Type, "FLOOR_DIST_TYPE" is 1] Load Angle(A1) | `"LOAD_ANGLE"` | Number | 0 | Optional |
| **FLOOR_DIST_TYPE = 2** | | | | | |
| 8 | [When Distribution Type, "FLOOR_DIST_TYPE" is 2] Allow Polygon Type Unit Angle | `"OPT_ALLOW_POLYGON_TYPE_UNIT_AREA"` | Boolean | false | Optional |
| **FLOOR_DIST_TYPE = 1 or 2** | | | | | |
| 9 | Exclude Inner Element of Area | `"OPT_EXCLUDE_INNER_ELEM_AREA"` | Boolean | false | Optional |
| 10 | No. of Sub Beams | `"SUB_BEAM_NUM"` | Integer | 0 | Optional |
| 11 | Sub-Beam Angle (A2) | `"SUB_BEAM_ANGLE"` | Number | 0 | Optional |
| 12 | Unit Self Weight | `"UNIT_SELF_WEIGHT"` | Number | 0 | Optional |

### Python Example

```python
# 바닥 하중 할당 (POST)
fbla_data = {
    "Assign": {
        "1": {
            "FLOOR_LOAD_TYPE_NAME": "TypicalFloor",  # FBLD에서 정의한 이름
            "FLOOR_DIST_TYPE": 2,    # Two Way 배분
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "DESC": "3층 바닥 영역",
            "GROUP_NAME": "FloorLoads",
            "NODES": [101, 102, 103, 104],  # 바닥 영역 노드
            "SUB_BEAM_NUM": 0,
            "UNIT_SELF_WEIGHT": 0.0
        },
        "2": {
            "FLOOR_LOAD_TYPE_NAME": "RoofFloor",
            "FLOOR_DIST_TYPE": 3,    # Polygon-Centroid
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "DESC": "옥상 영역",
            "GROUP_NAME": "RoofLoads",
            "NODES": [201, 202, 203, 204, 205]
        }
    }
}
result = midas_api("POST", "/db/FBLA", fbla_data)

# 조회
all_fbla = midas_api("GET", "/db/FBLA")

# 삭제
midas_api("DELETE", "/db/FBLA", {"Assign": {"2": {}}})
```

<!-- om-fields:35953653792665 -->
**Additional fields from the OM source — Assign Floor Loads ([35953653792665](https://support.midasuser.com/hc/en-us/articles/35953653792665))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 12 | [When Distribution Type, "FLOOR_DIST_TYPE" is 1 or 2] Unit Self Weight | `"UNIT_SELF_WIEGHT"` | Number | 0 | Optional |

<!-- /om-fields -->


---

## 15. /db/FMLD — Finishing Material Loads<a id="db-fmld"></a>

> Defines Finishing Material Loads around column/beam elements. The key is the **element number**.

**Input URI:** `{base url}/db/FMLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "448": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "FMLD_examples",
          "GROUP_NAME": "LoadGroups",
          "COVERING_TYPE": "ENVELOP",
          "COVERING_RANGE": ["HALF", "HALF", "FULL", "FULL"],
          "THICKNESS": 0.2,
          "DENSITY": 24.5,
          "DIR": "GZ",
          "SCALE_FACTOR": 1.0
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Finishing Material Loads · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Covering Type · Envelop: "ENVELOP" · Fill: "FILL" · Surround: "SURROUND" | `"COVERING_TYPE"` | String | `"ENVELOP"` | Optional |
| (5) | Covering Range · Full: "FULL" · Half: "HALF" · [+x dir. face, -y dir. face, -x dir. face, +y dir. face] | `"COVERING_RANGE"` | Array \[String, 4\] | - | **Required** |
| (6) | Covering Thickness (d) | `"THICKNESS"` | Number | 0 | Optional |
| (7) | Filling Property (Density) | `"DENSITY"` | Number | 0 | Optional |
| (8) | Direction · Global X: "GX" · Global Y: "GY" · Global Z: "GZ" | `"DIR"` | String | `"GZ"` | Optional |
| (9) | Scale Factor | `"SCALE_FACTOR"` | Number | 0 | Required |

### Python Example

```python
# 마감재 하중 정의 (POST)
fmld_data = {
    "Assign": {
        "200": {   # 요소 200번 (기둥)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "DL",
                    "GROUP_NAME": "",
                    "COVERING_TYPE": "ENVELOP",   # 외피형
                    "COVERING_RANGE": ["FULL", "FULL", "FULL", "FULL"],  # 4면 전체
                    "THICKNESS": 0.05,     # 50mm 마감재
                    "DENSITY": 20.0,       # 20 kN/m³
                    "DIR": "GZ",
                    "SCALE_FACTOR": 1.0
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/FMLD", fmld_data)

# 조회
all_fmld = midas_api("GET", "/db/FMLD")

# 삭제
midas_api("DELETE", "/db/FMLD", {"Assign": {"200": {}}})
```

---

## 16. /db/POSP — Parameter of Soil Properties<a id="db-posp"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `ITEMS` type (document `Array [Object]`, official table `Arrary [Object]`) — Arrary in the official table is a misspelling, and the request example of the same article uses an array of objects.

> Defines the soil property parameters used for earth pressure calculation.

**Input URI:** `{base url}/db/POSP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "NAME": "Soil-1",
      "DESC": "",
      "OPT_USE_N": false,
      "GROUND_LEVEL": 6,
      "BEDROCK_LEVEL": -21,
      "FOOTING_LEVEL": -17.5,
      "ITEMS": [
        {"HEIGHT": 7,  "ANGLE_OR_N": 30, "DENSITY": 17, "VS": 160, "KH": 11449, "DISP": 0.001},
        {"HEIGHT": 1,  "ANGLE_OR_N": 30, "DENSITY": 17, "VS": 160, "KH": 11449, "DISP": 0.001}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Parameters of Soil Properties Name | `"NAME"` | String | - | **Required** |
| 2 | Description | `"DESC"` | String | Blank | Optional |
| 3 | Use N Value · True : Use N Value of soil · False : Internal friction angle of soil | `"OPT_USE_N"` | Number | false | Optional |
| 4 | Level of ground surface | `"GROUND_LEVEL"` | Number | - | **Required** |
| 5 | Level of Bedrock | `"BEDROCK_LEVEL"` | Number | - | Required |
| 6 | Level of footing bottom | `"FOOTING_LEVEL"` | Number | - | **Required** |
| 7 | Soil Characteristic · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Soil layer thickness | `"HEIGHT"` | Number | - | **Required** |
| (2) | Internal friction angle of soil or N Value | `"ANGLE_OR_N"` | Number | - | **Required** |
| (3) | Unit volume weight of soil | `"DENSITY"` | Number | - | **Required** |
| (4) | Shear Wave Velocity | `"VS"` | Number | - | Required |
| (5) | Coeff.of Horizontal Ground Reaction | `"KH"` | Number | - | **Required** |
| (6) | Relative Displacement | `"DISP"` | Number | - | Required |

### Python Example

```python
# 지반 특성 파라미터 정의 (POST)
posp_data = {
    "Assign": {
        "1": {
            "NAME": "SiteA-Soil",
            "DESC": "A 부지 지반 특성",
            "OPT_USE_N": False,       # 내부마찰각 기준
            "GROUND_LEVEL": 0.0,      # GL±0
            "BEDROCK_LEVEL": -25.0,   # 기반암 GL-25m
            "FOOTING_LEVEL": -10.0,   # 기초저면 GL-10m
            "ITEMS": [
                # [층두께, 내부마찰각(°), 단위중량(kN/m³), 전단파속도, 수평지반반력계수, 상대변위]
                {"HEIGHT": 5.0,  "ANGLE_OR_N": 28, "DENSITY": 17.0, "VS": 150, "KH": 10000, "DISP": 0.001},
                {"HEIGHT": 5.0,  "ANGLE_OR_N": 32, "DENSITY": 18.0, "VS": 200, "KH": 20000, "DISP": 0.001},
                {"HEIGHT": 15.0, "ANGLE_OR_N": 35, "DENSITY": 19.0, "VS": 300, "KH": 50000, "DISP": 0.001},
            ]
        }
    }
}
result = midas_api("POST", "/db/POSP", posp_data)

# 조회
all_posp = midas_api("GET", "/db/POSP")

# 삭제
midas_api("DELETE", "/db/POSP", {"Assign": {"1": {}}})
```

---

## 17. /db/EPST — Static Earth Pressure<a id="db-epst"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `DIR` type (document `String`, official table `Stringr`) — the spelling or brackets of the official Value type are off. Added based on the Schema and request example of the same article.
> - `EP_TYPE` type (document `String`, official table `Number`) — `Assign.1.EP_TYPE` in the request example "Import to Json" of official article 49511059178521 uses `"AT_REST"` (string).

> Calculates static earth pressure and applies it to wall elements.

**Input URI:** `{base url}/db/EPST`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "LOADCASE": "HsX(+)",
      "DIR": "XY",
      "ANGLE": 0,
      "IN_PT": [5000, 0, 0],
      "SF": 1,
      "EP_TYPE": "AT_REST",
      "SURCHARGE_LOAD": 16,
      "WATER_LEVEL": -4.7,
      "SOIL_PROP": "Soil-1",
      "SEL_TYPE": "GRUP",
      "ELEM_TYPE": "FRAME",
      "LOADING_AREA_GROUP": 1,
      "PRES_PROFILE_ITEMS": [
        {"LEVEL": 6,   "SOIL_PRES": 8,   "ADD_PRES": 0},
        {"LEVEL": -1,  "SOIL_PRES": 12,  "ADD_PRES": 0}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LOADCASE"` | String | - | Required |
| 2 | Load Direction (`"XY"` / `"NORMAL"`) | `"DIR"` | String | `"XY"` | Optional |
| 3 | Static Earth Pressure Angle | `"ANGLE"` | Number | - | Required |
| 4 | Inner Point | `"IN_PT"` | Array \[Number\] | - | Optional |
| 5 | Scale Factor | `"SF"` | Number | - | Required |
| 6 | EP Type (`"AT_REST"` / `"ACTIVE"`) | `"EP_TYPE"` | String | - | Required |
| 7 | Surcharge Load | `"SURCHARGE_LOAD"` | Number | - | Required |
| 8 | Water Level | `"WATER_LEVEL"` | Number | - | Required |
| 9 | Soil Properties Name | `"SOIL_PROP"` | String | - | Required |
| 10 | Selection Type (`"GRUP"` / `"ELEMENT"`) | `"SEL_TYPE"` | String | - | Required |
| 11 | Element Type (`"FRAME"` / `"PLANAR"`) | `"ELEM_TYPE"` | String | - | Required |
| 12 | Node List | `"NODE_LIST"` | Array(Integer) | - | Optional |
| 13 | Element List | `"ELEM_LIST"` | Array(Integer) | - | Optional |
| 14 | Loading Area Group Name | `"LOADING_AREA_GROUP"` | Integer | - | Optional |
| 15 | Pressure Profile items | `"PRES_PROFILE_ITEMS"` | Array(Object) | - | Optional |
| (1) | Level of pressure profile point | `"LEVEL"` | Number | - | Required |
| (2) | Soil pressure at level | `"SOIL_PRES"` | Number | - | Required |
| (3) | Additional pressure at level | `"ADD_PRES"` | Number | - | Required |

### Python Example

```python
# 정적 토압 부가 (POST)
epst_data = {
    "Assign": {
        "1": {
            "LOADCASE": "EP",
            "DIR": "XY",
            "ANGLE": 0.0,
            "IN_PT": [0, 0, 0],
            "SF": 1.0,
            "EP_TYPE": "AT_REST",         # 정지 토압
            "SURCHARGE_LOAD": 10.0,       # 상재하중 10 kN/m²
            "WATER_LEVEL": -5.0,          # 지하수위 GL-5m
            "SOIL_PROP": "SiteA-Soil",    # POSP에서 정의
            "SEL_TYPE": "ELEMENT",
            "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [501, 502, 503, 504],  # 대상 요소
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "SOIL_PRES": 0.0,  "ADD_PRES": 5.0},
                {"LEVEL": -5.0, "SOIL_PRES": 42.5, "ADD_PRES": 5.0},
                {"LEVEL": -10.0,"SOIL_PRES": 90.0, "ADD_PRES": 5.0},
            ]
        }
    }
}
result = midas_api("POST", "/db/EPST", epst_data)

# 조회
all_epst = midas_api("GET", "/db/EPST")

# 삭제
midas_api("DELETE", "/db/EPST", {"Assign": {"1": {}}})
```

---

## 18. /db/EPSE — Seismic Earth Pressure<a id="db-epse"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `DIR` type (document `String`, official table `Stringr`) — the spelling or brackets of the official Value type are off. Added based on the Schema and request example of the same article.

> Calculates dynamic earth pressure during an earthquake and applies it to wall elements.

**Input URI:** `{base url}/db/EPSE`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "LOADCASE": "HaX(+)",
      "DIR": "XY",
      "ANGLE": 0,
      "IN_PT": [0, 0, 0],
      "SF": 1,
      "CODE": "KDS(41-17-00:2019)",
      "SEIS_LOAD": "KDS(2019)",
      "LAYER_PARAM": "SINGLE",
      "LAYER_LV": 0,
      "SOIL_PROP": "Soil-1",
      "SEL_TYPE": "ELEMENT",
      "ELEM_TYPE": "PLANAR",
      "NODE_LIST": [3461, 3831, 4856, 5597],
      "ELEM_LIST": [18451],
      "PRES_PROFILE_ITEMS": []
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LOADCASE"` | String | - | Required |
| 2 | Load Direction · "XY" : Apply load in horizontal direction · "NORMAL" : Apply load normal to surface | `"DIR"` | String | `"XY"` | Optional |
| 3 | Seismic Earth Pressure Angle | `"ANGLE"` | Number | 0 | Optional |
| 4 | Inner Point | `"IN_PT"` | Number | - | Optional |
| 5 | Scale Factor | `"SF"` | Number | - | Optional |
| 6 | Design Code | `"CODE"` | String | - | Optional |
| 7 | Seismic Load Code | `"SEIS_LOAD"` | String | - | **Required** |
| 8 | Soil Layer Parameter · "SINGLE" :Single layer to calculate ground displacement. · "DOUBLE" :Two layers to calculate ground displacement. | `"LAYER_PARAM"` | String | `"SINGLE"` | Optional |
| 9 | Soil Second Layer Level (for Double Cosine Method) | `"LAYER_LV"` | Number | 0 | Optional |
| 10 | Parameters of Soil Properties | `"SOIL_PROP"` | String | - | **Required** |
| 11 | Selection Type · GROUP: Use Area Group from Loading Area Plane · ELEMENT: Use selected boundary elements | `"SEL_TYPE"` | String | - | **Required** |
| 12 | Element Type · FRAME: Apply loads to frame nodes · PLANAR: Apply loads to planar element nodes | `"ELEM_TYPE"` | String | `"ELEM"` | Optional |
| 13 | Node List | `"NODE_LIST"` | Array \[Integer\] | - | Optional |
| 14 | Element List | `"ELEM_LIST"` | Array(Integer) | - | Optional |
| 15 | Loading Area Group Name | `"LOADING_AREA_GROUP"` | Integer | - | Optional |
| 16 | Pressure Profile Items | `"PRES_PROFILE_ITEMS"` | Array(Object) | - | Optional |
| (1) | Level | `"LEVEL"` | Number | - | Required |
| (2) | Horizontal Coefficient KH | `"KH"` | Number | - | Required |
| (3) | Relative Displacement | `"REL_DISP"` | Number | - | Required |
| (4) | Seismic Pressure | `"SEIS_PRES"` | Number | - | Required |
| (5) | Additional Pressure | `"ADD_PRES"` | Number | - | Optional |

### Python Example

```python
# 지진 토압 부가 (POST)
epse_data = {
    "Assign": {
        "1": {
            "LOADCASE": "EEP",             # 지진 토압 하중 케이스
            "DIR": "XY",
            "ANGLE": 0.0,
            "IN_PT": [0, 0, 0],
            "SF": 1.0,
            "CODE": "KDS(41-17-00:2019)",
            "SEIS_LOAD": "KDS(2019)",       # POSL에서 정의한 이름
            "LAYER_PARAM": "SINGLE",
            "LAYER_LV": 0.0,
            "SOIL_PROP": "SiteA-Soil",
            "SEL_TYPE": "ELEMENT",
            "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [501, 502, 503],
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "KH": 0.15, "REL_DISP": 0.01, "SEIS_PRES": 12.5, "ADD_PRES": 0.0},
                {"LEVEL": -10.0,"KH": 0.15, "REL_DISP": 0.01, "SEIS_PRES": 37.5, "ADD_PRES": 0.0},
            ]
        }
    }
}
result = midas_api("POST", "/db/EPSE", epse_data)

# 조회
all_epse = midas_api("GET", "/db/EPSE")

# 삭제
midas_api("DELETE", "/db/EPSE", {"Assign": {"1": {}}})
```

---

## 19. /db/POSL — Parameter of Seismic Loads<a id="db-posl"></a>

> Defines the seismic load parameters needed for static seismic load calculation (based on KDS 41-17-00:2019).

**Input URI:** `{base url}/db/POSL`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "NAME": "KDS(2019)",
      "CODE": "KDS(41-17-00:2019)",
      "METHOD": "RES_DISP",
      "SZ": "1",
      "EPA": 0.22,
      "SC": "S1",
      "FA": 1.12,
      "FV": 0.84,
      "SDS": 0.41066666666666674,
      "SD1": 0.12319999999999999,
      "USER_GROUP": "1",
      "IF": 1.2,
      "RMF": 3
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Parameters of Seismic Earth Name | `"NAME"` | String | - | **Required** |
| 2 | Seismic Load Code | `"CODE"` | String | - | Optional |
| 3 | Seismic Calculation Method · RES_DISP: Response Displacement Method · EQV_STATIC: Equivalent Static Method | `"METHOD"` | String | - | Optional |
| 4 | Seismic Zone | `"SZ"` | String | - | Required |
| 5 | Effective Peak Ground Acceleration | `"EPA"` | Number | - | Required |
| 6 | Site Class | `"SC"` | String | - | Required |
| 7 | Short-period site coefficient | `"FA"` | Number | - | **Required** |
| 8 | Long-period Site Coefficient | `"FV"` | Number | - | Required |
| 9 | Design spectral acceleration at short period | `"SDS"` | Number | - | Required |
| 10 | Design spectral acceleration at 1-second period | `"SD1"` | Number | - | Required |
| 11 | Seismic User Group | `"USER_GROUP"` | String | - | Optional |
| 12 | Importance Factor | `"IF"` | Number | - | Required |
| 13 | Response Modification Factor | `"RMF"` | Number | - | Required |

> ⚠️ The official Specifications table describes `FV` as `Soil layer thickness` with the Required cell `Requirel`, writes the Required cell of `SDS`·`SD1`·`IF`·`RMF` as `Require`, and leaves the Required cell of `USER_GROUP` blank. The Schema of the same article writes `FV` as `Fv`, and the preceding row is `Short-period site coefficient` (Fa), so the `FV` description was treated as an error and the existing description kept. The Required cells were treated as typos and written as `Required`/`Optional`.

### Python Example

```python
# 지진 하중 파라미터 정의 (POST) — KDS 41-17-00:2019
posl_data = {
    "Assign": {
        "1": {
            "NAME": "KDS2019",
            "CODE": "KDS(41-17-00:2019)",
            "METHOD": "EQV_STATIC",    # 등가정적법
            "SZ": "1",                 # 지진구역 I
            "EPA": 0.22,               # 유효지반가속도
            "SC": "S2",                # 지반종류 (S2)
            "FA": 1.0,                 # 단주기 지반 증폭계수
            "FV": 1.4,                 # 장주기 지반 증폭계수
            "SDS": 0.2933,             # 단주기 설계스펙트럼
            "SD1": 0.1467,             # 1초 설계스펙트럼
            "USER_GROUP": "1",         # 내진등급 I
            "IF": 1.5,                 # 중요도 계수
            "RMF": 3.0                 # 반응수정계수
        }
    }
}
result = midas_api("POST", "/db/POSL", posl_data)

# 조회
all_posl = midas_api("GET", "/db/POSL")

# 삭제
midas_api("DELETE", "/db/POSL", {"Assign": {"1": {}}})
```

<!-- om-fields:49511410691609 -->
**Additional fields from the OM source — Parameter of Seismic Loads ([49511410691609](https://support.midasuser.com/hc/en-us/articles/49511410691609))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys only in the Schema or request examples (may include typos in the source): `CALC_OPT`

<!-- /om-fields -->


---

## 20. /db/SWIND — Static Wind Load<a id="db-swind"></a>

> Defines static wind loads based on KDS 41-12:2022. The Simplified / General / Vortex Shedding method is selected by `INPUT_METHOD`. Setting `WIND_CODE` to `"USER TYPE"` also allows entering wind pressure per story directly (see ADDITIONAL below).

**Input URI:** `{base url}/db/SWIND`  
**Active Methods:** `POST, GET, PUT, DELETE`

> **Note:** the URL path uses `DB/SWIND` (uppercase).

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Wind Load Code (`"KDS(41-12: 2022)"`) | `"WIND_CODE"` | string (enum) | - | Required |
| 2 | Optional description. | `"DESC"` | string | `""` | Optional |
| 3 | Scale factor for X direction. | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Scale factor for Y direction. | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | KDS(41-12:2022) wind parameters. | `"PARAMETERS"` | object | - | **Required** |
| (1) | Input method for KDS(41-12:2022) wind parameters. · 0 : Simplified Method · 1 : General Method · 2 : General Method - Vortex Shedding | `"INPUT_METHOD"` | integer (enum) | - | **Required** |
| **INPUT_METHOD = 0 (Simplified)** | | | | | |
| | Basic Wind Speed | `"WIND_SPEED"` | number | - | Required |
| | Roof Height | `"ROOF_HEIGHT"` | number | system | Optional |
| | [When INPUT_METHOD = 0] Exposure coefficient. | `"CE"` | number | 1 | Optional |
| **INPUT_METHOD = 1 (General)** | | | | | |
| | [When INPUT_METHOD = 1] Exposure category. · 0 : A · 1 : B · 2 : C · 3 : D | `"EXP_CATEGORY"` | integer (enum) | - | **Required** |
| | Basic Wind Speed | `"WIND_SPEED"` | number | - | Required |
| | [When INPUT_METHOD = 1] Importance factor. | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| | Roof Height | `"ROOF_HEIGHT"` | number | system | Optional |
| | [When INPUT_METHOD = 1] Optional topographic effect. | `"TOPOGRAPHIC_EFFECT"` | object | - | Optional |
| a | Use Topographic Effect | `"OPT_USE"` | boolean | false | Optional |
| a | [When TOPOGRAPHIC_EFFECT.OPT_USE = true] Topographic factor. | `"KZT"` | number | - | Conditional |
| | [When TOPOGRAPHIC_EFFECT.OPT_USE = true] Direction factor for X direction. | `"DIRECTION_FACTOR_X"` | number | 1 | Optional |
| | [When TOPOGRAPHIC_EFFECT.OPT_USE = true] Direction factor for Y direction. | `"DIRECTION_FACTOR_Y"` | number | 1 | Optional |
| | [When TOPOGRAPHIC_EFFECT.OPT_USE = true] Rigidity classification. | `"RIGIDITY"` | integer | - | **Required** |
| | [When TOPOGRAPHIC_EFFECT.OPT_USE = true] Gust factor for X direction. | `"GUST_FACTOR_X"` | number | - | **Required** |
| | [When TOPOGRAPHIC_EFFECT.OPT_USE = true] Gust factor for Y direction. | `"GUST_FACTOR_Y"` | number | - | **Required** |
| | Force Coefficient | `"FORCE_COEF"` | object | - | Optional |
| a | Use User-defined Force Coefficient | `"OPT_USE"` | boolean | false | Optional |
| a | [When FORCE_COEF.OPT_USE = true] Force coefficient value. | `"FORCE_COEF"` | number | - | Conditional |
| | [When FORCE_COEF.OPT_USE = true] Building type. · 0 : Middle Low Rise Building · 1 : High Rise Building | `"BUILDING_TYPE"` | integer (enum) | - | Optional |
| | [When FORCE_COEF.OPT_USE = true] Conditional vibration parameters. | `"VIBRATION_PARAMS"` | object | - | Optional |
| a | [When FORCE_COEF.OPT_USE = true] Across-wind vibration option. | `"ACROSS_WIND"` | boolean | false | Optional |
| b | [When FORCE_COEF.OPT_USE = true] Torsional-wind vibration option. | `"TORSIONAL_WIND"` | boolean | false | Optional |
| c | [When FORCE_COEF.OPT_USE = true] Wind response option. | `"WIND_RESPONSE"` | boolean | false | Optional |
| d | [When FORCE_COEF.OPT_USE = true] Building Length X. | `"BL_X"` | number | - | **Required** |
| e | [When FORCE_COEF.OPT_USE = true] Building Length Y. | `"BL_Y"` | number | - | **Required** |
| f | [When FORCE_COEF.OPT_USE = true] Natural frequency in X direction. | `"NO_X"` | number | - | **Required** |
| g | [When FORCE_COEF.OPT_USE = true] Natural frequency in Y direction. | `"NO_Y"` | number | - | **Required** |
| h | [When FORCE_COEF.OPT_USE = true] Torsional natural frequency. | `"NO_T"` | number | - | **Required** |
| i | [When FORCE_COEF.OPT_USE = true] Mass. | `"M"` | number | system | Optional |
| j | [When FORCE_COEF.OPT_USE = true] Mass in X direction. | `"MX"` | number | system | Optional |
| k | [When FORCE_COEF.OPT_USE = true] Mass in Y direction. | `"MY"` | number | system | Optional |
| l | [When FORCE_COEF.OPT_USE = true] Mass moment of inertia. | `"MI"` | number | system | Optional |
| m | [When FORCE_COEF.OPT_USE = true] Damping ratio. | `"ZF"` | number | - | **Required** |
| n | [When FORCE_COEF.OPT_USE = true] Vibration mode coefficient. | `"VIBRATION_MODE"` | number | - | **Required** |
| **INPUT_METHOD = 2 (General + Vortex Shedding)** | | | | | |
| | Roof Height | `"ROOF_HEIGHT"` | number | system | Optional |
| | [When INPUT_METHOD = 2] Vortex shedding parameter DM. | `"DM"` | number | - | **Required** |
| | [When INPUT_METHOD = 2] Vortex shedding parameter DB. | `"DB"` | number | - | **Required** |
| | [When INPUT_METHOD = 2] Natural frequency for vortex shedding check. | `"N"` | number | - | **Required** |
| | Mass for Vortex Check | `"M"` | number | system | Optional |
| | Damping Ratio for Vortex | `"ZF"` | number | - | Required |
| 6 | Additional story-level wind load list. | `"ADDITIONAL_LOAD"` | array \[object\] | - | Optional |
| (1) | Story Name | `"STORY_NAME"` | string | - | Required |
| (2) | Additional along-wind load in X direction. | `"ALONG_X"` | number | - | Optional |
| (3) | Additional along-wind load in Y direction. | `"ALONG_Y"` | number | - | Optional |
| (4) | Additional across-wind load in X direction. | `"ACROSS_X"` | number | - | Optional |
| (5) | Additional across-wind load in Y direction. | `"ACROSS_Y"` | number | - | Optional |
| (6) | Additional torsional wind load RZ. | `"TORSIONAL_RZ"` | number | - | Optional |
| (7) | Additional torsional wind load RZ for X direction. | `"TORSIONAL_RZ_X"` | number | - | Optional |
| (8) | Additional torsional wind load RZ for Y direction. | `"TORSIONAL_RZ_Y"` | number | - | Optional |

### Python Example

```python
# 정적 풍하중 정의 (POST) — INPUT_METHOD=0: Simplified
swind_simplified = {
    "Assign": {
        "1": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "Simplified Method",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 0,          # Simplified Method
                "WIND_SPEED": 30.0,         # 기본풍속 30 m/s
                "ROOF_HEIGHT": 45.0,        # 건물 높이 45m
                "CE": 1.0                   # 노출계수
            }
        }
    }
}
result = midas_api("POST", "/db/SWIND", swind_simplified)

# General Method (INPUT_METHOD=1)
swind_general = {
    "Assign": {
        "2": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "General Method",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 1,
                "EXP_CATEGORY": 1,          # 노출범주 B
                "WIND_SPEED": 30.0,
                "IMPORTANCE_FACTOR": 1.1,
                "ROOF_HEIGHT": 45.0,
                "TOPOGRAPHIC_EFFECT": {"OPT_USE": False},
                "DIRECTION_FACTOR_X": 1.0,
                "DIRECTION_FACTOR_Y": 1.0,
                "RIGIDITY": 1,              # 강성 분류
                "GUST_FACTOR_X": 1.8,
                "GUST_FACTOR_Y": 1.8,
                "BUILDING_TYPE": 1          # 고층 건물
            }
        }
    }
}
midas_api("POST", "/db/SWIND", swind_general)

# 조회
all_swind = midas_api("GET", "/db/SWIND")

# 삭제
midas_api("DELETE", "/db/SWIND", {"Assign": {"1": {}}})
```

### ADDITIONAL — `WIND_CODE = "USER TYPE"` variant (officially applied 2026-08-07)<a id="additional-wind-code-user-type"></a>

> Enters wind pressure per story directly instead of the KDS (41-12:2022) formulas. Setting `WIND_CODE` to `"USER TYPE"` uses the `STORY_WIND_PRESSURE` array instead of the `PARAMETERS` object above.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Wind load code. | `"WIND_CODE"` | string (enum) | - | **Required** |
| 2 | Optional description. | `"DESC"` | string | `""` | Optional |
| 3 | Wind eccentricity option for X direction. · 0 : Positive · 1 : Negative · 2 : None | `"WIND_ECCEN_X"` | integer (enum) | `2` | Optional |
| 4 | Wind eccentricity option for Y direction. · 0 : Positive · 1 : Negative · 2 : None | `"WIND_ECCEN_Y"` | integer (enum) | `2` | Optional |
| 5 | Scale factor for X direction. | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 6 | Scale factor for Y direction. | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 7 | User-defined story-level wind pressure list. | `"STORY_WIND_PRESSURE"` | array [object] | - | **Required** |
| (1) | Story name. | `"STORY_NAME"` | string | - | **Required** |
| (2) | User-defined wind pressure in X direction. | `"PRESS_X"` | number | - | **Required** |
| (3) | User-defined wind pressure in Y direction. | `"PRESS_Y"` | number | - | **Required** |
| 8 | Additional story-level wind load list. | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | Story name. | `"STORY_NAME"` | string | - | **Required** |
| (2) | Additional along-wind load in X direction. | `"ALONG_X"` | number | - | Optional |
| (3) | Additional along-wind load in Y direction. | `"ALONG_Y"` | number | - | Optional |
| (4) | Additional torsional wind load RZ. | `"TORSIONAL_RZ"` | number | - | Optional |

> ⚠️ Story geometry fields that appear only in GET responses, such as `ELEV`, `LOAD_H`, `LOAD_BX`, `LOAD_BY`, are stated in the official JSON Schema as not to be sent in the request payload, so they were excluded from the table above.

```json
{
  "Assign": {
    "1": {
      "LC_NAME": "WX",
      "WIND_CODE": "USER TYPE",
      "DESC": "",
      "WIND_ECCEN_X": 2,
      "WIND_ECCEN_Y": 2,
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "STORY_WIND_PRESSURE": [
        {"STORY_NAME": "RF", "PRESS_X": 1.2, "PRESS_Y": 1},
        {"STORY_NAME": "3F", "PRESS_X": 1, "PRESS_Y": 0.8},
        {"STORY_NAME": "2F", "PRESS_X": 0.8, "PRESS_Y": 0.6},
        {"STORY_NAME": "1F", "PRESS_X": 0.6, "PRESS_Y": 0.4}
      ],
      "ADDITIONAL_LOAD": [
        {"STORY_NAME": "RF", "ALONG_X": 10, "ALONG_Y": 8, "TORSIONAL_RZ": 2.5},
        {"STORY_NAME": "3F", "ALONG_X": 7, "ALONG_Y": 5, "TORSIONAL_RZ": 1.5}
      ]
    }
  }
}
```

### ADDITIONAL — `WIND_CODE = "DPT.1311-50:2007"` variant (officially applied 2026-11-30)<a id="additional-wind-code-dpt-1311-50-2007"></a>

> Static wind load per Thailand's DPT.1311-50:2007. `PARAMETERS.INPUT_METHOD` selects the Simplified Method (0) or General Method (1); condition rows (**When …**) are copied as written in the official table.

- **Source**: [Static Wind Load - DPT(1311-50:2007) ↗](https://support.midasuser.com/hc/en-us/articles/64860426152729)

#### Specifications — DPT.1311-50:2007

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is an ID string (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Wind Load Code · DPT.1311-50:2007: "DPT.1311-50:2007" | `"WIND_CODE"` | string (enum) | - | **Required** |
| 2 | Description | `"DESC"` | string | - | Optional |
| 3 | Wind Load Parameters | `"PARAMETERS"` | object | - | **Required** |
| (1) | └ Application Method · Simplified Method: 0 · General Method: 1 | `"INPUT_METHOD"` | integer (enum) | - | **Required** |
| (2) | └ Wind Zone · Zone 1: 0 · Zone 2: 1 · Zone 3: 2 · Zone 4A: 3 · Zone 4B: 4 | `"WIND_ZONE"` | integer (enum) | - | **Required** |
| (3) | └ Basic Wind Speed Range: \> 0 Unit: m/sec (fixed — not converted by the model unit system) | `"WIND_SPEED"` | number | - | **Required** |
| (4) | └ Terrain Category · A: 0 · B: 1 · C: 2 WHEN INPUT_METHOD = 1 | `"EXP_CATEGORY"` | integer (enum) | - | **Required** |
| (5) | └ Importance Factor | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (6) | └ Topographic Effects | `"TOPOGRAPHIC_EFFECT"` | object | - | **Required** |
| a | 　└ Include Topographic Effects | `"OPT_USE"` | boolean | - | **Required** |
|  | **When OPT_USE = true** |  |  |  |  |
| b | 　└ Hill Shape · 2D Ridge or Valley: 0 · 2D Escarpment: 1 · 3D Axisym. Hill: 2 | `"HILL_SHAPE"` | integer (enum) | - | Conditional |
| c | 　└ Building Location · Upwind: 0 · Downwind: 1 | `"BUILDING_LOCATION"` | integer (enum) | - | Conditional |
| d | 　└ Hill Height | `"HILL_HEIGHT"` | number | - | Conditional |
| e | 　└ Hill Length | `"HILL_LENGTH"` | number | - | Conditional |
| f | 　└ Crest-Building Distance | `"BUILDING_DISTANCE"` | number | - | Conditional |
| (7) | └ Gust Factors and Pressure Coefficient | `"GUST_FACTORS"` | object | - | **Required** |
| a | 　└ X-Dir. | `"GUST_FACTOR_X"` | number | - | **Required** |
| b | 　└ Y-Dir. | `"GUST_FACTOR_Y"` | number | - | **Required** |
|  | **When INPUT_METHOD = 1** |  |  |  |  |
| (8) | └ Additional Parameters | `"ADDITIONAL_PARAMETERS"` | object | - | Conditional |
| a | 　└ Across Wind | `"ACROSS_WIND"` | boolean | - | **Required** |
| b | 　└ Torsional Wind | `"TORSIONAL_WIND"` | boolean | - | **Required** |
|  | **When ACROSS_WIND = true** |  |  |  |  |
| c | 　└ Parameters of Wind Vibration | `"VIBRATION_PARAMS"` | object | - | Conditional |
| (a) | 　　└ 1st Natural Frequency | `"NATURAL_FREQUENCY"` | object | - | **Required** |
| ⅰ | 　　　└ Along Wind Range: \>= 0 Unit: Hz | `"ALONG_WIND"` | number | - | Conditional |
| ⅱ | 　　　└ Cross Wind Range: \>= 0 Unit: Hz | `"CROSS_WIND"` | number | - | Conditional |
| (b) | 　　└ Damping Ratio | `"DAMPING_RATIO"` | object | - | **Required** |
| ⅰ | 　　　└ Along Wind Range: \>= 0 | `"ALONG_WIND"` | number | - | Conditional |
| ⅱ | 　　　└ Cross Wind Range: \>= 0 | `"CROSS_WIND"` | number | - | Conditional |
|  | **When TORSIONAL_WIND = true** |  |  |  |  |
| d | 　└ Parameters of Wind Vibration | `"VIBRATION_PARAMS"` | object | - | Conditional |
| (a) | 　　└ 1st Natural Frequency | `"NATURAL_FREQUENCY"` | object | - | **Required** |
| ⅰ | 　　　└ Torsional Wind Range: \>= 0 Unit: Hz | `"TORSIONAL_WIND"` | number | - | Conditional |
| (b) | 　　└ Damping Ratio | `"DAMPING_RATIO"` | object | - | **Required** |
| ⅰ | 　　　└ Torsional Wind Range: \>= 0 | `"TORSIONAL_WIND"` | number | - | Conditional |
|  | **When INPUT_METHOD = 0** |  |  |  |  |
| (9) | └ Wind Eccentricity | `"WIND_ECCENTRICITY"` | object | - | Conditional |
| a | 　└ X-Dir. (Wx) · Positive: "POS" · Negative: "NEG" · None: "NONE" | `"X_DIR"` | string (enum) | - | **Required** |
| b | 　└ Y-Dir. (Wy) · Positive: "POS" · Negative: "NEG" · None: "NONE" | `"Y_DIR"` | string (enum) | - | **Required** |
| 4 | Scale Factor X-Dir. | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 5 | Scale Factor Y-Dir. | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 6 | Additional Wind Loads Range: 1 or more items | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | └ Story | `"STORY_NAME"` | string | - | **Required** |
|  | **When PARAMETERS.INPUT_METHOD = 0** |  |  |  |  |
| (2) | └ Add.-X | `"ALONG_X"` | number | - | **Required** |
| (3) | └ Add.-Y | `"ALONG_Y"` | number | - | **Required** |
| (4) | └ Add.-RZ | `"TORSIONAL_RZ"` | number | - | Conditional |
|  | **When PARAMETERS.INPUT_METHOD = 1** |  |  |  |  |
| (5) | └ Along Add.-X | `"ALONG_X"` | number | - | **Required** |
| (6) | └ Along Add.-Y | `"ALONG_Y"` | number | - | **Required** |
|  | **When PARAMETERS.ADDITIONAL_PARAMETERS.ACROSS_WIND = true** |  |  |  |  |
| (7) | └ Across Add.-X | `"ACROSS_X"` | number | - | Conditional |
| (8) | └ Across Add.-Y | `"ACROSS_Y"` | number | - | Conditional |
|  | **When PARAMETERS.ADDITIONAL_PARAMETERS.TORSIONAL_WIND = true** |  |  |  |  |
| (9) | └ Torsional Add.-RZ(X) | `"TORSIONAL_RZ_X"` | number | - | Conditional |
| (10) | └ Torsional Add.-RZ(Y) | `"TORSIONAL_RZ_Y"` | number | - | Conditional |

#### Request Examples — DPT.1311-50:2007

**Simplified Method**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**Simplified Method - Topographic Effects**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**General Method**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": false
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0
        }
      ]
    }
  }
}
```

**General Method - Across Wind**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": false,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0
        }
      ]
    }
  }
}
```

**General Method - Torsional Wind**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

**General Method - Across Wind, Torsional Wind and Topographic Effects**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

#### Response Examples — DPT.1311-50:2007

**Simplified Method**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**Simplified Method - Topographic Effects**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**General Method**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": false
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0
        }
      ]
    }
  }
}
```

**General Method - Across Wind**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": false,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0
        }
      ]
    }
  }
}
```

**General Method - Torsional Wind**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

**General Method - Across Wind, Torsional Wind and Topographic Effects**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

<!-- om-fields:58908673370521 -->
**Additional fields from the OM source — Static Wind Load - KDS(41-12:2022) ([58908673370521](https://support.midasuser.com/hc/en-us/articles/58908673370521))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys only in the Schema or request examples (may include typos in the source): `$comment`

<!-- /om-fields -->


---

## 21. /db/SSEIS — Static Seismic Load<a id="db-sseis"></a>

> Defines equivalent static seismic loads based on KDS 41-17-00:2019. Setting `SEIS_CODE` to `"USER TYPE"` also allows entering seismic forces per story directly (see ADDITIONAL below).

**Input URI:** `{base url}/db/SSEIS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Seismic Load Code (`"KDS(41-17-00:2019)"`) | `"SEIS_CODE"` | string (enum) | - | Required |
| 2 | Description | `"DESC"` | string | `""` | Optional |
| 3 | Scale factor for X direction. | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Scale factor for Y direction. | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | Accidental eccentricity option for X direction. · 0 : Positive · 1 : Negative · 2 : None | `"ACCIDENT_ECCEN_X"` | integer (enum) | 0 | Optional |
| 6 | Accidental eccentricity option for Y direction. · 0 : Positive · 1 : Negative · 2 : None | `"ACCIDENT_ECCEN_Y"` | integer (enum) | 0 | Optional |
| 7 | Whether to consider accidental torsion. | `"ACCIDENT_TORSION"` | boolean | false | Optional |
| 8 | KDS(41-17-00:2019) Parameters | `"PARAMETERS"` | object | - | Required |
| (1) | Seismic zone. · 0 : Zone 1 · 1 : Zone 2 | `"SEIS_ZONE"` | integer (enum) | - | **Required** |
| (2) | Effective peak acceleration. | `"EPA"` | number | - | **Required** |
| (3) | Site class. · 0 : S1 · 1 : S2 · 2 : S3 · 3 : S4 · 4 : S5 · 5 : S6 | `"SITE_CLASS"` | integer (enum) | - | **Required** |
| (4) | Short-period site coefficient. | `"FA"` | number | system | Optional |
| (5) | Long-period site coefficient. | `"FV"` | number | system | Optional |
| (6) | Design spectral response acceleration at short period. | `"SDS"` | number | system | Optional |
| (7) | Design spectral response acceleration at 1-second period. | `"SD1"` | number | system | Optional |
| (8) | Seismic use group. · 0 : Special · 1 : I · 2 : II | `"SEIS_USE_GROUP"` | integer (enum) | - | **Required** |
| (9) | Importance factor. | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (10) | Period input method. · 0 : Analytical Period · 1 : Approximate Period | `"PERIOD_METHOD"` | integer (enum) | - | **Required** |
| **PERIOD_METHOD = 0** | | | | | |
| | [When PERIOD_METHOD = 0] Analytical period for X direction. | `"PERIOD_ANALYSIS_X"` | number | - | **Required** |
| | [When PERIOD_METHOD = 0] Analytical period for Y direction. | `"PERIOD_ANALYSIS_Y"` | number | - | **Required** |
| | Approximate Period X | `"PERIOD_APPR_X"` | number | - | Required |
| | Approximate Period Y | `"PERIOD_APPR_Y"` | number | - | Required |
| **PERIOD_METHOD = 1** | | | | | |
| | Approximate Period X | `"PERIOD_APPR_X"` | number | - | Required |
| | Approximate Period Y | `"PERIOD_APPR_Y"` | number | - | Required |
| | [When PERIOD_METHOD = 1] Response modification factor for X direction. | `"RESPONSE_MOD_FACTOR_X"` | number | - | **Required** |
| | [When PERIOD_METHOD = 1] Response modification factor for Y direction. | `"RESPONSE_MOD_FACTOR_Y"` | number | - | **Required** |
| 9 | Additional story-level seismic load. | `"ADDITIONAL_LOAD"` | object | - | Optional |
| (1) | Story Name | `"STORY_NAME"` | string | - | Required |
| (2) | Additional seismic load in X direction. | `"ALONG_X"` | number | - | **Required** |
| (3) | Additional seismic load in Y direction. | `"ALONG_Y"` | number | - | **Required** |
| (4) | Additional torsional seismic load RZ. | `"TORSIONAL_RZ"` | number | - | **Required** |

### Python Example

```python
# 등가정적 지진하중 정의 (POST) — KDS 41-17-00:2019
sseis_data = {
    "Assign": {
        "1": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "X방향 지진하중",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 0.0,         # X방향만 적용
            "ACCIDENT_ECCEN_X": 0,          # X방향 우발 편심 (+)
            "ACCIDENT_ECCEN_Y": 2,          # Y방향 우발 편심 없음
            "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0,             # 지진구역 I
                "EPA": 0.22,
                "SITE_CLASS": 1,            # S2 지반
                "FA": 1.0,
                "FV": 1.4,
                "SDS": 0.2933,
                "SD1": 0.1467,
                "SEIS_USE_GROUP": 1,        # 내진등급 I
                "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,         # 근사주기법
                "PERIOD_APPR_X": 1.2,       # X방향 근사주기 (초)
                "PERIOD_APPR_Y": 1.0,       # Y방향 근사주기 (초)
                "RESPONSE_MOD_FACTOR_X": 5.0,  # X방향 반응수정계수
                "RESPONSE_MOD_FACTOR_Y": 5.0   # Y방향 반응수정계수
            }
        },
        "2": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "Y방향 지진하중",
            "SCALE_FACTOR_X": 0.0,
            "SCALE_FACTOR_Y": 1.0,
            "ACCIDENT_ECCEN_X": 2,
            "ACCIDENT_ECCEN_Y": 0,
            "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0,
                "EPA": 0.22,
                "SITE_CLASS": 1,
                "FA": 1.0,
                "FV": 1.4,
                "SEIS_USE_GROUP": 1,
                "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,
                "PERIOD_APPR_X": 1.2,
                "PERIOD_APPR_Y": 1.0,
                "RESPONSE_MOD_FACTOR_X": 5.0,
                "RESPONSE_MOD_FACTOR_Y": 5.0
            }
        }
    }
}
result = midas_api("POST", "/db/SSEIS", sseis_data)

# 조회
all_sseis = midas_api("GET", "/db/SSEIS")

# 삭제
midas_api("DELETE", "/db/SSEIS", {"Assign": {"2": {}}})
```

### ADDITIONAL — `SEIS_CODE = "USER TYPE"` variant (officially applied 2026-08-07)<a id="additional-seis-code-user-type"></a>

> Enters seismic forces per story directly instead of the KDS (41-17-00:2019) formulas. Setting `SEIS_CODE` to `"USER TYPE"` uses the `SEISMIC_FORCE` array instead of the `PARAMETERS` object above.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Seismic Load Code (`"USER TYPE"`) | `"SEIS_CODE"` | string (enum) | - | Required |
| 2 | Description | `"DESC"` | string | `""` | Optional |
| 3 | Scale factor for X direction. | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Scale factor for Y direction. | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | Accidental eccentricity option for X direction. · 0 : Positive · 1 : Negative · 2 : None | `"ACCIDENT_ECCEN_X"` | integer (enum) | `0` | Optional |
| 6 | Accidental eccentricity option for Y direction. · 0 : Positive · 1 : Negative · 2 : None | `"ACCIDENT_ECCEN_Y"` | integer (enum) | `0` | Optional |
| 7 | Whether to consider accidental torsion. | `"ACCIDENT_TORSION"` | boolean | `false` | Optional |
| 8 | Consider Inherent Torsion | `"INHERENT_TORSION"` | boolean | `false` | Optional |
| 9 | User-defined Story-level Seismic Force | `"SEISMIC_FORCE"` | array [object] | - | Required |
| (1) | Story name. | `"STORY_NAME"` | string | - | **Required** |
| (2) | User-defined seismic force in X direction. | `"FORCE_X"` | number | - | **Required** |
| (3) | User-defined seismic force in Y direction. | `"FORCE_Y"` | number | - | **Required** |
| 10 | Additional story-level seismic load. | `"ADDITIONAL_LOAD"` | object | - | Optional |
| (1) | Story name. | `"STORY_NAME"` | string | - | **Required** |
| (2) | Additional seismic load in X direction. | `"ALONG_X"` | number | - | **Required** |
| (3) | Additional seismic load in Y direction. | `"ALONG_Y"` | number | - | **Required** |
| (4) | Additional torsional seismic load RZ. | `"TORSIONAL_RZ"` | number | - | **Required** |

> ⚠️ **Contamination of the official ko locale — unresolved on recheck 2026-09-28 (only its form changed).** The contamination first found on 2026-09-06 took the form "the ko body of the KDS and User Type articles is completely identical (56,247 characters)". The 2026-09-28 update was rechecked, but **the ko page of the KDS article (`58908676674585`) is still internally inconsistent** — only the symptom changed:
>
> | Article | Locale | Last edited | JSON Schema section | Examples·table |
> | --- | --- | --- | --- | --- |
> | KDS (`58908676674585`) | en-us | 2026-06-18 (unchanged) | KDS schema (`const: "KDS(41-17-00:2019)"`, `PARAMETERS` required) — OK | KDS examples·table — OK |
> | KDS (`58908676674585`) | **ko** | **2026-09-28** | **User Type schema as is** (`const: "USER TYPE"`, `SEISMIC_FORCE`/`INHERENT_TORSION` required, no `PARAMETERS` property) — **contamination persists** | Corrected to KDS examples·table (`SEIS_CODE: "KDS(41-17-00: 2019)"`, `PARAMETERS` row present) |
> | User Type (`58908928576153`) | ko / en-us | 2026-09-28 | User Type schema — OK | OK |
>
> In other words, where previously "the whole page was swapped for the User Type body", it is now "the Examples·table were fixed to KDS but only the JSON Schema section remains the User Type schema" — **the same inconsistency in a different form**. A correct request still cannot be built from the KDS ko page alone, because the fields required by the Schema section (`SEISMIC_FORCE`, `INHERENT_TORSION`) differ from the fields the Examples·table actually use (`PARAMETERS`).
>
> In addition, **the typos `IINHERENT_TORSION` (I twice) · `NHERENT_TORSION` (I missing) remain in the User Type article (`58908928576153`, both ko and en-us)** — `IINHERENT_TORSION` 1 time in the JSON Schema description text and `NHERENT_TORSION` 1 time in one of the two examples.
>
> The table and example below remain supported by the **USER TYPE JSON Schema** (`SEISMIC_FORCE` array, `INHERENT_TORSION` boolean with default `false`), so they are kept as is. Re-comparison is needed once the source is fully restored. `scripts/manual_sync` fetches only the `SYNC_LOCALE` (= **en-us**) body, so the KDS ko contamination does not appear in the fetched body — it was found because the article-level `updated_at` is the maximum of the per-locale timestamps, so a ko-only edit raises the changed flag. `check_diff.py`'s `locale_note` reports `en-us did NOT` in such cases, so always open the ko page directly and compare.

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "USER TYPE",
      "DESC": "",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "ACCIDENT_TORSION": false,
      "INHERENT_TORSION": false,
      "SEISMIC_FORCE": [
        {"STORY_NAME": "Roof", "FORCE_X": 1250.5, "FORCE_Y": 1180.75},
        {"STORY_NAME": "Story3", "FORCE_X": 980.25, "FORCE_Y": 925.5},
        {"STORY_NAME": "Story2", "FORCE_X": 710, "FORCE_Y": 665.25},
        {"STORY_NAME": "Story1", "FORCE_X": 420.75, "FORCE_Y": 390.5}
      ],
      "ADDITIONAL_LOAD": {
        "STORY_NAME": "Roof",
        "ALONG_X": 35.5,
        "ALONG_Y": 28.25,
        "TORSIONAL_RZ": 12.75
      }
    }
  }
}
```

### ADDITIONAL — `SEIS_CODE = "DPT.1301/1302-61:2018"` variant (officially applied 2026-11-30)<a id="additional-seis-code-dpt-1301-1302-61-2018"></a>

> Static seismic load per Thailand's DPT.1301/1302-61:2018. `PARAMETERS.REGION` selects Bangkok (0) or Region except Bangkok (1); condition rows (**When …**) are copied as written in the official table.

- **Source**: [Static Seismic Load - DPT(1301/1302-61:2018) ↗](https://support.midasuser.com/hc/en-us/articles/64860474605081)

#### Specifications — DPT.1301/1302-61:2018

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is a Static Load Case ID (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Seismic Load Code · DPT.1301/1302-61:2018: "DPT.1301/1302-61:2018" | `"SEIS_CODE"` | string (enum) | - | **Required** |
| 2 | Description | `"DESC"` | string | "" | Optional |
| 3 | Scale Factor X-Dir. | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Scale Factor Y-Dir. | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | Accidental Eccentricity X-Dir. · Positive: 0 · Negative: 1 · None: 2 | `"ACCIDENT_ECCEN_X"` | integer (enum) | 0 | Optional |
| 6 | Accidental Eccentricity Y-Dir. · Positive: 0 · Negative: 1 · None: 2 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | 0 | Optional |
| 7 | Seismic Load Parameters | `"PARAMETERS"` | object | - | **Required** |
| (1) | └ Region · Bangkok: 0 · Region except Bangkok: 1 | `"REGION"` | integer (enum) | - | **Required** |
| (2) | └ Seismic Zone · Zone 1: 0 · Zone 2: 1 · Zone 3: 2 · Zone 4: 3 · Zone 5: 4 · Zone 6: 5 · Zone 7: 6 · Zone 8: 7 · Zone 9: 8 · Zone 10: 9 WHEN REGION = 0 | `"SEIS_ZONE"` | integer (enum) | - | Conditional |
|  | **When REGION = 1** |  |  |  |  |
| (3) | └ Design Spectral Acceleration | `"DESIGN_SPECTRAL_ACCELERATION"` | object | - | Conditional |
| a | 　└ Site Class · Sa: 0 · Sb: 1 · Sc: 2 · Sd: 3 · Se: 4 | `"SITE_CLASS"` | integer (enum) | - | **Required** |
| b | 　└ by Code | `"BY_CODE"` | boolean | - | **Required** |
| c | 　└ Ss Unit: g | `"SS"` | number | - | **Required** |
| d | 　└ S1 Unit: g | `"S1"` | number | - | **Required** |
|  | **When BY_CODE = false** |  |  |  |  |
| e | 　└ Fa | `"FA"` | number | - | Conditional |
| f | 　└ Fv | `"FV"` | number | - | Conditional |
| g | 　└ Sds Unit: g | `"SDS"` | number | - | Conditional |
| h | 　└ Sd1 Unit: g | `"SD1"` | number | - | Conditional |
| (4) | └ Category | `"CATEGORY"` | object | - | **Required** |
| a | 　└ Risk Category · I: 0 · II: 1 · III: 2 · IV: 3 | `"RISK_CATEGORY"` | integer (enum) | - | **Required** |
| b | 　└ Importance | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (5) | └ Structural Parameters | `"STRUCTURAL_PARAMETERS"` | object | - | **Required** |
| a | 　└ Period · Analytical Period: 0 · Approximate Period: 1 | `"PERIOD_METHOD"` | integer (enum) | - | **Required** |
|  | **When PERIOD_METHOD = 0** |  |  |  |  |
| b | 　└ Analytical Period - Major Unit: sec | `"PERIOD_ANALYSIS_MAJOR"` | number | - | Conditional |
| c | 　└ Analytical Period - Ortho. Unit: sec | `"PERIOD_ANALYSIS_ORTHO"` | number | - | Conditional |
| d | 　└ Approximate Period - Major Unit: sec | `"PERIOD_APPR_MAJOR"` | number | - | **Required** |
| e | 　└ Approximate Period - Ortho. Unit: sec | `"PERIOD_APPR_ORTHO"` | number | - | **Required** |
| f | 　└ Response Mod. Factor - Major | `"RESPONSE_MOD_FACTOR_MAJOR"` | number | - | **Required** |
| g | 　└ Response Mod. Factor - Ortho. | `"RESPONSE_MOD_FACTOR_ORTHO"` | number | - | **Required** |
| h | 　└ Damping Ratio | `"DAMPING"` | number | - | **Required** |
| 8 | Additional Seismic Loads | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | └ Story | `"STORY_NAME"` | string | - | **Required** |
| (2) | └ Add.-X | `"ALONG_X"` | number | - | **Required** |
| (3) | └ Add.-Y | `"ALONG_Y"` | number | - | **Required** |
| (4) | └ Add.-RZ | `"TORSIONAL_RZ"` | number | - | **Required** |

#### Request Examples — DPT.1301/1302-61:2018

**Bangkok - Analytical Period**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok - Approximate Period**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      }
    }
  }
}
```

**Region except Bangkok - by Code - Analytical Period**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Region except Bangkok - by Code - Approximate Period**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Region except Bangkok - User Coefficients - Analytical Period**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Region except Bangkok - User Coefficients - Approximate Period**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

#### Response Examples — DPT.1301/1302-61:2018

**Bangkok - Analytical Period**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok - Approximate Period**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      }
    }
  }
}
```

**Region except Bangkok - by Code - Analytical Period**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Region except Bangkok - by Code - Approximate Period**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Region except Bangkok - User Coefficients - Analytical Period**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Region except Bangkok - User Coefficients - Approximate Period**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

<!-- om-fields:58908676674585 -->
**Additional fields from the OM source — Static Seismic Load - KDS(41-17-00:2019) ([58908676674585](https://support.midasuser.com/hc/en-us/articles/58908676674585))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys only in the Schema or request examples (may include typos in the source): `$comment`

<!-- /om-fields -->


---

## Full workflow example<a id="workflow-example"></a>

Below is a complete example of entering static load data in bulk for a typical building structure.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY_HERE"

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}

# ─── Step 1: 정적 하중 케이스 정의 ───────────────────────────────
stld_data = {
    "Assign": {
        "1": {"NAME": "DL",  "TYPE": "D",  "DESC": "사하중"},
        "2": {"NAME": "LL",  "TYPE": "L",  "DESC": "활하중"},
        "3": {"NAME": "WX",  "TYPE": "W",  "DESC": "풍하중 +X"},
        "4": {"NAME": "WY",  "TYPE": "W",  "DESC": "풍하중 +Y"},
        "5": {"NAME": "EX",  "TYPE": "E",  "DESC": "지진하중 X"},
        "6": {"NAME": "EY",  "TYPE": "E",  "DESC": "지진하중 Y"},
        "7": {"NAME": "EP",  "TYPE": "EP", "DESC": "토압"},
        "8": {"NAME": "STL", "TYPE": "STL","DESC": "지점 침하"},
    }
}
midas_api("POST", "/db/STLD", stld_data)

# ─── Step 2: 자중 (Self-Weight) ──────────────────────────────────
midas_api("POST", "/db/BODF", {
    "Assign": {
        "1": {"LCNAME": "DL", "GROUP_NAME": "", "FV": [0, 0, -1]}
    }
})

# ─── Step 3: 하중→질량 변환 ──────────────────────────────────────
midas_api("POST", "/db/LTOM", {
    "Assign": {
        "1": {
            "DIR": "XYZ",
            "bNODAL": True, "bBEAM": True, "bFLOOR": True, "bPRES": False,
            "GRAV": 9.806,
            "vLC": [
                {"LCNAME": "DL", "FACTOR": 1.0},
                {"LCNAME": "LL", "FACTOR": 0.25},
            ]
        }
    }
})

# ─── Step 4: 노드 집중하중 ────────────────────────────────────────
midas_api("POST", "/db/CNLD", {
    "Assign": {
        "50": {   # 노드 50번
            "ITEMS": [{"ID": 1, "LCNAME": "LL", "GROUP_NAME": "",
                       "FX": 0, "FY": 0, "FZ": -200.0, "MX": 0, "MY": 0, "MZ": 0}]
        }
    }
})

# ─── Step 5: 보 분포하중 ──────────────────────────────────────────
midas_api("POST", "/db/BMLD", {
    "Assign": {
        "100": {   # 요소 100번
            "ITEMS": [{"ID": 1, "LCNAME": "LL", "GROUP_NAME": "",
                       "CMD": "BEAM", "TYPE": "UNILOAD", "DIRECTION": "GZ",
                       "USE_PROJECTION": False, "USE_ECCEN": False,
                       "D": [0, 1, 0, 0], "P": [-25.0, -25.0, 0, 0]}]
        }
    }
})

# ─── Step 6: 바닥 하중 타입 정의 후 할당 ────────────────────────
midas_api("POST", "/db/FBLD", {
    "Assign": {
        "1": {
            "NAME": "TypFloor",
            "DESC": "",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 3.5, "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 2.5, "OPT_SUB_BEAM_WEIGHT": False},
            ]
        }
    }
})
midas_api("POST", "/db/FBLA", {
    "Assign": {
        "1": {
            "FLOOR_LOAD_TYPE_NAME": "TypFloor",
            "FLOOR_DIST_TYPE": 2,           # Two Way
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "GROUP_NAME": "FloorGroup",
            "NODES": [11, 12, 13, 14],      # 바닥 영역 노드
        }
    }
})

# ─── Step 7: 지반 파라미터 + 정적 토압 ──────────────────────────
midas_api("POST", "/db/POSP", {
    "Assign": {
        "1": {
            "NAME": "SiteA",
            "OPT_USE_N": False,
            "GROUND_LEVEL": 0.0,
            "BEDROCK_LEVEL": -20.0,
            "FOOTING_LEVEL": -8.0,
            "ITEMS": [
                {"HEIGHT": 8.0, "ANGLE_OR_N": 30, "DENSITY": 18.0,
                 "VS": 200, "KH": 20000, "DISP": 0.001},
                {"HEIGHT": 12.0,"ANGLE_OR_N": 35, "DENSITY": 19.0,
                 "VS": 350, "KH": 60000, "DISP": 0.001},
            ]
        }
    }
})
midas_api("POST", "/db/EPST", {
    "Assign": {
        "1": {
            "LOADCASE": "EP",
            "DIR": "XY", "ANGLE": 0, "IN_PT": [0, 0, 0], "SF": 1.0,
            "EP_TYPE": "AT_REST",
            "SURCHARGE_LOAD": 10.0, "WATER_LEVEL": -3.0,
            "SOIL_PROP": "SiteA",
            "SEL_TYPE": "ELEMENT", "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [201, 202, 203],
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "SOIL_PRES": 0.0,  "ADD_PRES": 5.0},
                {"LEVEL": -8.0, "SOIL_PRES": 72.0, "ADD_PRES": 5.0},
            ]
        }
    }
})

# ─── Step 8: 지진하중 파라미터 + 정적 지진하중 ──────────────────
midas_api("POST", "/db/POSL", {
    "Assign": {
        "1": {
            "NAME": "KDS2019",
            "CODE": "KDS(41-17-00:2019)",
            "METHOD": "EQV_STATIC",
            "SZ": "1", "EPA": 0.22, "SC": "S2",
            "FA": 1.0, "FV": 1.4,
            "SDS": 0.2933, "SD1": 0.1467,
            "USER_GROUP": "1", "IF": 1.5, "RMF": 5.0
        }
    }
})
midas_api("POST", "/db/SSEIS", {
    "Assign": {
        "1": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "EX", "SCALE_FACTOR_X": 1.0, "SCALE_FACTOR_Y": 0.0,
            "ACCIDENT_ECCEN_X": 0, "ACCIDENT_ECCEN_Y": 2, "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0, "EPA": 0.22, "SITE_CLASS": 1,
                "SEIS_USE_GROUP": 1, "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,
                "PERIOD_APPR_X": 1.2, "PERIOD_APPR_Y": 1.0,
                "RESPONSE_MOD_FACTOR_X": 5.0, "RESPONSE_MOD_FACTOR_Y": 5.0
            }
        }
    }
})

# ─── Step 9: 정적 풍하중 (KDS 41-12:2022) ───────────────────────
midas_api("POST", "/db/SWIND", {
    "Assign": {
        "1": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "Wind X+Y", "SCALE_FACTOR_X": 1.0, "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 0,       # Simplified
                "WIND_SPEED": 30.0,
                "ROOF_HEIGHT": 45.0,
                "CE": 1.0
            }
        }
    }
})

print("정적 하중 데이터 입력 완료")
```
