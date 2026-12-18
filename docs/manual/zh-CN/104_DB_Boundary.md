# 104. DB – Boundary（边界条件）

> **非官方参考译文**，原文为 [104_DB_Boundary.md](../104_DB_Boundary.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **认证：** 所有请求都必须带有 `MAPI-Key: <your-key>` 请求头  
> **出处：** [MIDAS API Online Manual – Boundary](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## 目录<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [`/db/CONS`](#db-cons) | Constraint Support（节点支承条件） |
| 2 | [`/db/NSPR`](#db-nspr) | Point Spring（点弹簧） |
| 3 | [`/db/GSTP`](#db-gstp) | Define General Spring Type（定义一般弹簧类型） |
| 4 | [`/db/GSPR`](#db-gspr) | Assign General Spring Supports（分配一般弹簧支承） |
| 5 | [`/db/SSPS`](#db-ssps) | Surface Spring（面弹簧） |
| 6 | [`/db/ELNK`](#db-elnk) | 弹性连接 |
| 7 | [`/db/RIGD`](#db-rigd) | 刚性连接 |
| 8 | [`/db/NLLP`](#db-nllp) | General Link Properties（一般连接特性） |
| 9 | [`/db/NLNK`](#db-nlnk) | General Link（一般连接） |
| 10 | [`/db/NLNK-M1`](#db-nlnk-m1) | General Link – Hyper-S（一般连接 – Hyper-S） |
| 11 | [`/db/CGLP`](#db-cglp) | 更改一般连接特性 |
| 12 | [`/db/FRLS`](#db-frls) | Beam End Release（梁端部释放） |
| 13 | [`/db/OFFS`](#db-offs) | Beam End Offsets（梁端部偏心） |
| 14 | [`/db/PRLS`](#db-prls) | Plate End Release（板端部释放） |
| 15 | [`/db/MLFC`](#db-mlfc) | Force-Deformation Function（力-变形函数） |
| 16 | [`/db/SDVI`](#db-sdvi) | Seismic Device – Viscous/Oil Damper（抗震装置 – 黏滞/油阻尼器） |
| 17 | [`/db/SDVE`](#db-sdve) | Seismic Device – Viscoelastic Damper（抗震装置 – 黏弹性阻尼器） |
| 18 | [`/db/SDST`](#db-sdst) | Seismic Device – Steel Damper（抗震装置 – 钢阻尼器） |
| 19 | [`/db/SDHY`](#db-sdhy) | Seismic Device – Hysteretic Isolator (MSS)（抗震装置 – 滞回型隔震支座 (MSS)） |
| 20 | [`/db/SDIS`](#db-sdis) | Seismic Device – Isolator (MSS)（抗震装置 – 隔震支座 (MSS)） |
| 21 | [`/db/MCON`](#db-mcon) | Linear Constraints（线性约束） |
| 22 | [`/db/PZEF`](#db-pzef) | Panel Zone Effects（节点域效应） |
| 23 | [`/db/CLDR`](#db-cldr) | Define Constraints Label Direction（定义约束标签方向） |
| 24 | [`/db/DRLS`](#db-drls) | Diaphragm Disconnect（解除刚性楼板） |

---

## 通用 Python 辅助函数<a id="python-helpers"></a>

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

## 1. `/db/CONS` — Constraint Support（节点支承条件）<a id="db-cons"></a>

为节点分配支承条件（固定、铰接、滚动等）。  
`CONSTRAINT` 字符串的 7 位按 `[DX, DY, DZ, RX, RY, RZ, RW]` 顺序排列，`1` 表示约束，`0` 表示自由。  
RW 为翘曲扭转自由度。

**Endpoint:** `{base url}/db/CONS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Constraint Supports · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Constraint · [DX, DY, DZ, RX, RY, RZ, RW] / 约束: 1 / 非约束: 0 / RW: 翘曲扭转 | `"CONSTRAINT"` | String | — | **Required** |

### 请求体示例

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

### Python 示例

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

## 2. `/db/NSPR` — Point Spring（点弹簧）<a id="db-nspr"></a>

为节点分配点弹簧。支持 Linear / Compression-Only / Tension-Only / Multi-Linear 四种类型。

**Endpoint:** `{base url}/db/NSPR`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后全面更正。** 旧版本把 COMP/TENS/MULTI 三种类型合并，错误地记为 `DIR`（1~4）、`DV` 以及并不存在的 `"SK"` 字段（文章 id `35945908301081`）。实际上 **COMP/TENS 使用 `STIFF`（单一刚度值）**，**MULTI 使用 `FUNCTION`（MLFC 函数 ID）**；`DIR` 是 0~6（含 Vector）的 enum，`DV` 是仅在 `DIR=6`（Vector）时使用的方向向量。LINEAR 类型的 `Cr`（阻尼系数数组）也曾被遗漏。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `DV` 类型（文档 `Array[Number,3]`，官方表格 `Array [Number,3)`）— 官方 Value 类型的拼写和括号不一致。依据同一篇文章的 Schema 和请求示例采用现有写法。
> - `DK` 类型（文档 `Array[Number,3]`，官方表格 `Array [Number,3)`）— 官方 Value 类型的拼写和括号不一致。依据同一篇文章的 Schema 和请求示例采用现有写法。

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Point Spring · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | Spring Type · Linear: "LINEAR" · Compression-Only: "COMP" · Tension-Only: "TENS" · Multi-Linear: "MULTI" | `"TYPE"` | String | — | **Required** |
| (3) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Create Function Type · by Point Spring Function: 0 · by Surface Spring Function: 1 | `"FormType"` | Integer | 0 | Optional |

#### 仅限 LINEAR

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | 弹簧刚度 `[SDx, SDy, SDz, SRx, SRy, SRz]` | `"SDR"` | Array[Number,6] | — | Required |
| (6) | 固定选项 `[SDx, SDy, SDz, SRx, SRy, SRz]` | `"F_S"` | Array[Boolean,6] | false | Optional |
| (7) | [Linear 类型] 阻尼常数 | `"DAMPING"` | Boolean | false | Optional |
| (8) | 阻尼 `[Cx, Cy, Cz, CRx, CRy, CRz]` | `"Cr"` | Array[Number,6] | 0 | Optional |

#### 仅限 COMP(Compression-Only) / TENS(Tension-Only)

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | 刚度 | `"STIFF"` | Number | — | Required |
| (6) | 方向 · Dx(+):0 / Dx(–):1 / Dy(+):2 / Dy(–):3 / Dz(+):4 / Dz(–):5 / Vector:6 | `"DIR"` | Integer | — | Required |
| (7) | 法向量 · 当 "DIR" 为 6 时 | `"DV"` | Array[Number,3] | 0 | Optional |

#### 仅限 MULTI(Multi-Linear)

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | [Multi-Linear 类型] 已定义的力-变形函数 ID 编号 | `"FUNCTION"` | Integer | — | Required |
| (6) | 方向 · Dx(+):0 / Dx(–):1 / Dy(+):2 / Dy(–):3 / Dz(+):4 / Dz(–):5 / Vector:6 | `"DIR"` | Integer | — | Required |
| (7) | 法向量 · 当 "DIR" 为 6 时 | `"DV"` | Array[Number,3] | 0 | Optional |

#### 仅限 By Surface Spring Function（`FormType`=1 时统一追加）

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (9) | 框架宽度 | `"EFFAREA"` | Number | 0 | Optional |
| (10) | 地基反力系数 `[Kx, Ky, Kz]` | `"DK"` | Array[Number,3] | 0 | Optional |

### 请求体示例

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

### Python 示例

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

## 3. `/db/GSTP` — Define General Spring Type（定义一般弹簧类型）<a id="db-gstp"></a>

定义由用户自定义完整 6×6 刚度、质量、阻尼矩阵的一般弹簧类型。  
`SPRING`、`MASS`、`DAMPING` 数组由**上三角矩阵**的 21 个项组成。

**Endpoint:** `{base url}/db/GSTP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后更正。** 21 项数组的索引与矩阵位置的对应关系，实际上是“先排 6 个对角项，再按行顺序排列非对角项”（文章 id `35946004118169`，脚注 ¹⁾）。这与旧版本所写的标准上三角（K11,K12,K13,...,K22,K23,...）顺序不同，若按旧顺序填充数组，数值会落到完全不同的弹簧位置——该更正对实务影响很大，因此下方表格与示例已按原文整体替换。

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 一般弹簧名称 | `"NAME"` | String | — | Required |
| 2 | 刚度矩阵选项 · True | `"OPT_STIFFNESS"` | Boolean | false | Optional |
| 3 | 刚度矩阵 ¹⁾ | `"SPRING"` | Array[Number,21] | 0 | Optional |
| 4 | 质量矩阵选项 | `"OPT_MASS"` | Boolean | false | Optional |
| 5 | 质量矩阵¹⁾ | `"MASS"` | Array[Number,21] | 0 | Optional |
| 6 | 阻尼矩阵选项 | `"OPT_DAMPING"` | Boolean | false | Optional |
| 7 | 阻尼矩阵¹⁾ | `"DAMPING"` | Array[Number,21] | 0 | Optional |

> **注意：** 只有当选项标志为 `true` 时，`SPRING`/`MASS`/`DAMPING` 数组才有效。

#### ¹⁾ 21 项数组索引 ↔ 矩阵位置 (Row, Column) 对应关系（以 1 为起点）

| 索引（以 0 为起点） | 位置 | 索引 | 位置 | 索引 | 位置 |
| --- | --- | --- | --- | --- | --- |
| 0 | (1,1) | 7 | (1,3) | 14 | (2,6) |
| 1 | (2,2) | 8 | (1,4) | 15 | (3,4) |
| 2 | (3,3) | 9 | (1,5) | 16 | (3,5) |
| 3 | (4,4) | 10 | (1,6) | 17 | (3,6) |
| 4 | (5,5) | 11 | (2,3) | 18 | (4,5) |
| 5 | (6,6) | 12 | (2,4) | 19 | (4,6) |
| 6 | (1,2) | 13 | (2,5) | 20 | (5,6) |

先排对角项 (1,1)~(6,6) 共 6 个，之后从 (1,2) 开始按行顺序排列非对角项。

### 请求体示例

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

> 上述示例与原文相同，数值本身只是表示其在数组中位置的占位符（placeholder），原文示例中没有 `OPT_STIFFNESS`/`OPT_MASS`/`OPT_DAMPING` 选项标志——实际使用时，需要同时将所用矩阵对应的选项设为 `true` 后发送。

### Python 示例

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

## 4. `/db/GSPR` — Assign General Spring Supports（分配一般弹簧支承）<a id="db-gspr"></a>

将 GSTP 中定义的一般弹簧类型分配给节点。

**Endpoint:** `{base url}/db/GSPR`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | General Spring · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 已定义的一般弹簧名称 | `"TYPE_NAME"` | String | — | **Required** |

### 请求体示例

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

### Python 示例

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

## 5. `/db/SSPS` — Surface Spring（面弹簧）<a id="db-ssps"></a>

在单元（框架、板、实体）的面或边上分配基于地基反力系数的弹簧。

**Endpoint:** `{base url}/db/SSPS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Surface Spring · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Element Type · Frame: "FRAME" · Planar(Face): "PLANAR(FACE)" · Planar(Edge): "PLANAR(EDGE)" · Solid(Face): "SOLID" | `"ELEM_TYPE"` | String | — | **Required** |
| (4) | Frame (局部轴) · 局部 x: 2 · 局部 y: 0 · 局部 z: 1 Planar & Solid (Edge Face) · Edge#1: 0 · Edge#2: 1 · Edge#3: 2 · Edge#4: 3 | `"EDGE_FACE"` | Integer | 0 | Optional |
| (5) | Spring Type · Linear: 0 · Comp. -only: 1 · Tens. -only: 2 | `"SPRING_TYPE"` | Integer | 0 | Optional |
| (6) | 地基反力系数 (Ks) | `"MODULUS"` | Number | — | **Required** |
| (7) | 宽度 · 仅适用于 Frame 类型 | `"WIDTH"` | Number | — | **Required** |

### 请求体示例 (FRAME / PLANAR / SOLID)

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

### Python 示例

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

## 6. `/db/ELNK` — Elastic Link（弹性连接）<a id="db-elnk"></a>

在两个节点之间分配弹性连接。连接类型通过 `LINK` 键区分，支持 7 种。

**Endpoint:** `{base url}/db/ELNK`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 通用参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 已分配的节点号 · [i 节点, j 节点] | `"NODE"` | Array[Integer,2] | — | **Required** |
| 2 | 边界组名称 | `"BNGR_NAME"` | String | Blank | Optional |
| 3 | Beta 角 | `"ANGLE"` | Number | 0 | Optional |
| 4 | 连接类型 | `"LINK"` | String | — | Required |

### 按 LINK 类型的追加参数

> ⚠️ 原文 Specifications 表格将 `"LINK"` 值写为 `"MULTI LINEAR"`、`"RAIL INTERACT"`（含空格），但 JSON Schema 和 Request Example 均使用不含空格的 `"MULTILINEAR"`、`"RAILINTERACT"`（示例优先于表格）。下方为正确写法，请勿改回（文章 id `35946439146649`，2026-08-25 确认）。

| LINK 值 | 说明 | 追加键 |
|---------|------|---------|
| `"GEN"` | General（6 自由度弹簧） | `SDR[6]`, `R_S[6]`, `bSHEAR`, `DR[2]` |
| `"RIGID"` | 刚性连接 | （无） |
| `"SADDLE"` | 鞍座（桥梁支座专用） | （无） |
| `"TENS"` | Tension-Only | `SDR[6]`（仅 Dx 有效） |
| `"COMP"` | Compression-Only | `SDR[6]`（仅 Dx 有效） |
| `"MULTILINEAR"` | Multi-Linear | `DIR`(0=Dx/1=Dy/2=Dz/3=Rx/4=Ry/5=Rz)、`MLFC`(函数 ID)、`bSHEAR`、`DRENDI` |
| `"RAILINTERACT"` | Rail Track Interaction（轨道相互作用） | `DIR`(**仅 1=Dy/2=Dz 有效** — 与 Multi-Linear 的 enum 范围不同)、`RLFC`(函数 ID)、`bSHEAR`、`DRENDI` |

`SDR` / `R_S` 数组顺序：`[SDx, SDy, SDz, SRx, SRy, SRz]`  
`DIR` 值：0=Dx, 1=Dy, 2=Dz, 3=Rx, 4=Ry, 5=Rz

### 请求体示例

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

### Python 示例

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

## 7. `/db/RIGD` — Rigid Link（刚性连接）<a id="db-rigd"></a>

在主节点与多个从节点之间分配刚性连接。  
`DOF` 整数的每一位中，`1` 表示刚性，`0` 表示自由，位的顺序为 DX↔第 6 位、DY↔第 5 位、DZ↔第 4 位、RX↔第 3 位、RY↔第 2 位、RZ↔第 1 位。

**Endpoint:** `{base url}/db/RIGD`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Rigid Link · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Degree of Freedom · 刚性: 1, 自由: 0 / 第 6 位: DX / 第 5 位: DY / 第 4 位: DZ / 第 3 位: RX / 第 2 位: RY / 第 1 位: RZ | `"DOF"` | Integer | — | **Required** |
| (4) | 从节点 ID 编号 | `"S_NODE"` | Array[Integer] | — | **Required** |

**DOF 示例：**  
`110001` → 约束 DX(=1)、DY(=1)、DZ(=0)、RX(=0)、RY(=0)、RZ(=1)

### 请求体示例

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

### Python 示例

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

## 8. `/db/NLLP` — General Link Properties（一般连接特性）<a id="db-nllp"></a>

定义一般连接 (General Link) 所使用的非线性特性。通过 `APPLICATION_TYPE` + `APPLICATION_TYPE_D` 的组合指定装置类型。

**Endpoint:** `{base url}/db/NLLP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### APPLICATION_TYPE 组合表

| APPLICATION_TYPE | APPLICATION_TYPE_D | 说明 |
|------------------|--------------------|------|
| `"ELEMENT"` | `"SPG"` | Spring（弹簧） |
| `"ELEMENT"` | `"DSP"` | Linear Dashpot |
| `"ELEMENT"` | `"SLD"` | Spring & Linear Dashpot |
| `"ELEMENT2"` | `"VI"` | Viscous/Oil Damper → 引用内部 SDVI |
| `"ELEMENT2"` | `"VE"` | Viscoelastic Damper → 引用内部 SDVE |
| `"ELEMENT2"` | `"ST"` | Steel Damper → 引用内部 SDST |
| `"ELEMENT2"` | `"HY"` | Hysteretic Isolator → 引用内部 SDHY |
| `"ELEMENT2"` | `"IS"` | Isolator (MSS) → 引用内部 SDIS |
| `"FORCE"` | `"VD"` | Force-Type Viscoelastic Damper |
| `"FORCE"` | `"GAP"` | 间隙 |
| `"FORCE"` | `"HOOK"` | Hook |
| `"FORCE"` | `"HS"` | Hysteretic System |
| `"FORCE"` | `"LRBI"` | Lead Rubber Bearing Isolator |
| `"FORCE"` | `"FPSI"` | Friction Pendulum System Isolator |
| `"FORCE"` | `"TFPSI"` | Triple Friction Pendulum System Isolator |

### 请求参数（通用）

> ⚠️ **2026-08-25 复核后补充：** 通用字段之后遗漏了 `DIST_RATIO_DY`/`DIST_RATIO_DZ`/ `COUPLED_INPUT_METHOD` 3 项（文章 id `35946764618905`）。该原文篇幅庞大（6000 多行），`APPLICATION_TYPE`/`APPLICATION_TYPE_D` 的 14 种组合各自有单独的参数集（各装置的详细物性），因此仅以上方“APPLICATION_TYPE 组合表”的概要程度来处理，不逐一记录各组合的详细字段（除 SDVI/SDVE/SDST/SDHY/SDIS 引用的内容之外，FORCE 系列的 GAP/HOOK/HS/LRBI/FPSI/TFPSI 等也不全部记录）（与 SECT/TDMT 的原则相同）。

| No. | 说明 | 键 | 类型 | 必填 |
|-----|------|----|------|------|
| 1 | 一般连接特性名称 | `"PROPERTY_NAME"` | String | - |
| 2 | 说明 | `"DESC"` | String | - |
| 3 | 应用类型 | `"APPLICATION_TYPE"` | String | - |
| 4 | 特性/装置类型 | `"APPLICATION_TYPE_D"` | String | - |
| 5 | 自重 (总计) | `"TOTAL_WEIGHT"` | Number | - |
| 6 | 集中重量比 | `"L_WEIGHT_RATIO"` | Number | - |
| 7 | 使用质量选项 | `"OPT_USE_MASS"` | Boolean | - |
| 8 | 质量 (总计) | `"TOTAL_MASS"` | Number | - |
| 9 | 集中质量比 | `"L_MASS_RATIO"` | Number | - |
| 10 | 剪切弹簧位置选项 | `"OPT_SHEAR_SPR_LOC"` | Boolean | - |
| 11 | 距 I 端的距离比 (Dy) | `"DIST_RATIO_DY"` | Number | - |
| 12 | 距 I 端的距离比 (Dz) | `"DIST_RATIO_DZ"` | Number | - |
| 13 | 耦合输入方式 | `"COUPLED_INPUT_METHOD"` | Integer | - |

### 请求体示例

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

### Python 示例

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
**OM 原文补充字段 — General Link Properties ([35946764618905](https://support.midasuser.com/hc/en-us/articles/35946764618905))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AREA_PRESSURE`, `COEFF_UREF_ITEMS`, `DFPSI`, `FRIC_COEFF_FAST_ITEMS`, `FRIC_COEFF_SLOW_ITEMS`, `HEIGHT_IN`, `HEIGHT_OUT`, `INDEX`, `OPT_SYM_OUT`, `PARAM_COEFF_AP_ITEMS`, `PARAM_COEFF_HP_ITEMS`, `RADIUS_ITEMS`, `RADIUS_OF_SLIDING_SURFACE_ITEMS`, `RATE_PARAMETER_ITEMS`, `RATIO_COEFF_UP_ITEMS`, `RATIO_COEFF_UV_ITEMS`, `REF_AXIAL_PRESSURE`, `STIFFNESS_ITEMS`, `STOP_DISTANCE_ITEMS`

<!-- /om-fields -->


---

## 9. `/db/NLNK` — General Link（一般连接）<a id="db-nlnk"></a>

将 NLLP 中定义的一般连接特性分配到两个节点之间。根据坐标系（单元坐标系/整体坐标系）的不同，有三种方向指定方式。

**Endpoint:** `{base url}/db/NLNK`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 节点 1 ID 编号 | `"NODE1"` | Integer | — | **Required** |
| 2 | 节点 2 ID 编号 | `"NODE2"` | Integer | — | **Required** |
| 3 | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| 4 | 一般连接特性名称 | `"PROP_NAME"` | String | — | Required |
| 5 | 非弹性铰特性名称 | `"IEHP_NAME"` | String | Blank | Optional |
| 6 | Reference Coordinate System · Element: 0 · Global: 1 | `"REF_SYSTEM"` | Integer | — | **Required** |
| — | **REF_SYSTEM=0（单元坐标系）** | | | | |
| 7 | [Element] Beta 角 | `"BETA_ANGLE"` | Number | 0 | Optional |
| — | **REF_SYSTEM=1（整体坐标系）– Angle 方式** | | | | |
| 7 | Input Method · 0=Angle | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | [Global - Angle] 角度 · 以对象形式输入数据 | `"ANGLE_VALUES"` | Array[Object] | — | **Required** |
| — | **REF_SYSTEM=1（整体坐标系）– 3Points 方式** | | | | |
| 7 | Input Method · 1=3 Points | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | 点值 `[P0[3], P1[3], P2[3]]` | `"POINT_VALUES"` | Array[Object,3] | — | Required |
| — | **REF_SYSTEM=1（整体坐标系）– Vector 方式** | | | | |
| 7 | Input Method · 2=Vector | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | 向量点 `[V1[3], V2[3]]` | `"VECTOR_VALUES"` | Array[Object,2] | — | Required |

### 请求体示例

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

### Python 示例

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

## 10. `/db/NLNK-M1` — General Link (Hyper-S)（一般连接 (Hyper-S)）<a id="db-nlnk-m1"></a>

用于 Hyper-S 求解器的一般连接分配端点。

> ⚠️ **2026-08-25 复核后全面补充。** 旧版本写着“官方网站没有 JSON Schema 示例”，仅保留了只有 3 个字段的占位内容，但实际上文章 id `56511465190937`（928 行）中有完整的规格——这是本次定期检查重新比对时发现的。其结构与第 9 节 `/db/NLNK` 几乎相同（连坐标系和输入方式的分支也相同），只是缺少 `IEHP_NAME`（非线性铰特性）。

**Endpoint:** `{base url}/db/NLNK-M1`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 一般连接特性名称 | `"PROP_NAME"` | String | — | Required |
| 2 | 节点号 1 | `"NODE1"` | Integer | — | **Required** |
| 3 | 节点 2 ID | `"NODE2"` | Integer | — | Required |
| 4 | Reference Coordinate System · Element: 0 · Global: 1 | `"REF_SYSTEM"` | integer (enum) | — | **Required** |
| 5 (REF_SYSTEM=0) | Beta 角 | `"BETA_ANGLE"` | Number | 0 | Required |
| 6 (REF_SYSTEM=1) | [当 REF_SYSTEM = 1 时] Input Method · Angle: 0 · 3 Points: 1 · Vector: 2 | `"INPUT_METHOD"` | integer (enum) | — | **Required** |
| 7 (INPUT_METHOD=0) | [当 INPUT_METHOD = 0 时] 角度值 | `"ANGLE_VALUES"` | Array[Object] | — | **Required** |
| 8 (INPUT_METHOD=1) | [当 INPUT_METHOD = 1 时] 点值 | `"POINT_VALUES"` | Array[Object] | — | **Required** |
| 9 (INPUT_METHOD=2) | [当 INPUT_METHOD = 2 时] 向量值 | `"VECTOR_VALUES"` | Array[Object] | — | **Required** |
| 10 | 边界组名称 | `"GROUP_NAME"` | String | — | Optional |

> ⚠️ 官方 Specifications 表格把 `NODE2` 的说明写成与第一个节点行相同的 `Node Number 1`。因其是第二个节点，故保留了原有说明。

每个 `ANGLE_VALUES`/`POINT_VALUES`/`VECTOR_VALUES` 数组元素均为 `{"VALUE": [x, y, z]}` 形式的 object（与 NLNK 相同）。

### 请求体示例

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

### Python 示例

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

## 11. `/db/CGLP` — Change General Link Property（更改一般连接特性）<a id="db-cglp"></a>

将指定一般连接单元的特性更改为其他 NLLP 特性。

**Endpoint:** `{base url}/db/CGLP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 一般连接 ID 编号 | `"GLINK_KEY"` | Integer | — | Required |
| 2 | 更改后的特性名称 | `"CHANGE_PROPERTY_NAME"` | String | — | **Required** |
| 3 | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |

### 请求体示例

```json
{
  "Assign": {
    "1": { "GLINK_KEY": 1, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "Stage2" },
    "2": { "GLINK_KEY": 2, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "Stage2" }
  }
}
```

### Python 示例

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

## 12. `/db/FRLS` — Beam End Release（梁端部释放）<a id="db-frls"></a>

> ⚠️ 对照官方表格及英文、韩文原文后，保留以下写法。
> - `VALUE_I` 类型（文档 `Array[Number,7]`，官方表格 `Number`）— 官方文章 35947184258585 的请求示例「Beam End Release」中，`Assign.9.ITEMS.VALUE_I` 使用 `[0.1,0.2,0.3,0.4,0.5,0.6,0.7]`（array）。
> - `VALUE_J` 类型（文档 `Array[Number,7]`，官方表格 `Number`）— 官方文章 35947184258585 的请求示例「Beam End Release」中，`Assign.9.ITEMS.VALUE_J` 使用 `[0.1,0.2,0.3,0.4,0.5,0.6,0.7]`（array）。

释放梁单元端部的自由度。`FLAG_I`/`FLAG_J` 为 7 位字符串 `[Fx, Fy, Fz, Mx, My, Mz, Mb]`，`1` 表示释放，`0` 表示连接。  
当 `bVALUE=true` 时，在 `VALUE_I`/`VALUE_J` 中输入部分固定度（Partial Fixity）值。

**Endpoint:** `{base url}/db/FRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Beam End Release · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Input Method · Relative: false · Value: true | `"bVALUE"` | Boolean | false | Optional |
| (4) | 释放 i 节点 | `"FLAG_I"` | String | — | **Required** |
| (5) | i 节点的部分固定度 · [Fx, Fy, Fz, Mx, My, Mz, Mb ] | `"VALUE_I"` | Array[Number,7] | 0 | Optional |
| (6) | 释放 j 节点 | `"FLAG_J"` | String | — | **Required** |
| (7) | j 节点的部分固定度 · [Fx, Fy, Fz, Mx, My, Mz, Mb ] | `"VALUE_J"` | Array[Number,7] | 0 | Optional |

### 请求体示例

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

### Python 示例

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

## 13. `/db/OFFS` — Beam End Offsets（梁端部偏心）<a id="db-offs"></a>

对梁单元端部施加偏心（偏移）。按整体坐标系 (GLOBAL) 或单元坐标系 (ELEMENT) 输入。

**Endpoint:** `{base url}/db/OFFS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Beam End Offsets · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Reference Coordinate System · Global : "GLOBAL" · Element : "ELEMENT" | `"TYPE"` | String | — | **Required** |
| — | **仅限 GLOBAL** | | | | |
| (4) | [Global ¹⁾] N1 端沿 GCS X 方向的端部偏移距离向量 | `"RGDXi"` | Number | 0 | Optional |
| (5) | [Global ¹⁾] N1 端沿 GCS Y 方向的端部偏移距离向量 | `"RGDYi"` | Number | 0 | Optional |
| (6) | [Global ¹⁾] N1 端沿 GCS Z 方向的端部偏移距离向量 | `"RGDZi"` | Number | 0 | Optional |
| (7) | [Global ¹⁾] N2 端沿 GCS X 方向的端部偏移距离向量 | `"RGDXj"` | Number | 0 | Optional |
| (8) | [Global ¹⁾] N2 端沿 GCS Y 方向的端部偏移距离向量 | `"RGDYj"` | Number | 0 | Optional |
| (9) | [Global ¹⁾] N2 端沿 GCS Z 方向的端部偏移距离向量 | `"RGDZj"` | Number | 0 | Optional |
| — | **仅限 ELEMENT** | | | | |
| (4) | [Element ¹⁾] N1 端在单元局部 (+) X-Y 平面内的端部偏移距离 | `"RGDYi"` | Number | 0 | Optional |
| (5) | [Element ¹⁾] N1 端在单元局部 (+) X-Z 平面内的端部偏移距离 | `"RGDZi"` | Number | 0 | Optional |
| (6) | [Element ¹⁾] N2 端在单元局部 (+) X-Y 平面内的端部偏移距离 | `"RGDYj"` | Number | 0 | Optional |
| (7) | [Element ¹⁾] N2 端在单元局部 (+) X-Z 平面内的端部偏移距离 | `"RGDZj"` | Number | 0 | Optional |

### 请求体示例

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

### Python 示例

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

## 14. `/db/PRLS` — Plate End Release（板端部释放）<a id="db-prls"></a>

释放板单元各节点位置的自由度。N1∼N4 为板的各角点节点，数组值 `1` 表示释放，`0` 表示连接。  
数组顺序：`[Fx, Fy, Fz, Mx, My]`

**Endpoint:** `{base url}/db/PRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Plate End Release · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Position - N1 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N1"` | Array[Integer,5] | — | **Required** |
| (4) | Position - N2 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N2"` | Array[Integer,5] | — | **Required** |
| (5) | Position - N3 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N3"` | Array[Integer,5] | — | **Required** |
| (6) | Position - N4 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N4"` | Array[Integer,5] | — | **Required** |

### 请求体示例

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

### Python 示例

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

## 15. `/db/MLFC` — Force-Deformation Function（力-变形函数）<a id="db-mlfc"></a>

定义供 Elastic Link (MULTILINEAR) 或 General Link (FORCE 类型) 引用的非线性力-位移函数。

**Endpoint:** `{base url}/db/MLFC`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 函数名称 | `"NAME"` | String | — | Required |
| 2 | Type of Function · Force: "FORCE" · Moment: "MOMENT" | `"TYPE"` | String | `"MOMENT"` | Optional |
| 3 | Symmetric Boolean · Symmetric: true · Unsymmetric: false | `"SYMM"` | Boolean | false | Optional |
| 4 | 函数 ID | `"FUNC_ID"` | Integer | 0 | Optional |
| 5 | 函数数据 · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | X 轴 · Force: 位移 · Moment: 弧度 | `"X"` | Number | — | **Required** |
| (2) | Y 轴 | `"Y"` | Number | — | **Required** |

### 请求体示例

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

### Python 示例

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

## 16. `/db/SDVI` — Seismic Device – Viscous/Oil Damper（抗震装置 – 黏滞/油阻尼器）<a id="db-sdvi"></a>

定义抗震用黏滞阻尼器 (Viscous Damper) 或油阻尼器 (Oil Damper) 的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="VI"` 引用。

**Endpoint:** `{base url}/db/SDVI`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用数据 | `"COMMON"` | Object | Required |
| (1) | 名称 | `"NAME"` | String | Required |
| (2) | 说明 | `"DESC"` | String | Optional |
| (3) | Input Method · 0=用户输入, 1=参考 DB | `"INPUT_METHOD"` | Integer | Required |
| (4) | 厂商 | `"COMPANY"` | String | Required |
| (5) | 产品名称 | `"PRODUCT_NAME"` | String | Required |
| (6) | 型号 | `"TYPE_NUMBER"` | String | Required |
| 2 | 装置类型 | `"DEVICE_TYPE"` | String | Optional |
| 3 | 阻尼器模型 · 0=Single Dashpot, 1=Kelvin(Voigt), 2=Maxwell | `"DAMPER_TYPE"` | Integer | Required |
| 4 | Dashpot 类型 · 0=Linear Elastic, 1=Bilinear, 2=Exponential | `"DASHPOT_TYPE"` | Integer | Required |
| 5 | Input Type · 0=阻尼比 α₁, 1=阻尼常数 C₁ | `"INPUT_TYPE"` | Integer | Required |
| 6 | Input Type（用于 Exponential Function Type） | `"INPUT_TYPE_EXFN"` | Integer | Required |
| 7 | 特性数据（每个 DOF 6 项） | `"ITEM"` | Array[Object,6] | Required |
| (1) | 是否启用 DOF | `"OPT_DOF"` | Boolean | Required |
| (2) | 初始阻尼系数 CE | `"CE"` | Number | Required |
| (3) | 最大阻尼力 P₁ | `"P1"` | Number | Required |
| (4) | 二次阻尼系数 C₁ | `"C1"` | Number | Required |
| (5) | 阻尼折减系数 α₁ | `"ALPHA1"` | Number | Required |
| (6) | 初始刚度 K₀ | `"K0"` | Number | Required |
| (7) | 阻尼力 (Exponential, Damping Force) | `"EXFN_PY"` | Number | Required |
| (8) | 参考速度 (Exponential, Reference Velocity) | `"EXFN_VY"` | Number | Required |
| (9) | 阻尼指数 (Exponential, Damping Exponent) | `"EXFN_DE"` | Number | Required |
| (10) | 阻尼系数 (Exponential, Damping Coefficient) | `"EXFN_DC"` | Number | Required |
| (11) | 是否使用 Exponential 初始阻尼系数 | `"OPT_EXFN_CE"` | Boolean | Required |
| (12) | Exponential 初始阻尼系数值 | `"EXFN_CE"` | Number | Required |

> ⚠️ **2026-08-25 复核后补充：** 遗漏了 `INPUT_TYPE_EXFN`（最上层）和 `ITEM[]` 中 (7)~(12) 共 6 个仅用于 Exponential Function Type（`DASHPOT_TYPE=2`）的字段。从原文 Request Example 来看，无论 `DASHPOT_TYPE` 取何值，`ITEM[]` 的每个元素发送时都始终包含全部 12 个字段（文章 id `35947995586713`）。

### 请求体示例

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

### Python 示例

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

## 17. `/db/SDVE` — Seismic Device – Viscoelastic Damper（抗震装置 – 黏弹性阻尼器）<a id="db-sdve"></a>

定义黏弹性阻尼器 (Viscoelastic Damper) 的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="VE"` 引用。

**Endpoint:** `{base url}/db/SDVE`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后全面补充。** 旧版本只有 `COMMON`/`MATERIAL_TYPE`/`SHEAR_AREA` 3 个字段，而原文（文章 id `35948062417049`）的实际 Request Example 还额外发送了下列 14 个字段——仅凭表格无法得知，只有通过 Request Example 才能确认。

| No. | 说明 | 键 | 类型 | 必填 |
|-----|------|----|------|------|
| 1 | Common Data（与 SDVI 结构相同） | `"COMMON"` | Object | Required |
| 2 | Material Type · `"GR100"` / `"GR300"` / `"SR05"` / `"GR400"` / `"CST"` / `"TRC"` | `"MATERIAL_TYPE"` | String | Required |
| 3 | 剪切面积 | `"SHEAR_AREA"` | Number | Required |
| 4 | 厚度 | `"THICKNESS"` | Number | Required |
| 5 | 乘数 | `"MULTIPL"` | Number | Required |
| 6 | 方向（`"Dx"`/`"Dy"`/`"Dz"` 等） | `"DIR"` | String | Required |
| 7 | 频率 | `"FREQ"` | Number | Required |
| 8 | 刚度系数 | `"STIFF_FACTOR"` | Number | Required |
| 9 | 阻尼系数 | `"DAMP_FACTOR"` | Number | Required |
| 10 | 参考温度 | `"REF_T"` | Number | Required |
| 11 | 极限变形 | `"LIMIT_DEF"` | Number | Required |
| 12 | 有效刚度 | `"EFF_STIFF"` | Number | Required |
| 13 | 等效阻尼 | `"EQUI_DAMP"` | Number | Required |
| 14 | 是否使用安装刚度 | `"OPT_MOUNT_STIFF"` | Boolean | Required |
| 15 | 安装刚度 | `"MOUNT_STIFF"` | Number | Required |
| 16 | 是否使用动摩擦 | `"OPT_KINETIC_FRIC"` | Boolean | Required |
| 17 | 动摩擦 | `"KINETIC_FRIC"` | Number | Required |

### 请求体示例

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

### Python 示例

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
**OM 原文补充字段 — Seismic Device - Viscoelastic Damper ([35948062417049](https://support.midasuser.com/hc/en-us/articles/35948062417049))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 18. `/db/SDST` — Seismic Device – Steel Damper（抗震装置 – 钢阻尼器）<a id="db-sdst"></a>

定义钢阻尼器 (Steel Damper) 的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="ST"` 引用。

**Endpoint:** `{base url}/db/SDST`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后全面更正。** 原文 Specifications 表格写着该端点含有 `MATERIAL_TYPE`（SUMITOMO GR100 等）和 `MULTIPL` 字段，但这应是**第 17 节 SDVE（黏弹性阻尼器）页面的内容被误混入**——JSON Schema 和实际 Request Example 中都没有 `MATERIAL_TYPE`。实际使用的是 `K0`/`P1`/`ALPHA1`/`KB` 以及各滞回模型的子对象（`BL2`/`LY2`/`LY3`/`IK2`）（文章 id `35948150053529`）。

| No. | 说明 | 键 | 类型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用数据 | `"COMMON"` | Object | Required |
| 2 | 方向 | `"DIR"` | String | Required |
| 3 | Hysteresis Model · Degrading Bilinear: `"BL2"` / Low Yielding Steel(LY2): `"LY2"` / Low Yielding Steel(LY3): `"LY3"` / Isotropic-Kinematic(IK2): `"IK2"` | `"SDST_HYS_MODEL"` | String | Required |
| 4 | 初始刚度 (K0) | `"K0"` | Number | Required |
| 5 | 屈服强度 (P1) | `"P1"` | Number | Required |
| 6 | 刚度系数 (α1) | `"ALPHA1"` | Number | Required |
| 7 | 安装部件刚度 (Kb) | `"KB"` | Number | Required |

#### 按 `SDST_HYS_MODEL` 划分的子对象

| 模型 | Key | 子字段 |
| --- | --- | --- |
| `"BL2"` | `"BL2"` | `BETA`(Exponent in Unloading Stiffness Calculation) |
| `"LY2"` | `"LY2"` | `ALPHA2`(Stiffness Factor)、`THETA`(Strength Factor) |
| `"LY3"` | `"LY3"` | `ALPHA2`、`THETA`、`GAMMA`(Stiffness Ratio) |
| `"IK2"` | `"IK2"` | `GAMMA`(Isotropic Factor) |

### 请求体示例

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

### Python 示例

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
**OM 原文补充字段 — Seismic Device - Steel Damper ([35948150053529](https://support.midasuser.com/hc/en-us/articles/35948150053529))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 19. `/db/SDHY` — Seismic Device – Hysteretic Isolator (MSS)（抗震装置 – 滞回型隔震支座 (MSS)）<a id="db-sdhy"></a>

定义滞回型隔震装置（多剪切弹簧模型，MSS）的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="HY"` 引用。

**Endpoint:** `{base url}/db/SDHY`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后补充。** 遗漏了 `P1`/`P2`/`ALPHA1`/`ALPHA2`/`BETA`/`Phi`/`LAMBDA` 7 个字段（文章 id `35948292269977`）。原文表格中还有 `MULTIPL`(Multiplier)，但 JSON Schema 和 Request Example 中均未出现（判断与 SDST/SDVE 表格中反复出现的原文错误相同），因此没有放入表格。

| No. | 说明 | 键 | 类型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用数据 | `"COMMON"` | Object | Required |
| 2 | Hysteresis Model · `"DegradingBiLinear"` 等 | `"SDHY_HYS_MODEL"` | String | Required |
| 3 | 剪切弹簧数量 (MSS 剪切弹簧数) | `"MSS"` | Integer | Required |
| 4 | K0 初始刚度 | `"K0"` | Number | Required |
| 5 | P1 屈服强度 | `"P1"` | Number | Required |
| 6 | P2 屈服强度 | `"P2"` | Number | Required |
| 7 | Alpha1 刚度系数 | `"ALPHA1"` | Number | Required |
| 8 | Alpha2 刚度系数 | `"ALPHA2"` | Number | Required |
| 9 | Beta(Exponent in Unloading Stiffness Calculation) | `"BETA"` | Number | Required |
| 10 | Phi | `"Phi"` | Number | Required |
| 11 | Lambda | `"LAMBDA"` | Number | Required |

### 请求体示例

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

### Python 示例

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
**OM 原文补充字段 — Seismic Device - Hysteretic Isolator(MSS) ([35948292269977](https://support.midasuser.com/hc/en-us/articles/35948292269977))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 20. `/db/SDIS` — Seismic Device – Isolator (MSS)（抗震装置 – 隔震支座 (MSS)）<a id="db-sdis"></a>

定义基于 MSS 的隔震装置（铅芯橡胶 LRB / 天然橡胶 NRB / 滑动 SB）的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="IS"` 引用。

**Endpoint:** `{base url}/db/SDIS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后全面更正。** 旧版本存在以下错误：(1) 将 `SDIS_DEV_TYPE` 的第三个值误记为 `"SB"`（实际为 **`"SLD"`**，只有数据对象的键是 `"SB"`）；(2) 将 LRB 的 `DX`/`OPT_CONS_NONL`/ `BETA`/`ALPHA`/`SIGMA_V` 误记为同一层级的兄弟字段（实际上 **`DX` 是容纳 `{OPT_CONS_NONL, BETA, ALPHA, SIGMA_V}` 的子对象**）；(3) 遗漏了 LRB 的 `KE`、`K0`（名称相似但互不相同的两个初始刚度字段）中的 `K0`；(4) 误记 NRB Data 只有 `KH` 一项（实际为 `AR`/`TR`/`KH`/`DX{...}` 共 4+4 项）；(5) 遗漏了 SB Data 的 `QD`(Index)、`Pi_VALUE`。现已对照原文 JSON Schema + Request Example 全部重写（文章 id `35948330042649`）。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `DX` 类型（文档 `Object`，官方表格 `Integer`）— 官方文章 35948330042649 的 JSON Schema 中，`SDIS.properties.LRB.DX` 明确为 `type: object`。
> - `DX` 必填（文档 `Optional`，官方表格 `Required`）— 英文、韩文 Isolator(MSS) 用户输入示例（INPUT_METHOD=0）的 Assign.1.LRB、Assign.2.LRB、Assign.3.NRB 中省略了 DX。

| No. | 说明 | 键 | 类型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用数据 | `"COMMON"` | Object | Required |
| 2 | Device Type · `"LRB"` / `"NRB"` / `"SLD"`（数据存放在 `"SB"` 对象中） | `"SDIS_DEV_TYPE"` | String | Required |
| 3 | 剪切弹簧数量 | `"MSS"` | Integer | Required |
| 4 | 调整参数 τk | `"TAU_K"` | Number | Required |
| 5 | 调整参数 τq | `"TAU_Q"` | Number | Required |
| 6 | 竖向刚度 Kv | `"KV"` | Number | Required |
| 7 | LRB Data（当 SDIS_DEV_TYPE="LRB" 时） | `"LRB"` | Object | Required |
| 8 | NRB Data（当 SDIS_DEV_TYPE="NRB" 时） | `"NRB"` | Object | Required |
| 9 | SB Data（当 SDIS_DEV_TYPE="SLD" 时） | `"SB"` | Object | Required |

**`LRB` 对象**

| No. | 说明 | 键 | 类型 | 必填 |
| --- | --- | --- | --- | --- |
| (1) | 滞回模型 | `"SDIS_HYS_MODEL"` | String | Required |
| (2) | 初始刚度 Ke | `"KE"` | Number | Required |
| (3) | 橡胶截面面积 AR | `"AR"` | Number | Required |
| (4) | 橡胶总厚度 TR | `"TR"` | Number | Required |
| (5) | 初始刚度 K0（与 KE 是不同的字段） | `"K0"` | Number | Required |
| (6) | 第 2 刚度 K2 | `"K2"` | Number | Required |
| (7) | 特征强度 QD | `"QD"` | Number | Required |
| (8) | 竖向特性 | `"DX"` | Object | Optional |
| (8)-i | 是否考虑竖向非线性（`DX` 下属） | `"OPT_CONS_NONL"` | Boolean | **Required** |
| (8)-ii | 拉伸刚度折减系数 β（`DX` 下属） | `"BETA"` | Number | **Required** |
| (8)-iii | 拉伸刚度折减比 α（`DX` 下属） | `"ALPHA"` | Number | **Required** |
| (8)-iv | 拉伸极限强度（`DX` 下属） | `"SIGMA_V"` | Number | **Required** |

**`NRB` 对象**

| No. | 说明 | 键 | 类型 | 必填 |
| --- | --- | --- | --- | --- |
| (1) | 橡胶截面面积 AR | `"AR"` | Number | Required |
| (2) | 橡胶总厚度 TR | `"TR"` | Number | Required |
| (3) | 水平刚度 KH | `"KH"` | Number | Required |
| (4) | 竖向特性（`DX`，与 LRB 结构相同） | `"DX"` | Object | Optional |

**`SB` 对象**（SDIS_DEV_TYPE=`"SLD"`）

| No. | 说明 | 键 | 类型 | 必填 |
| --- | --- | --- | --- | --- |
| (1) | 滑动头面积 AS | `"AS"` | Number | Required |
| (2) | 初始刚度 K0 | `"K0"` | Number | Required |
| (3) | 指数 Qd | `"QD"` | Integer | Required |
| (4) | Pi | `"Pi_VALUE"` | Number | Required |
| (5) | 摩擦系数 μ0 | `"MU0"` | Number | Required |

### 请求体示例 (LRB / NRB / SLD)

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

### Python 示例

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
**OM 原文补充字段 — Seismic Device - Isolator(MSS) ([35948330042649](https://support.midasuser.com/hc/en-us/articles/35948330042649))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 21. `/db/MCON` — Linear Constraints（线性约束）<a id="db-mcon"></a>

设置节点之间的线性从属约束条件（等位移、加权位移等）。  
`SLAVE_TYPE` 的 6 位按 `[DX,DY,DZ,RX,RY,RZ]` 顺序排列，`1` 表示启用约束。

**Endpoint:** `{base url}/db/MCON`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

> ⚠️ **2026-08-25 复核后更正。** `SLAVES[]` 的字段因 `TYPE` 而不同——旧版本错误地认为两种类型都使用 `COEFF`，但实际上 **只有 `"EX"` 使用 `COEFF`+`DOF` 组合**（每个元素单独指定 DOF），**`"WD"` 仅使用 `WEIGHT"` 一项**（文章 id `35948507217689`）。

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Linear Constraints · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 约束节点的 DOF · 第 6 位: DX · 第 5 位: DY · 第 4 位: DZ · 第 3 位: RX · 第 2 位: RY · 第 1 位: RZ | `"SLAVE_TYPE"` | String | — | **Required** |
| (4) | 约束类型 · `"EX"`=Explicit, `"WD"`=Weighted Displacement | `"TYPE"` | String | — | Required |
| (5) | 独立节点 | `"SLAVES"` | Array[Object] | — | Required |

**`TYPE="EX"`(Explicit) 时的 `SLAVES[]`**

| No. | 说明 | 键 | 类型 | 必填 |
| --- | --- | --- | --- | --- |
| i | 节点 ID | `"NODE_KEY"` | Integer | Required |
| ii | 系数 | `"COEFF"` | Number | Required |
| iii | Degree of Freedom · DX:0/DY:1/DZ:2/RX:3/RY:4/RZ:5 | `"DOF"` | Integer | Required |

**`TYPE="WD"`(Weighted Displacement) 时的 `SLAVES[]`**

| No. | 说明 | 键 | 类型 | 必填 |
| --- | --- | --- | --- | --- |
| i | 节点 ID | `"NODE_KEY"` | Integer | Required |
| ii | 权重 | `"WEIGHT"` | Number | Required |

### 请求体示例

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

### Python 示例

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

## 22. `/db/PZEF` — Panel Zone Effects（节点域效应）<a id="db-pzef"></a>

设置梁柱连接处节点域 (Panel Zone) 的变形效应。

**Endpoint:** `{base url}/db/PZEF`  
**Methods:** `POST` · `GET` · `PUT`  
*（不支持 DELETE）*

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Calculation Option · Auto Calculate Panel Zone Offset Distances: true · Do not Calculate: false | `"OPT_OFFSET"` | Boolean | — | **Required** |
| 2 | 偏移系数 | `"OFFS_FACTOR"` | Number | — | Required |
| 3 | Output Position · Panel Zone: 1 · Offset Position: 2 | `"OUTPUT_POSITION"` | Integer | — | **Required** |

### 请求体示例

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

### Python 示例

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

## 23. `/db/CLDR` — Define Constraints Label Direction（定义约束标签方向）<a id="db-cldr"></a>

按节点指定约束条件标签的显示方向。

**Endpoint:** `{base url}/db/CLDR`  
**Methods:** `POST` · `GET` · `PUT`  
*（不支持 DELETE）*

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Constraint Label Direction · 局部 x (+): 0 · 局部 x (-): 1 · 局部 y (+): 2 · 局部 y (-): 3 · 局部 z (+): 4 · 局部 z (-): 5 | `"DIR"` | Integer | — | **Required** |

**DIR 值：**

| 值 | 方向 |
|----|------|
| 0 | 局部 x (+) |
| 1 | 局部 x (–) |
| 2 | 局部 y (+) |
| 3 | 局部 y (–) |
| 4 | 局部 z (+) |
| 5 | 局部 z (–) |

### 请求体示例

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

### Python 示例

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

## 24. `/db/DRLS` — Diaphragm Disconnect（解除刚性楼板）<a id="db-drls"></a>

将指定节点从刚性楼板 (Diaphragm) 中排除（解除）。  
`Assign` 的键为**节点 ID**，值为空对象 `{}`。

**Endpoint:** `{base url}/db/DRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 请求参数

| No. | 说明 | 键 | 类型 | 默认值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Assign Object · 按索引定义单元分配。 · Keys: 节点号 · Value: 占位整数值 | `"Assign"` | Object | `{}` | **Required** |

### 请求体示例

```json
{
  "Assign": {
    "1": {},
    "2": {},
    "5": {}
  }
}
```

### Python 示例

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
**OM 原文补充字段 — Diaphragm Disconnect ([51740138178969](https://support.midasuser.com/hc/en-us/articles/51740138178969))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`DUMMY`

<!-- /om-fields -->


---

## 完整 Boundary 设置示例（工作流）<a id="workflow-example"></a>

以下是在典型 RC 建筑模型中依次输入 Boundary 数据的实务示例。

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
