# 104. DB – Boundary

> **Unofficial reference translation** of [104_DB_Boundary.md](../104_DB_Boundary.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **Authentication:** every request requires the `MAPI-Key: <your-key>` header  
> **Source:** [MIDAS API Online Manual – Boundary](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## Contents<a id="contents"></a>

| No. | Endpoint | Function |
|-----|----------|------|
| 1 | [`/db/CONS`](#db-cons) | Constraint Support (node supports) |
| 2 | [`/db/NSPR`](#db-nspr) | Point Spring |
| 3 | [`/db/GSTP`](#db-gstp) | Define General Spring Type |
| 4 | [`/db/GSPR`](#db-gspr) | Assign General Spring Supports |
| 5 | [`/db/SSPS`](#db-ssps) | Surface Spring |
| 6 | [`/db/ELNK`](#db-elnk) | Elastic Link |
| 7 | [`/db/RIGD`](#db-rigd) | Rigid Link |
| 8 | [`/db/NLLP`](#db-nllp) | General Link Properties |
| 9 | [`/db/NLNK`](#db-nlnk) | General Link (assignment) |
| 10 | [`/db/NLNK-M1`](#db-nlnk-m1) | General Link – Hyper-S |
| 11 | [`/db/CGLP`](#db-cglp) | Change General Link Property |
| 12 | [`/db/FRLS`](#db-frls) | Beam End Release |
| 13 | [`/db/OFFS`](#db-offs) | Beam End Offsets |
| 14 | [`/db/PRLS`](#db-prls) | Plate End Release |
| 15 | [`/db/MLFC`](#db-mlfc) | Force-Deformation Function (nonlinear function definition) |
| 16 | [`/db/SDVI`](#db-sdvi) | Seismic Device – Viscous/Oil Damper |
| 17 | [`/db/SDVE`](#db-sdve) | Seismic Device – Viscoelastic Damper |
| 18 | [`/db/SDST`](#db-sdst) | Seismic Device – Steel Damper |
| 19 | [`/db/SDHY`](#db-sdhy) | Seismic Device – Hysteretic Isolator (MSS) |
| 20 | [`/db/SDIS`](#db-sdis) | Seismic Device – Isolator (MSS) |
| 21 | [`/db/MCON`](#db-mcon) | Linear Constraints |
| 22 | [`/db/PZEF`](#db-pzef) | Panel Zone Effects |
| 23 | [`/db/CLDR`](#db-cldr) | Define Constraints Label Direction |
| 24 | [`/db/DRLS`](#db-drls) | Diaphragm Disconnect |

---

## Common Python helper<a id="python-helpers"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "your-mapi-key-here"

def midas_api(method: str, endpoint: str, body=None):
    """MIDAS NX API 호출 헬퍼"""
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. `/db/CONS` — Constraint Support<a id="db-cons"></a>

Assigns supports (fixed, pinned, roller, etc.) to nodes.  
The 7-character `CONSTRAINT` string is in the order `[DX, DY, DZ, RX, RY, RZ, RW]`, where `1`=fixed and `0`=free.  
RW is the Warping Torsion degree of freedom.

**Endpoint:** `{base url}/db/CONS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Constraint Supports · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Constraint · [DX, DY, DZ, RX, RY, RZ, RW] / Constraint: 1 / Unconstraint: 0 / RW: Warping Torsion | `"CONSTRAINT"` | String | — | **Required** |

### Request body example

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        { "ID": 1, "GROUP_NAME": "Support", "CONSTRAINT": "1111111" }
      ]
    },
    "2": {
      "ITEMS": [
        { "ID": 2, "GROUP_NAME": "Support", "CONSTRAINT": "1110000" }
      ]
    },
    "5": {
      "ITEMS": [
        { "ID": 5, "GROUP_NAME": "Support", "CONSTRAINT": "1111000" }
      ]
    }
  }
}
```

### Python Example

```python
# --- CONS: 절점 지지조건 설정 ---
# CONSTRAINT 코드표
# "1111111" → 완전 고정 (Fixed)
# "1110000" → 핀 지지 (Pin: DX DY DZ 구속, 회전 자유)
# "1111000" → 일반 힌지 (DX DY DZ RX 구속)
# "1010000" → 롤러 (DY만 구속)

cons_data = {
    "Assign": {
        # 절점 1: 완전 고정
        "1": {"ITEMS": [{"ID": 1, "GROUP_NAME": "Foundation", "CONSTRAINT": "1111111"}]},
        # 절점 5: 핀 지지
        "5": {"ITEMS": [{"ID": 5, "GROUP_NAME": "Foundation", "CONSTRAINT": "1110000"}]},
        # 절점 10: Y방향 롤러
        "10": {"ITEMS": [{"ID": 10, "GROUP_NAME": "Foundation", "CONSTRAINT": "0110000"}]},
    }
}

# 지지조건 입력
result = midas_api("POST", "/db/CONS", cons_data)

# 전체 조회
all_cons = midas_api("GET", "/db/CONS")

# 특정 절점(ID=5) 수정
update_data = {
    "Assign": {
        "5": {"ITEMS": [{"ID": 5, "GROUP_NAME": "Foundation", "CONSTRAINT": "1111000"}]}
    }
}
midas_api("PUT", "/db/CONS", update_data)

# 특정 절점(ID=10) 지지 해제
midas_api("DELETE", "/db/CONS", {"Assign": {"10": {}}})
```

---

## 2. `/db/NSPR` — Point Spring<a id="db-nspr"></a>

Assigns point springs to nodes. Supports four types: Linear / Compression-Only / Tension-Only / Multi-Linear.

**Endpoint:** `{base url}/db/NSPR`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Full correction after recheck, 2026-08-25.** The previous version lumped the three types COMP/TENS/MULTI together and wrongly described them with `DIR` (1~4), `DV` and a nonexistent `"SK"` field (article id `35945908301081`). In fact **COMP/TENS use `STIFF` (a single stiffness value)** and **MULTI uses `FUNCTION` (MLFC function ID)**; `DIR` is an enum of 0~6 (including Vector), and `DV` is a direction vector used only when `DIR=6` (Vector). `Cr` (damping coefficient array) of the LINEAR type was also missing.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `DV` type (document `Array[Number,3]`, official table `Array [Number,3)`) — the spelling or brackets of the official Value type are off. Added based on the Schema and request example of the same article.
> - `DK` type (document `Array[Number,3]`, official table `Array [Number,3)`) — the spelling or brackets of the official Value type are off. Added based on the Schema and request example of the same article.

| No. | Description | Key | Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Point Spring · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Spring Type · Linear: "LINEAR" · Compression-Only: "COMP" · Tension-Only: "TENS" · Multi-Linear: "MULTI" | `"TYPE"` | String | — | **Required** |
| (3) | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Create Function Type · by Point Spring Function: 0 · by Surface Spring Function: 1 | `"FormType"` | Integer | 0 | Optional |

#### LINEAR only

| No. | Description | Key | Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | Spring Stiffness `[SDx, SDy, SDz, SRx, SRy, SRz]` | `"SDR"` | Array[Number,6] | — | Required |
| (6) | Fixed Option `[SDx, SDy, SDz, SRx, SRy, SRz]` | `"F_S"` | Array[Boolean,6] | false | Optional |
| (7) | [Linear Type] Damping Constant | `"DAMPING"` | Boolean | false | Optional |
| (8) | Damping `[Cx, Cy, Cz, CRx, CRy, CRz]` | `"Cr"` | Array[Number,6] | 0 | Optional |

#### COMP (Compression-Only) / TENS (Tension-Only) only

| No. | Description | Key | Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | Stiffness | `"STIFF"` | Number | — | Required |
| (6) | Direction · Dx(+):0 / Dx(–):1 / Dy(+):2 / Dy(–):3 / Dz(+):4 / Dz(–):5 / Vector:6 | `"DIR"` | Integer | — | Required |
| (7) | Normal Vector · When "DIR" is 6 | `"DV"` | Array[Number,3] | 0 | Optional |

#### MULTI (Multi-Linear) only

| No. | Description | Key | Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | [Multi-Linear Type] Defined Forces-Deformation Function ID Number | `"FUNCTION"` | Integer | — | Required |
| (6) | Direction · Dx(+):0 / Dx(–):1 / Dy(+):2 / Dy(–):3 / Dz(+):4 / Dz(–):5 / Vector:6 | `"DIR"` | Integer | — | Required |
| (7) | Normal Vector · When "DIR" is 6 | `"DV"` | Array[Number,3] | 0 | Optional |

#### By Surface Spring Function only (added in common when `FormType`=1)

| No. | Description | Key | Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (9) | Width of Frame | `"EFFAREA"` | Number | 0 | Optional |
| (10) | Modulus of Subgrade Reaction `[Kx, Ky, Kz]` | `"DK"` | Array[Number,3] | 0 | Optional |

### Request body example

```json
{
  "Assign": {
    "2": {
      "ITEMS": [{
        "ID": 1, "TYPE": "LINEAR", "GROUP_NAME": "Service",
        "SDR": [33000, 34000, 35000, 33000000, 34000000, 35000000],
        "F_S": [false, false, false, false, false, false],
        "DAMPING": true,
        "Cr": [1, 2, 3, 4, 5, 6]
      }]
    },
    "4": {
      "ITEMS": [{
        "ID": 1, "TYPE": "COMP", "GROUP_NAME": "Service",
        "DIR": 4, "DV": [0, 0, 0], "STIFF": 1000000
      }]
    },
    "6": {
      "ITEMS": [{
        "ID": 1, "TYPE": "TENS", "GROUP_NAME": "Service",
        "DIR": 6, "DV": [0, -1, -1], "STIFF": 1000000
      }]
    },
    "8": {
      "ITEMS": [{
        "ID": 1, "TYPE": "MULTI", "GROUP_NAME": "Service",
        "DIR": 4, "DV": [0, 0, 0], "FUNCTION": 1
      }]
    }
  }
}
```

### Python Example

```python
# --- NSPR: 점 스프링 배정 ---

# 절점 2: 선형 스프링 (수평 Kx=33000, Ky=34000, Kz=35000 kN/m)
nspr_linear = {
    "Assign": {
        "2": {
            "ITEMS": [{
                "ID": 2,
                "TYPE": "LINEAR",
                "GROUP_NAME": "Foundation_Spring",
                "SDR": [33000.0, 34000.0, 35000.0, 33000000.0, 34000000.0, 35000000.0],
                "F_S": [False, False, False, False, False, False]
            }]
        }
    }
}

# 절점 4: 압축 전용 스프링 — DIR=6(Vector), DV로 방향 지정 (토압 방향)
nspr_comp = {
    "Assign": {
        "4": {
            "ITEMS": [{
                "ID": 4,
                "TYPE": "COMP",
                "GROUP_NAME": "Soil_Spring",
                "DIR": 6,            # Vector 방식
                "DV": [0.0, -1.0, -1.0],
                "STIFF": 2000000.0
            }]
        }
    }
}

midas_api("POST", "/db/NSPR", nspr_linear)
midas_api("POST", "/db/NSPR", nspr_comp)

# 전체 조회
all_nspr = midas_api("GET", "/db/NSPR")
```

---

## 3. `/db/GSTP` — Define General Spring Type<a id="db-gstp"></a>

Defines a general spring type with fully user-defined 6×6 stiffness, mass and damping matrices.  
The `SPRING`, `MASS` and `DAMPING` arrays consist of the 21 entries of the **upper triangular matrix**.

**Endpoint:** `{base url}/db/GSTP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Correction after recheck, 2026-08-25.** The index-to-matrix-position mapping of the 21-entry array actually places "the 6 diagonal terms first, then the off-diagonal terms in row order" (article id `35946004118169`, footnote ¹⁾). This differs from the standard upper-triangular order (K11,K12,K13,...,K22,K23,...) written in the previous version; filling the array in that order puts values at completely different spring positions — a correction with major practical impact, so the table and example below were replaced with the source as is.

| No. | Description | Key | Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | General Spring Name | `"NAME"` | String | — | Required |
| 2 | Stiffness Matrix Option · True | `"OPT_STIFFNESS"` | Boolean | false | Optional |
| 3 | Stiffness Matrix ¹⁾ | `"SPRING"` | Array[Number,21] | 0 | Optional |
| 4 | Mass Matrix Option | `"OPT_MASS"` | Boolean | false | Optional |
| 5 | Mass Matrix¹⁾ | `"MASS"` | Array[Number,21] | 0 | Optional |
| 6 | Damping Matrix Option | `"OPT_DAMPING"` | Boolean | false | Optional |
| 7 | Damping Matrix¹⁾ | `"DAMPING"` | Array[Number,21] | 0 | Optional |

> **Caution:** the `SPRING`/`MASS`/`DAMPING` arrays are valid only when the option flag is `true`.

#### ¹⁾ Mapping of 21-entry array index ↔ matrix position (Row, Column) (1-based)

| Index (0-based) | Position | Index | Position | Index | Position |
| --- | --- | --- | --- | --- | --- |
| 0 | (1,1) | 7 | (1,3) | 14 | (2,6) |
| 1 | (2,2) | 8 | (1,4) | 15 | (3,4) |
| 2 | (3,3) | 9 | (1,5) | 16 | (3,5) |
| 3 | (4,4) | 10 | (1,6) | 17 | (3,6) |
| 4 | (5,5) | 11 | (2,3) | 18 | (4,5) |
| 5 | (6,6) | 12 | (2,4) | 19 | (4,6) |
| 6 | (1,2) | 13 | (2,5) | 20 | (5,6) |

The 6 diagonal terms (1,1)~(6,6) come first, followed by the off-diagonal terms in row order starting from (1,2).

### Request body example

```json
{
  "Assign": {
    "3": {
      "NAME": "GS_Damping",
      "SPRING": [1, 7, 12, 16, 19, 21, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 17, 18, 20],
      "MASS": [1, 7, 12, 16, 19, 21, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 17, 18, 20]
    }
  }
}
```

> In the example above, as in the source, the values themselves are placeholders indicating their position in the array, and the `OPT_STIFFNESS`/`OPT_MASS`/`OPT_DAMPING` option flags are not in the official example — in actual use, also send the options for the matrices you use as `true`.

### Python Example

```python
# --- GSTP: 일반 스프링 타입 정의 ---
# 21항 순서(0-based): 0~5=대각항(1,1)~(6,6), 6~10=(1,2)~(1,6),
#                      11~14=(2,3)~(2,6), 15~17=(3,4)~(3,6),
#                      18~19=(4,5)~(4,6), 20=(5,6)

gstp_data = {
    "Assign": {
        "1": {
            "NAME": "Foundation_GS",
            "OPT_STIFFNESS": True,
            # 대각항만 값(비대각항 전부 0): idx0~5 = Kxx,Kyy,Kzz,Krxrx,Kryry,Krzrz
            "SPRING": [
                1000, 800, 800, 0, 0, 0,   # 대각항: Kx=1000, Ky=800, Kz=800, 회전 0
                0, 0, 0, 0, 0,              # (1,2)~(1,6)
                0, 0, 0, 0,                 # (2,3)~(2,6)
                0, 0, 0,                    # (3,4)~(3,6)
                0, 0,                       # (4,5)~(4,6)
                0                           # (5,6)
            ]
        }
    }
}

midas_api("POST", "/db/GSTP", gstp_data)
```

---

## 4. `/db/GSPR` — Assign General Spring Supports<a id="db-gspr"></a>

Assigns a general spring type defined in GSTP to nodes.

**Endpoint:** `{base url}/db/GSPR`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | General Spring · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Defined General Spring Name | `"TYPE_NAME"` | String | — | **Required** |

### Request body example

```json
{
  "Assign": {
    "14": {
      "ITEMS": [
        { "ID": 14, "GROUP_NAME": "Service", "TYPE_NAME": "Foundation_GS" }
      ]
    }
  }
}
```

### Python Example

```python
# --- GSPR: 일반 스프링 지지 배정 ---
# 사전조건: GSTP에 "Foundation_GS" 타입이 정의되어 있어야 함

gspr_data = {
    "Assign": {
        "10": {"ITEMS": [{"ID": 10, "GROUP_NAME": "Pile_Cap", "TYPE_NAME": "Foundation_GS"}]},
        "11": {"ITEMS": [{"ID": 11, "GROUP_NAME": "Pile_Cap", "TYPE_NAME": "Foundation_GS"}]},
        "12": {"ITEMS": [{"ID": 12, "GROUP_NAME": "Pile_Cap", "TYPE_NAME": "Foundation_GS"}]},
    }
}

midas_api("POST", "/db/GSPR", gspr_data)
```

---

## 5. `/db/SSPS` — Surface Spring<a id="db-ssps"></a>

Assigns springs based on the subgrade reaction modulus to the faces or edges of elements (frame, plate, solid).

**Endpoint:** `{base url}/db/SSPS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Surface Spring · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Element Type · Frame: "FRAME" · Planar(Face): "PLANAR(FACE)" · Planar(Edge): "PLANAR(EDGE)" · Solid(Face): "SOLID" | `"ELEM_TYPE"` | String | — | **Required** |
| (4) | Frame (Local Axis) · Local x: 2 · Local y: 0 · Local z: 1 Planar & Solid (Edge Face) · Edge#1: 0 · Edge#2: 1 · Edge#3: 2 · Edge#4: 3 | `"EDGE_FACE"` | Integer | 0 | Optional |
| (5) | Spring Type · Linear: 0 · Comp. -only: 1 · Tens. -only: 2 | `"SPRING_TYPE"` | Integer | 0 | Optional |
| (6) | Modulus of Subgrade Reaction (Ks) | `"MODULUS"` | Number | — | **Required** |
| (7) | Width · Only for Frame Type | `"WIDTH"` | Number | — | **Required** |

### Request body example (FRAME / PLANAR / SOLID)

```json
{
  "Assign": {
    "1": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Soil", "ELEM_TYPE": "FRAME",
        "EDGE_FACE": 1, "WIDTH": 1.2, "SPRING_TYPE": 0, "MODULUS": 500
      }]
    },
    "21": {
      "ITEMS": [{
        "ID": 21, "GROUP_NAME": "Soil", "ELEM_TYPE": "PLANAR(FACE)",
        "SPRING_TYPE": 0, "MODULUS": 500
      }]
    },
    "41": {
      "ITEMS": [{
        "ID": 41, "GROUP_NAME": "Soil", "ELEM_TYPE": "SOLID",
        "EDGE_FACE": 4, "SPRING_TYPE": 0, "MODULUS": 500
      }]
    }
  }
}
```

### Python Example

```python
# --- SSPS: 면 스프링 배정 ---
# 판요소(PLANAR) 지반스프링 - 지하외벽/기초 슬래브 모델링에 활용

ssps_data = {
    "Assign": {
        # 판요소 ID 5: 기초 슬래브 면에 선형 지반 반력 스프링 Ks=30000 kN/m³
        "5": {
            "ITEMS": [{
                "ID": 5,
                "GROUP_NAME": "Foundation_Slab",
                "ELEM_TYPE": "PLANAR(FACE)",
                "SPRING_TYPE": 0,   # 0 = Linear
                "MODULUS": 30000.0  # Ks (kN/m³)
            }]
        },
        # 프레임요소 ID 3: 말뚝 측면에 압축 전용 수평 스프링
        "3": {
            "ITEMS": [{
                "ID": 3,
                "GROUP_NAME": "Pile_Side",
                "ELEM_TYPE": "FRAME",
                "EDGE_FACE": 0,     # Local y 방향
                "WIDTH": 1.0,
                "SPRING_TYPE": 1,   # 1 = Compression-Only
                "MODULUS": 10000.0  # Ks (kN/m³)
            }]
        }
    }
}

midas_api("POST", "/db/SSPS", ssps_data)
```

---

## 6. `/db/ELNK` — Elastic Link<a id="db-elnk"></a>

Assigns an elastic link between two nodes. The link type is selected with the `LINK` key; 7 types are supported.

**Endpoint:** `{base url}/db/ELNK`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Common parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Assigned Node Number · [i Node, j Node] | `"NODE"` | Array[Integer,2] | — | **Required** |
| 2 | Boundary Group Name | `"BNGR_NAME"` | String | Blank | Optional |
| 3 | Beta Angle | `"ANGLE"` | Number | 0 | Optional |
| 4 | Link Type | `"LINK"` | String | — | Required |

### Additional parameters per LINK type

> ⚠️ The official Specifications table writes the `"LINK"` values as `"MULTI LINEAR"`·`"RAIL INTERACT"` (with a space), but the JSON Schema and Request Example both use `"MULTILINEAR"`·`"RAILINTERACT"` without a space (examples take precedence over the table). The notation below is correct; do not revert it (article id `35946439146649`, confirmed 2026-08-25).

| LINK value | Description | Additional keys |
|---------|------|---------|
| `"GEN"` | General (6-DOF spring) | `SDR[6]`, `R_S[6]`, `bSHEAR`, `DR[2]` |
| `"RIGID"` | Rigid link | (none) |
| `"SADDLE"` | Saddle (specialized for bridge bearings) | (none) |
| `"TENS"` | Tension-Only | `SDR[6]` (only Dx is valid) |
| `"COMP"` | Compression-Only | `SDR[6]` (only Dx is valid) |
| `"MULTILINEAR"` | Multi-Linear | `DIR` (0=Dx/1=Dy/2=Dz/3=Rx/4=Ry/5=Rz), `MLFC` (function ID), `bSHEAR`, `DRENDI` |
| `"RAILINTERACT"` | Rail Track Interaction | `DIR` (**only 1=Dy/2=Dz are valid** — enum range differs from Multi-Linear), `RLFC` (function ID), `bSHEAR`, `DRENDI` |

`SDR` / `R_S` array order: `[SDx, SDy, SDz, SRx, SRy, SRz]`  
`DIR` values: 0=Dx, 1=Dy, 2=Dz, 3=Rx, 4=Ry, 5=Rz

### Request body example

```json
{
  "Assign": {
    "1": {
      "NODE": [1, 2], "LINK": "GEN", "ANGLE": 0,
      "SDR": [1000, 500, 500, 0, 0, 0],
      "R_S": [false, false, false, false, false, false],
      "bSHEAR": false, "DR": [0, 0]
    },
    "3": { "NODE": [3, 4], "LINK": "RIGID", "ANGLE": 0, "BNGR_NAME": "Service" },
    "5": { "NODE": [5, 6], "LINK": "COMP", "ANGLE": 0, "SDR": [1100, 0, 0, 0, 0, 0] },
    "6": {
      "NODE": [6, 7], "LINK": "MULTILINEAR", "ANGLE": 0,
      "BNGR_NAME": "Service", "DIR": 1, "MLFC": 1, "DRENDI": 0.5
    }
  }
}
```

### Python Example

```python
# --- ELNK: 탄성 링크 배정 ---

elnk_data = {
    "Assign": {
        # GEN 타입: 6 자유도 독립 스프링
        "1": {
            "NODE": [1, 2],
            "LINK": "GEN",
            "ANGLE": 0.0,
            "SDR": [5000.0, 3000.0, 3000.0, 0.0, 0.0, 0.0],  # kN/m
            "R_S": [False, False, False, False, False, False],
            "bSHEAR": False,
            "DR": [0.0, 0.0]
        },
        # RIGID 타입: 강체 링크
        "2": {
            "NODE": [3, 4],
            "LINK": "RIGID",
            "ANGLE": 0.0,
            "BNGR_NAME": "Seismic_Links"
        },
        # TENS 타입: 인장 전용
        "3": {
            "NODE": [5, 6],
            "LINK": "TENS",
            "ANGLE": 0.0,
            "SDR": [2000.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        },
        # MULTILINEAR 타입: 비선형 함수 참조 (MLFC ID=1 필요)
        "4": {
            "NODE": [7, 8],
            "LINK": "MULTILINEAR",
            "ANGLE": 0.0,
            "BNGR_NAME": "Nonlinear_Links",
            "DIR": 1,       # Dy 방향
            "MLFC": 1,      # Force-Deformation 함수 ID
            "DRENDI": 0.5   # 전단 스프링 위치 비율
        }
    }
}

midas_api("POST", "/db/ELNK", elnk_data)
```

---

## 7. `/db/RIGD` — Rigid Link<a id="db-rigd"></a>

Assigns a rigid link between a master node and multiple slave nodes.  
Each digit of the `DOF` integer is `1`=rigid, `0`=free, with digit order DX↔6th, DY↔5th, DZ↔4th, RX↔3rd, RY↔2nd, RZ↔1st.

**Endpoint:** `{base url}/db/RIGD`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Rigid Link · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Degree of Freedom · Rigid: 1, Free: 0 / 6th decimal place: DX / 5th decimal place: DY / 4th decimal place: DZ / 3rd decimal place: RX / 2nd decimal place: RY / 1st decimal place: RZ | `"DOF"` | Integer | — | **Required** |
| (4) | Slave Nodes ID Number | `"S_NODE"` | Array[Integer] | — | **Required** |

**DOF example:**  
`110001` → DX(=1), DY(=1), DZ(=0), RX(=0), RY(=0), RZ(=1) constrained

### Request body example

```json
{
  "Assign": {
    "1": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Diaphragm",
        "DOF": 110001,
        "S_NODE": [2, 3, 4, 5, 6, 7, 8]
      }]
    }
  }
}
```

### Python Example

```python
# --- RIGD: 강체 링크 (층 다이어프램 모델링에 사용) ---

rigd_data = {
    "Assign": {
        # 마스터 절점 1: DX, DY, RZ 구속 (평면 다이어프램)
        # DOF = 110001 → 6th(DX)=1, 5th(DY)=1, 4th(DZ)=0, 3rd(RX)=0, 2nd(RY)=0, 1st(RZ)=1
        "1": {
            "ITEMS": [{
                "ID": 1,
                "GROUP_NAME": "Floor_Diaphragm",
                "DOF": 110001,
                "S_NODE": [2, 3, 4, 5, 6, 7, 8, 9, 10]
            }]
        }
    }
}

midas_api("POST", "/db/RIGD", rigd_data)
```

---

## 8. `/db/NLLP` — General Link Properties<a id="db-nllp"></a>

Defines nonlinear properties used by a General Link. The device type is specified by the combination `APPLICATION_TYPE` + `APPLICATION_TYPE_D`.

**Endpoint:** `{base url}/db/NLLP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### APPLICATION_TYPE combination table

| APPLICATION_TYPE | APPLICATION_TYPE_D | Description |
|------------------|--------------------|------|
| `"ELEMENT"` | `"SPG"` | Spring |
| `"ELEMENT"` | `"DSP"` | Linear Dashpot |
| `"ELEMENT"` | `"SLD"` | Spring & Linear Dashpot |
| `"ELEMENT2"` | `"VI"` | Viscous/Oil Damper → refers internally to SDVI |
| `"ELEMENT2"` | `"VE"` | Viscoelastic Damper → refers internally to SDVE |
| `"ELEMENT2"` | `"ST"` | Steel Damper → refers internally to SDST |
| `"ELEMENT2"` | `"HY"` | Hysteretic Isolator → refers internally to SDHY |
| `"ELEMENT2"` | `"IS"` | Isolator (MSS) → refers internally to SDIS |
| `"FORCE"` | `"VD"` | Force-Type Viscoelastic Damper |
| `"FORCE"` | `"GAP"` | Gap |
| `"FORCE"` | `"HOOK"` | Hook |
| `"FORCE"` | `"HS"` | Hysteretic System |
| `"FORCE"` | `"LRBI"` | Lead Rubber Bearing Isolator |
| `"FORCE"` | `"FPSI"` | Friction Pendulum System Isolator |
| `"FORCE"` | `"TFPSI"` | Triple Friction Pendulum System Isolator |

### Request parameters (common)

> ⚠️ **Addition after recheck, 2026-08-25:** 3 fields after the common fields, `DIST_RATIO_DY`/`DIST_RATIO_DZ`/ `COUPLED_INPUT_METHOD`, were missing (article id `35946764618905`). This source is a huge document of over 6000 lines with a separate parameter set (detailed device properties) for each of the 14 `APPLICATION_TYPE`/`APPLICATION_TYPE_D` combinations, so it is covered only at the overview level summarized in the "APPLICATION_TYPE combination table" above, and the detailed fields per combination (FORCE-family GAP/HOOK/HS/LRBI/FPSI/TFPSI etc., other than those referred to as SDVI/SDVE/SDST/SDHY/SDIS) are not all listed (same principle as SECT/TDMT/FIMP).

| No. | Description | Key | Type | Required |
|-----|------|----|------|------|
| 1 | General Link Property Name | `"PROPERTY_NAME"` | String | - |
| 2 | Description | `"DESC"` | String | - |
| 3 | Application Type | `"APPLICATION_TYPE"` | String | - |
| 4 | Property/Devices Type | `"APPLICATION_TYPE_D"` | String | - |
| 5 | Self-Weight (Total) | `"TOTAL_WEIGHT"` | Number | - |
| 6 | Lumped Weight Ratio | `"L_WEIGHT_RATIO"` | Number | - |
| 7 | Use Mass Option | `"OPT_USE_MASS"` | Boolean | - |
| 8 | Mass (Total) | `"TOTAL_MASS"` | Number | - |
| 9 | Lumped Mass Ratio | `"L_MASS_RATIO"` | Number | - |
| 10 | Shear Spring Location Option | `"OPT_SHEAR_SPR_LOC"` | Boolean | - |
| 11 | Distance Ratio from End I (Dy) | `"DIST_RATIO_DY"` | Number | - |
| 12 | Distance Ratio from End I (Dz) | `"DIST_RATIO_DZ"` | Number | - |
| 13 | Coupled Input Method | `"COUPLED_INPUT_METHOD"` | Integer | - |

### Request body example

```json
{
  "Assign": {
    "1": {
      "PROPERTY_NAME": "GL_Spring01", "APPLICATION_TYPE": "ELEMENT",
      "APPLICATION_TYPE_D": "SPG", "DESC": "Foundation Spring",
      "TOTAL_WEIGHT": 0, "OPT_USE_MASS": false
    },
    "11": {
      "PROPERTY_NAME": "GL_ViscousDamper01", "APPLICATION_TYPE": "ELEMENT2",
      "APPLICATION_TYPE_D": "VI", "DESC": "Seismic Viscous Damper"
    }
  }
}
```

### Python Example

```python
# --- NLLP: 일반 링크 속성 정의 ---

nllp_data = {
    "Assign": {
        # 스프링 타입 일반 링크
        "1": {
            "PROPERTY_NAME": "GL_Isolator_Spring",
            "DESC": "Base Isolation Spring",
            "APPLICATION_TYPE": "ELEMENT",
            "APPLICATION_TYPE_D": "SPG",
            "TOTAL_WEIGHT": 0.0,
            "OPT_USE_MASS": False
        },
        # 지진격리장치 (납고무받침 - ELEMENT2 + IS)
        # 실제 장치 데이터는 SDIS에서 별도 정의
        "2": {
            "PROPERTY_NAME": "GL_LRB_01",
            "DESC": "Lead Rubber Bearing",
            "APPLICATION_TYPE": "ELEMENT2",
            "APPLICATION_TYPE_D": "IS"
        }
    }
}

midas_api("POST", "/db/NLLP", nllp_data)
```

<!-- om-fields:35946764618905 -->
**Additional fields from the OM source — General Link Properties ([35946764618905](https://support.midasuser.com/hc/en-us/articles/35946764618905))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 13 | [Element Type 1] Coupled Matrix for Stiffness ²⁾ · Except Linear Dashpot | `"LDP_EFF_STIFF_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| 14 | Coupled Matrix for Damping ²⁾ · Except Spring | `"LDP_EFF_DAMPING_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| 15 | Linear/Nonlinear Properties · Insert the data as an object / [Dx, Dy, Dz, Rx, Ry, Rz] | `"ITEMS"` | Array [Object, 6] | - | - |
| (1) | Activation Option - Linear Properties | `"LINEAR_PROP"` | Boolean | - | - |
| (2) | Stiffness · Except Linear Dashpot | `"EFF_STIFF"` | Number |  |  |
| (3) | Damping · Except Spring | `"EFF_DAMPING"` | Number |  |  |
| 13 | [Element Type 2: Seismic Control Devices] Seismic Control Devices Type ¹⁾ | `"SEIS_TYPE"` | String | - | - |
| 14 | Seismic Control Devices Properties | `"SEIS_PROP"` | String | - | - |
| 15 | Linear/Nonlinear Properties <strong> · </strong>Insert the data as an object / [Dx, Dy, Dz, Rx, Ry, Rz] | `"ITEMS"` | Array [Object, 6] | - | - |
| (2) | Stiffness | `"EFF_STIFF"` | Number |  |  |
| 13 | [Force Type: Boundary Nonlinear Analysis] Coupled Matrix for Stiffness ²⁾ | `"LDP_EFF_STIFF_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| 14 | Coupled Matrix for Damping ²⁾ | `"LDP_EFF_DAMPING_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| (3) | Damping | `"EFF_DAMPING"` | Number | - | - |
| (4) | Activation Option for Nonlinear Properties | `"NONLINEAR_PROP"` | Boolean | - | - |
| i. | [Viscoelastic Damper] Damper Type · Maxwell Model: 0 · Kelvin (Voigt) Model: 1 · Damper-Brace Assembly Model (Maxwell+Kelvin): 2 | `"DAMPER_TYPE"` | Integer | - | - |
| ii. | Damper Stiffness · Not use for Maxwell Model | `"DAMPER_STIFFNESS"` | Number | - | - |
| iii. | Reference Damping Force | `"DAMPING"` | Number | - | - |
| iv. | Damping Exponent | `"DAMPING_EXP"` | Number | - | - |
| v. | Bracing Stiffness · Not use for Kelvin Model | `"BRACING_STIFFNESS"` | Number | - | - |
| vi. | Reference Velocity | `"REF_VELOCITY"` | Number | - | - |
| i. | [Gap] Stiffness | `"STIFFNESS"` | Number | - | - |
| ii. | Open | `"OPN"` | Number | - | - |
| ii. | Yield Strength | `"YIELD_STRENGTH"` | Number | - | - |
| iii. | Post Yield Stiffness Ratio | `"POST_YIELD_STIFF_RATIO"` | Number | - | - |
| iv. | Yielding Exponent | `"YIELD_EXP"` | Number | - | - |
| v. | Hysteretic Loop Parameter Alpha | `"LOOP_PARAM_A"` | Number | - | - |
| vi. | Hysteretic Loop Parameter Beta | `"LOOP_PARAM_B"` | Number | - | - |
| iv. | Hysteretic Loop Parameter Alpha | `"LOOP_PARAM_A"` | Number | - | - |
| v. | Hysteretic Loop Parameter Beta | `"LOOP_PARAM_B"` | Number | - | - |
| ii. | Frictional Coefficient, Slow | `"FRIC_COEFF_SLOW"` | Number | - | - |
| iii. | Frictional Coefficient, Fast | `"FRIC_COEFF_FAST"` | Number | - | - |
| iv. | Rate Parameter | `"RATE_PARAMETER"` | Number | - | - |
| v. | Radius of Sliding Surface | `"RADIUS_OF_SLIDING_SURFACE"` | Number | - | - |
| vi. | Hysteretic Loop Parameter Alpha | `"LOOP_PARAM_A"` | Number | - | - |
| vii. | Hysteretic Loop Parameter Beta | `"LOOP_PARAM_B"` | Number | - | - |

Keys only in the Schema or request examples (may include typos in the source): `AREA_PRESSURE`, `COEFF_UREF_ITEMS`, `DFPSI`, `FRIC_COEFF_FAST_ITEMS`, `FRIC_COEFF_SLOW_ITEMS`, `HEIGHT_IN`, `HEIGHT_OUT`, `INDEX`, `OPT_SYM_OUT`, `PARAM_COEFF_AP_ITEMS`, `PARAM_COEFF_HP_ITEMS`, `RADIUS_ITEMS`, `RADIUS_OF_SLIDING_SURFACE_ITEMS`, `RATE_PARAMETER_ITEMS`, `RATIO_COEFF_UP_ITEMS`, `RATIO_COEFF_UV_ITEMS`, `REF_AXIAL_PRESSURE`, `STIFFNESS_ITEMS`, `STOP_DISTANCE_ITEMS`

<!-- /om-fields -->


---

## 9. `/db/NLNK` — General Link<a id="db-nlnk"></a>

Assigns general link properties defined in NLLP between two nodes. There are three ways to specify the direction, depending on the coordinate system (element/global).

**Endpoint:** `{base url}/db/NLNK`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Node 1 ID Number | `"NODE1"` | Integer | — | **Required** |
| 2 | Node 2 ID Number | `"NODE2"` | Integer | — | **Required** |
| 3 | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| 4 | General Link Property Name | `"PROP_NAME"` | String | — | Required |
| 5 | Inelastic Hinge Property Name | `"IEHP_NAME"` | String | Blank | Optional |
| 6 | Reference Coordinate System · Element: 0 · Global: 1 | `"REF_SYSTEM"` | Integer | — | **Required** |
| — | **REF_SYSTEM=0 (element system)** | | | | |
| 7 | [Element] Beta Angle | `"BETA_ANGLE"` | Number | 0 | Optional |
| — | **REF_SYSTEM=1 (global system) – Angle method** | | | | |
| 7 | Input Method · 0=Angle | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | [Global - Angle] Angle · Insert the data as an object | `"ANGLE_VALUES"` | Array[Object] | — | **Required** |
| — | **REF_SYSTEM=1 (global system) – 3Points method** | | | | |
| 7 | Input Method · 1=3 Points | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | Point Values `[P0[3], P1[3], P2[3]]` | `"POINT_VALUES"` | Array[Object,3] | — | Required |
| — | **REF_SYSTEM=1 (global system) – Vector method** | | | | |
| 7 | Input Method · 2=Vector | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | Vector Points `[V1[3], V2[3]]` | `"VECTOR_VALUES"` | Array[Object,2] | — | Required |

### Request body example

```json
{
  "Assign": {
    "1": {
      "NODE1": 10, "NODE2": 11,
      "PROP_NAME": "GL_LRB_01", "REF_SYSTEM": 0, "BETA_ANGLE": 0,
      "GROUP_NAME": "Isolation_Layer"
    },
    "2": {
      "NODE1": 11, "NODE2": 12, "PROP_NAME": "GL_LRB_01",
      "REF_SYSTEM": 1, "INPUT_METHOD": 0,
      "ANGLE_VALUES": [{ "VALUE": [0, 0, 30] }]
    }
  }
}
```

### Python Example

```python
# --- NLNK: 일반 링크 배정 ---
# 사전조건: NLLP에 "GL_LRB_01" 속성이 정의되어 있어야 함

nlnk_data = {
    "Assign": {
        # 요소 좌표계 기준, 베타각 0도
        "1": {
            "NODE1": 10, "NODE2": 11,
            "PROP_NAME": "GL_LRB_01",
            "IEHP_NAME": "",
            "REF_SYSTEM": 0,
            "BETA_ANGLE": 0.0,
            "GROUP_NAME": "Isolation_Level_1"
        },
        # 전역 좌표계 기준, 각도 방법
        "2": {
            "NODE1": 12, "NODE2": 13,
            "PROP_NAME": "GL_LRB_01",
            "REF_SYSTEM": 1,
            "INPUT_METHOD": 0,
            "ANGLE_VALUES": [{"VALUE": [0.0, 0.0, 0.0]}],
            "GROUP_NAME": "Isolation_Level_1"
        }
    }
}

midas_api("POST", "/db/NLNK", nlnk_data)
```

---

## 10. `/db/NLNK-M1` — General Link (Hyper-S)<a id="db-nlnk-m1"></a>

General link assignment endpoint for the Hyper-S solver only.

> ⚠️ **Full addition after recheck, 2026-08-25.** The previous version said "the official site has no JSON schema example" and was left as a 3-field stub, but article id `56511465190937` (928 lines) actually has a complete spec — found by re-comparison during this periodic check. The structure is almost the same as `/db/NLNK` in section 9 (including the coordinate system and input method branches), with only `IEHP_NAME` (inelastic hinge property) missing.

**Endpoint:** `{base url}/db/NLNK-M1`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | General Link Property Name | `"PROP_NAME"` | String | — | Required |
| 2 | Node Number 1 | `"NODE1"` | Integer | — | **Required** |
| 3 | Node 2 ID | `"NODE2"` | Integer | — | Required |
| 4 | Reference Coordinate System · Element: 0 · Global: 1 | `"REF_SYSTEM"` | integer (enum) | — | **Required** |
| 5 (REF_SYSTEM=0) | Beta Angle | `"BETA_ANGLE"` | Number | 0 | Required |
| 6 (REF_SYSTEM=1) | [When REF_SYSTEM = 1] Input Method · Angle: 0 · 3 Points: 1 · Vector: 2 | `"INPUT_METHOD"` | integer (enum) | — | **Required** |
| 7 (INPUT_METHOD=0) | [When INPUT_METHOD = 0] Angle Value | `"ANGLE_VALUES"` | Array[Object] | — | **Required** |
| 8 (INPUT_METHOD=1) | [When INPUT_METHOD = 1] Points Value | `"POINT_VALUES"` | Array[Object] | — | **Required** |
| 9 (INPUT_METHOD=2) | [When INPUT_METHOD = 2] Vector Value | `"VECTOR_VALUES"` | Array[Object] | — | **Required** |
| 10 | Boundary Group Name | `"GROUP_NAME"` | String | — | Optional |

> ⚠️ The official Specifications table describes `NODE2` as `Node Number 1`, the same as the first node row. Since it is the second node, the existing description was kept.

Each element of the `ANGLE_VALUES`/`POINT_VALUES`/`VECTOR_VALUES` arrays is an object of the form `{"VALUE": [x, y, z]}` (same as NLNK).

### Request body example

```json
{
  "Assign": {
    "1": {
      "PROP_NAME": "NLL_PROP_1",
      "NODE1": 101,
      "NODE2": 102,
      "REF_SYSTEM": 0,
      "BETA_ANGLE": 0,
      "GROUP_NAME": "Boundary Group 1"
    },
    "2": {
      "PROP_NAME": "NLL_PROP_1",
      "NODE1": 101,
      "NODE2": 102,
      "REF_SYSTEM": 1,
      "INPUT_METHOD": 0,
      "ANGLE_VALUES": [{ "VALUE": [0, 0, 0] }],
      "GROUP_NAME": "Boundary Group 1"
    }
  }
}
```

### Python Example

```python
# --- NLNK-M1: Hyper-S 전용 일반 링크 배정 ---
# Hyper-S 솔버 사용 시에만 유효, 구조는 /db/NLNK와 동일(IEHP_NAME 제외)

nlnk_m1_data = {
    "Assign": {
        "1": {
            "PROP_NAME": "GL_HyperS_Prop",
            "NODE1": 20,
            "NODE2": 21,
            "REF_SYSTEM": 0,
            "BETA_ANGLE": 0,
            "GROUP_NAME": "Isolation_Level_1"
        }
    }
}

midas_api("POST", "/db/NLNK-M1", nlnk_m1_data)
```

---

## 11. `/db/CGLP` — Change General Link Property<a id="db-cglp"></a>

Changes the property of specific general link elements to another NLLP property.

**Endpoint:** `{base url}/db/CGLP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | General Link ID Number | `"GLINK_KEY"` | Integer | — | Required |
| 2 | Change Property Name | `"CHANGE_PROPERTY_NAME"` | String | — | **Required** |
| 3 | Boundary Group Name | `"GROUP_NAME"` | String | Blank | Optional |

### Request body example

```json
{
  "Assign": {
    "1": { "GLINK_KEY": 1, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "Stage2" },
    "2": { "GLINK_KEY": 2, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "Stage2" }
  }
}
```

### Python Example

```python
# --- CGLP: 일반 링크 속성 변경 (시공단계별 속성 교체에 사용) ---

cglp_data = {
    "Assign": {
        # 일반 링크 요소 1, 2의 속성을 "GL_LRB_02"로 교체
        "1": {"GLINK_KEY": 1, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "PostTension"},
        "2": {"GLINK_KEY": 2, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "PostTension"},
    }
}

midas_api("POST", "/db/CGLP", cglp_data)
```

---

## 12. `/db/FRLS` — Beam End Release<a id="db-frls"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `VALUE_I` type (document `Array[Number,7]`, official table `Number`) — `Assign.9.ITEMS.VALUE_I` in the request example "Beam End Release" of official article 35947184258585 uses `[0.1,0.2,0.3,0.4,0.5,0.6,0.7]` (array).
> - `VALUE_J` type (document `Array[Number,7]`, official table `Number`) — `Assign.9.ITEMS.VALUE_J` in the request example "Beam End Release" of official article 35947184258585 uses `[0.1,0.2,0.3,0.4,0.5,0.6,0.7]` (array).

Releases end degrees of freedom of beam elements. `FLAG_I`/`FLAG_J` are 7-character strings `[Fx, Fy, Fz, Mx, My, Mz, Mb]`, where `1`=released and `0`=connected.  
If `bVALUE=true`, enter Partial Fixity values in `VALUE_I`/`VALUE_J`.

**Endpoint:** `{base url}/db/FRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Beam End Release · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Input Method · Relative: false · Value: true | `"bVALUE"` | Boolean | false | Optional |
| (4) | Release i-Node | `"FLAG_I"` | String | — | **Required** |
| (5) | Partial Fixity for i-Node · [Fx, Fy, Fz, Mx, My, Mz, Mb ] | `"VALUE_I"` | Array[Number,7] | 0 | Optional |
| (6) | Release j-Node | `"FLAG_J"` | String | — | **Required** |
| (7) | Partial Fixity for j-Node · [Fx, Fy, Fz, Mx, My, Mz, Mb ] | `"VALUE_J"` | Array[Number,7] | 0 | Optional |

### Request body example

```json
{
  "Assign": {
    "9": {
      "ITEMS": [{
        "ID": 9, "GROUP_NAME": "Service", "bVALUE": false,
        "FLAG_I": "0000100", "VALUE_I": [0, 0, 0, 0, 0, 0, 0],
        "FLAG_J": "0000100", "VALUE_J": [0, 0, 0, 0, 0, 0, 0]
      }]
    }
  }
}
```

### Python Example

```python
# --- FRLS: 보 단부 모멘트 해제 (핀 접합 모델링) ---
# FLAG 코드: "0000110" → My, Mz 해제 (핀 접합)
# FLAG 코드: "0000010" → Mz만 해제 (2D 핀)
# FLAG 코드: "0001110" → Mx, My, Mz 해제 (완전 힌지)

frls_data = {
    "Assign": {
        # 보 요소 9: 양단 My 해제 (단순보 수직 면내 핀 접합)
        "9": {
            "ITEMS": [{
                "ID": 9,
                "GROUP_NAME": "Pin_Beam",
                "bVALUE": False,
                "FLAG_I": "0000100",   # My 해제
                "VALUE_I": [0, 0, 0, 0, 0, 0, 0],
                "FLAG_J": "0000100",   # My 해제
                "VALUE_J": [0, 0, 0, 0, 0, 0, 0]
            }]
        },
        # 보 요소 12: i단 완전 핀, j단 모멘트 연속
        "12": {
            "ITEMS": [{
                "ID": 12,
                "GROUP_NAME": "Pin_Beam",
                "bVALUE": False,
                "FLAG_I": "0001110",   # Mx, My, Mz 해제
                "VALUE_I": [0, 0, 0, 0, 0, 0, 0],
                "FLAG_J": "0000000",   # 완전 연속
                "VALUE_J": [0, 0, 0, 0, 0, 0, 0]
            }]
        }
    }
}

midas_api("POST", "/db/FRLS", frls_data)
```

---

## 13. `/db/OFFS` — Beam End Offsets<a id="db-offs"></a>

Applies eccentricity (offset) to beam element ends. Entered in the global coordinate system (GLOBAL) or the element coordinate system (ELEMENT).

**Endpoint:** `{base url}/db/OFFS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Beam End Offsets · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Reference Coordinate System · Global : "GLOBAL" · Element : "ELEMENT" | `"TYPE"` | String | — | **Required** |
| — | **GLOBAL only** | | | | |
| (4) | [Global ¹⁾] Vector of the End Offset Distance at N1 end in GCS X-Direction | `"RGDXi"` | Number | 0 | Optional |
| (5) | [Global ¹⁾] Vector of the End Offset Distance at N1 end in GCS Y-Direction | `"RGDYi"` | Number | 0 | Optional |
| (6) | [Global ¹⁾] Vector of the End Offset Distance at N1 end in GCS Z-Direction | `"RGDZi"` | Number | 0 | Optional |
| (7) | [Global ¹⁾] Vector of the End Offset Distance at N2 end in GCS X-Direction | `"RGDXj"` | Number | 0 | Optional |
| (8) | [Global ¹⁾] Vector of the End Offset Distance at N2 end in GCS Y-Direction | `"RGDYj"` | Number | 0 | Optional |
| (9) | [Global ¹⁾] Vector of the End Offset Distance at N2 end in GCS Z-Direction | `"RGDZj"` | Number | 0 | Optional |
| — | **ELEMENT only** | | | | |
| (4) | [Element ¹⁾] End Offset Distance in the Element’s Local (+) X-Y Plane at N1 end | `"RGDYi"` | Number | 0 | Optional |
| (5) | [Element ¹⁾] End Offset Distance in the Element’s Local (+) X-Z Plane at N1 end | `"RGDZi"` | Number | 0 | Optional |
| (6) | [Element ¹⁾] End Offset Distance in the Element’s Local (+) X-Y Plane at N2 end | `"RGDYj"` | Number | 0 | Optional |
| (7) | [Element ¹⁾] End Offset Distance in the Element’s Local (+) X-Z Plane at N2 end | `"RGDZj"` | Number | 0 | Optional |

### Request body example

```json
{
  "Assign": {
    "8": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service", "TYPE": "GLOBAL",
        "RGDXi": 0.11, "RGDYi": 0.12, "RGDZi": 0.13,
        "RGDXj": 0.21, "RGDYj": 0.22, "RGDZj": 0.23
      }]
    },
    "7": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service", "TYPE": "ELEMENT",
        "RGDYi": 0.11, "RGDZi": 0.12, "RGDYj": 0.21, "RGDZj": 0.22
      }]
    }
  }
}
```

### Python Example

```python
# --- OFFS: 보 단부 오프셋 (슬래브·거더 편심 모델링) ---

offs_data = {
    "Assign": {
        # 요소 5: 슬래브와 거더의 중립축 차이 반영 (요소 좌표계)
        # z방향 오프셋 0.15m (슬래브 상단 - 거더 중립축 거리)
        "5": {
            "ITEMS": [{
                "ID": 5,
                "GROUP_NAME": "Slab_Offset",
                "TYPE": "ELEMENT",
                "RGDYi": 0.0,
                "RGDZi": 0.15,  # m 단위, 슬래브-거더 편심
                "RGDYj": 0.0,
                "RGDZj": 0.15
            }]
        }
    }
}

midas_api("POST", "/db/OFFS", offs_data)
```

---

## 14. `/db/PRLS` — Plate End Release<a id="db-prls"></a>

Releases degrees of freedom at each node of plate elements. N1∼N4 are the corner nodes of the plate; array value `1`=released, `0`=connected.  
Array order: `[Fx, Fy, Fz, Mx, My]`

**Endpoint:** `{base url}/db/PRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Plate End Release · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Position - N1 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N1"` | Array[Integer,5] | — | **Required** |
| (4) | Position - N2 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N2"` | Array[Integer,5] | — | **Required** |
| (5) | Position - N3 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N3"` | Array[Integer,5] | — | **Required** |
| (6) | Position - N4 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N4"` | Array[Integer,5] | — | **Required** |

### Request body example

```json
{
  "Assign": {
    "21": {
      "ITEMS": [{
        "ID": 21, "GROUP_NAME": "Service",
        "N1": [1, 0, 1, 0, 1],
        "N2": [1, 0, 1, 0, 1],
        "N3": [1, 0, 1, 0, 1],
        "N4": [1, 0, 1, 0, 1]
      }]
    }
  }
}
```

### Python Example

```python
# --- PRLS: 판 단부 해제 ---
# N1~N4: 판 요소의 4개 절점 순서대로 해제 조건 지정
# [Fx, Fy, Fz, Mx, My] = 1이면 해제

prls_data = {
    "Assign": {
        "21": {
            "ITEMS": [{
                "ID": 21,
                "GROUP_NAME": "Slab_Release",
                "N1": [0, 0, 0, 0, 0],  # 완전 연속
                "N2": [0, 0, 0, 0, 0],
                "N3": [0, 0, 0, 0, 1],  # My 해제
                "N4": [0, 0, 0, 0, 1]   # My 해제
            }]
        }
    }
}

midas_api("POST", "/db/PRLS", prls_data)
```

---

## 15. `/db/MLFC` — Force-Deformation Function<a id="db-mlfc"></a>

Defines nonlinear force-displacement functions referenced by an Elastic Link (MULTILINEAR) or a General Link (FORCE type).

**Endpoint:** `{base url}/db/MLFC`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Function Name | `"NAME"` | String | — | Required |
| 2 | Type of Function · Force: "FORCE" · Moment: "MOMENT" | `"TYPE"` | String | `"MOMENT"` | Optional |
| 3 | Symmetric Boolean · Symmetric: true · Unsymmetric: false | `"SYMM"` | Boolean | false | Optional |
| 4 | Function ID | `"FUNC_ID"` | Integer | 0 | Optional |
| 5 | Function Data · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | X-Axis · Force: Displacement · Moment: Radian | `"X"` | Number | — | **Required** |
| (2) | Y-Axis | `"Y"` | Number | — | **Required** |

### Request body example

```json
{
  "Assign": {
    "1": {
      "NAME": "Force_Deform_Isolator",
      "TYPE": "FORCE", "SYMM": false, "FUNC_ID": 0,
      "ITEMS": [
        { "X": -0.20, "Y": -1200 },
        { "X": -0.05, "Y": -500 },
        { "X":  0.00, "Y":    0 },
        { "X":  0.05, "Y":  500 },
        { "X":  0.20, "Y": 1200 }
      ]
    },
    "2": {
      "NAME": "Moment_Radian_Hinge",
      "TYPE": "MOMENT", "SYMM": true, "FUNC_ID": 0,
      "ITEMS": [
        { "X": 0.00, "Y":    0 },
        { "X": 0.01, "Y":  500 },
        { "X": 0.03, "Y":  800 },
        { "X": 0.10, "Y":  900 }
      ]
    }
  }
}
```

### Python Example

```python
# --- MLFC: 힘-변위 함수 정의 ---
# ELNK MULTILINEAR 타입 또는 NLLP FORCE 타입에서 MLFC ID를 참조

mlfc_data = {
    "Assign": {
        "1": {
            "NAME": "Bilinear_Isolator_FD",
            "TYPE": "FORCE",
            "SYMM": False,          # 비대칭 (인장/압축 다른 경우)
            "FUNC_ID": 0,
            "ITEMS": [
                {"X": -0.200, "Y": -1200.0},   # 최대 압축
                {"X": -0.050, "Y":  -300.0},   # 항복 전
                {"X":  0.000, "Y":     0.0},   # 원점
                {"X":  0.050, "Y":   300.0},   # 항복 후
                {"X":  0.200, "Y":  1200.0}    # 최대 인장
            ]
        }
    }
}

midas_api("POST", "/db/MLFC", mlfc_data)
```

---

## 16. `/db/SDVI` — Seismic Device – Viscous/Oil Damper<a id="db-sdvi"></a>

Defines the properties of a seismic Viscous Damper or Oil Damper.  
Referenced by `APPLICATION_TYPE_D="VI"` of NLLP.

**Endpoint:** `{base url}/db/SDVI`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Required |
|-----|------|----|------|------|
| 1 | Common Data | `"COMMON"` | Object | Required |
| (1) | Name | `"NAME"` | String | Required |
| (2) | Description | `"DESC"` | String | Optional |
| (3) | Input Method · 0=user input, 1=reference DB | `"INPUT_METHOD"` | Integer | Required |
| (4) | Company | `"COMPANY"` | String | Required |
| (5) | Product Name | `"PRODUCT_NAME"` | String | Required |
| (6) | Type Number | `"TYPE_NUMBER"` | String | Required |
| 2 | Device Type | `"DEVICE_TYPE"` | String | Optional |
| 3 | Damper Model · 0=Single Dashpot, 1=Kelvin(Voigt), 2=Maxwell | `"DAMPER_TYPE"` | Integer | Required |
| 4 | Dashpot Type · 0=Linear Elastic, 1=Bilinear, 2=Exponential | `"DASHPOT_TYPE"` | Integer | Required |
| 5 | Input Type · 0=damping ratio α₁, 1=damping constant C₁ | `"INPUT_TYPE"` | Integer | Required |
| 6 | Input Type (for Exponential Function Type) | `"INPUT_TYPE_EXFN"` | Integer | Required |
| 7 | Property Data (6 items per DOF) | `"ITEM"` | Array[Object,6] | Required |
| (1) | Whether the DOF is active | `"OPT_DOF"` | Boolean | Required |
| (2) | Initial damping coefficient CE | `"CE"` | Number | Required |
| (3) | Maximum damping force P₁ | `"P1"` | Number | Required |
| (4) | Secondary damping coefficient C₁ | `"C1"` | Number | Required |
| (5) | Damping reduction factor α₁ | `"ALPHA1"` | Number | Required |
| (6) | Initial stiffness K₀ | `"K0"` | Number | Required |
| (7) | Damping force (Exponential, Damping Force) | `"EXFN_PY"` | Number | Required |
| (8) | Reference velocity (Exponential, Reference Velocity) | `"EXFN_VY"` | Number | Required |
| (9) | Damping exponent (Exponential, Damping Exponent) | `"EXFN_DE"` | Number | Required |
| (10) | Damping coefficient (Exponential, Damping Coefficient) | `"EXFN_DC"` | Number | Required |
| (11) | Whether to use the Exponential initial damping coefficient | `"OPT_EXFN_CE"` | Boolean | Required |
| (12) | Exponential initial damping coefficient value | `"EXFN_CE"` | Number | Required |

> ⚠️ **Addition after recheck, 2026-08-25:** `INPUT_TYPE_EXFN` (top level) and the 6 Exponential Function Type (`DASHPOT_TYPE=2`) fields (7)~(12) of `ITEM[]` were missing. The official Request Example shows that each element of `ITEM[]` always includes all 12 fields regardless of the `DASHPOT_TYPE` value (article id `35947995586713`).

### Request body example

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "ViscousDamper_D01", "DESC": "",
        "INPUT_METHOD": 0, "COMPANY": "", "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "DEVICE_TYPE": "",
      "DAMPER_TYPE": 0,
      "DASHPOT_TYPE": 0,
      "INPUT_TYPE": 0,
      "INPUT_TYPE_EXFN": 0,
      "ITEM": [
        { "OPT_DOF": true, "CE": 13000, "P1": 0, "C1": 0, "ALPHA1": 0, "K0": 0,
          "EXFN_PY": 1, "EXFN_VY": 1, "EXFN_DE": 0.3, "EXFN_DC": 1,
          "OPT_EXFN_CE": false, "EXFN_CE": 1 },
        { "OPT_DOF": false, "CE": 0, "P1": 0, "C1": 0, "ALPHA1": 0, "K0": 0,
          "EXFN_PY": 1, "EXFN_VY": 1, "EXFN_DE": 0.3, "EXFN_DC": 1,
          "OPT_EXFN_CE": false, "EXFN_CE": 1 }
      ]
    }
  }
}
```

### Python Example

```python
# --- SDVI: 점성 댐퍼 물성 정의 ---
# ITEM 배열 순서: Dx, Dy, Dz, Rx, Ry, Rz
# DASHPOT_TYPE 값과 무관하게 ITEM 각 원소는 12개 필드를 모두 전송해야 함

def make_dof_item(active, CE=0, P1=0, C1=0, alpha1=1.0, K0=0,
                   exfn_py=1, exfn_vy=1, exfn_de=0.3, exfn_dc=1,
                   opt_exfn_ce=False, exfn_ce=1):
    return {
        "OPT_DOF": active, "CE": CE, "P1": P1, "C1": C1, "ALPHA1": alpha1, "K0": K0,
        "EXFN_PY": exfn_py, "EXFN_VY": exfn_vy, "EXFN_DE": exfn_de, "EXFN_DC": exfn_dc,
        "OPT_EXFN_CE": opt_exfn_ce, "EXFN_CE": exfn_ce
    }

sdvi_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "OilDamper_500kN",
                "DESC": "Seismic Oil Damper 500kN",
                "INPUT_METHOD": 0,
                "COMPANY": "SUMITOMO",
                "PRODUCT_NAME": "OD-500",
                "TYPE_NUMBER": "OD500-A"
            },
            "DEVICE_TYPE": "",
            "DAMPER_TYPE": 2,       # Maxwell 모델
            "DASHPOT_TYPE": 2,      # 지수함수 타입
            "INPUT_TYPE": 0,        # 감쇠비 α₁ 입력
            "INPUT_TYPE_EXFN": 0,
            "ITEM": [
                make_dof_item(True,  CE=500, P1=1000, C1=200, alpha1=0.5),  # Dx 활성
                make_dof_item(False),   # Dy 비활성
                make_dof_item(False),   # Dz
                make_dof_item(False),   # Rx
                make_dof_item(False),   # Ry
                make_dof_item(False),   # Rz
            ]
        }
    }
}

midas_api("POST", "/db/SDVI", sdvi_data)
```

---

## 17. `/db/SDVE` — Seismic Device – Viscoelastic Damper<a id="db-sdve"></a>

Defines Viscoelastic Damper properties.  
Referenced by `APPLICATION_TYPE_D="VE"` of NLLP.

**Endpoint:** `{base url}/db/SDVE`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Full addition after recheck, 2026-08-25.** The previous version had only the 3 fields `COMMON`/`MATERIAL_TYPE`/`SHEAR_AREA`, but the actual Request Example of the source (article id `35948062417049`) sends 14 more fields below — this could not be seen from the table alone and was confirmed only from the Request Example.

| No. | Description | Key | Type | Required |
|-----|------|----|------|------|
| 1 | Common Data (same structure as SDVI) | `"COMMON"` | Object | Required |
| 2 | Material Type · `"GR100"` / `"GR300"` / `"SR05"` / `"GR400"` / `"CST"` / `"TRC"` | `"MATERIAL_TYPE"` | String | Required |
| 3 | Shear Area | `"SHEAR_AREA"` | Number | Required |
| 4 | Thickness | `"THICKNESS"` | Number | Required |
| 5 | Multiplier | `"MULTIPL"` | Number | Required |
| 6 | Direction (`"Dx"`/`"Dy"`/`"Dz"` etc.) | `"DIR"` | String | Required |
| 7 | Frequency | `"FREQ"` | Number | Required |
| 8 | Stiffness Factor | `"STIFF_FACTOR"` | Number | Required |
| 9 | Damping Factor | `"DAMP_FACTOR"` | Number | Required |
| 10 | Reference Temperature | `"REF_T"` | Number | Required |
| 11 | Limit Deformation | `"LIMIT_DEF"` | Number | Required |
| 12 | Effective Stiffness | `"EFF_STIFF"` | Number | Required |
| 13 | Equivalent Damping | `"EQUI_DAMP"` | Number | Required |
| 14 | Use Mount Stiffness | `"OPT_MOUNT_STIFF"` | Boolean | Required |
| 15 | Mount Stiffness | `"MOUNT_STIFF"` | Number | Required |
| 16 | Use Kinetic Friction | `"OPT_KINETIC_FRIC"` | Boolean | Required |
| 17 | Kinetic Friction | `"KINETIC_FRIC"` | Number | Required |

### Request body example

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "Viscoelastic01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "MATERIAL_TYPE": "GR100",
      "SHEAR_AREA": 0.2,
      "THICKNESS": 0.02,
      "MULTIPL": 1,
      "DIR": "Dx",
      "FREQ": 0,
      "STIFF_FACTOR": 1,
      "DAMP_FACTOR": 1,
      "REF_T": 20,
      "LIMIT_DEF": 0.3,
      "EFF_STIFF": 0,
      "EQUI_DAMP": 0,
      "OPT_MOUNT_STIFF": true,
      "MOUNT_STIFF": 1200,
      "OPT_KINETIC_FRIC": false,
      "KINETIC_FRIC": 0
    }
  }
}
```

### Python Example

```python
# --- SDVE: 점탄성 댐퍼 물성 정의 ---

sdve_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "VE_Damper_GR100",
                "DESC": "Viscoelastic Damper - SUMITOMO GR100",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "GR100-Series",
                "TYPE_NUMBER": "GR100-200"
            },
            "MATERIAL_TYPE": "GR100",   # SUMITOMO GR100 재료
            "SHEAR_AREA": 0.2,          # 전단 면적 (m²)
            "THICKNESS": 0.02,          # 두께 (m)
            "MULTIPL": 1,               # 배수(적층 개수 등)
            "DIR": "Dx",
            "FREQ": 0,
            "STIFF_FACTOR": 1,
            "DAMP_FACTOR": 1,
            "REF_T": 20,                # 기준 온도 (°C)
            "LIMIT_DEF": 0.3,           # 한계 변형
            "EFF_STIFF": 0,
            "EQUI_DAMP": 0,
            "OPT_MOUNT_STIFF": True,
            "MOUNT_STIFF": 1200,
            "OPT_KINETIC_FRIC": False,
            "KINETIC_FRIC": 0
        }
    }
}

midas_api("POST", "/db/SDVE", sdve_data)
```

<!-- om-fields:35948062417049 -->
**Additional fields from the OM source — Seismic Device - Viscoelastic Damper ([35948062417049](https://support.midasuser.com/hc/en-us/articles/35948062417049))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 18. `/db/SDST` — Seismic Device – Steel Damper<a id="db-sdst"></a>

Defines Steel Damper properties.  
Referenced by `APPLICATION_TYPE_D="ST"` of NLLP.

**Endpoint:** `{base url}/db/SDST`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Full correction after recheck, 2026-08-25.** The official Specifications table lists `MATERIAL_TYPE` (SUMITOMO GR100 etc.) and `MULTIPL` fields for this endpoint, but this appears to be **content from the section 17 SDVE (viscoelastic damper) page mixed in by mistake** — `MATERIAL_TYPE` appears in neither the JSON Schema nor the actual Request Example. Instead, `K0`/`P1`/`ALPHA1`/`KB` and per-hysteresis-model sub-objects (`BL2`/`LY2`/`LY3`/`IK2`) are actually used (article id `35948150053529`).

| No. | Description | Key | Type | Required |
|-----|------|----|------|------|
| 1 | Common Data | `"COMMON"` | Object | Required |
| 2 | Direction | `"DIR"` | String | Required |
| 3 | Hysteresis Model · Degrading Bilinear: `"BL2"` / Low Yielding Steel(LY2): `"LY2"` / Low Yielding Steel(LY3): `"LY3"` / Isotropic-Kinematic(IK2): `"IK2"` | `"SDST_HYS_MODEL"` | String | Required |
| 4 | Initial Stiffness (K0) | `"K0"` | Number | Required |
| 5 | Yield Strength (P1) | `"P1"` | Number | Required |
| 6 | Stiffness Factor (α1) | `"ALPHA1"` | Number | Required |
| 7 | Mounting Parts Stiffness (Kb) | `"KB"` | Number | Required |

#### Sub-objects per `SDST_HYS_MODEL`

| Model | Key | Sub-fields |
| --- | --- | --- |
| `"BL2"` | `"BL2"` | `BETA`(Exponent in Unloading Stiffness Calculation) |
| `"LY2"` | `"LY2"` | `ALPHA2`(Stiffness Factor), `THETA`(Strength Factor) |
| `"LY3"` | `"LY3"` | `ALPHA2`, `THETA`, `GAMMA`(Stiffness Ratio) |
| `"IK2"` | `"IK2"` | `GAMMA`(Isotropic Factor) |

### Request body example

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "SteelDamper01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "DIR": "Dx",
      "SDST_HYS_MODEL": "BL2",
      "K0": 1000,
      "P1": 100,
      "ALPHA1": 0.2,
      "KB": 2000,
      "BL2": { "BETA": 0 }
    }
  }
}
```

### Python Example

```python
# --- SDST: 강재 댐퍼 물성 정의 ---

sdst_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "SteelDamper_Dx_300kN",
                "DESC": "Steel Damper 300kN Bilinear",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "SD-300",
                "TYPE_NUMBER": "SD300-B"
            },
            "DIR": "Dx",
            "SDST_HYS_MODEL": "BL2",     # Degrading Bilinear 이력 모델
            "K0": 1000,                  # 초기 강성
            "P1": 100,                   # 항복강도
            "ALPHA1": 0.2,               # 강성 계수
            "KB": 2000,                  # 부착부 강성
            "BL2": {"BETA": 0}           # BL2 모델 전용 파라미터
        }
    }
}

midas_api("POST", "/db/SDST", sdst_data)
```

<!-- om-fields:35948150053529 -->
**Additional fields from the OM source — Seismic Device - Steel Damper ([35948150053529](https://support.midasuser.com/hc/en-us/articles/35948150053529))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 19. `/db/SDHY` — Seismic Device – Hysteretic Isolator (MSS)<a id="db-sdhy"></a>

Defines the properties of a hysteretic seismic isolator (multiple shear spring model, MSS).  
Referenced by `APPLICATION_TYPE_D="HY"` of NLLP.

**Endpoint:** `{base url}/db/SDHY`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Addition after recheck, 2026-08-25.** 7 fields `P1`/`P2`/`ALPHA1`/`ALPHA2`/`BETA`/`Phi`/`LAMBDA` were missing (article id `35948292269977`). The official table also has `MULTIPL` (Multiplier), but it appears in neither the JSON Schema nor the Request Example (judged to be the same source error found repeatedly in the SDST/SDVE tables), so it was not added to the table.

| No. | Description | Key | Type | Required |
|-----|------|----|------|------|
| 1 | Common Data | `"COMMON"` | Object | Required |
| 2 | Hysteresis Model · `"DegradingBiLinear"` etc. | `"SDHY_HYS_MODEL"` | String | Required |
| 3 | Number of Shear Springs (number of MSS shear springs) | `"MSS"` | Integer | Required |
| 4 | K0 Initial Stiffness | `"K0"` | Number | Required |
| 5 | P1 Yield Strength | `"P1"` | Number | Required |
| 6 | P2 Yield Strength | `"P2"` | Number | Required |
| 7 | Alpha1 Stiffness Factor | `"ALPHA1"` | Number | Required |
| 8 | Alpha2 Stiffness Factor | `"ALPHA2"` | Number | Required |
| 9 | Beta(Exponent in Unloading Stiffness Calculation) | `"BETA"` | Number | Required |
| 10 | Phi | `"Phi"` | Number | Required |
| 11 | Lambda | `"LAMBDA"` | Number | Required |

### Request body example

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "HystereticIsolator01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "SDHY_HYS_MODEL": "DegradingBiLinear",
      "MSS": 8,
      "K0": 1000,
      "P1": 100,
      "P2": 0,
      "ALPHA1": 1,
      "ALPHA2": 0,
      "BETA": 0.5,
      "Phi": 0,
      "LAMBDA": 8
    }
  }
}
```

### Python Example

```python
# --- SDHY: 이력형 격리장치 물성 정의 ---

sdhy_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "HI_DegBilinear_500",
                "DESC": "Hysteretic Isolator - Degrading Bilinear",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "HI-500",
                "TYPE_NUMBER": "HI500-A"
            },
            "SDHY_HYS_MODEL": "DegradingBiLinear",
            "MSS": 8,           # 전단 스프링 분할 수
            "K0": 5000.0,       # 초기 강성 (kN/m)
            "P1": 100.0,        # 1차 항복강도
            "P2": 0.0,          # 2차 항복강도
            "ALPHA1": 1.0,
            "ALPHA2": 0.0,
            "BETA": 0.5,
            "Phi": 0.0,
            "LAMBDA": 8.0
        }
    }
}

midas_api("POST", "/db/SDHY", sdhy_data)
```

<!-- om-fields:35948292269977 -->
**Additional fields from the OM source — Seismic Device - Hysteretic Isolator(MSS) ([35948292269977](https://support.midasuser.com/hc/en-us/articles/35948292269977))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 20. `/db/SDIS` — Seismic Device – Isolator (MSS)<a id="db-sdis"></a>

Defines the properties of MSS-based seismic isolators (lead rubber LRB / natural rubber NRB / sliding SB).  
Referenced by `APPLICATION_TYPE_D="IS"` of NLLP.

**Endpoint:** `{base url}/db/SDIS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Full correction after recheck, 2026-08-25.** The previous version (1) wrongly listed the third `SDIS_DEV_TYPE` value as `"SB"` (actually **`"SLD"`**; only the data object key is `"SB"`), (2) wrongly listed LRB's `DX`/`OPT_CONS_NONL`/ `BETA`/`ALPHA`/`SIGMA_V` as sibling fields at the same level (actually **`DX` is a sub-object containing `{OPT_CONS_NONL, BETA, ALPHA, SIGMA_V}`**), (3) omitted `K0` of LRB's `KE`·`K0` (two separate initial stiffness fields with similar names), (4) wrongly listed NRB Data as having only `KH` (actually `AR`/`TR`/`KH`/`DX{...}`, 4+4 fields), and (5) omitted `QD` (Index)·`Pi_VALUE` of SB Data. Fully rewritten by checking against the official JSON Schema + Request Example (article id `35948330042649`).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `DX` type (document `Object`, official table `Integer`) — `type: object` is stated for `SDIS.properties.LRB.DX` in the JSON Schema of official article 35948330042649.
> - `DX` Required (document `Optional`, official table `Required`) — DX is omitted in Assign.1.LRB·Assign.2.LRB·Assign.3.NRB of the English and Korean Isolator(MSS) user-input examples (INPUT_METHOD=0).

| No. | Description | Key | Type | Required |
|-----|------|----|------|------|
| 1 | Common Data | `"COMMON"` | Object | Required |
| 2 | Device Type · `"LRB"` / `"NRB"` / `"SLD"` (data is held in the `"SB"` object) | `"SDIS_DEV_TYPE"` | String | Required |
| 3 | Number of Shear Springs | `"MSS"` | Integer | Required |
| 4 | Adjustment Parameter τk | `"TAU_K"` | Number | Required |
| 5 | Adjustment Parameter τq | `"TAU_Q"` | Number | Required |
| 6 | Vertical Stiffness Kv | `"KV"` | Number | Required |
| 7 | LRB Data (when SDIS_DEV_TYPE="LRB") | `"LRB"` | Object | Required |
| 8 | NRB Data (when SDIS_DEV_TYPE="NRB") | `"NRB"` | Object | Required |
| 9 | SB Data (when SDIS_DEV_TYPE="SLD") | `"SB"` | Object | Required |

**`LRB` object**

| No. | Description | Key | Type | Required |
| --- | --- | --- | --- | --- |
| (1) | Hysteresis Model | `"SDIS_HYS_MODEL"` | String | Required |
| (2) | Initial Stiffness Ke | `"KE"` | Number | Required |
| (3) | Rubber Cross Section Area AR | `"AR"` | Number | Required |
| (4) | Total Thickness of Rubber TR | `"TR"` | Number | Required |
| (5) | Initial Stiffness K0 (separate field from KE) | `"K0"` | Number | Required |
| (6) | 2nd Stiffness K2 | `"K2"` | Number | Required |
| (7) | Characteristic Strength QD | `"QD"` | Number | Required |
| (8) | Vertical Direction Properties | `"DX"` | Object | Optional |
| (8)-i | Use Consider Vertical Direction Nonlinearity (under `DX`) | `"OPT_CONS_NONL"` | Boolean | **Required** |
| (8)-ii | Tensile Stiffness Reduction Factor β (under `DX`) | `"BETA"` | Number | **Required** |
| (8)-iii | Tensile Stiffness Reduction Ratio α (under `DX`) | `"ALPHA"` | Number | **Required** |
| (8)-iv | Tensile Limit Strength (under `DX`) | `"SIGMA_V"` | Number | **Required** |

**`NRB` object**

| No. | Description | Key | Type | Required |
| --- | --- | --- | --- | --- |
| (1) | Rubber Cross Section Area AR | `"AR"` | Number | Required |
| (2) | Total Thickness of Rubber TR | `"TR"` | Number | Required |
| (3) | Horizontal Stiffness KH | `"KH"` | Number | Required |
| (4) | Vertical Direction Properties (`DX`, same structure as LRB) | `"DX"` | Object | Optional |

**`SB` object** (SDIS_DEV_TYPE=`"SLD"`)

| No. | Description | Key | Type | Required |
| --- | --- | --- | --- | --- |
| (1) | Area of Sliding Head AS | `"AS"` | Number | Required |
| (2) | Initial Stiffness K0 | `"K0"` | Number | Required |
| (3) | Index Qd | `"QD"` | Integer | Required |
| (4) | Pi | `"Pi_VALUE"` | Number | Required |
| (5) | Frictional Factor μ0 | `"MU0"` | Number | Required |

### Request body example (LRB / NRB / SLD)

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "LRB_Isolator_01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "LRB-500", "TYPE_NUMBER": "LRB500-A"
      },
      "SDIS_DEV_TYPE": "LRB", "MSS": 8,
      "TAU_K": 1.0, "TAU_Q": 1.0, "KV": 150000,
      "LRB": {
        "SDIS_HYS_MODEL": "BiLinear",
        "KE": 20000, "AR": 0.196, "TR": 0.15, "K0": 20000, "K2": 2000, "QD": 80,
        "DX": { "OPT_CONS_NONL": false, "BETA": 0.1, "ALPHA": 0.5, "SIGMA_V": 3000 }
      }
    },
    "3": {
      "COMMON": {
        "NAME": "NRB_Isolator_01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "SDIS_DEV_TYPE": "NRB", "MSS": 8,
      "TAU_K": 1.0, "KV": 150000,
      "NRB": { "AR": 0.196, "TR": 0.15, "KH": 1200 }
    },
    "4": {
      "COMMON": {
        "NAME": "SlidingBearing_01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "SDIS_DEV_TYPE": "SLD", "MSS": 8,
      "TAU_K": 1.0, "TAU_Q": 1.0, "KV": 150000,
      "SB": { "AS": 0.05, "K0": 100000, "QD": 2, "Pi_VALUE": 0, "MU0": 0.05 }
    }
  }
}
```

### Python Example

```python
# --- SDIS: 지진격리장치 물성 정의 (LRB) ---
# LRB: Lead Rubber Bearing (납고무 받침)
# 납고무 받침은 비선형 시간이력 해석에서 필수적인 격리장치

sdis_lrb_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "LRB_500kN",
                "DESC": "Lead Rubber Bearing 500kN",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "LRB-500",
                "TYPE_NUMBER": "LRB500-Standard"
            },
            "SDIS_DEV_TYPE": "LRB",
            "MSS": 8,               # 전단 스프링 분할 수
            "TAU_K": 1.0,           # 강성 보정 계수
            "TAU_Q": 1.0,           # 항복력 보정 계수
            "KV": 150000.0,         # 수직 강성 (kN/m)
            "LRB": {
                "SDIS_HYS_MODEL": "BiLinear",   # 이력 모델
                "KE": 20000.0,  # 초기 강성 Ke (kN/m)
                "AR": 0.196,    # 고무 단면적 (m²)
                "TR": 0.150,    # 고무 총 두께 (m)
                "K0": 20000.0,  # 초기 강성 K0 (KE와 별개 필드, kN/m)
                "K2": 2000.0,   # 이차 강성 (kN/m)
                "QD": 80.0,     # 특성강도 (kN)
                "DX": {                  # 수직 방향 특성(선택)
                    "OPT_CONS_NONL": False,
                    "BETA": 0.1,
                    "ALPHA": 0.5,
                    "SIGMA_V": 3000.0    # 인장 강도 한계 (kN/m²)
                }
            }
        }
    }
}

midas_api("POST", "/db/SDIS", sdis_lrb_data)
```

<!-- om-fields:35948330042649 -->
**Additional fields from the OM source — Seismic Device - Isolator(MSS) ([35948330042649](https://support.midasuser.com/hc/en-us/articles/35948330042649))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 21. `/db/MCON` — Linear Constraints<a id="db-mcon"></a>

Sets linear dependency constraints between nodes (equal displacement, weighted displacement, etc.).  
The 6 characters of `SLAVE_TYPE` are in the order `[DX,DY,DZ,RX,RY,RZ]`, `1`=constraint active.

**Endpoint:** `{base url}/db/MCON`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

> ⚠️ **Correction after recheck, 2026-08-25.** The fields of `SLAVES[]` differ by `TYPE` — the previous version wrongly showed both types using `COEFF`, but in fact **only `"EX"` uses the `COEFF`+`DOF` combination** (DOF specified per element), while **`"WD"` uses only `WEIGHT"`** (article id `35948507217689`).

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Linear Constraints · Insert the data as an object | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | DOF of Constraint Node · 6th decimal place: DX · 5th decimal place: DY · 4th decimal place: DZ · 3rd decimal place: RX · 2nd decimal place: RY · 1st decimal place: RZ | `"SLAVE_TYPE"` | String | — | **Required** |
| (4) | Constraint Type · `"EX"`=Explicit, `"WD"`=Weighted Displacement | `"TYPE"` | String | — | Required |
| (5) | Independent Nodes | `"SLAVES"` | Array[Object] | — | Required |

**`SLAVES[]` when `TYPE="EX"` (Explicit)**

| No. | Description | Key | Type | Required |
| --- | --- | --- | --- | --- |
| i | Node ID | `"NODE_KEY"` | Integer | Required |
| ii | Coefficient | `"COEFF"` | Number | Required |
| iii | Degree of Freedom · DX:0/DY:1/DZ:2/RX:3/RY:4/RZ:5 | `"DOF"` | Integer | Required |

**`SLAVES[]` when `TYPE="WD"` (Weighted Displacement)**

| No. | Description | Key | Type | Required |
| --- | --- | --- | --- | --- |
| i | Node ID | `"NODE_KEY"` | Integer | Required |
| ii | Weight | `"WEIGHT"` | Number | Required |

### Request body example

```json
{
  "Assign": {
    "21": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service", "SLAVE_TYPE": "100000",
        "TYPE": "EX",
        "SLAVES": [
          { "NODE_KEY": 22, "COEFF": 0.5, "DOF": 0 },
          { "NODE_KEY": 23, "COEFF": 0.5, "DOF": 1 }
        ]
      }]
    }
  }
}
```

### Python Example

```python
# --- MCON: 선형 구속조건 (층 다이어프램 구속 대안) ---
# EX 타입: NODE_KEY+COEFF+DOF 조합으로 등변위/가중 구속 (DOF는 원소별 개별 지정)
# WD 타입: NODE_KEY+WEIGHT만 사용 (경사 지붕, 비정형 구조 등)

mcon_data = {
    "Assign": {
        # 절점 5, 10의 DX 변위를 동일하게 구속
        "1": {
            "ITEMS": [{
                "ID": 1,
                "GROUP_NAME": "Diaphragm_Constraint",
                "SLAVE_TYPE": "100000",   # DX만 활성
                "TYPE": "EX",
                "SLAVES": [
                    {"NODE_KEY": 5,  "COEFF":  1.0, "DOF": 0},
                    {"NODE_KEY": 10, "COEFF": -1.0, "DOF": 0}
                ]
            }]
        },
        # 가중 변위 구속 (WD): D_node5 = 0.5 * D_node10 + 0.5 * D_node15
        "2": {
            "ITEMS": [{
                "ID": 2,
                "GROUP_NAME": "Weighted_Constraint",
                "SLAVE_TYPE": "110001",   # DX, DY, RZ
                "TYPE": "WD",
                "SLAVES": [
                    {"NODE_KEY": 10, "WEIGHT": 0.5},
                    {"NODE_KEY": 15, "WEIGHT": 0.5}
                ]
            }]
        }
    }
}

midas_api("POST", "/db/MCON", mcon_data)
```

---

## 22. `/db/PZEF` — Panel Zone Effects<a id="db-pzef"></a>

Sets the Panel Zone deformation effect at beam-column joints.

**Endpoint:** `{base url}/db/PZEF`  
**Methods:** `POST` · `GET` · `PUT`  
*(DELETE not supported)*

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Calculation Option · Auto Calculate Panel Zone Offset Distances: true · Do not Calculate: false | `"OPT_OFFSET"` | Boolean | — | **Required** |
| 2 | Offset Factor | `"OFFS_FACTOR"` | Number | — | Required |
| 3 | Output Position · Panel Zone: 1 · Offset Position: 2 | `"OUTPUT_POSITION"` | Integer | — | **Required** |

### Request body example

```json
{
  "Assign": {
    "1": {
      "OPT_OFFSET": true,
      "OFFS_FACTOR": 1.0,
      "OUTPUT_POSITION": 1
    }
  }
}
```

### Python Example

```python
# --- PZEF: 패널 존 효과 설정 ---
# 보-기둥 접합부에서 강체 오프셋 자동 계산 사용

pzef_data = {
    "Assign": {
        "1": {
            "OPT_OFFSET": True,     # 자동 계산 사용
            "OFFS_FACTOR": 1.0,     # 오프셋 계수 (1.0 = 전체 적용)
            "OUTPUT_POSITION": 1    # 결과 출력 위치
        }
    }
}

# 패널 존 효과 설정 (프로젝트 전역 설정)
midas_api("POST", "/db/PZEF", pzef_data)

# 현재 설정 조회
current_pzef = midas_api("GET", "/db/PZEF")

# 설정 수정
pzef_data["Assign"]["1"]["OFFS_FACTOR"] = 0.8
midas_api("PUT", "/db/PZEF", pzef_data)
```

---

## 23. `/db/CLDR` — Define Constraints Label Direction<a id="db-cldr"></a>

Specifies the display direction of constraint labels per node.

**Endpoint:** `{base url}/db/CLDR`  
**Methods:** `POST` · `GET` · `PUT`  
*(DELETE not supported)*

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Constraint Label Direction · Local x (+): 0 · Local x (-): 1 · Local y (+): 2 · Local y (-): 3 · Local z (+): 4 · Local z (-): 5 | `"DIR"` | Integer | — | **Required** |

**DIR values:**

| Value | Direction |
|----|------|
| 0 | Local x (+) |
| 1 | Local x (–) |
| 2 | Local y (+) |
| 3 | Local y (–) |
| 4 | Local z (+) |
| 5 | Local z (–) |

### Request body example

```json
{
  "Assign": {
    "53": { "DIR": 0 },
    "55": { "DIR": 1 },
    "57": { "DIR": 2 },
    "59": { "DIR": 3 },
    "61": { "DIR": 4 },
    "63": { "DIR": 5 }
  }
}
```

### Python Example

```python
# --- CLDR: 구속 레이블 방향 설정 ---
# 키: 절점 ID, 값: DIR(0~5)

cldr_data = {
    "Assign": {
        "10": {"DIR": 4},   # Local z (+) 방향으로 레이블 표시
        "11": {"DIR": 4},
        "12": {"DIR": 4},
        "20": {"DIR": 0},   # Local x (+) 방향
    }
}

midas_api("POST", "/db/CLDR", cldr_data)
```

---

## 24. `/db/DRLS` — Diaphragm Disconnect<a id="db-drls"></a>

Excludes (disconnects) specific nodes from the diaphragm.  
The `Assign` key is the **node ID**, and the value is an empty object `{}`.

**Endpoint:** `{base url}/db/DRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### Request parameters

| No. | Description | Key | Type | Default | Required |
|-----|------|----|------|--------|------|
| 1 | Assign Object · Defines unit assignment by index. · Keys: Node Number · Value: Dummy Integer Value | `"Assign"` | Object | `{}` | **Required** |

### Request body example

```json
{
  "Assign": {
    "1": {},
    "2": {},
    "5": {}
  }
}
```

### Python Example

```python
# --- DRLS: 다이어프램 해제 ---
# 다이어프램에서 분리할 절점 ID를 키로 지정
# 예: 수직 부재, 코어벽 연결 절점 등을 다이어프램에서 제외

drls_data = {
    "Assign": {
        "5": {},    # 절점 5를 다이어프램에서 해제
        "12": {},   # 절점 12 해제
        "18": {},   # 절점 18 해제
    }
}

# 다이어프램 해제 절점 등록
midas_api("POST", "/db/DRLS", drls_data)

# 현재 해제 목록 조회
current_drls = midas_api("GET", "/db/DRLS")

# 특정 절점(ID=5) 해제 취소
midas_api("DELETE", "/db/DRLS", {"Assign": {"5": {}}})
```

<!-- om-fields:51740138178969 -->
**Additional fields from the OM source — Diaphragm Disconnect ([51740138178969](https://support.midasuser.com/hc/en-us/articles/51740138178969))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys only in the Schema or request examples (may include typos in the source): `DUMMY`

<!-- /om-fields -->


---

## Full Boundary setup example (workflow)<a id="workflow-example"></a>

Below is a practical example of entering Boundary data in order for a typical RC building model.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "your-mapi-key-here"

def midas_api(method, endpoint, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    r = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{r.status_code}] {method.upper()} {endpoint}")
    return r.json() if r.text else {}

# ── STEP 1: 지지조건 입력 ──────────────────────────────────────
# 1층 기둥 하단 절점(1~4) 완전 고정
cons_data = {
    "Assign": {
        str(n): {
            "ITEMS": [{"ID": n, "GROUP_NAME": "Foundation", "CONSTRAINT": "1111111"}]
        }
        for n in range(1, 5)
    }
}
midas_api("POST", "/db/CONS", cons_data)

# ── STEP 2: 힘-변위 함수 정의 (비선형 링크용) ────────────────────
mlfc_data = {
    "Assign": {
        "1": {
            "NAME": "Isolator_FD",
            "TYPE": "FORCE", "SYMM": True, "FUNC_ID": 0,
            "ITEMS": [
                {"X": 0.00, "Y":    0},
                {"X": 0.05, "Y":  300},
                {"X": 0.15, "Y":  500},
                {"X": 0.30, "Y":  600}
            ]
        }
    }
}
midas_api("POST", "/db/MLFC", mlfc_data)

# ── STEP 3: 강체 링크 (층 다이어프램) ────────────────────────────
rigd_data = {
    "Assign": {
        "100": {
            "ITEMS": [{
                "ID": 100,
                "GROUP_NAME": "Floor_Diaphragm",
                "DOF": 110001,           # DX, DY, RZ 구속
                "S_NODE": list(range(5, 25))  # 5∼24 슬레이브 절점
            }]
        }
    }
}
midas_api("POST", "/db/RIGD", rigd_data)

# ── STEP 4: 보 단부 해제 (핀 접합 보) ────────────────────────────
frls_data = {
    "Assign": {
        str(eid): {
            "ITEMS": [{
                "ID": eid,
                "GROUP_NAME": "Pin_Beams",
                "bVALUE": False,
                "FLAG_I": "0000110",   # My, Mz 해제
                "VALUE_I": [0]*7,
                "FLAG_J": "0000110",
                "VALUE_J": [0]*7
            }]
        }
        for eid in [101, 102, 103, 104]
    }
}
midas_api("POST", "/db/FRLS", frls_data)

# ── STEP 5: 패널 존 효과 ──────────────────────────────────────
midas_api("POST", "/db/PZEF", {
    "Assign": {"1": {"OPT_OFFSET": True, "OFFS_FACTOR": 1.0, "OUTPUT_POSITION": 1}}
})

print("Boundary 설정 완료")
```
