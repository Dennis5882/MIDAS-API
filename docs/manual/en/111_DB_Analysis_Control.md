# 111. DB – Analysis Control

> **Unofficial reference translation** of [111_DB_Analysis_Control.md](../111_DB_Analysis_Control.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

Database APIs for Analysis Control. Define analysis options such as main control, P-Delta, buckling, eigenvalue, heat of hydration, moving load, settlement, nonlinear, construction stage and boundary change.

> **Base URL**
> - Civil NX : `https://moa-engineers.midasit.com:443/civil`
> - Gen NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **Authentication header** : every request must include the `MAPI-Key: <your_api_key>` header.
>
> **Hyper-S (`-M1`) endpoints** : control data for the next-generation solver based on MIDAS Engineering Core (MEC). They use nested object structures and `enum`-based string values, and some support only `GET, PUT, DELETE` (no POST).

---

## Contents<a id="contents"></a>

| No. | Endpoint | Description | Remarks |
|-----|----------|------|------|
| 1 | [/db/ACTL](#db-actl) | Main Control Data | |
| 2 | [/db/ACTL-M1](#db-actl-m1) | Main Control Data | Hyper-S |
| 3 | [/db/PDEL](#db-pdel) | P-Delta Analysis Control | |
| 4 | [/db/BUCK](#db-buck) | Buckling Analysis Control | |
| 5 | [/db/EIGV](#db-eigv) | Eigenvalue Analysis Control | |
| 6 | [/db/EIGV-M1](#db-eigv-m1) | Eigenvalue Analysis Control | Hyper-S |
| 7 | [/db/HHCT](#db-hhct) | Heat of Hydration Analysis Control | |
| 8 | [/db/HHCT-M1](#db-hhct-m1) | Heat of Hydration Analysis Control | Hyper-S |
| 9 | [/db/MVCT](#db-mvct) | Moving Load Analysis Control | |
| 10 | [/db/MVCTch](#db-mvctch) | Moving Load Analysis Control – China | |
| 11 | [/db/MVCTid](#db-mvctid) | Moving Load Analysis Control – India | |
| 12 | [/db/MVCTbs](#db-mvctbs) | Moving Load Analysis Control – BS | |
| 13 | [/db/MVCTtr](#db-mvcttr) | Moving Load Analysis Control – Transverse | |
| 14 | [/db/SMCT](#db-smct) | Settlement Analysis Control Data | |
| 15 | [/db/NLCT](#db-nlct) | Nonlinear Analysis Control Data | |
| 16 | [/db/NLCT-M1](#db-nlct-m1) | Nonlinear Analysis Control | Hyper-S |
| 17 | [/db/STCT](#db-stct) | Construction Stage Analysis Control Data | |
| 18 | [/db/STCT-M1](#db-stct-m1) | Construction Stage Analysis Control Data | Hyper-S |
| 19 | [/db/BCCT](#db-bcct) | Boundary Change Assignment | |
| 20 | [/db/BCGD-M1](#db-bcgd-m1) | Define Boundary Combination | Hyper-S |
| 21 | [/db/BCGA-M1](#db-bcga-m1) | Assign Boundary Combination | Hyper-S |

---

## 1. /db/ACTL — Main Control Data<a id="db-actl"></a>

Defines the main analysis control data. Sets auto constraints, number of iterations, convergence tolerance, etc.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/ACTL` | Create main control data |
| GET | `{base_url}/db/ACTL` | Get |
| PUT | `{base_url}/db/ACTL/{id}` | Modify |
| DELETE | `{base_url}/db/ACTL/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Auto Rotational DOF Constraint for Truss / Plane Stress / Solid Elements | `"ARDC"` | Boolean | false | Optional |
| 2 | Auto Normal Rotation Constraint for Plate Elements | `"ANRC"` | Boolean | false | Optional |
| 3 | Consider Section Stiffness Scale Factor for Stress Calculation | `"CSECF"` | Boolean | false | Optional |
| 4 | Transfer Reactions of Slave Node to the Master Node | `"TRS"` | Boolean | false | Optional |
| 5 | Calculate Equivalent Beam Stresses (Von-Mises and Max-Shear) | `"BMSTRESS"` | Boolean | false | Optional |
| 6 | Consider Reinforcement for Section Stiffness Calculation | `"CRBAR"` | Boolean | false | Optional |
| 7 | Change Local Axis of Tapered Section for Force / Stress Calculation | `"CLATS"` | Boolean | false | Optional |
| 8 | Number of Iterations / Load Case | `"ITER"` | Number | - | Required |
| 9 | Convergence Tolerance | `"TOL"` | Number | - | Required |

> ⚠️ **10th field `ACWC`, present only in the ja locale — not yet reflected (checked 2026-09-24).** When the official article (id `35409287717657`) **had its Japanese translation updated on 2026-09-24**, the row `| 5 | Auto Constraint for Wall Elements Connectivity | "ACWC" | Boolean | false | Optional |` was added (ja 10 rows / en-us·ko 9 rows). In ja this row is inserted at No. 5, shifting the former Nos. 5–9 to 6–10.
>
> | Locale | Last edited | Table rows | `ACWC` |
> | --- | --- | --- | --- |
> | ja | 2026-09-24 | 10 | Present (row 5) |
> | en-us | 2025-11-04 | 9 | Absent |
> | ko | 2025-09-17 | 9 | Absent |
>
> This repository follows en-us, so **the table above stays at 9 rows.**
>
> Whether its absence from the en-us/ko tables is an omission or a ja-only field cannot be determined from the official documents alone, so it is recorded only in this note.

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ARDC": true,
      "ANRC": true,
      "ITER": 20,
      "TOL": 0.001,
      "CSECF": false,
      "TRS": true,
      "CRBAR": false,
      "BMSTRESS": false,
      "CLATS": false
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

def set_main_control():
    payload = {
        "Assign": {
            "1": {
                "ARDC": True,      # 트러스/평면응력/솔리드 요소 자동 회전 구속
                "ANRC": True,      # 판 요소 자동 법선 회전 구속
                "ITER": 20,        # 하중케이스당 반복 횟수
                "TOL": 0.001,      # 수렴 허용오차
                "CSECF": False,    # 응력계산 시 단면강성 스케일계수 고려
                "TRS": True,       # 종속절점 반력을 주절점으로 전달
                "CRBAR": False,    # 단면강성 계산 시 철근 고려
                "BMSTRESS": False, # 등가 보 응력 계산
                "CLATS": False     # 변단면 국부축 변경
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/ACTL", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Main Control Data set:", resp.json())

set_main_control()
```

---

## 2. /db/ACTL-M1 — Main Control Data (Hyper-S)<a id="db-actl-m1"></a>

Main control data for the Hyper-S (MEC) solver. Includes advanced nonlinear parameters for Tension/Compression Truss elements (`TCELEM`) as a nested object.

> **Active Methods**: `GET, PUT, DELETE` (no POST). The source does not explain why there is no POST — ⚠️ checked 2026-08-30: a previous rationale, "a default record is created automatically", was found nowhere in the source and was an unfounded guess, so it was removed.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| GET | `{base_url}/db/ACTL-M1` | Get |
| PUT | `{base_url}/db/ACTL-M1/{id}` | Modify |
| DELETE | `{base_url}/db/ACTL-M1/{id}` | Delete |

### Parameters — Basic Settings

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Auto Rotational DOF Constraint | `"ARCD"` | Boolean | true | Optional |
| 2 | Auto Normal Rotation Constraint | `"ANRC"` | Boolean | true | Optional |
| 3 | Consider Section Stiffness Scale Factor | `"CSECF"` | Boolean | false | Optional |
| 4 | Consider Reinforcement for Section Stiffness | `"CRBAR"` | Boolean | false | Optional |
| 5 | Transfer Reactions to Master Node | `"TRS"` | Boolean | true | Optional |
| 6 | Change Local Axis of Tapered Section | `"CLATS"` | Boolean | false | Optional |
| 7 | Calculate Equivalent Beam Stresses | `"BMSTRESS"` | Boolean | false | Optional |
| 8 | Classical Formula for Solid Element | `"CLFORM"` | Boolean | false | Optional |
| 9 | Beam Section Property Changes · Constant: CONSTANT · Change: CHANGE | `"BSCHG"` | String (enum) | "CHANGE" | Optional |
| 10 | Consider Initial Tension for Cable Element | `"CABINIT"` | Boolean | true | Optional |
| 11 | Tension/Compression Truss Element | `"TCELEM"` | Object | - | Optional |

### Parameters — TCELEM Object (Tension/Compression Truss)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Number of Increments | `"NUMINC"` | Integer | 1 | Optional |
| 2 | Intermediate Output Request · Every Increment: EVERY · Last Increment: LAST | `"INTOUT"` | String (enum) | "LAST" | Optional |
| 3 | Displacement | `"CONVERGENCE"` | Object | - | Optional |

**CONVERGENCE object** — each of `DISPL` (displacement U) / `LOAD` (load P) / `WORK` (work W):

| Key | Value Type | Description |
|-----|------------|-------------|
| `"OPT_USE"` | Boolean | Whether this criterion is used |
| `"VALUE"` | Number | Tolerance (required when OPT_USE = true) |

### Request Body (PUT)

```json
{
  "Assign": {
    "1": {
      "ARCD": true,
      "ANRC": true,
      "CSECF": false,
      "CRBAR": false,
      "TRS": true,
      "CLATS": false,
      "BMSTRESS": false,
      "CLFORM": false,
      "BSCHG": "CHANGE",
      "CABINIT": true,
      "TCELEM": {
        "NUMINC": 10,
        "INTOUT": "LAST",
        "CONVERGENCE": {
          "DISPL": { "OPT_USE": true, "VALUE": 0.001 },
          "LOAD":  { "OPT_USE": false },
          "WORK":  { "OPT_USE": false }
        }
      }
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

def update_main_control_m1():
    payload = {
        "Assign": {
            "1": {
                "ARCD": True,
                "ANRC": True,
                "CSECF": False,
                "CRBAR": False,
                "TRS": True,
                "CLATS": False,
                "BMSTRESS": False,
                "CLFORM": False,
                "BSCHG": "CHANGE",       # 보 단면 물성 변경 방식
                "CABINIT": True,         # 케이블 초기 장력 고려
                "TCELEM": {              # 인장/압축 트러스 요소 제어
                    "NUMINC": 10,        # 증분 수
                    "INTOUT": "LAST",    # 중간 출력: 마지막만
                    "CONVERGENCE": {
                        "DISPL": {"OPT_USE": True, "VALUE": 0.001},
                        "LOAD":  {"OPT_USE": False},
                        "WORK":  {"OPT_USE": False}
                    }
                }
            }
        }
    }
    # Hyper-S 엔드포인트는 PUT으로 수정
    resp = requests.put(f"{BASE_URL}/db/ACTL-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Main Control (Hyper-S) updated:", resp.json())

update_main_control_m1()
```

---

## 3. /db/PDEL — P-Delta Analysis Control<a id="db-pdel"></a>

Defines P-Delta (2nd-order effect) analysis control data. Sets the number of iterations, convergence tolerance and target load cases.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/PDEL` | Create P-Delta control |
| GET | `{base_url}/db/PDEL` | Get |
| PUT | `{base_url}/db/PDEL/{id}` | Modify |
| DELETE | `{base_url}/db/PDEL/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Number of Iterations | `"ITER"` | Number | - | Required |
| 2 | Convergence Tolerance | `"TOL"` | Number | 0 | Optional |
| 3 | Load Cases · Insert the data as an object | `"PDEL_CASES"` | Array [Object] | - | **Required** |
| (1) | Load Case Name | `"LCNAME"` | String | - | Required |
| (2) | Scale Factor | `"FACTOR"` | Number | - | Required |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ITER": 5,
      "TOL": 1e-05,
      "PDEL_CASES": [
        { "LCNAME": "A", "FACTOR": 1 },
        { "LCNAME": "B", "FACTOR": 1 }
      ]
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

def set_pdelta_control():
    payload = {
        "Assign": {
            "1": {
                "ITER": 5,           # 반복 횟수
                "TOL": 1e-05,        # 수렴 허용오차
                "PDEL_CASES": [      # P-Delta 적용 하중 케이스
                    {"LCNAME": "DL", "FACTOR": 1.0},
                    {"LCNAME": "LL", "FACTOR": 1.0}
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/PDEL", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("P-Delta Control set:", resp.json())

set_pdelta_control()
```

---

## 4. /db/BUCK — Buckling Analysis Control<a id="db-buck"></a>

Defines Buckling analysis control data. Sets the number of modes, load factor range, Sturm Sequence check and buckling combinations.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/BUCK` | Create buckling control |
| GET | `{base_url}/db/BUCK` | Get |
| PUT | `{base_url}/db/BUCK/{id}` | Modify |
| DELETE | `{base_url}/db/BUCK/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Number of Modes | `"MODE_NUM"` | Integer | - | Required |
| 2 | Load Factor Range Type · Positive Value Only: true · Search: false | `"OPT_POSITIVE"` | Boolean | false | Optional |
| 3 | Search From · When the "OPT_POSITIVE" is false | `"LOAD_FACTOR_FROM"` | Number | 0 | Optional |
| 4 | Search To · When the "OPT_POSITIVE" is false | `"LOAD_FACTOR_TO"` | Number | 0 | Optional |
| 5 | Check Sturm Sequence | `"OPT_STURM_SEQ"` | Boolean | false | Optional |
| 6 | Frame Geometric Stiffness Option · Consider Axial Only | `"OPT_CONSIDER_AXIAL_ONLY"` | Boolean | false | Optional |
| 7 | Load Cases · Insert the data as an object | `"ITEMS"` | Array [Object] | - | **Required** |
| (1) | Load Case Name | `"LCNAME"` | String | - | Required |
| (2) | Scale Factor | `"FACTOR"` | Number | 0 | Optional |
| (3) | Load Type · Variable: 0 · Constant: 1 | `"LOAD_TYPE"` | Integer | 0 | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "MODE_NUM": 12,
      "OPT_POSITIVE": true,
      "OPT_CONSIDER_AXIAL_ONLY": true,
      "LOAD_FACTOR_FROM": 0,
      "LOAD_FACTOR_TO": 0,
      "OPT_STURM_SEQ": true,
      "ITEMS": [
        { "LCNAME": "A", "FACTOR": 1, "LOAD_TYPE": 0 },
        { "LCNAME": "B", "FACTOR": 1, "LOAD_TYPE": 1 }
      ]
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

def set_buckling_control():
    payload = {
        "Assign": {
            "1": {
                "MODE_NUM": 12,                    # 좌굴 모드 수
                "OPT_POSITIVE": True,              # 양수 하중계수만 사용
                "OPT_CONSIDER_AXIAL_ONLY": True,   # 축력만 고려
                "LOAD_FACTOR_FROM": 0,
                "LOAD_FACTOR_TO": 0,
                "OPT_STURM_SEQ": True,             # Sturm Sequence 체크
                "ITEMS": [
                    {"LCNAME": "DL", "FACTOR": 1, "LOAD_TYPE": 1},  # Constant
                    {"LCNAME": "LL", "FACTOR": 1, "LOAD_TYPE": 0}   # Variable
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BUCK", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Buckling Control set:", resp.json())

set_buckling_control()
```

---

## 5. /db/EIGV — Eigenvalue Analysis Control<a id="db-eigv"></a>

Defines Eigenvalue analysis control data. Parameters vary with the analysis type (`TYPE`): Subspace Iteration (`EIGEN`), Lanczos (`LANCZOS`), Ritz Vectors (`RITZ`).

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/EIGV` | Create eigenvalue control |
| GET | `{base_url}/db/EIGV` | Get |
| PUT | `{base_url}/db/EIGV/{id}` | Modify |
| DELETE | `{base_url}/db/EIGV/{id}` | Delete |

### Parameters — Common

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Type of Analysis (Subspace Iteration: `"EIGEN"` / Lanczos: `"LANCZOS"` / Ritz Vectors: `"RITZ"`) | `"TYPE"` | String | - | Required |

### Parameters — Eigen Vectors (Subspace Iteration, `TYPE = "EIGEN"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 2 | Number of Frequencies | `"iFREQ"` | Integer | - | Required |
| 3 | Number of Iterations | `"iITER"` | Integer | - | Required |
| 4 | Subspace Dimension | `"iDIM"` | Integer | 0 | Optional |
| 5 | Convergence Tolerance | `"TOL"` | Number | 0 | Optional |

### Parameters — Eigen Vectors (Lanczos, `TYPE = "LANCZOS"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 2 | Number of Frequencies | `"iFREQ"` | Integer | - | Required |
| 3 | Frequency Range of Interest | `"bMINMAX"` | Boolean | false | Optional |
| 4 | [Eigen Vectors - Lanczos] Seach From [cps] · When the "bMINMAX" is true · "FRMIN" < "FRMAX" | `"FRMIN"` | Number | - | **Required** |
| 5 | [Eigen Vectors - Lanczos] Seach to [cps] · When the "bMINMAX" is true · "FRMIN" < "FRMAX" | `"FRMAX"` | Number | - | **Required** |
| 6 | Sturm Sequence Check | `"bSTRUM"` | Boolean | false | Optional |

### Parameters — Ritz Vectors (`TYPE = "RITZ"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 2 | Include GL-link Force Vectors | `"bINCNL"` | Boolean | false | Optional |
| 3 | Number of Generations for Each GL-link Force | `"iGNUM"` | Integer | - | Required |
| 4 | [Ritz Vectors] Load Cases · Insert the data as an object | `"vRITZ"` | Array [Object] | - | **Required** |
| (1) | [Ritz Vectors] Load Case Type · Ground Acc.: "GROUND" · General: "CASE" | `"KIND"` | String | - | **Required** |
| (2) | [Ritz Vectors] Load Case Name · General: Defined Load Case Name | `"CASE"` | String | - | Required |
| (3) | [Ritz Vectors] Load Case Name · Ground Acc. X: "ACCX" · Ground Acc. Y: "ACCY" · Ground Acc. Z: "ACCZ" | `"GROUND"` | String | - | Required |
| (4) | Number of Generations | `"iNOG"` | Integer | Blank | Optional |

> ⚠️ **Checked 2026-08-25:** The official Specifications table gives item (2) only a single Key, `"CASE"`, lumping the General and Ground Acc. branches together, but the JSON Schema declares `CASE` and `GROUND` as separate properties, and both the official example and the local example below use the `"GROUND"` key for Ground Acc. items (the table contradicts its own example). Following the examples/schema-first rule, the table was split (article id `35989224565273`).

### Request Body — Subspace Iteration

```json
{
  "Assign": {
    "1": {
      "TYPE": "EIGEN",
      "iFREQ": 100,
      "iITER": 20,
      "iDIM": 1,
      "TOL": 1e-10,
      "bMINMAX": false,
      "FRMIN": 0,
      "FRMAX": 1600,
      "bSTRUM": false
    }
  }
}
```

### Request Body — Lanczos

```json
{
  "Assign": {
    "1": {
      "TYPE": "LANCZOS",
      "iFREQ": 100,
      "bMINMAX": false,
      "FRMIN": 0,
      "FRMAX": 0,
      "bSTRUM": false
    }
  }
}
```

> ⚠️ **Checked 2026-08-25:** The previous example wrongly mixed in `iITER`/ `iDIM`/`TOL`, fields specific to Subspace Iteration (`TYPE="EIGEN"`) (also absent from the Lanczos parameter table above). They are not in the official Lanczos example, so they were removed (article id `35989224565273`).

### Request Body — Ritz Vectors

```json
{
  "Assign": {
    "1": {
      "TYPE": "RITZ",
      "bINCNL": false,
      "iGNUM": 1,
      "vRITZ": [
        { "KIND": "GROUND", "GROUND": "ACCX", "iNOG": 30 },
        { "KIND": "GROUND", "GROUND": "ACCY", "iNOG": 30 },
        { "KIND": "GROUND", "GROUND": "ACCZ", "iNOG": 30 }
      ]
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

# Lanczos 방식 고유치 해석 제어
def set_eigenvalue_lanczos():
    payload = {
        "Assign": {
            "1": {
                "TYPE": "LANCZOS",   # Lanczos 방식
                "iFREQ": 30,         # 고유진동수 개수
                "bMINMAX": True,     # 관심 주파수 범위 사용
                "FRMIN": 0.1,        # 검색 시작 [cps]
                "FRMAX": 50,         # 검색 끝 [cps]
                "bSTRUM": True       # Sturm Sequence 체크
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/EIGV", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Eigenvalue (Lanczos) set:", resp.json())

# Ritz Vector 방식 (지반 가속도 기반)
def set_eigenvalue_ritz():
    payload = {
        "Assign": {
            "1": {
                "TYPE": "RITZ",
                "bINCNL": False,
                "iGNUM": 1,
                "vRITZ": [
                    {"KIND": "GROUND", "GROUND": "ACCX", "iNOG": 30},
                    {"KIND": "GROUND", "GROUND": "ACCY", "iNOG": 30},
                    {"KIND": "GROUND", "GROUND": "ACCZ", "iNOG": 30}
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/EIGV", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Eigenvalue (Ritz) set:", resp.json())

set_eigenvalue_lanczos()
```

---

## 6. /db/EIGV-M1 — Eigenvalue Analysis Control (Hyper-S)<a id="db-eigv-m1"></a>

Eigenvalue analysis control for the Hyper-S (MEC) solver. The UI's Subspace Iteration has been merged into Lanczos in MEC. The analysis type is `LANCZOS` or `RITZ`, and nested objects (`FREQ_RANGE`, `GLINK_VECTOR`, `RITZ_LOAD`) are used.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| GET | `{base_url}/db/EIGV-M1` | Get |
| PUT | `{base_url}/db/EIGV-M1/{id}` | Modify |
| DELETE | `{base_url}/db/EIGV-M1/{id}` | Delete |

### Parameters — Common

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Eigen Vectors · Eigen Vectors (Lanczos): LANCZOS · Ritz Vectors: RITZ | `"ANAL_TYPE"` | String (enum) | - | **Required** |

### Parameters — Lanczos (`ANAL_TYPE = "LANCZOS"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 2 | [When ANAL_TYPE = "LANCZOS"] Number of Frequencies | `"FREQ_NO"` | Integer | - | **Required** |
| 3 | Frequency range of interest | `"FREQ_RANGE"` | Object | - | Optional |
| (1) | Use Option | `"OPT_USE"` | Boolean | false | Required |
| (2) | [When ANAL_TYPE = "LANCZOS"] Search From When OPT_USE = true | `"FREQ_MIN"` | Number | - | Optional |
| (3) | [When ANAL_TYPE = "LANCZOS"] Search To When OPT_USE = true | `"FREQ_MAX"` | Number | - | Optional |
| 4 | Sturm Sequence Check | `"STURM_SEQ"` | Boolean | false | Optional |

> Official JSON Schema constraint: `FREQ_NO` has `"minimum": 1`, `"maximum": 1000`.

### Parameters — Ritz Vectors (`ANAL_TYPE = "RITZ"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 2 | Include GL-link Force Vectors | `"GLINK_VECTOR"` | Object | - | Optional |
| (1) | Use Option | `"OPT_USE"` | Boolean | - | Required |
| (2) | Number of Generations for Each GL-link Force Vectors When OPT_USE = true | `"GLINK_NUMBER"` | Integer | - | Optional |
| 3 | [When ANAL_TYPE = "RITZ"] Load Case / Number of Generations / Starting Load Vectors | `"RITZ_LOAD"` | Array [Object] | - | **Required** |
| (1) | [When ANAL_TYPE = "RITZ"] Load Case Type · Static Load Case : LOAD · Ground Acceleration : GROUND | `"TYPE"` | String (enum) | - | **Required** |
| (2) | [When ANAL_TYPE = "RITZ"] Load Case Name | `"LOAD_NAME"` | String | - | **Required** |
| (3) | Number of Generations | `"NUM_OF_GEN"` | Integer | - | Required |

### Request Body — Lanczos

```json
{
  "Assign": {
    "1": {
      "ANAL_TYPE": "LANCZOS",
      "FREQ_NO": 30,
      "FREQ_RANGE": {
        "OPT_USE": true,
        "FREQ_MIN": 0.1,
        "FREQ_MAX": 50
      },
      "STURM_SEQ": true
    }
  }
}
```

### Request Body — Ritz Vectors

```json
{
  "Assign": {
    "1": {
      "ANAL_TYPE": "RITZ",
      "GLINK_VECTOR": {
        "OPT_USE": true,
        "GLINK_NUMBER": 3
      },
      "RITZ_LOAD": [
        { "TYPE": "GROUND", "LOAD_NAME": "ACCX", "NUM_OF_GEN": 5 },
        { "TYPE": "GROUND", "LOAD_NAME": "ACCY", "NUM_OF_GEN": 5 },
        { "TYPE": "GROUND", "LOAD_NAME": "ACCZ", "NUM_OF_GEN": 5 },
        { "TYPE": "LOAD", "LOAD_NAME": "DL", "NUM_OF_GEN": 3 },
        { "TYPE": "LOAD", "LOAD_NAME": "LL", "NUM_OF_GEN": 3 }
      ]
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

def update_eigenvalue_m1_ritz():
    payload = {
        "Assign": {
            "1": {
                "ANAL_TYPE": "RITZ",
                "GLINK_VECTOR": {
                    "OPT_USE": True,
                    "GLINK_NUMBER": 3
                },
                "RITZ_LOAD": [
                    {"TYPE": "GROUND", "LOAD_NAME": "ACCX", "NUM_OF_GEN": 5},
                    {"TYPE": "GROUND", "LOAD_NAME": "ACCY", "NUM_OF_GEN": 5},
                    {"TYPE": "GROUND", "LOAD_NAME": "ACCZ", "NUM_OF_GEN": 5},
                    {"TYPE": "LOAD", "LOAD_NAME": "DL", "NUM_OF_GEN": 3}
                ]
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/EIGV-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Eigenvalue (Hyper-S, Ritz) updated:", resp.json())

update_eigenvalue_m1_ritz()
```

---

## 7. /db/HHCT — Heat of Hydration Analysis Control<a id="db-hhct"></a>

Defines Heat of Hydration analysis control data. Sets the integration factor, initial temperature, stress output position, and creep/shrinkage options.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/HHCT` | Create heat of hydration control |
| GET | `{base_url}/db/HHCT` | Get |
| PUT | `{base_url}/db/HHCT/{id}` | Modify |
| DELETE | `{base_url}/db/HHCT/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Final Stage · Last Stage: true · Other Stage: false | `"FINAL_STAGE"` | Boolean | false | Optional |
| 2 | Construction Stage for Hydration · When the "FINAL_STAGE" is false | `"STAGE_NAME"` | String | - | **Required** |
| 3 | Integration Factor | `"THETA"` | Number | 0 | Optional |
| 4 | Initial Temperature | `"INIT_TEMP"` | Number | 0 | Optional |
| 5 | Element Stress Evaluation · Center: "CENTER" · Gauss: "GAUSS" · Nodal Point: "NODAL" | `"EVAL"` | String | "CENTER" | Optional |
| 6 | Creep & Shrinkage Option | `"OPT_IS_CREEP_SHRINKAGE"` | Boolean | false | Optional |
| 7 | Creep & Shrinkage · Insert the data as an object | `"ITEM"` | Object | - | Optional |
| (1) | Type · Creep: "CREEP" · Shrinkage: "SHRINK" · Creep & Shrinkage: "BOTH" | `"TYPE"` | String | "CREEP" | Optional |
| (2) | Creep Calculation Method · General: 0 · Effective Modulus: 1 | `"CREEP_CALC_METHOD"` | Integer | 0 | Optional |
| (3) | [Creep Calculation Method - General] General Data | `"M_GENERAL"` | Object | - | Optional |
| i | Number of Iterations | `"ITER"` | Integer | 0 | Optional |
| ii | Tolerance | `"TOL"` | Number | 0 | Optional |
| (3) | [Creep Calculation Method - Effective Modulus] Effective Modulus Data | `"M_EFF_MOD"` | Object | - | **Required** |
| i | Phi1 | `"PHI1"` | Number | - | Required |
| ii | Day1 | `"DAY1"` | Integer | - | Required |
| iii | Phi2 | `"PHI2"` | Number | - | Required |
| iv | Day2 | `"DAY2"` | Integer | - | Required |
| 8 | Use Equivalent Age by Time & Temperature | `"OPT_USE_EQUI_AGE"` | Boolean | false | Optional |
| 9 | Include Self-weight Load | `"OPT_INCL_SELF_WEIGHT"` | Boolean | false | Optional |
| 10 | Self-weight Factor | `"SELF_WEIGHT_FACTOR"` | Number | 0 | Optional |

### Request Body — General

```json
{
  "Assign": {
    "1": {
      "FINAL_STAGE": true,
      "STAGE_NAME": "",
      "THETA": 1,
      "INIT_TEMP": 20,
      "EVAL": "GAUSS",
      "OPT_USE_EQUI_AGE": true,
      "OPT_INCL_SELF_WEIGHT": false,
      "SELF_WEIGHT_FACTOR": -1,
      "OPT_IS_CREEP_SHRINKAGE": true,
      "ITEM": {
        "TYPE": "BOTH",
        "CREEP_CALC_METHOD": 0,
        "M_GENERAL": { "ITER": 20, "TOL": 0.001 }
      }
    }
  }
}
```

### Request Body — Effective Modulus

```json
{
  "Assign": {
    "1": {
      "FINAL_STAGE": true,
      "STAGE_NAME": "",
      "THETA": 1,
      "INIT_TEMP": 20,
      "EVAL": "GAUSS",
      "OPT_USE_EQUI_AGE": true,
      "OPT_INCL_SELF_WEIGHT": false,
      "SELF_WEIGHT_FACTOR": -1,
      "OPT_IS_CREEP_SHRINKAGE": true,
      "ITEM": {
        "TYPE": "BOTH",
        "CREEP_CALC_METHOD": 1,
        "M_EFF_MOD": { "PHI1": 0.73, "DAY1": 3, "PHI2": 1, "DAY2": 5 }
      }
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

def set_hydration_control():
    payload = {
        "Assign": {
            "1": {
                "FINAL_STAGE": True,          # 마지막 단계
                "STAGE_NAME": "",
                "THETA": 1,                   # 적분계수
                "INIT_TEMP": 20,              # 초기온도 (°C)
                "EVAL": "GAUSS",              # 응력 평가: Gauss point
                "OPT_USE_EQUI_AGE": True,     # 등가재령 사용
                "OPT_INCL_SELF_WEIGHT": False,
                "SELF_WEIGHT_FACTOR": -1,
                "OPT_IS_CREEP_SHRINKAGE": True,
                "ITEM": {
                    "TYPE": "BOTH",            # 크리프 + 건조수축
                    "CREEP_CALC_METHOD": 0,    # General 방식
                    "M_GENERAL": {"ITER": 20, "TOL": 0.001}
                }
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/HHCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Heat of Hydration Control set:", resp.json())

set_hydration_control()
```

<!-- om-fields:35989317531417 -->
**Additional fields from the official text — Heat of Hydration Analysis Control ([35989317531417](https://support.midasuser.com/hc/en-us/articles/35989317531417))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos in the source): `OPT_USE_CREEP_SHRINKAGE`

<!-- /om-fields -->


---

## 8. /db/HHCT-M1 — Heat of Hydration Analysis Control (Hyper-S)<a id="db-hhct-m1"></a>

Heat of hydration analysis control for the Hyper-S (MEC) solver. Adds the number of iterations (`ITER`) and a convergence criteria (`CONVERGENCE`) object.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| GET | `{base_url}/db/HHCT-M1` | Get |
| PUT | `{base_url}/db/HHCT-M1/{id}` | Modify |
| DELETE | `{base_url}/db/HHCT-M1/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Final Stage · Last Stage: true · Other Stage: false | `"FINAL_STAGE"` | boolean (enum) | true | Optional |
| 2 | [When FINAL_STAGE = false] Stage Name | `"STAGE_NAME"` | String | - | **Required** |
| 3 | Initial Temperature | `"INIT_TEMP"` | Number | 20 | Optional |
| 4 | [When FINAL_STAGE = false] Element Stress Evaluation · Center: CENTER · Gauss: GAUSS · Nodal Point: NODAL | `"EVAL"` | String (enum) | "GAUSS" | Optional |
| 5 | Creep & Shrinkage | `"OPT_IS_CREEP_SHRINKAGE"` | Boolean | true | Optional |
| 6 | [When OPT_IS_CREEP_SHRINKAGE = true] Creep & Shrinkage Settings | `"ITEM"` | Object | - | **Required** |
| (1) | [When OPT_IS_CREEP_SHRINKAGE = true] Creep & Shrinkage Type · Creep: CREEP · Shrinkage: SHRINKAGE · Creep && Shrinkage: BOTH | `"TYPE"` | String (enum) | "BOTH" | Optional |
| (2) | [When OPT_IS_CREEP_SHRINKAGE = true] Creep Calculation Method · General: 0 · Effective Modulus: 1 | `"CREEP_CALC_METHOD"` | Integer (enum) | 0 | Optional |
| (3) | [When OPT_IS_CREEP_SHRINKAGE = true] Effective Modulus Input Parameters When CREEP_CALC_METHOD = 1 | `"M_EFF_MOD"` | Object | - | **Required** |
| a | phi 1 | `"PHI1"` | Number | - | Required |
| b | day 1 | `"DAY1"` | Integer | - | Required |
| c | phi 2 | `"PHI2"` | Number | - | Required |
| d | day 2 | `"DAY2"` | Integer | - | Required |
| 7 | Use Equivalent Age by Time & Temperature | `"OPT_USE_EQUI_AGE"` | Boolean | true | Optional |
| 8 | Include Selfweight Load | `"OPT_INCL_SELF_WEIGHT"` | Boolean | false | Optional |
| 9 | [When OPT_INCL_SELF_WEIGHT = true] Self Weight Factor | `"SELF_WEIGHT_FACTOR"` | Number | - | **Required** |
| 10 | Max. No. of Iterations per Increment | `"ITER"` | Integer | 50 | Optional |
| 11 | [When OPT_INCL_SELF_WEIGHT = true] Convergence Criteria / Error Tolerance At least one of DISP, LOAD, or WORK is required. | `"CONVERGENCE"` | Object | - | Optional |
| (1) | Displacement(U) | `"DISP"` | Object | - | Optional |
| (2) | Load(P) | `"LOAD"` | Object | - | Optional |
| (3) | Work(W) | `"WORK"` | Object | - | Optional |
| a | Use Option | `"OPT_CHECK"` | Boolean | - | Required |
| b | Tolerance (when `OPT_CHECK` true) | `"VALUE"` | Number | - | Required |

### Request Body (PUT)

```json
{
  "Assign": {
    "1": {
      "FINAL_STAGE": false,
      "STAGE_NAME": "Stage 1",
      "INIT_TEMP": 20,
      "EVAL": "GAUSS",
      "OPT_IS_CREEP_SHRINKAGE": true,
      "ITEM": {
        "TYPE": "BOTH",
        "CREEP_CALC_METHOD": 1,
        "M_EFF_MOD": { "PHI1": 1, "DAY1": 3, "PHI2": 2, "DAY2": 28 }
      },
      "OPT_USE_EQUI_AGE": true,
      "OPT_INCL_SELF_WEIGHT": true,
      "SELF_WEIGHT_FACTOR": 1,
      "ITER": 50,
      "CONVERGENCE": {
        "DISP": { "OPT_CHECK": true, "VALUE": 0.001 },
        "LOAD": { "OPT_CHECK": true, "VALUE": 0.001 },
        "WORK": { "OPT_CHECK": true, "VALUE": 0.001 }
      }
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

def update_hydration_control_m1():
    payload = {
        "Assign": {
            "1": {
                "FINAL_STAGE": False,
                "STAGE_NAME": "Stage 1",
                "INIT_TEMP": 20,
                "EVAL": "GAUSS",
                "OPT_IS_CREEP_SHRINKAGE": True,
                "ITEM": {
                    "TYPE": "BOTH",
                    "CREEP_CALC_METHOD": 1,             # Effective Modulus
                    "M_EFF_MOD": {"PHI1": 1, "DAY1": 3, "PHI2": 2, "DAY2": 28}
                },
                "OPT_USE_EQUI_AGE": True,
                "OPT_INCL_SELF_WEIGHT": True,
                "SELF_WEIGHT_FACTOR": 1,
                "ITER": 50,                             # 증분당 최대 반복 횟수
                "CONVERGENCE": {                        # 수렴 기준 (최소 1개)
                    "DISP": {"OPT_CHECK": True, "VALUE": 0.001},
                    "LOAD": {"OPT_CHECK": True, "VALUE": 0.001},
                    "WORK": {"OPT_CHECK": True, "VALUE": 0.001}
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/HHCT-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Heat of Hydration (Hyper-S) updated:", resp.json())

update_hydration_control_m1()
```

---

## 9. /db/MVCT — Moving Load Analysis Control<a id="db-mvct"></a>

Defines Moving Load analysis control data. Sets the analysis method, influence line generation points, result options for plate/frame/link, and calculation filters (reaction/displacement/member force/link).

> **¹⁾** `METHOD` (Analysis Method) is a MIDAS Civil NX only item.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/MVCT` | Create moving load control |
| GET | `{base_url}/db/MVCT` | Get |
| PUT | `{base_url}/db/MVCT/{id}` | Modify |
| DELETE | `{base_url}/db/MVCT/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Analysis Method ¹⁾ · Exact: "EXACT" · Pivot: "PIVOT" · Quick: "QUICK" | `"METHOD"` | String | "EXACT" | Optional |
| 2 | Load Point Selection ¹⁾ · Influence Line Dependent Point: "INF" · All Points: "ALL" | `"POINT"` | String | - | **Required** |
| 3 | Influence Generating Points · Number/Line Element: 0 · Distance between Points: 1 | `"iIGP"` | Integer | 0 | Optional |
| 4 | Number/Line Element · When "iIGP" is 0 | `"iIGPN"` | Integer | - | **Required** |
| 5 | Distance between Points · When "iIGP" is 1 | `"DIST"` | Number | - | **Required** |
| 6 | [Analysis Results - Plate] Options · Center: "CENTER" · Center + Nodal: "NODAL" | `"PLATE"` | String | - | **Required** |
| 7 | [Analysis Results - Plate] Stress · Active/Inactive | `"bSTRCALC"` | Boolean | false | Optional |
| 8 | [Analysis Results - Plate] Concurrent Force · Active/Inactive | `"bCONCURRENT"` | Boolean | false | Optional |
| 9 | [Analysis Results - Frame] Options · Normal: "NORMAL" · Normal + Concurrent Force/Stress: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 10 | [Analysis Results - Frame] Combined Stress · Active/Inactive | `"bCSTRCALC"` | Boolean | false | Optional |
| 11 | [Analysis Results - Link] Link Options · Concurrent Force of Elastic/General Links | `"bCONCLINK"` | Boolean | false | Optional |
| 12 | [Calculation Filters - Reactions] Reactions · Active/Inactive | `"bREAC"` | Boolean | false | Optional |
| 13 | [Calculation Filters - Reactions] Option · All: false · Structure Group: true | `"bRG"` | Boolean | false | Optional |
| 14 | [Calculation Filters - Reactions] Structure Group Name · When the "bRG" is true | `"RGN"` | String | - | **Required** |
| 15 | [Calculation Filters - Displacements] Displacements · Active/Inactive | `"bDISP"` | Boolean | false | Optional |
| 16 | [Calculation Filters - Displacements] Option · All: false · Structure Group: true | `"bDG"` | Boolean | false | Optional |
| 17 | [Calculation Filters - Displacements] Structure Group Name · When the "bDG" is true | `"DGN"` | String | - | **Required** |
| 18 | [Calculation Filters - Forces/Moments] Forces/Moments · Active/Inactive | `"bFM"` | Boolean | false | Optional |
| 19 | [Calculation Filters - Forces/Moments] Option · All: false · Structure Group: true | `"bFG"` | Boolean | false | Optional |
| 20 | [Calculation Filters - Forces/Moments] Structure Group Name · When the "bFG" is true | `"FGN"` | String | - | **Required** |
| 21 | [Calculation Filters - Elastic/General Links] Elastic/General Links · Active/Inactive | `"bL"` | Boolean | false | Optional |
| 22 | [Calculation Filters - Elastic/General Links] Option · All: false · Boundary Group: true | `"bLG"` | Boolean | false | Optional |
| 23 | [Calculation Filters - Elastic/General Links] Boundary Group Name · When the "bLG" is true | `"LGN"` | String | - | **Required** |

> Additional parameters when the **Russia code** is applied: `MATTYPE`, `BRIDGETYPE`, `AKMATTYPE`, `AKBRIDGETYPE` (Integer), `MINFACTS2` (Number, minimum factor), `MAXV` (Integer, maximum consecutive vehicles), `INCV` (Integer, vehicle increment), `MAXSPACE` (Number, maximum train spacing).

### Request Body — General

```json
{
  "Assign": {
    "1": {
      "METHOD": "EXACT",
      "POINT": "INF",
      "iIGP": 0,
      "iIGPN": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "bCONCURRENT": true,
      "bCONCLINK": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true,
      "bRG": false,
      "RGN": "",
      "bDISP": true,
      "bDG": false,
      "DGN": "",
      "bFM": true,
      "bFG": false,
      "FGN": "",
      "bL": true,
      "bLG": false,
      "LGN": ""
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

def set_moving_load_control():
    payload = {
        "Assign": {
            "1": {
                "METHOD": "EXACT",       # 정밀 해석법
                "POINT": "INF",          # 영향선 종속점
                "iIGP": 0,               # Number/Line Element 방식
                "iIGPN": 3,              # 부재당 분할 수
                "PLATE": "NODAL",        # 판: 중심+절점
                "bSTRCALC": True,        # 판 응력 계산
                "bCONCURRENT": True,     # 판 동시력
                "bCONCLINK": True,       # 링크 동시력
                "FRAME": "AXIAL",        # 프레임: Normal+동시력
                "bCSTRCALC": True,       # 조합 응력
                "bREAC": True,  "bRG": False, "RGN": "",   # 반력 (전체)
                "bDISP": True,  "bDG": False, "DGN": "",   # 변위 (전체)
                "bFM": True,    "bFG": False, "FGN": "",   # 부재력 (전체)
                "bL": True,     "bLG": False, "LGN": ""    # 링크 (전체)
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control set:", resp.json())

set_moving_load_control()
```

---

## 10. /db/MVCTch — Moving Load Analysis Control – China<a id="db-mvctch"></a>

Moving load analysis control specific to Chinese codes (JTG, etc.). Includes impact factor (`bIF`), code type, natural frequency method, frequency data (`FREQ`), bridge data (`BRIDGE1`), etc.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/MVCTch` | Create |
| GET | `{base_url}/db/MVCTch` | Get |
| PUT | `{base_url}/db/MVCTch/{id}` | Modify |
| DELETE | `{base_url}/db/MVCTch/{id}` | Delete |

### Parameters — Basic (result options shared with MVCT)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Load Point Selection · Influence Line Dependent Point: "INF" · All Points: "ALL" | `"POINT"` | String | - | **Required** |
| 2 | Influence Generating Points · Number/Line Element: 0 · Distance between Points: 1 | `"iIGP"` | Integer | 0 | Optional |
| 3 | Number/Line Element · When "iIGP" is 0 | `"UNUMT"` | Integer | - | **Required** |
| 4 | Distance between Points · When "iIGP" is 1 | `"DIST"` | Number | - | **Required** |
| 5 | [Analysis Results - Plate] Options · Center: "CENTER" · Center + Nodal: "NODAL" | `"PLATE"` | String | - | **Required** |
| 6 | [Analysis Results - Plate] Stress · Active/Inactive | `"bSTRCALC"` | Boolean | false | Optional |
| 7 | [Analysis Results - Frame] Options · Normal: "NORMAL" · Normal + Concurrent Force/Stress: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 8 | [Analysis Results - Frame] Combined Stress · Active/Inactive | `"bCSTRCALC"` | Boolean | false | Optional |
| 9 | [Calculation Filters - Reactions] Reactions · Active/Inactive | `"bREAC"` | Boolean | false | Optional |
| 10 | [Calculation Filters - Reactions] Option · All: false · Structure Group: true | `"bRG"` | Boolean | false | Optional |
| 11 | [Calculation Filters - Reactions] Structure Group Name · When the "bRG" is true | `"RGN"` | String | - | **Required** |
| 12 | [Calculation Filters - Displacements] Displacements · Active/Inactive | `"bDISP"` | Boolean | false | Optional |
| 13 | [Calculation Filters - Displacements] Option · All: false · Structure Group: true | `"bDG"` | Boolean | false | Optional |
| 14 | [Calculation Filters - Displacements] Structure Group Name · When the "bDG" is true | `"DGN"` | String | - | **Required** |
| 15 | [Calculation Filters - Forces/Moments] Elastic/General Links · Active/Inactive | `"bFM"` | Boolean | false | Optional |
| 16 | [Calculation Filters - Forces/Moments] Option · All: false · Boundary Group: true | `"bFG"` | Boolean | false | Optional |
| 17 | [Calculation Filters - Forces/Moments] Boundary Group Name · When the "bLG" is true | `"FGN"` | String | - | **Required** |
| 18 | [Calculation Filters - Elastic/General Links] Elastic/General Links · Active/Inactive | `"bL"` | Boolean | false | Optional |
| 19 | [Calculation Filters - Elastic/General Links] Option · All: false · Boundary Group: true | `"bLG"` | Boolean | false | Optional |
| 20 | [Calculation Filters - Elastic/General Links] Boundary Group Name · When the "bLG" is true | `"LGN"` | String | - | **Required** |

### Parameters — Impact Factor

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 21 | Impact Factor · Active/Inactive | `"bIF"` | Boolean | false | Optional |
| 22 | Code Type (`0`=JTG D60-2015/JTG04 / `1`=Other Codes / `2`=TB 10002-2017 / `3`=Q/CR 9300-2018) | `"iCODETYPE"` | Integer | - | Required |
| 23 | [When the Code Type is JTG D60-2015/JTG04] Natural Frequency Method · User Input: 0 · Simple Beam: 1 · Continuous Beam: 2 · Arch Bridge: 3 · Cable Stayed Bridge: 4 · Suspension Bridge: 5 | `"iNFM"` | Integer | - | **Required** |
| 24 | Span Length (`0`=Span Length by Lane Input / `1`=Loaded Length by Influence Line) | `"iSLCM"` | Integer | - | Required |
| 25 | Vehicle Load Class · Active/Inactive | `"bBC"` | Boolean | false | Optional |
| 26 | Vehicle Load Class Type (`0`=Class I / `1`=Class II) | `"iBC"` | Integer | 0 | Required |
| 27 | [When the Code Type is JTG D60-2015/JTG04] Natural Frequency Data | `"FREQ"` | Object | - | **Required** |
| 28 | [When the Code Type is Other Code] Bridge Data | `"BRIDGE1"` | Object | - | **Required** |
| 29 | [When the Code Type is TB 10002-2017 or Q/CR 8200-2018] Bridge Data | `"BRIDGE2"` | Object | - | **Required** |

> ⚠️ **Checked 2026-08-25:** All 4 fields `iCODETYPE`/`iNFM`/`iSLCM`/`iBC` have enum value lists in the official Specifications table, yet they were missing from the previous document, and they were wrongly listed as Optional when they are actually (conditionally) Required. The `BRIDGE2` object (only for TB 10002-2017/Q·CR 9300-2018 codes) was missing entirely and has been added below as a separate table (article id `35989644995609`).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `RC_bCASE2` type (document `Boolean (기본 false)`, official table `Boolean`) — this table has no cell stating the false default, so dropping the default from the type would lose information.
> - `STL_bCASE2` type (document `Boolean (기본 false)`, official table `Boolean`) — this table has no cell stating the false default, so dropping the default from the type would lose information.
> - `bCHECK` type (document `Boolean (기본 false)`, official table `Boolean`) — this table has no cell stating the false default, so dropping the default from the type would lose information.
> - `bLFAI` type (document `Boolean (기본 false)`, official table `Boolean`) — this table has no cell stating the false default, so dropping the default from the type would lose information.
> - `bLENGTH` type (document `Boolean (기본 false)`, official table `Boolean`) — this table has no cell stating the false default, so dropping the default from the type would lose information.

**Main keys of the FREQ object** (frequency calculation parameters by bridge type):

| Key | Description | Key | Description |
|-----|------|-----|------|
| `"USER_F"` | f [Hz] | `"SBEM_L"`/`"SBEM_E"`/`"SBEM_IC"`/`"SBEM_MC"` | Simple beam L/E/Ic/mc |
| `"CBEM_A"`/`"CBEM_B"`/`"CBEM_L"`/`"CBEM_E"`/`"CBEM_IC"`/`"CBEM_MC"` | Continuous beam a/b/L/E/Ic/mc | `"iARCH_TYPE"` | Arch bridge type |
| `"ARCH_N"`/`"ARCH_F"`/`"ARCH_L"`/`"ARCH_E"`/`"ARCH_IC"`/`"ARCH_MC"` | Arch bridge n/f/L/E/Ic/mc | `"CABL_A"`/`"CABL_L"` | Cable-stayed bridge a/L |
| `"SUSP_L"`/`"SUSP_E"`/`"SUSP_I"`/`"SUSP_HG"`/`"SUSP_M"` | Suspension bridge L/E/I/Hg/m | | |

**BRIDGE1 object — fields by `"BTYPE"` (Bridge Type: `"RC"` / `"STEEL"` / `"MBRG"` (Old Urban Bridge) / `"TRAIN"` (Train·Subway)):**

| Key | Description | Value Type |
| --- | --- | --- |
| `"RC_C1L1"`/`"RC_C1F1"`/`"RC_C1L2"`/`"RC_C1F2"` | RC — Case 1 L1/F1/L2/F2 | Number |
| `"RC_bCASE2"` | RC — use Case 2 | Boolean (default false) |
| `"RC_C2L1"`/`"RC_C2F1"`/`"RC_C2L2"`/`"RC_C2F2"` | RC — Case 2 L1/F1/L2/F2 (when `RC_bCASE2`=true) | Number |
| `"RC_GROUP"` | RC — structure group name | String |
| `"STL_C1V1"`/`"STL_C1V2"` | Steel — Case 1 V1/V2 | Number |
| `"STL_bCASE2"` | Steel — use Case 2 | Boolean (default false) |
| `"STL_C2V1"`/`"STL_C2V2"` | Steel — Case 2 V1/V2 (when `STL_bCASE2`=true) | Number |
| `"STL_GROUP"` | Steel — structure group name | String |
| `"MBRG_RL1"`/`"MBRG_RF1"`/`"MBRG_RL2"`/`"MBRG_RF2"`/`"MBRG_RF3"`/`"MBRG_RF4"` | Old Urban Bridge — lane load impact factor L1/F1/L2/F2/F3/F4 | Number |
| `"MBRG_CF1"`/`"MBRG_CF2"`/`"MBRG_CF3"` | Old Urban Bridge — vehicle load impact factor F1/F2/F3 | Number |
| `"TRAIN_SUB_TYPE"` | Train — Sub-Type(`"SIMPLE"`/`"COMPOSITE"`/`"RCCONC"`/`"RCARCH"`) | String |
| `"TRAIN_NUMERATOR"`/`"TRAIN_DENOMINATOR"` | Train — Value 1 / Value 2 | Number |
| `"TRAIN_H"` | Train — Surcharge Thickness (`TRAIN_SUB_TYPE="RCCONC"` only) | Number |
| `"TRAIN_bCLSL"` | Train — Apply Loaded Span Length (`RCCONC` only, `0`=not considered/`1`=considered) | Integer |
| `"TRAIN_LAMBDA"`/`"TRAIN_F"` | Train — Lambda / f (`RCARCH` only) | Number |
| `"TRAIN_bALSL"` | Train — Apply Loaded Span Length (`RCARCH` only, `0`=not considered/`1`=considered) | Integer |
| `"TRAIN_GROUP"` | Train — structure group name | String |

**BRIDGE2 object** (only for `iCODETYPE`=2 TB 10002-2017 / 3 Q·CR 9300-2018) — fields by `"BTYPE"` (Bridge Type: `"RAILWAY"` (Passenger-Freight Mixed Line·Heavy Haul Railway Bridge) / `"RAILBRG"` (High Speed· Intercity Railway Bridge) / `"RAILCUL"` (High Speed·Intercity Railway Culvert)):

| Key | Description | Value Type |
| --- | --- | --- |
| `"METHOD"` | RAILWAY — Sub-Type(`"SIMPLE"`/`"COMPOSITE"`/`"RCCONC"`/`"RCARCH"`) | String |
| `"SIMPLE_U"`/`"SIMPLE_L"` | RAILWAY(`METHOD="SIMPLE"`) — Value 1/2 | Number |
| `"COMPO_U"`/`"COMPO_L"` | RAILWAY(`METHOD="COMPOSITE"`) — Value 1/2 | Number |
| `"CONC_U"`/`"CONC_L"`/`"CONC_H"` | RAILWAY(`METHOD="RCCONC"`) — Value 1/2, Surcharge Thickness | Number |
| `"ARCH_U"`/`"ARCH_L"`/`"ARCH_LAMBDA"`/`"ARCH_F"` | RAILWAY(`METHOD="RCARCH"`) — Value 1/2, Lambda, f | Number |
| `"bCHECK"` | RAILWAY(`RCCONC`/`RCARCH`) — whether to Apply Loaded Span Length | Boolean (default false) |
| `"GROUP"` | RAILWAY(`RCCONC`/`RCARCH`) — structure group name | String |
| `"MU1"`/`"MU2"`/`"MU3"` | RAILBRG·RAILCUL common — Value 1/2/3 for calculating mu | Number |
| `"bLFAI"` | RAILBRG·RAILCUL common — whether to Apply Loaded Span Length | Boolean (default false) |
| `"LFAI"` | RAILBRG·RAILCUL common — Lfai (when `bLFAI`=false) | Number |
| `"bCHECK"` | RAILBRG only — Apply Loaded Span Length (when `bLFAI`=true) | Boolean (default false) |
| `"bLENGTH"` | RAILCUL only — Apply Loaded Span Length (when `bLFAI`=true) | Boolean (default false) |
| `"MUR1"`/`"MUR2"`/`"MUR3"` | RAILCUL only — Value 1/2/3 for calculating mu Reduction | Number |
| `"HC"` | RAILCUL only — Surcharge Thickness | Number |
| `"GROUP"` | RAILBRG·RAILCUL common — structure group name | String |

> The `BRIDGE2.bCHECK`/`GROUP` keys are shared by name between the RAILWAY and RAILBRG branches (the official table also reuses the same Key) — interpret them by branch using `BTYPE`.

### Request Body (summary example)

```json
{
  "Assign": {
    "1": {
      "POINT": "INF",
      "iIGP": 0,
      "UNUMT": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true, "bRG": false, "RGN": "",
      "bDISP": true, "bDG": false, "DGN": "",
      "bFM": true, "bFG": false, "FGN": "",
      "bL": true, "bLG": false, "LGN": "",
      "bIF": true,
      "iCODETYPE": 0,
      "iNFM": 0,
      "bBC": false,
      "FREQ": {
        "USER_F": 0,
        "SBEM_L": 30, "SBEM_E": 3.0e10, "SBEM_IC": 0.5, "SBEM_MC": 2500
      }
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

def set_moving_load_china():
    payload = {
        "Assign": {
            "1": {
                "POINT": "INF", "iIGP": 0, "UNUMT": 3,
                "PLATE": "NODAL", "bSTRCALC": True,
                "FRAME": "AXIAL", "bCSTRCALC": True,
                "bREAC": True, "bRG": False, "RGN": "",
                "bDISP": True, "bDG": False, "DGN": "",
                "bFM": True,  "bFG": False, "FGN": "",
                "bL": True,   "bLG": False, "LGN": "",
                "bIF": True,           # 충격계수 사용
                "iCODETYPE": 0,        # 코드 타입
                "iNFM": 0,             # 고유진동수 산정법
                "bBC": False,          # 차량하중등급 미사용
                "FREQ": {              # 단순보 진동수 데이터
                    "USER_F": 0,
                    "SBEM_L": 30, "SBEM_E": 3.0e10,
                    "SBEM_IC": 0.5, "SBEM_MC": 2500
                }
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTch", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (China) set:", resp.json())

set_moving_load_china()
```

---

## 11. /db/MVCTid — Moving Load Analysis Control – India<a id="db-mvctid"></a>

Moving load analysis control specific to Indian codes (IRC/IRS). Includes the bridge type for impact/CDA calculation and railway bridge information (tracks, sleeper width, fill depth), etc. Calculation filter group keys use the `*GP` suffix.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/MVCTid` | Create |
| GET | `{base_url}/db/MVCTid` | Get |
| PUT | `{base_url}/db/MVCTid/{id}` | Modify |
| DELETE | `{base_url}/db/MVCTid/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Influence Generating Points · Number/Line Element: 0 · Distance between Points: 1 | `"iIGP"` | Integer | 0 | Optional |
| 2 | Number/Line Element · When "iIGP" is 0 | `"UNUMT"` | Integer | - | **Required** |
| 3 | Distance between Points · When "iIGP" is 1 | `"DIST"` | Number | - | **Required** |
| 4 | [Analysis Results - Plate] Options · Center: "CENTER" · Center + Nodal: "NODAL" | `"PLATE"` | String | - | **Required** |
| 5 | [Analysis Results - Plate] Stress · Active/Inactive | `"bSTRCALC"` | Boolean | false | Optional |
| 6 | [Analysis Results - Frame] Options · Normal: "NORMAL" · Normal + Concurrent Force/Stress: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 7 | [Analysis Results - Frame] Combined Stress · Active/Inactive | `"bCSTRCALC"` | Boolean | false | Optional |
| 8 | [Calculation Filters - Reactions] Reactions · Active/Inactive | `"bREAC"` | Boolean | false | Optional |
| 9 | Reactions Option (All/Group) | `"bRGP"` | Boolean | false | Optional |
| 10 | Reactions Group Name | `"RGP"` | String | - | Required |
| 11 | [Calculation Filters - Displacements] Displacements · Active/Inactive | `"bDISP"` | Boolean | false | Optional |
| 12 | Displacements Option (All/Group) | `"bDGP"` | Boolean | false | Optional |
| 13 | Displacements Group Name | `"DGP"` | String | - | Required |
| 14 | [Calculation Filters - Forces/Moments] Forces/Moments · Active/Inactive | `"bFM"` | Boolean | false | Optional |
| 15 | [Calculation Filters - Forces/Moments] Option · All: false · Structure Group: true | `"bFGP"` | Boolean | false | Optional |
| 16 | [Calculation Filters - Forces/Moments] Structure Group Name · When the "bFG" is true | `"FGP"` | String | - | **Required** |
| 17 | [Calculation Filters - Elastic/General Links] Elastic/General Links · Active/Inactive | `"bL"` | Boolean | false | Optional |
| 18 | [Calculation Filters - Elastic/General Links] Option · All: false · Boundary Group: true | `"bLG"` | Boolean | false | Optional |
| 19 | [Calculation Filters - Elastic/General Links] Boundary Group Name · When the "bLG" is true | `"LGP"` | String | - | **Required** |
| 20 | [Impact/CDA Calculation] Bridge Type · Steel: 0 · RC: 1 | `"BRIDGE"` | Integer | 0 | Optional |
| 21 | [Railway Bridge Information] Track · Single: 0 · Double: 1 · Multiple: 2 | `"TRACKS"` | Integer | 0 | Optional |
| 22 | [Railway Bridge Information] Sleeper Width Type · Type 1: 0 · Type 2: 1 · User: 2 | `"WIDTHTYPE"` | Integer | 0 | Optional |
| 23 | Sleeper Width for User | `"WIDTH"` | Number | 0 | Optional |
| 24 | Depth of Fill | `"DEPTH"` | Number | 0 | Optional |
| 25 | Maximum Successive Vehicles | `"VHMAX"` | Integer | - | Required |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "iIGP": 0,
      "UNUMT": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true, "bRGP": false, "RGP": "",
      "bDISP": true, "bDGP": false, "DGP": "",
      "bFM": true, "bFGP": false, "FGP": "",
      "bL": true, "bLG": false, "LGP": "",
      "BRIDGE": 0,
      "TRACKS": 0,
      "WIDTHTYPE": 0,
      "WIDTH": 0,
      "DEPTH": 10,
      "VHMAX": 10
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

def set_moving_load_india():
    payload = {
        "Assign": {
            "1": {
                "iIGP": 0, "UNUMT": 3,
                "PLATE": "NODAL", "bSTRCALC": True,
                "FRAME": "AXIAL", "bCSTRCALC": True,
                "bREAC": True, "bRGP": False, "RGP": "",
                "bDISP": True, "bDGP": False, "DGP": "",
                "bFM": True,  "bFGP": False, "FGP": "",
                "bL": True,   "bLG": False, "LGP": "",
                "BRIDGE": 0,        # Steel bridge
                "TRACKS": 0,        # Single track
                "WIDTHTYPE": 0,     # Type 1
                "WIDTH": 0,
                "DEPTH": 10,        # 성토 깊이
                "VHMAX": 10         # 최대 연속 차량 수
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTid", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (India) set:", resp.json())

set_moving_load_india()
```

---

## 12. /db/MVCTbs — Moving Load Analysis Control – BS<a id="db-mvctbs"></a>

Moving load analysis control specific to British codes (BS 5400 / BD 37/01 / CS 454). Additionally specifies the number of Notional Lanes.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/MVCTbs` | Create |
| GET | `{base_url}/db/MVCTbs` | Get |
| PUT | `{base_url}/db/MVCTbs/{id}` | Modify |
| DELETE | `{base_url}/db/MVCTbs/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Influence Generating Points · Number/Line Element: 0 · Distance between Points: 1 | `"iIGP"` | Integer | 0 | Optional |
| 2 | Number/Line Element · When "iIGP" is 0 | `"UNUMT"` | Integer | - | **Required** |
| 3 | Distance between Points · When "iIGP" is 1 | `"DIST"` | Number | - | **Required** |
| 4 | [Analysis Results - Plate] Options · Center: "CENTER" · Center + Nodal: "NODAL" | `"PLATE"` | String | - | **Required** |
| 5 | [Analysis Results - Plate] Stress · Active/Inactive | `"bSTRCALC"` | Boolean | false | Optional |
| 6 | [Analysis Results - Plate] Concurrent Force · Active/Inactive | `"bCONCURRENT"` | Boolean | false | Optional |
| 7 | [Analysis Results - Frame] Options · Normal: "NORMAL" · Normal + Concurrent Force/Stress: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 8 | [Analysis Results - Frame] Combined Stress · Active/Inactive | `"bCSTRCALC"` | Boolean | false | Optional |
| 9 | [Calculation Fiters - Reactions] Reactions · Active/Inactive | `"bREAC"` | Boolean | false | Optional |
| 10 | [Calculation Fiters - Reactions] Option · All: false · Structure Group: true | `"bRGP"` | Boolean | false | Optional |
| 11 | [Calculation Fiters - Reactions] Structure Group Name · When the "bRG" is true | `"RGP"` | String | - | **Required** |
| 12 | [Calculation Fiters - Displacements] Displacements · Active/Inactive | `"bDISP"` | Boolean | false | Optional |
| 13 | Displacements Option (All/Group) | `"bDGP"` | Boolean | false | Optional |
| 14 | Displacements Group Name | `"DGP"` | String | - | Required |
| 15 | [Calculation Fiters - Forces/Moments] Forces/Moments · Active/Inactive | `"bFM"` | Boolean | false | Optional |
| 16 | [Calculation Fiters - Forces/Moments] Option · All: false · Structure Group: true | `"bFGP"` | Boolean | false | Optional |
| 17 | [Calculation Fiters - Forces/Moments] Structure Group Name · When the "bFG" is true | `"FGP"` | String | - | **Required** |
| 18 | [Calculation Fiters - Elastic/General Links] Elastic/General Links · Active/Inactive | `"bL"` | Boolean | false | Optional |
| 19 | [Calculation Fiters - Elastic/General Links] Option · All: false · Boundary Group: true | `"bLG"` | Boolean | false | Optional |
| 20 | [Calculation Fiters - Elastic/General Links] Boundary Group Name · When the "bLG" is true | `"LGP"` | String | - | **Required** |
| 21 | [Number of Notional Lanes] N for HA Lane Factor (BD/37/01) or ALL Model 2 (CS 454) · N < 6: 0 · N >= 6: 1 | `"NUMLANE"` | Integer | 0 | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "iIGP": 0,
      "UNUMT": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "bCONCURRENT": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true, "bRGP": false, "RGP": "",
      "bDISP": true, "bDGP": false, "DGP": "",
      "bFM": true, "bFGP": false, "FGP": "",
      "bL": true, "bLG": false, "LGP": "",
      "NUMLANE": 0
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

def set_moving_load_bs():
    payload = {
        "Assign": {
            "1": {
                "iIGP": 0, "UNUMT": 3,
                "PLATE": "NODAL", "bSTRCALC": True, "bCONCURRENT": True,
                "FRAME": "AXIAL", "bCSTRCALC": True,
                "bREAC": True, "bRGP": False, "RGP": "",
                "bDISP": True, "bDGP": False, "DGP": "",
                "bFM": True,  "bFGP": False, "FGP": "",
                "bL": True,   "bLG": False, "LGP": "",
                "NUMLANE": 0     # N < 6
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTbs", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (BS) set:", resp.json())

set_moving_load_bs()
```

<!-- om-fields:35989838706969 -->
**Additional fields from the official text — Moving Load Analysis Control - BS ([35989838706969](https://support.midasuser.com/hc/en-us/articles/35989838706969))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 13 | [Calculation Fiters - Displacements] Option · All: false · Structure Group: true | `"bDP"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 13. /db/MVCTtr — Moving Load Analysis Control – Transverse<a id="db-mvcttr"></a>

Transverse moving load analysis control. Sets the number of unit loads, analysis result type and result options (combined stress/reaction/displacement/member force).

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/MVCTtr` | Create |
| GET | `{base_url}/db/MVCTtr` | Get |
| PUT | `{base_url}/db/MVCTtr/{id}` | Modify |
| DELETE | `{base_url}/db/MVCTtr/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Load Point Selection · Influence Line Dependent Point: 1 · All Point: 2 | `"LOAD_POINT_SEL"` | Integer | - | **Required** |
| 2 | Influence Generation Method · Number/Line Element: 0 · Distance between Points: 1 | `"INFL_GEN_POINT"` | Integer | 0 | Optional |
| 3 | Number/Line Element · When "INFL_GEN_POINT" is 0 | `"NUM_UNIT_LOAD"` | Integer | - | **Required** |
| 4 | Distance between Points · When "INFL_GEN_POINT" is 1 | `"DISTANCE"` | Number | - | **Required** |
| 5 | Analysis Results Type · Normal: 1 · Normal + Concurrent Force/Stress: 2 | `"ANALYSIS_RESULT"` | Integer | - | **Required** |
| 6 | Combined Stress · Active/Inactive | `"OPT_COMBINED_STR"` | Boolean | false | Optional |
| 7 | Reactions · Active/Inactive | `"OPT_REACTIONS"` | Boolean | false | Optional |
| 8 | Displacement · Active/Inactive | `"OPT_DISPLACEMENTS"` | Boolean | false | Optional |
| 9 | Forces/Moments · Active/Inactive | `"OPT_FORCE"` | Boolean | false | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "LOAD_POINT_SEL": 1,
      "INFL_GEN_POINT": 0,
      "NUM_UNIT_LOAD": 3,
      "ANALYSIS_RESULT": 2,
      "OPT_COMBINED_STR": true,
      "OPT_REACTIONS": true,
      "OPT_DISPLACEMENTS": true,
      "OPT_FORCE": false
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

def set_moving_load_transverse():
    payload = {
        "Assign": {
            "1": {
                "LOAD_POINT_SEL": 1,       # 영향선 종속점
                "INFL_GEN_POINT": 0,       # Number/Line Element
                "NUM_UNIT_LOAD": 3,        # 단위하중 분할 수
                "ANALYSIS_RESULT": 2,      # Normal + 동시력/응력
                "OPT_COMBINED_STR": True,  # 조합 응력
                "OPT_REACTIONS": True,     # 반력
                "OPT_DISPLACEMENTS": True, # 변위
                "OPT_FORCE": False         # 부재력/모멘트
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTtr", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (Transverse) set:", resp.json())

set_moving_load_transverse()
```

---

## 14. /db/SMCT — Settlement Analysis Control Data<a id="db-smct"></a>

Defines Settlement analysis control data. Sets whether Concurrent Force calculation is enabled for plate/link elements.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/SMCT` | Create |
| GET | `{base_url}/db/SMCT` | Get |
| PUT | `{base_url}/db/SMCT/{id}` | Modify |
| DELETE | `{base_url}/db/SMCT/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Plate Concurrent Force · Active: true · Inactive: false | `"CONCURRENT_CALC"` | Boolean | false | Optional |
| 2 | Elastic / General Links Concurrent Force · Active: true · Inactive: false | `"CONCURRENT_LINK"` | Boolean | false | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "CONCURRENT_CALC": true,
      "CONCURRENT_LINK": false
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

def set_settlement_control():
    payload = {
        "Assign": {
            "1": {
                "CONCURRENT_CALC": True,   # 판 요소 동시력 계산
                "CONCURRENT_LINK": False   # 링크 요소 동시력 계산
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/SMCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Settlement Control set:", resp.json())

set_settlement_control()
```

---

## 15. /db/NLCT — Nonlinear Analysis Control Data<a id="db-nlct"></a>

Defines Nonlinear analysis control data. Depending on the nonlinear type and iteration method (Newton-Raphson/Arc-Length/Displacement-Control), per-load-case control items (`NEWTON_ITEMS`/`ARCLEN_ITEMS`/`DISPCT_ITEMS`) are used.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/NLCT` | Create |
| GET | `{base_url}/db/NLCT` | Get |
| PUT | `{base_url}/db/NLCT/{id}` | Modify |
| DELETE | `{base_url}/db/NLCT/{id}` | Delete |

### Parameters — Common

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Nonlinear Type · Geometry Nonlinear: "GEOM" · Material Nonlinear: "MATL" · Geometry/Material Nonlinear: "GEOM+MATL" | `"NONLINEAR_TYPE"` | String | "GEOM" | Optional |
| 2 | Iteration Method · Newton-Raphson: "NEWTON" · Arc-Length: "ARC" · Displacement-Control: "DISP" | `"ITERATION_METHOD"` | String | "NEWTON" | Optional |
| 3 | Energy Norm · Active/Inactive | `"OPT_ENERGY_NORM"` | Boolean | false | Optional |
| 4 | Energy Norm | `"ENERGY_NORM"` | Number | - | Required |
| 5 | Displacement Norm · Active/Inactive | `"OPT_DISPLACEMENT_NORM"` | Boolean | false | Optional |
| 6 | Displacement Norm | `"DISPLACEMENT_NORM"` | Number | - | Required |
| 7 | Force Norm · Active/Inactive | `"OPT_FORCE_NORM"` | Boolean | false | Optional |
| 8 | Force Norm | `"FORCE_NORM"` | Number | - | Required |

### Parameters — Newton-Raphson (`ITERATION_METHOD = "NEWTON"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 9 | Number of Load Steps | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | Maximum Number of Iterations/Load Step | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | [Iteration Method: Newton-Raphson] Load Case Specific Nonlinear Analysis Control Data - Newton-Raphson · Insert the data as an object | `"NEWTON_ITEMS"` | Array [Object] | - | **Required** |
| (1) | Iteration Method (`"NEWTON"`) | `"ITERATION_METHOD"` | String | "NEWTON" | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Number of Load Steps | `"NUMBER_STEPS"` | Number | - | Required |
| (4) | Max Iterations/Load Step | `"MAX_ITERATIONS"` | Integer | - | Required |
| (5) | Load Factor (Index: Step) | `"LOAD_FACTORS"` | Array [Number] | 1 | Optional |

### Parameters — Arc-Length (`ITERATION_METHOD = "ARC"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 9 | Number of Load Steps | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | Maximum Number of Iterations/Load Step | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | Initial Force Ratio for Unit Arc-Length | `"INITIAL_FORCE_RATIO_ARC_LEN"` | Number | - | Required |
| 12 | Maximum Displacement Bound | `"MAXIMUM_DISPLACEMENT"` | Number | 0 | Optional |
| 13 | Load Case Specific Data | `"ARCLEN_ITEMS"` | Array [Object] | - | Required |
| (1) | Iteration Method (`"ARC"`) | `"ITERATION_METHOD"` | String | "ARC" | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Initial Force Ratio for Unit Arc-Length | `"INITIAL_FORCE_RATIO_ARC_LEN"` | Number | - | Required |
| (4) | Number of Steps | `"NUMBER_STEPS"` | Number | - | Required |
| (5) | Max Iterations/Increment Step | `"MAX_ITERATIONS"` | Integer | - | Required |
| (6) | Maximum Displacement | `"MAXIMUM_DISPLACEMENT"` | Number | 0 | Optional |

> ⚠️ **Checked 2026-08-25:** `MAXIMUM_DISPLACEMENT` (No. 12 at the top level and in `ARCLEN_ITEMS`(6)) has default `0`/Optional in both the official Specifications table and examples, but was previously listed as Required by mistake (article id `35990229420441`).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `INITIAL_FORCE_RATIO_ARC_LEN` type (document `Number`, official table `Integer`) — the JSON Schema of official article 35990229420441 explicitly gives `type: number` for `NLCT.INITIAL_FORCE_RATIO_ARC_LEN`.

### Parameters — Displacement-Control (`ITERATION_METHOD = "DISP"`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 9 | Number of Steps | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | Max Iterations/Load Step | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | [Iteration Method: Displacement-Control] Master Node ID Number | `"MASTER_NODE"` | Integer | - | **Required** |
| 12 | [Iteration Method: Displacement-Control] Direction · Dx: 0 · Dy: 1 · Dz: 2 | `"DIRECTION"` | Integer | 0 | Optional |
| 13 | Maximum Displacement | `"MAXIMUM_DISPLACEMENT"` | Number | - | Required |
| 14 | Load Case Specific Data | `"DISPCT_ITEMS"` | Array [Object] | - | Required |
| (1) | Iteration Method (`"DISP"`) | `"ITERATION_METHOD"` | String | "DISP" | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Number of Steps | `"NUMBER_STEPS"` | Integer | - | Required |
| (4) | Max Iterations/Load Step | `"MAX_ITERATIONS"` | Number | - | Required |
| (5) | Master Node ID | `"MASTER_NODE"` | Integer | - | Required |
| (6) | Direction (Dx: 0 / Dy: 1 / Dz: 2) | `"DIRECTION"` | Integer | 0 | Optional |
| (7) | Maximum Displacement | `"MAXIMUM_DISPLACEMENT"` | Number | - | Required |
| (8) | Master Node Displacement (Index: Step) | `"LOAD_FACTORS"` | Array [Number] | 1 | Optional |

### Request Body — Newton-Raphson

```json
{
  "Assign": {
    "1": {
      "NONLINEAR_TYPE": "GEOM+MATL",
      "ITERATION_METHOD": "NEWTON",
      "NUMBER_STEPS": 1,
      "MAX_ITERATIONS": 30,
      "OPT_ENERGY_NORM": true,
      "ENERGY_NORM": 0.001,
      "OPT_DISPLACEMENT_NORM": true,
      "DISPLACEMENT_NORM": 0.001,
      "OPT_FORCE_NORM": true,
      "FORCE_NORM": 0.001,
      "NEWTON_ITEMS": [
        {
          "ITERATION_METHOD": "NEWTON",
          "LCNAME": "A",
          "NUMBER_STEPS": 1,
          "MAX_ITERATIONS": 30,
          "LOAD_FACTORS": [1]
        }
      ],
      "DISPCT_ITEMS": [
        {
          "ITERATION_METHOD": "DISP",
          "LCNAME": "B",
          "NUMBER_STEPS": 1,
          "MAX_ITERATIONS": 10,
          "MASTER_NODE": 1,
          "DIRECTION": 0,
          "MAXIMUM_DISPLACEMENT": 0.1,
          "LOAD_FACTORS": [1]
        }
      ]
    }
  }
}
```

### Request Body — Arc-Length

```json
{
  "Assign": {
    "1": {
      "NONLINEAR_TYPE": "GEOM+MATL",
      "ITERATION_METHOD": "ARC",
      "NUMBER_STEPS": 100,
      "MAX_ITERATIONS": 10,
      "INITIAL_FORCE_RATIO_ARC_LEN": 5,
      "MAXIMUM_DISPLACEMENT": 0,
      "OPT_ENERGY_NORM": true,
      "ENERGY_NORM": 0.001,
      "OPT_DISPLACEMENT_NORM": true,
      "DISPLACEMENT_NORM": 0.001,
      "OPT_FORCE_NORM": true,
      "FORCE_NORM": 0.001,
      "ARCLEN_ITEMS": [
        {
          "ITERATION_METHOD": "ARC",
          "LCNAME": "A",
          "INITIAL_FORCE_RATIO_ARC_LEN": 5,
          "NUMBER_STEPS": 100,
          "MAX_ITERATIONS": 10,
          "MAXIMUM_DISPLACEMENT": 1
        }
      ]
    }
  }
}
```

### Request Body — Displacement-Control

```json
{
  "Assign": {
    "1": {
      "NONLINEAR_TYPE": "GEOM+MATL",
      "ITERATION_METHOD": "DISP",
      "NUMBER_STEPS": 1,
      "MAX_ITERATIONS": 10,
      "MASTER_NODE": 1,
      "DIRECTION": 0,
      "MAXIMUM_DISPLACEMENT": 0.1,
      "OPT_ENERGY_NORM": true,
      "ENERGY_NORM": 0.001,
      "OPT_DISPLACEMENT_NORM": true,
      "DISPLACEMENT_NORM": 0.001,
      "OPT_FORCE_NORM": true,
      "FORCE_NORM": 0.001,
      "DISPCT_ITEMS": [
        {
          "ITERATION_METHOD": "DISP",
          "LCNAME": "B",
          "NUMBER_STEPS": 1,
          "MAX_ITERATIONS": 10,
          "MASTER_NODE": 1,
          "DIRECTION": 0,
          "MAXIMUM_DISPLACEMENT": 0.1,
          "LOAD_FACTORS": [1]
        }
      ]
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

def set_nonlinear_control_newton():
    payload = {
        "Assign": {
            "1": {
                "NONLINEAR_TYPE": "GEOM+MATL",     # 기하+재료 비선형
                "ITERATION_METHOD": "NEWTON",      # Newton-Raphson
                "NUMBER_STEPS": 1,
                "MAX_ITERATIONS": 30,
                "OPT_ENERGY_NORM": True,  "ENERGY_NORM": 0.001,
                "OPT_DISPLACEMENT_NORM": True, "DISPLACEMENT_NORM": 0.001,
                "OPT_FORCE_NORM": True,   "FORCE_NORM": 0.001,
                "NEWTON_ITEMS": [
                    {
                        "ITERATION_METHOD": "NEWTON",
                        "LCNAME": "PUSH",
                        "NUMBER_STEPS": 10,
                        "MAX_ITERATIONS": 30,
                        "LOAD_FACTORS": [0.1, 0.2, 0.3, 0.4, 0.5,
                                         0.6, 0.7, 0.8, 0.9, 1.0]
                    }
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/NLCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Nonlinear Control (Newton-Raphson) set:", resp.json())

set_nonlinear_control_newton()
```

---

## 16. /db/NLCT-M1 — Nonlinear Analysis Control (Hyper-S)<a id="db-nlct-m1"></a>

Nonlinear analysis control for the Hyper-S (MEC) solver. The scope is specified with `LC_SCOPE`, and `LOAD_STEPS` (step mode/output) and `CONV_CRITERIA` (convergence criteria) are used as nested objects. Supported iteration methods are Force Control (`FORCE`), Arc Length (`ARC`) and Displacement Control (`DISP`).

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| GET | `{base_url}/db/NLCT-M1` | Get |
| PUT | `{base_url}/db/NLCT-M1/{id}` | Modify |
| DELETE | `{base_url}/db/NLCT-M1/{id}` | Delete |

### Parameters — Common

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Nonlinear Analysis Type · Global: ALL · Load Case: SELECT | `"LC_SCOPE"` | String (enum) | "ALL" | Optional |
| 6 | [When LC_SCOPE = "SELECT"] Load Case Name | `"LOAD_CASE"` | String | - | **Required** |
| 2 | [When LC_SCOPE = "SELECT"] Geometry Nonlinear · Geometry: GEOM · Material: MATL · Geometry + Material: GEOM_MATL | `"NONLINEAR_TYPE"` | String (enum) | - | **Required** |
| 3 | [When LC_SCOPE = "SELECT"] Iteration Method · Force Control: FORCE · Arc-Length: ARC · Displacement Control: DISP | `"ITER_METHOD"` | String (enum) | - | **Required** |
| 4 | Load step configuration | `"LOAD_STEPS"` | Object | - | Required |
| 5 | Convergence criteria | `"CONV_CRITERIA"` | Object | - | **Required** |
| 7 | Advanced Nonlinear Setting | `"ADVANCED"` | Object | - | Optional |

> ⚠️ **Checked 2026-08-25:** `LOAD_CASE` (No. 6) was entirely missing from the previous document — it is required when creating a new item with `LC_SCOPE="SELECT"`. The `ADVANCED` (No. 7) object was also missing entirely (article id `56506850582425`). The official JSON Schema unusually includes detailed implementation comments, which were used as the basis. According to the Schema comments, if `LOAD_CASE` is not specified when modifying an existing item, the existing value is kept.

### Parameters — LOAD_STEPS Object (fields used differ by `ITER_METHOD`)

| Key | Value Type | Default | Description |
| --- | --- | --- | --- |
| `"STEP_MODE"` | string (enum) | - | Step mode (Required). Fixed to `"AUTO"` in the UI when `ITER_METHOD="ARC"` |
| `"NUMBER_STEPS"` | integer | 1 | Number of steps (required when `STEP_MODE="AUTO"`) |
| `"OUTPUT"` | string (enum) | "EVERY" | Intermediate output (required when `STEP_MODE="AUTO"`) |
| `"MANUAL_STEPS"` | array | - | User-defined step list (when `STEP_MODE="MANUAL"`) |
| `"MIN_ARC_RATIO"` | number | - | (`ITER_METHOD="ARC"`) Minimum arc-length adjustment ratio |
| `"MAX_ARC_RATIO"` | number | - | (`ITER_METHOD="ARC"`) Maximum arc-length adjustment ratio |
| `"MAX_ARC_INCREMENTS"` | integer | - | (`ITER_METHOD="ARC"`) Maximum number of arc-length increments |
| `"MASTER_NODE"` | Integer | - | (`ITER_METHOD="DISP"`) Master node ID |
| `"MAX_DISP"` | number | - | (`ITER_METHOD="DISP"`) Maximum displacement — an explicit value is required, since validation fails if the server fills in 0 |
| `"DIRECTION"` | string (enum) | "DX" | (`ITER_METHOD="DISP"`) Direction |
| `"REF_NODE"` | Object | - | (`ITER_METHOD="DISP"`) Reference (relative) node — sub-keys `OPT_USE` (Boolean, Required)/`NODE` (Integer, default 0 when `OPT_USE=false`) |

### Parameters — CONV_CRITERIA Object

Each of `DISP` (displacement) / `LOAD` (load) / `WORK` (work) — at least 1 must have `OPT_USE=true`:

| Key | Value Type | Default | Description |
| --- | --- | --- | --- |
| `"OPT_USE"` | Boolean | - | Whether this criterion is used (Required) |
| `"VALUE"` | number | - | Tolerance (required when `OPT_USE=true`) |

### Parameters — ADVANCED Object (advanced nonlinear settings, all Optional — server defaults are used if not specified)

| Key | Value Type | Default | Description |
| --- | --- | --- | --- |
| `"OPT_USE_DEFAULT"` | Boolean | - | Whether to use default settings (Required — if true, all fields below may be omitted) |
| `"STIFF_UPDATE_SCHEME"` | string (enum) | - | Stiffness update scheme |
| `"ITER_BEFORE_STIFF_UPDATE"` | Integer | - | Iterations before stiffness update (if not `CUSTOM`, the server's automatic value for each scheme applies) |
| `"OPT_TERMINATE_ON_FAILED_CONV"` | Boolean | - | Whether to terminate the analysis on convergence failure |
| `"MAX_ITER_PER_INCREMENT"` | Integer | - | Maximum iterations per increment |
| `"MAX_BISECTION_LEVEL"` | integer | - | Maximum Bisection level |
| `"OPT_SMART_BISECTION"` | Boolean | - | Whether to use Smart Bisection |
| `"DIVERGENCE_THRESHOLD"` | Number | - | Divergence threshold |
| `"OPT_ENABLE_LINE_SEARCH"` | Boolean | - | Whether to use Line Search |
| `"LINE_SEARCH_OPTION"` | string (enum) | - | Line Search type |
| `"MAX_LINE_SEARCH_PER_ITER"` | Integer | - | Maximum Line Search iterations per iteration |
| `"LINE_SEARCH_TOL"` | Number | - | Line Search tolerance |

### Request Body — Force Control

```json
{
  "Assign": {
    "1": {
      "LC_SCOPE": "ALL",
      "NONLINEAR_TYPE": "GEOM",
      "ITER_METHOD": "FORCE",
      "LOAD_STEPS": {
        "STEP_MODE": "AUTO",
        "NUMBER_STEPS": 10,
        "OUTPUT": "EVERY"
      },
      "CONV_CRITERIA": {
        "DISP": { "OPT_USE": true, "VALUE": 0.001 }
      }
    }
  }
}
```

### Request Body — Arc Length

```json
{
  "Assign": {
    "1": {
      "LC_SCOPE": "ALL",
      "NONLINEAR_TYPE": "GEOM_MATL",
      "ITER_METHOD": "ARC",
      "LOAD_STEPS": {
        "STEP_MODE": "AUTO",
        "NUMBER_STEPS": 20,
        "OUTPUT": "LAST",
        "MIN_ARC_RATIO": 0.25,
        "MAX_ARC_RATIO": 4,
        "MAX_ARC_INCREMENTS": 100
      },
      "CONV_CRITERIA": {
        "DISP": { "OPT_USE": true, "VALUE": 0.001 },
        "LOAD": { "OPT_USE": true, "VALUE": 0.001 }
      }
    }
  }
}
```

### Request Body — Displacement Control

```json
{
  "Assign": {
    "1": {
      "LC_SCOPE": "ALL",
      "NONLINEAR_TYPE": "MATL",
      "ITER_METHOD": "DISP",
      "LOAD_STEPS": {
        "STEP_MODE": "AUTO",
        "NUMBER_STEPS": 15,
        "OUTPUT": "EVERY",
        "MASTER_NODE": 101,
        "MAX_DISP": 0.05,
        "DIRECTION": "DX",
        "REF_NODE": { "OPT_USE": false }
      },
      "CONV_CRITERIA": {
        "WORK": { "OPT_USE": true, "VALUE": 0.001 }
      }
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

def update_nonlinear_control_m1_arc():
    payload = {
        "Assign": {
            "1": {
                "LC_SCOPE": "ALL",
                "NONLINEAR_TYPE": "GEOM_MATL",
                "ITER_METHOD": "ARC",           # Arc Length 방식
                "LOAD_STEPS": {
                    "STEP_MODE": "AUTO",
                    "NUMBER_STEPS": 20,
                    "OUTPUT": "LAST",
                    "MIN_ARC_RATIO": 0.25,
                    "MAX_ARC_RATIO": 4,
                    "MAX_ARC_INCREMENTS": 100
                },
                "CONV_CRITERIA": {
                    "DISP": {"OPT_USE": True, "VALUE": 0.001},
                    "LOAD": {"OPT_USE": True, "VALUE": 0.001}
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/NLCT-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Nonlinear Control (Hyper-S, Arc) updated:", resp.json())

update_nonlinear_control_m1_arc()
```

---

## 17. /db/STCT — Construction Stage Analysis Control Data<a id="db-stct"></a>

Defines Construction Stage analysis control data. Parameters used depend on the analysis type (`iINC_NLA`: linear/nonlinear/material nonlinear) and stage option (`iNLA_TYPE`: independent/accumulative).

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/STCT` | Create |
| GET | `{base_url}/db/STCT` | Get |
| PUT | `{base_url}/db/STCT/{id}` | Modify |
| DELETE | `{base_url}/db/STCT/{id}` | Delete |

### Parameters — Common / Core

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Final Stage Option · Last Stage: true · Other Stage: false | `"bLAST_FINAL"` | Boolean | false | Optional |
| 2 | Construction Stage Name · When "bLAST_FINAL" is false | `"FINAL_STAGE"` | String | - | **Required** |
| 3 | Analysis type · Linear Analysis: 0 · Nonlinear Analysis ¹⁾: 1 · Material Nonlinear Analysis ¹⁾: 2 | `"iINC_NLA"` | Integer | 0 | Optional |
| 4 | Stage Option · Independent Stage: 0 · Accumulative Stage: 1 | `"iNLA_TYPE"` | Integer | 0 | Optional |

> **¹⁾** Nonlinear/material nonlinear analysis is MIDAS Civil NX only.

### Parameters — Erection Load (dead load classification for C.S. output)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 6 | Erection Load for Construction Stage | `"vEREC"` | Array [Object] | Empty | Optional |
| (1) | Erection Load Case Name | `"LTYPECC"` | String | - | Required |
| (2) | Load Type for C.S ⁴⁾ | `"EREC"` | String | - | Required |
| (3) | Load Case Name List | `"vLCNAME"` | Array [String] | - | Required |
| 8 | Secondary Dead Load Effect for Grid Model ᴶ⁾ | `"bSDLE"` | Boolean | false | Optional |
| 9 | Load Case Name List (Grid Analysis Load) ᴶ⁾ | `"vSDLE"` | Array [String] | - | Required |

> ᴶ⁾ = MIDAS Civil NX JP Version only ([jp_only.json](.././jp_only.json))

> **⁴⁾ `EREC` value list** (Erection Load Type for C.S.): Dead Load: `"D"` / Dead Load of Component and Attachments: `"DC"` / Dead Load of Wearing Surfaces and Utilities: `"DW"` / Earth Pressure: `"EP"` / Live Load: `"L"` / Wind Load on Structure: `"W"` / Temperature: `"T"` / Temperature Gradient: `"TPG"` / Earthquake: `"E"` / Erection Load: `"ER"`.
>
> ⚠️ **Checked 2026-08-25:** `bSDLE`/`vSDLE` (No. 9) and the `EREC` value list (footnote ⁴⁾) were missing from the previous document — `bSDLE`/`vSDLE` were already in the STCT-M1 section but missing from the main STCT section (article id `35990281053465`).

### Parameters — Cable-Pretension / Initial Force Control

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 7 | [- Cable-Pretension Force Control] Cable-Pretensions Force Type · Internal Force: "INTERNAL" · External Force: "EXTERNAL" | `"CPFC"` | String | "INTERNAL" | Optional |
| - | [- Cable-Pretension Force Control] External Force Type · Add: false · Replace: true | `"bEXT_REPL"` | Boolean | false | Optional |
| 8 | Convert Final Stage Member Forces to Initial Forces for Post C.S | `"bCONV"` | Boolean | false | Optional |
| 9 | Truss (when `bCONV` true) | `"bTRUSS"` | Boolean | false | Optional |
| 10 | Beam (when `bCONV` true) | `"bBEAM"` | Boolean | false | Optional |
| 11 | Change Cable Element to Equivalent Truss for Post C.S. | `"bCHANGE_CABLE"` | Boolean | false | Optional |
| 12 | Apply Initial Member Force to C.S | `"bAPPLY_IMF"` | Boolean | false | Optional |

### Parameters — Initial Displacement / Camber / Others

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| - | [- Initial Displacement for C.S.] Initial Tangent Displacement for Erected Structures | `"bITD"` | Boolean | false | Optional |
| - | Initial Tangent Displacement Type (All: `"ALL"` / Structure Group: `"GROUP"`) | `"ITD"` | String | "ALL" | Optional |
| - | [- Initial Displacement for C.S.] Structure Group Name for Initial Tangent Displacement · When the "ITD" is "GROUP" | `"GROUP"` | String | - | **Required** |
| - | [- Initial Displacement for C.S.] Lack-of-Fit Force Control | `"bLFFC"` | Boolean | false | Optional |
| - | [- Initial Displacement for C.S.] Structure Group Name · When the "bLFFC" is True | `"LFFGR"` | String | - | **Required** |
| - | Apply Camber Displacement to C.S. | `"bCAMBER"` | Boolean | false | Optional |
| - | Calculate Concurrent Forces of Frame | `"bCALC_CFF"` | Boolean | false | Optional |
| - | Calculate Output of Each Part of Composite Section | `"bCALC_CSP"` | Boolean | false | Optional |
| - | Self-constrained Forces & Stresses | `"bSELFCONS"` | Boolean | false | Optional |
| - | Save Output of Construction Stage | `"bSAVE_OCS"` | Boolean | false | Optional |
| - | [- Stress Decrease at Transfer Length Zone by Post-Tension] Stress Decrease at Transfer Length Zone by Post-Tension | `"bSD"` | Boolean | false | Optional |
| - | [- Stress Decrease at Transfer Length Zone by Post-Tension] Stress Decrease Method · Linear Interpolation: 0 · Constant Stress: 1 | `"iSDOPT"` | Integer | 0 | Optional |
| - | [- Stress Decrease at Transfer Length Zone by Post-Tension] Ratio Value for Constant Type · When the "iSDOPT" is 1 | `"SDCONST"` | Number | 0 | Optional |
| - | Beam Section Property Option (Constant: 0 / Change with Tendon: 1) | `"iBSC"` | Integer | 0 | Optional |

> ⚠️ **Checked 2026-08-25:** `iBSC` was wrongly labeled "Bi-Section Control" (bisection iteration control) in the previous document, but the official table describes it as "Beam Section Property Option" (how beam section properties change, 0=Constant/1=Change with Tendon), an entirely different concept — bisection control is handled separately by `BSSTEP`/`ADSTEP` (Nonlinear Analysis section below). The `ITD` default was also corrected from `-`→`"ALL"`, and `GROUP`/`LFFGR` each to conditionally Required (article id `35990281053465`).

### Parameters — Linear & Independent Stage

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 5 | Include P-Delta Effect ²⁾ | `"bINC_PDL"` | Boolean | false | Optional |
| - | Number of Iterations | `"iITER"` | Integer | - | **Required** |
| - | Convergence Tolerance | `"TOL"` | Number | - | **Required** |

### Parameters — Nonlinear Analysis (`iINC_NLA` = 1 or 2)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| - | Number of Load Steps | `"iLSTEP"` | Integer | - | **Required** |
| - | Maximum Number of Iteration/Load Step | `"iMAXITER"` | Integer | - | **Required** |
| - | Convergence Failure | `"CF"` | Boolean | - | - |
| - | Max Bi-Section Level for a Load Step | `"BSSTEP"` | Integer | - | - |
| - | Max Allowable Diverged Steps | `"ADSTEP"` | Integer | - | - |
| - | Considering Energy Norm | `"bENEG"` | Boolean | false | Optional |
| - | Energy Norm | `"EV"` | Number | - | **Required** |
| - | Considering Displacement Norm | `"bDISP"` | Boolean | false | Optional |
| - | Displacement Norm | `"DV"` | Number | - | **Required** |
| - | Considering Force Norm | `"bFORC"` | Boolean | false | Optional |
| - | Force Norm | `"FV"` | Number | - | **Required** |
| - | Include Equilibrium Element Nodal Forces | `"bIEMF"` | Boolean | false | Optional |

### Parameters — Time Dependent Effect (accumulative stage, `iNLA_TYPE` = 1)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| - | Include Time Dependent Effect | `"bINC_TDE"` | Boolean | false | Optional |
| - | Creep & Shrinkage | `"bCNS"` | Boolean | false | Optional |
| - | Type · Creep: "CREEP" · Shrinkage: "SHRINK" · Creep & Shrinkage: "BOTH" | `"TYPE"` | String | - | **Required** |
| - | Number of Iterations | `"iITER_CR"` | Integer | - | **Required** |
| - | Creep Tolerance | `"TOL_CR"` | Number | 0 | Optional |
| - | Only User’s Creep Coefficient | `"bOUCC"` | Boolean | false | Optional |
| - | Internal Time Step for Creep | `"bITS"` | Boolean | false | Optional |
| - | Time Step | `"iITS"` | Integer | - | Required |
| - | Auto Time Step Generation for Large Time Gap | `"bATS"` | Boolean | false | Optional |
| - | Time Gap Steps (T>10 / >100 / >1000 / >5000 / >10000) | `"iT10"` / `"iT100"` / `"iT1K"` / `"iT5K"` / `"iT10K"` | Integer | - | Optional |
| - | Tendon Tension Loss Effect (Creep & Shrinkage) | `"bTTLE_CS"` | Boolean | false | Optional |
| - | Consider Re-Bar Confinement Effect | `"bRCE"` | Boolean | false | Optional |
| - | Variation of Comp. Strength | `"bVAR"` | Boolean | false | Optional |
| - | Tendon Tension Load Effect (Elastic Shortening) | `"bTTLE_ES"` | Boolean | false | Optional |
| - | Loss Option · Change with Variation of Tendon Force: 0 · Constant: 1 | `"iTTLE_ES"` | Integer | 0 | Optional |
| - | Apply Time Dependent Effect Elastic Modulus to Post C.S. | `"bAPPLY_ELA"` | Boolean | false | Optional |

> ⚠️ **Checked 2026-08-25:** `TOL_CR` default corrected from `-`→`0`; `iITS` is a separate row from `bITS` in the official table and marked Required (previously `bITS`/`iITS` were lumped together and wrongly listed as `-`/Optional) (article id `35990281053465`).

### Request Body — Linear Analysis and Independent Stage

```json
{
  "Assign": {
    "1": {
      "bLAST_FINAL": false,
      "FINAL_STAGE": "CS1",
      "iINC_NLA": 0,
      "iNLA_TYPE": 0,
      "bINC_PDL": true,
      "iITER": 30,
      "TOL": 0.01,
      "vEREC": [
        { "LTYPECC": "Erection Load 1", "EREC": "D", "vLCNAME": ["A", "B"] },
        { "LTYPECC": "Erection Load 2", "EREC": "DC", "vLCNAME": ["C"] }
      ],
      "CPFC": "EXTERNAL",
      "bCONV": true,
      "bTRUSS": true,
      "bBEAM": true,
      "bCHANGE_CABLE": true,
      "bAPPLY_IMF": true,
      "bCAMBER": true,
      "bSD": true,
      "iSDOPT": 1,
      "SDCONST": 1,
      "iBSC": 0
    }
  }
}
```

### Request Body — Nonlinear Analysis and Accumulative Stage

```json
{
  "Assign": {
    "1": {
      "bLAST_FINAL": false,
      "FINAL_STAGE": "CS1",
      "iINC_NLA": 1,
      "iNLA_TYPE": 1,
      "iLSTEP": 1,
      "iMAXITER": 30,
      "CF": false,
      "BSSTEP": 5,
      "ADSTEP": 3,
      "bENEG": false, "EV": 0.01,
      "bDISP": true, "DV": 0.01,
      "bFORC": false, "FV": 0.01,
      "bINC_TDE": true,
      "bCNS": true,
      "TYPE": "BOTH",
      "iITER_CR": 5,
      "TOL_CR": 0.01,
      "bTTLE_CS": true,
      "bRCE": false,
      "bVAR": true,
      "bTTLE_ES": true,
      "iTTLE_ES": 0,
      "bAPPLY_ELA": false,
      "bOUCC": false,
      "bITS": false,
      "iITS": 2,
      "bATS": true,
      "iT10": 2, "iT100": 5, "iT1K": 7, "iT5K": 10, "iT10K": 20,
      "CPFC": "EXTERNAL",
      "bEXT_REPL": true,
      "bCONV": true,
      "bTRUSS": true,
      "bBEAM": true,
      "bCHANGE_CABLE": true,
      "bITD": true,
      "ITD": "GROUP",
      "GROUP": "Strt Group 1",
      "bLFFC": true,
      "LFFGR": "Strt Group 1",
      "bCAMBER": true,
      "iBSC": 1,
      "bCALC_CFF": true,
      "bCALC_CSP": true,
      "bSELFCONS": true,
      "bSAVE_OCS": false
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

def set_construction_stage_control():
    payload = {
        "Assign": {
            "1": {
                "bLAST_FINAL": False,
                "FINAL_STAGE": "CS1",   # 대상 시공단계
                "iINC_NLA": 0,          # 선형 해석
                "iNLA_TYPE": 1,         # 누가 단계 (시간의존효과 고려)
                "bINC_PDL": True,
                "iITER": 30,
                "TOL": 0.01,
                "bINC_TDE": True,       # 시간의존효과 포함
                "bCNS": True,           # 크리프 & 건조수축
                "TYPE": "BOTH",
                "iITER_CR": 5,
                "TOL_CR": 0.01,
                "CPFC": "EXTERNAL",     # 케이블 프리텐션: 외력
                "bCONV": True, "bTRUSS": True, "bBEAM": True,
                "bCHANGE_CABLE": True,
                "bCAMBER": True
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/STCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Construction Stage Control set:", resp.json())

set_construction_stage_control()
```

---

## 18. /db/STCT-M1 — Construction Stage Analysis Control Data (Hyper-S)<a id="db-stct-m1"></a>

Construction stage analysis control for the Hyper-S (MEC) solver. Reorganized into nested objects by function (`ANAL_TYPE`, `RESTART_CS_ANAL`, `ERECTION_LOAD`, `TIME_DEP_CONTROL`, `CABLE_CONTROL`, `INITIAL_CONTROL`, `INITIAL_DISP`, `STRESS_DECREASE`).

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| GET | `{base_url}/db/STCT-M1` | Get |
| PUT | `{base_url}/db/STCT-M1/{id}` | Modify |
| DELETE | `{base_url}/db/STCT-M1/{id}` | Delete |

### Parameters — Top Level

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Final Stage | `"bLAST_FINAL"` | Boolean | true | **Required** |
| 2 | Analysis Type Object | `"ANAL_TYPE"` | Object | - | Optional |
| 3 | [When bLAST_FINAL = false] Restart Construction Stage Analysis | `"RESTART_CS_ANAL"` | Object | - | Optional |
| 4 | Load Cases to be Distinguished from Dead Load for C.S. Output | `"ERECTION_LOAD"` | Array [Object] | - | Optional |
| 5 | Secondary Dead Load Effect for Grid Model / Load Case Name List | `"bSDLE"` / `"vSDLE"` | Boolean / Array [String] | false / - | Optional (`vSDLE` is **Required** when `bSDLE` is true) |
| 6 | Time Dependent Control | `"TIME_DEP_CONTROL"` | Object | - | Optional |
| 7 | Cable-Pretension Force Control | `"CABLE_CONTROL"` | Object | - | Optional |
| 8 | Initial Force Control | `"INITIAL_CONTROL"` | Object | - | Optional |
| 9 | Initial Displacement for C.S. | `"INITIAL_DISP"` | Object | - | Optional |
| 10 | Consider Stress Decrease at Transfer Length Zone by Post-tension | `"STRESS_DECREASE"` | Object | - | Optional |
| 11 | Beam Section Property Option (Constant: 0 / Change with Tendon: 1) | `"iBSC"` | integer (enum) | 1 | Optional |
| 12 | Frame Output | `"FRAME_OUTPUT"` | Object | - | Optional |
| 13 | Save Output of Current Stage (Beam/Truss) | `"bSAVE_OCS"` | Boolean | false | Optional |
| 14 | NONL_CONTROL | `"NONL_CONTROL"` | Object | - | Optional |

> ⚠️ **Checked 2026-08-25:** 4 fields, `iBSC`/`FRAME_OUTPUT`/`bSAVE_OCS`/`NONL_CONTROL`, were missing entirely. In particular, `iBSC` has the same name as in legacy `STCT` (section 17) but **a different default** (0 in STCT, 1 in STCT-M1) (article id `57053813627673`).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `NONL_CONTROL` default (document `-`, official table `[object Object]`) — the official table's default cell displays the object value as `[object Object]`.

### Parameters — ANAL_TYPE Object

| Key | Value Type | Description |
|-----|------------|-------------|
| `"iINC_NLA"` | integer (enum) | Analysis type (Linear: 0 / Geometric Nonlinear: 1 / Material Nonlinear: 2 / Geometric+Material Nonlinear: 3) |
| `"iNLA_TYPE"` | integer (enum) | Stage option (Independent: 0 / Accumulative: 1) — if `iINC_NLA`=2 or 3, only `iNLA_TYPE`=1 is allowed |
| `"bIEMF"` | Boolean | Include Equilibrium Element Nodal Forces (only when `iINC_NLA`=1 & `iNLA_TYPE`=0) |
| `"bINC_PDL"` | Boolean | Include P-Delta Effect (only when `iINC_NLA`=0) |
| `"bINC_TDE"` | Boolean | Include Time Dependent Effect (only when `iNLA_TYPE`=1 & `iINC_NLA`∈{0,1}) |

> ⚠️ **Checked 2026-08-25:** a 4th value had been added to `iINC_NLA` (3 = Geometric+Material Nonlinear considered together), and `bIEMF` was missing entirely (article id `57053813627673`).

### Parameters — RESTART_CS_ANAL Object

| Key | Value Type | Description |
|-----|------------|-------------|
| `"OPT_USE"` | Boolean | Whether to use Restart analysis |
| `"RESTART_STAGE"` | array | List of construction stages to restart |

### Parameters — ERECTION_LOAD Item

| Key | Value Type | Description |
|-----|------------|-------------|
| `"LTYPECC"` | String | Erection Load Case Name |
| `"EREC"` | string (enum) | Load Type for C.S (`"D"`, `"W"`, …) |
| `"vLCNAME"` | array | Load Case Name List |

### Parameters — TIME_DEP_CONTROL Object

| Key | Value Type | Description |
|-----|------------|-------------|
| `"CREEP_SHRINKAGE"` | Object | Creep/shrinkage settings |
| `"CREEP_SHRINKAGE.OPT_USE"` | Boolean | Whether used |
| `"CREEP_SHRINKAGE.TYPE"` | string (enum) | (`"CREEP"`/`"SHRINKAGE"`/`"BOTH"`) |
| `"CREEP_SHRINKAGE.bOUCC"` | Boolean | Only User's Creep Coefficient |
| `"CREEP_SHRINKAGE.INTERNAL_STEP"` | Object | `{ "OPT_USE": bool, "iITS": int }` |
| `"CREEP_SHRINKAGE.AUTO_TIME_STEP"` | Object | `{ "OPT_USE": bool, "iT10","iT100","iT1K","iT5K","iT10K": int }` |
| `"CREEP_SHRINKAGE.bTTLE_CS"` | Boolean | Tendon Tension Loss Effect |
| `"CREEP_SHRINKAGE.bRCE"` | Boolean | Re-bar Confinement Effect |
| `"bVAR"` | Boolean | Variation of Comp. Strength |
| `"bAPPLY_ELA"` | Boolean | Apply Time Dep. Elastic Modulus to Post C.S |
| `"bTTLE_ES"` / `"iTTLE_ES"` | Boolean / Integer | Tendon Tension Loss (Elastic Shortening) / Type |

> ⚠️ **Checked 2026-08-25:** the second enum value of `CREEP_SHRINKAGE.TYPE` is written **`"SHRINKAGE"`** in STCT-M1, unlike `"SHRINK"` in legacy `STCT` (section 17) — confirmed consistently in both the official JSON Schema and Specifications table (article id `57053813627673`). The previous document wrongly used `"SHRINK"` as in STCT.

### Parameters — NONL_CONTROL Object (used when `iINC_NLA` ≠ 0 — corresponds to legacy `NLCT`/`NLCT-M1`)

| Key | Value Type | Default | Description |
| --- | --- | --- | --- |
| `"iLSTEP"` | integer | - | Number of increment steps |
| `"INTOUT"` | string (enum) | "LAST" | Request intermediate output |
| `"ADVANCED"` | Object | - | Advanced settings — sub-keys `USE_DEF_SETTINGS` (Boolean, Required, default true)/`STIFF_UPD_SCHEME` (Integer enum 0=Custom·1=Full Newton-Raphson·2=Initial Stiffness, when `USE_DEF_SETTINGS=false`)/`ITER_BEF_UPDATE` (Integer, only when `STIFF_UPD_SCHEME=0`)/`TERMINATE_ON_FAIL_CONV` (Boolean)/`MAX_ITER_INCREMENT` (Integer)/`MAX_BISECT_LEVEL` (Integer)/`SMART_BISECT` (Boolean)/`DIVERG_THRESH` (Number)/`ENABLE_LINE_SEARCH` (Boolean, default true)/`LINE_SEARCH` (Object, required when `ENABLE_LINE_SEARCH=true` — sub-keys `OPT_USE` (Boolean,Required)/`LINE_SEARCH_TYPE` (enum `"AUTO"`/`"USER"`, default AUTO)/`MAX_LN_SRCH_ITER` (Integer, when `LINE_SEARCH_TYPE="USER"`)/`LN_SEARCH_TOL` (Number, 〃)) |
| `"DISP"`/`"LOAD"`/`"WORK"` | Object | - | Displacement/load/work convergence criteria — each with sub-keys `OPT_USE` (Boolean, Required, default false)/`VALUE` (Number >0, required when `OPT_USE=true`) |

> The Key names in `ADVANCED` resemble the `ADVANCED` object of §16 `NLCT-M1` (`STIFF_UPDATE_SCHEME`/`ITER_BEFORE_STIFF_UPDATE`/…, string enums) but **differ in name and type** (STCT-M1 uses `STIFF_UPD_SCHEME`/`ITER_BEF_UPDATE`/… with integer enums, and `LINE_SEARCH` is also a nested object) — even for the same concept, serialization differs by endpoint, so do not mix them (article id `57053813627673`).

### Parameters — Remaining Objects

| Object | Key | Value Type | Description |
|--------|-----|------------|-------------|
| `CABLE_CONTROL` | `"CPFC"` | string (enum) | Cable-Pretension Force Type (`"INTERNAL"`/`"EXTERNAL"`) |
| `CABLE_CONTROL` | `"bEXT_REPL"` | Boolean | External Force Replace |
| `INITIAL_CONTROL` | `"bCONV"` | Boolean | Convert Final Stage Forces to Initial Forces |
| `INITIAL_CONTROL` | `"bTRUSS"` / `"bBEAM"` | Boolean | Truss / Beam |
| `INITIAL_CONTROL` | `"bCHANGE_CABLE"` | Boolean | Change Cable to Equivalent Truss |
| `INITIAL_CONTROL` | `"bAPPLY_IMF"` | Boolean | Apply Initial Member Force to C.S |
| `INITIAL_DISP` | `"ITD_CONTROL"` | Object | `{ "OPT_USE", "ITD", "GROUP", "LFFC_OPT_USE", "LFFGR" }` |
| `INITIAL_DISP` | `"bCAMBER"` | Boolean | Apply Camber Displacement |
| `STRESS_DECREASE` | `"OPT_USE"` / `"iSDOPT"` / `"SDCONST"` | Boolean / Integer / Number | Stress Decrease use / option / constant |

### Request Body (PUT)

```json
{
  "Assign": {
    "1": {
      "bLAST_FINAL": true,
      "ANAL_TYPE": {
        "iINC_NLA": 0,
        "iNLA_TYPE": 1,
        "bINC_PDL": true,
        "bINC_TDE": true
      },
      "RESTART_CS_ANAL": {
        "OPT_USE": true,
        "RESTART_STAGE": ["CS1", "CS2"]
      },
      "ERECTION_LOAD": [
        { "LTYPECC": "Erection Dead Load", "EREC": "D", "vLCNAME": ["Self Weight", "Deck Concrete"] },
        { "LTYPECC": "Erection Wind Load", "EREC": "W", "vLCNAME": ["Wind Load"] }
      ],
      "bSDLE": true,
      "vSDLE": ["Grid Dead Load", "Grid Wearing Surface"],
      "TIME_DEP_CONTROL": {
        "CREEP_SHRINKAGE": {
          "OPT_USE": true,
          "TYPE": "BOTH",
          "bOUCC": false,
          "INTERNAL_STEP": { "OPT_USE": true, "iITS": 5 },
          "AUTO_TIME_STEP": {
            "OPT_USE": true,
            "iT10": 2, "iT100": 5, "iT1K": 10, "iT5K": 20, "iT10K": 30
          },
          "bTTLE_CS": true,
          "bRCE": true
        },
        "bVAR": true,
        "bAPPLY_ELA": true,
        "bTTLE_ES": true,
        "iTTLE_ES": 0
      },
      "CABLE_CONTROL": {
        "CPFC": "EXTERNAL",
        "bEXT_REPL": true
      },
      "INITIAL_CONTROL": {
        "bCONV": true,
        "bTRUSS": true,
        "bBEAM": true,
        "bCHANGE_CABLE": true,
        "bAPPLY_IMF": true
      },
      "INITIAL_DISP": {
        "ITD_CONTROL": {
          "OPT_USE": true,
          "ITD": "GROUP",
          "GROUP": "Erected Structure Group",
          "LFFC_OPT_USE": true,
          "LFFGR": "Lack of Fit Group"
        },
        "bCAMBER": true
      },
      "STRESS_DECREASE": {
        "OPT_USE": true,
        "iSDOPT": 1,
        "SDCONST": 1
      },
      "iBSC": 1,
      "FRAME_OUTPUT": {
        "bCALC_CFF": true,
        "bCALC_CSP": true,
        "bSELFCONS": true
      },
      "bSAVE_OCS": true,
      "NONL_CONTROL": {
        "iLSTEP": 10,
        "INTOUT": "EVERY",
        "ADVANCED": {
          "USE_DEF_SETTINGS": false,
          "STIFF_UPD_SCHEME": 0,
          "ITER_BEF_UPDATE": 3,
          "TERMINATE_ON_FAIL_CONV": true,
          "MAX_ITER_INCREMENT": 30,
          "MAX_BISECT_LEVEL": 5,
          "SMART_BISECT": true,
          "DIVERG_THRESH": 10,
          "ENABLE_LINE_SEARCH": true,
          "LINE_SEARCH": {
            "OPT_USE": true,
            "LINE_SEARCH_TYPE": "USER",
            "MAX_LN_SRCH_ITER": 5,
            "LN_SEARCH_TOL": 0.8
          }
        },
        "DISP": { "OPT_USE": true, "VALUE": 0.001 },
        "LOAD": { "OPT_USE": true, "VALUE": 0.001 },
        "WORK": { "OPT_USE": true, "VALUE": 0.000001 }
      }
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

def update_construction_stage_control_m1():
    payload = {
        "Assign": {
            "1": {
                "bLAST_FINAL": True,
                "ANAL_TYPE": {
                    "iINC_NLA": 0,       # 선형
                    "iNLA_TYPE": 1,      # 누가 단계
                    "bINC_PDL": True,
                    "bINC_TDE": True     # 시간의존효과
                },
                "ERECTION_LOAD": [
                    {"LTYPECC": "Erection Dead Load", "EREC": "D",
                     "vLCNAME": ["Self Weight", "Deck Concrete"]}
                ],
                "TIME_DEP_CONTROL": {
                    "CREEP_SHRINKAGE": {
                        "OPT_USE": True,
                        "TYPE": "BOTH",
                        "bOUCC": False,
                        "INTERNAL_STEP": {"OPT_USE": True, "iITS": 5},
                        "AUTO_TIME_STEP": {
                            "OPT_USE": True,
                            "iT10": 2, "iT100": 5, "iT1K": 10,
                            "iT5K": 20, "iT10K": 30
                        },
                        "bTTLE_CS": True,
                        "bRCE": True
                    },
                    "bVAR": True,
                    "bAPPLY_ELA": True,
                    "bTTLE_ES": True,
                    "iTTLE_ES": 0
                },
                "CABLE_CONTROL": {"CPFC": "EXTERNAL", "bEXT_REPL": True},
                "INITIAL_CONTROL": {
                    "bCONV": True, "bTRUSS": True, "bBEAM": True,
                    "bCHANGE_CABLE": True, "bAPPLY_IMF": True
                },
                "iBSC": 1,               # Change with Tendon
                "FRAME_OUTPUT": {
                    "bCALC_CFF": True,
                    "bCALC_CSP": True,
                    "bSELFCONS": True
                },
                "bSAVE_OCS": True,
                "NONL_CONTROL": {        # iINC_NLA != 0 일 때 사용 (레거시 NLCT/NLCT-M1 대응)
                    "iLSTEP": 10,
                    "INTOUT": "EVERY",
                    "ADVANCED": {
                        "USE_DEF_SETTINGS": False,
                        "STIFF_UPD_SCHEME": 0,       # Custom
                        "ITER_BEF_UPDATE": 3,
                        "TERMINATE_ON_FAIL_CONV": True,
                        "MAX_ITER_INCREMENT": 30,
                        "MAX_BISECT_LEVEL": 5,
                        "SMART_BISECT": True,
                        "DIVERG_THRESH": 10,
                        "ENABLE_LINE_SEARCH": True,
                        "LINE_SEARCH": {
                            "OPT_USE": True,
                            "LINE_SEARCH_TYPE": "USER",
                            "MAX_LN_SRCH_ITER": 5,
                            "LN_SEARCH_TOL": 0.8
                        }
                    },
                    "DISP": {"OPT_USE": True, "VALUE": 0.001},
                    "LOAD": {"OPT_USE": True, "VALUE": 0.001},
                    "WORK": {"OPT_USE": True, "VALUE": 0.000001}
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/STCT-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Construction Stage Control (Hyper-S) updated:", resp.json())

update_construction_stage_control_m1()
```

---

## 19. /db/BCCT — Boundary Change Assignment<a id="db-bcct"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `vBG` type (document `Array [String]`, official table `String`) — the request example “Boundary Change Assignment” in official article 35736960800281 uses `["BG1","BG2"]` (array) for `Assign.1.vBOUNDARY.vBG`.

Defines Boundary Change assignment data. Selects which kinds of boundary data (supports/springs/links/stiffness factors/end releases, etc.) are subject to change, and specifies the boundary group combination (`vBOUNDARY`) and per analysis/load case application (`vLOADANAL`).

> Some items such as `bWSSF`, `bESSF` may be Civil NX or Gen NX only.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/BCCT` | Create |
| GET | `{base_url}/db/BCCT` | Get |
| PUT | `{base_url}/db/BCCT/{id}` | Modify |
| DELETE | `{base_url}/db/BCCT/{id}` | Delete |

### Parameters — Data Selection Flags

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Support | `"bSPT"` | Boolean | false | Optional |
| 2 | Point Spring Support | `"bSPR"` | Boolean | false | Optional |
| 3 | General Spring Support | `"bGSPR"` | Boolean | false | Optional |
| 4 | Change General Link Property | `"bCGLINK"` | Boolean | false | Optional |
| 5 | Section Stiffness Scale Factor | `"bSSSF"` | Boolean | false | Optional |
| 6 | Plate Stiffness Scale Factor | `"bPSSF"` | Boolean | false | Optional |
| 7 | Beam End Release | `"bRLS"` | Boolean | false | Optional |
| 8 | Wall Stiffness Scale Factor | `"bWSSF"` | Boolean | false | Optional |
| 9 | Element Stiffness Scale Factor | `"bESSF"` | Boolean | false | Optional |
| 12 | Constrain DOF associated with specified displacements / Settlements by boundary group combinations | `"bCDOF"` | Boolean | false | Optional |

### Parameters — Boundary List (`vBOUNDARY`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 10 | Boundary List · Insert the data as an object | `"vBOUNDARY"` | Array [Object] | - | **Required** |
| (1) | Boundary Group Combination Name | `"BGCNAME"` | String | - | Required |
| (2) | Boundary Group List | `"vBG"` | Array [String] | - | Required |

### Parameters — Load Cases & Analysis List (`vLOADANAL`)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 11 | Load Cases & Analysis List | `"vLOADANAL"` | Array [Object] | - | Optional |
| (1) | Load Cases & Analysis · Static load Case: "ST" · Unlisted Analysis Types: "ULAT" · TH/ RS Analysis/ Eigenvalue: "THRSEV" · TH Nonlinear Static Analysis: "THNS" · Pushover Analysis: "PO" · Moving Load Analysis: "MV" · Settlements Analysis: "SM" | `"TYPE"` | String | - | **Required** |
| (2) | Boundary Group Combination name | `"BGCNAME"` | String | - | **Required** |
| (3) | Static Load Case | `"LCNAME"` | String | - | Required |

**`vLOADANAL.TYPE` values:**

| Value | Description |
|-------|-------------|
| `"ST"` | Static Load Case |
| `"ULAT"` | Unlisted Analysis Types |
| `"THRSEV"` | TH / RS Analysis / Eigenvalue |
| `"THNS"` | TH Nonlinear Static Analysis |
| `"PO"` | Pushover Analysis |
| `"MV"` | Moving Load Analysis |
| `"SM"` | Settlements Analysis |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "bSPT": true,
      "bSPR": true,
      "bGSPR": false,
      "bCGLINK": false,
      "bSSSF": true,
      "bPSSF": false,
      "bRLS": true,
      "bCDOF": false,
      "vBOUNDARY": [
        { "BGCNAME": "BGL1", "vBG": ["BG1", "BG2"] }
      ],
      "vLOADANAL": [
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC1" },
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC2" },
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC3" },
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC4" }
      ]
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

def set_boundary_change():
    payload = {
        "Assign": {
            "1": {
                "bSPT": True,      # 지점
                "bSPR": True,      # 점 스프링
                "bGSPR": False,
                "bCGLINK": False,
                "bSSSF": True,     # 단면강성 스케일계수
                "bPSSF": False,
                "bRLS": True,      # 보 단부해제
                "bCDOF": False,
                "vBOUNDARY": [
                    {"BGCNAME": "BGL1", "vBG": ["BG1", "BG2"]}
                ],
                "vLOADANAL": [
                    {"TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC1"},
                    {"TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC2"}
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BCCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Boundary Change Assignment set:", resp.json())

set_boundary_change()
```

---

## 20. /db/BCGD-M1 — Define Boundary Combination (Hyper-S)<a id="db-bcgd-m1"></a>

Defines Boundary Group Combinations for the Hyper-S (MEC) solver. Specifies the combination name and the list of boundary groups to include.

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/BCGD-M1` | Create boundary combination |
| GET | `{base_url}/db/BCGD-M1` | Get |
| PUT | `{base_url}/db/BCGD-M1/{id}` | Modify |
| DELETE | `{base_url}/db/BCGD-M1/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Boundary Combination Name | `"BCG_NAME"` | String | - | **Required** |
| 2 | Boundary Group List | `"GROUP_LIST"` | array | - | **Required** |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "BCG_NAME": "Support_BCG",
      "GROUP_LIST": ["Fixed_Support", "Elastic_Link"]
    },
    "2": {
      "BCG_NAME": "Stage_BCG",
      "GROUP_LIST": ["Stage1_Boundary", "Stage2_Boundary", "Stage3_Boundary"]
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

def define_boundary_combination():
    payload = {
        "Assign": {
            "1": {
                "BCG_NAME": "Support_BCG",   # 조합 이름 (1~20자)
                "GROUP_LIST": ["Fixed_Support", "Elastic_Link"]
            },
            "2": {
                "BCG_NAME": "Stage_BCG",
                "GROUP_LIST": ["Stage1_Boundary", "Stage2_Boundary", "Stage3_Boundary"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BCGD-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Boundary Combination defined:", resp.json())

define_boundary_combination()
```

---

## 21. /db/BCGA-M1 — Assign Boundary Combination (Hyper-S)<a id="db-bcga-m1"></a>

Boundary combination assignment data for the Hyper-S (MEC) solver. Assigns boundary combinations (BCGD) to analysis types and load cases (`BC_ASSIGN`) and specifies the boundary change items to apply (`BC_SELECT`).

### HTTP Methods

| Method | URL | Description |
|--------|-----|------|
| POST | `{base_url}/db/BCGA-M1` | Create boundary combination assignment |
| GET | `{base_url}/db/BCGA-M1` | Get |
| PUT | `{base_url}/db/BCGA-M1/{id}` | Modify |
| DELETE | `{base_url}/db/BCGA-M1/{id}` | Delete |

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|------------|---------|----------|
| 1 | Assign Boundary Combination to Analyses & Load Cases | `"BC_ASSIGN"` | Array [Object] | - | Required |
| (1) | ANAL_TYPE · Static Load Case: ST · Moving Load (): MV · Static Modal (): SM · Eigenvalue (): EIGV · Response Spectrum (): RS · Linear Time History (): LTH · Nonlinear Time History (Load Case ): NLTH · Pushover (Load Case ): PO | `"ANAL_TYPE"` | String (enum) | - | **Required** |
| (2) | Load Case Name | `"LCNAME"` | String | - | **Required** |
| (3) | Boundary Combination Name | `"BGCNAME"` | String | "" | Optional |
| 2 | Select Boundary Conditions for Boundary Change | `"BC_SELECT"` | array | - | **Required** |

**`BC_ASSIGN.ANAL_TYPE` values (enum):**

| Value | Description |
|-------|-------------|
| `"ST"` | Static |
| `"MV"` | Moving Load |
| `"SM"` | Settlement |
| `"EIGV"` | Eigenvalue |
| `"RS"` | Response Spectrum |
| `"LTH"` | Linear Time History |
| `"NLTH"` | Nonlinear Time History |
| `"PO"` | Pushover |

> **Conditionally required**: if `ANAL_TYPE` is `ST`, `NLTH` or `PO`, `LCNAME` is required. Other analysis types are single-set analyses, so `LCNAME` is not needed.

**`BC_SELECT` values (enum) — boundary change items to apply:**

| Value | Description | Value | Description |
|-------|-------------|-------|-------------|
| `"SECF"` | Section Stiffness Scale Factor | `"ESSF"` | Element Stiffness Scale Factor |
| `"EWSF"` | (Element) Wall Stiffness Scale Factor | `"PSSF"` | Plate Stiffness Scale Factor |
| `"WSSF"` | Wall Stiffness Scale Factor | `"CONS"` | Constraint |
| `"NSPR"` | Point (Nodal) Spring Support | `"GSPR"` | General Spring Support |
| `"SSPS"` | Surface Spring Support | `"ELNK"` | Elastic Link |
| `"RIGD"` | Rigid Link | `"NLNK"` | Nonlinear Link |
| `"CGLP"` | Change General Link Property | `"FRLS"` | Frame (Beam) End Release |
| `"OFFS"` | Beam Offset | `"PRLS"` | Plate End Release |
| `"MCON"` | Multi-Constraint | | |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "BC_ASSIGN": [
        { "ANAL_TYPE": "ST", "LCNAME": "DL", "BGCNAME": "Support_BCG" },
        { "ANAL_TYPE": "ST", "LCNAME": "LL", "BGCNAME": "Support_BCG" },
        { "ANAL_TYPE": "EIGV", "BGCNAME": "Stage_BCG" }
      ],
      "BC_SELECT": ["SECF", "NSPR", "ELNK", "FRLS"]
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

def assign_boundary_combination():
    payload = {
        "Assign": {
            "1": {
                "BC_ASSIGN": [
                    # Static 해석: LCNAME 필수
                    {"ANAL_TYPE": "ST", "LCNAME": "DL", "BGCNAME": "Support_BCG"},
                    {"ANAL_TYPE": "ST", "LCNAME": "LL", "BGCNAME": "Support_BCG"},
                    # Eigenvalue: LCNAME 불필요
                    {"ANAL_TYPE": "EIGV", "BGCNAME": "Stage_BCG"}
                ],
                # 적용할 경계 변경 항목
                "BC_SELECT": ["SECF", "NSPR", "ELNK", "FRLS"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BCGA-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Boundary Combination assigned:", resp.json())

assign_boundary_combination()
```

---

## End-to-End workflow example<a id="workflow-example"></a>

Overall flow of analysis control data setup: **ACTL → EIGV → PDEL → BUCK → MVCT → NLCT → STCT → BCCT**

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

# Step 1: 메인 제어 데이터
post("/db/ACTL", {"Assign": {
    "1": {"ARDC": True, "ANRC": True, "ITER": 20, "TOL": 0.001,
          "CSECF": False, "TRS": True, "CRBAR": False,
          "BMSTRESS": False, "CLATS": False}
}})

# Step 2: 고유치 해석 (Lanczos)
post("/db/EIGV", {"Assign": {
    "1": {"TYPE": "LANCZOS", "iFREQ": 30, "bMINMAX": False,
          "FRMIN": 0, "FRMAX": 0, "bSTRUM": True}
}})

# Step 3: P-Delta 해석
post("/db/PDEL", {"Assign": {
    "1": {"ITER": 5, "TOL": 1e-05,
          "PDEL_CASES": [{"LCNAME": "DL", "FACTOR": 1.0}]}
}})

# Step 4: 좌굴 해석
post("/db/BUCK", {"Assign": {
    "1": {"MODE_NUM": 5, "OPT_POSITIVE": True,
          "OPT_CONSIDER_AXIAL_ONLY": True,
          "LOAD_FACTOR_FROM": 0, "LOAD_FACTOR_TO": 0,
          "OPT_STURM_SEQ": True,
          "ITEMS": [{"LCNAME": "DL", "FACTOR": 1, "LOAD_TYPE": 1}]}
}})

# Step 5: 이동하중 해석 제어
post("/db/MVCT", {"Assign": {
    "1": {"METHOD": "EXACT", "POINT": "INF", "iIGP": 0, "iIGPN": 3,
          "PLATE": "NODAL", "bSTRCALC": True, "bCONCURRENT": True,
          "bCONCLINK": True, "FRAME": "AXIAL", "bCSTRCALC": True,
          "bREAC": True, "bRG": False, "RGN": "",
          "bDISP": True, "bDG": False, "DGN": "",
          "bFM": True, "bFG": False, "FGN": "",
          "bL": True, "bLG": False, "LGN": ""}
}})

# Step 6: 비선형 해석 제어 (Newton-Raphson)
post("/db/NLCT", {"Assign": {
    "1": {"NONLINEAR_TYPE": "GEOM+MATL", "ITERATION_METHOD": "NEWTON",
          "NUMBER_STEPS": 1, "MAX_ITERATIONS": 30,
          "OPT_ENERGY_NORM": True, "ENERGY_NORM": 0.001,
          "OPT_DISPLACEMENT_NORM": True, "DISPLACEMENT_NORM": 0.001,
          "OPT_FORCE_NORM": True, "FORCE_NORM": 0.001,
          "NEWTON_ITEMS": [{"ITERATION_METHOD": "NEWTON", "LCNAME": "DL",
                            "NUMBER_STEPS": 1, "MAX_ITERATIONS": 30,
                            "LOAD_FACTORS": [1]}]}
}})

# Step 7: 시공단계 해석 제어 (선형, 누가)
post("/db/STCT", {"Assign": {
    "1": {"bLAST_FINAL": True, "iINC_NLA": 0, "iNLA_TYPE": 1,
          "bINC_PDL": True, "iITER": 30, "TOL": 0.01,
          "bINC_TDE": True, "bCNS": True, "TYPE": "BOTH",
          "iITER_CR": 5, "TOL_CR": 0.01, "CPFC": "INTERNAL"}
}})

# Step 8: 경계 변경 할당
post("/db/BCCT", {"Assign": {
    "1": {"bSPT": True, "bSPR": True, "bSSSF": True, "bRLS": True,
          "vBOUNDARY": [{"BGCNAME": "BGL1", "vBG": ["BG1", "BG2"]}],
          "vLOADANAL": [{"TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "DL"}]}
}})

print("\nAll Analysis Control settings applied successfully.")
```

---

*Next part: [112_DB_Load_Combinations.md](112_DB_Load_Combinations.md)*
