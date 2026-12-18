# 110. DB – Settlement / Miscellaneous Loads（沉降 / 其他荷载）

> **非官方参考译文**，原文为 [110_DB_Settlement_Misc_Loads.md](../110_DB_Settlement_Misc_Loads.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

沉降荷载（Settlement Loads）及其他荷载（Miscellaneous Loads）相关的数据库 API。

> **Base URL**
> - Civil NX : `https://moa-engineers.midasit.com:443/civil`
> - Gen NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **认证请求头** : 所有请求都必须包含 `MAPI-Key: <your_api_key>` 请求头。

---

## 目录<a id="contents"></a>

### Settlement Loads（2 个）

| No. | Endpoint | 说明 |
|-----|----------|------|
| 1 | [/db/SMPT](#db-smpt) | Settlement Group（沉降组） |
| 2 | [/db/SMLC](#db-smlc) | Settlement Load Cases（沉降荷载工况） |

### Miscellaneous Loads（7 个）

| No. | Endpoint | 说明 |
|-----|----------|------|
| 3 | [/db/PLCB](#db-plcb) | Pre-composite Section（组合前截面） |
| 4 | [/db/LDSQ](#db-ldsq) | Load Sequence for Nonlinear（非线性荷载顺序） |
| 5 | [/db/WVLD](#db-wvld) | Wave Loads（波浪荷载） |
| 6 | [/db/IELC](#db-ielc) | Ignore Elements for Load Cases（荷载工况忽略单元） |
| 7 | [/db/IFGS](#db-ifgs) | Large Displacement – Initial Forces for Geometric Stiffness（大位移 – 几何刚度初始力） |
| 8 | [/db/EFCT](#db-efct) | Small Displacement – Initial Force Control Data（小位移 – 初始力控制数据） |
| 9 | [/db/INMF](#db-inmf) | Small Displacement – Initial Element Force（小位移 – 初始单元内力） |

### Grid Model Analysis Loads（1 个）

| No. | Endpoint | 说明 |
| --- | --- | --- |
| 10 | [/db/GALD](#db-gald) | Grid Analysis Load（格栅分析荷载）ᴶ⁾（仅限 Civil NX JP 版本） |

---

## 1. /db/SMPT — Settlement Group（沉降组）<a id="db-smpt"></a>

定义支座沉降组。保存施加沉降位移的节点列表和沉降量。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/SMPT` | 创建沉降组 |
| GET | `{base_url}/db/SMPT` | 查询全部沉降组 |
| GET | `{base_url}/db/SMPT/{id}` | 查询指定沉降组 |
| PUT | `{base_url}/db/SMPT/{id}` | 修改沉降组 |
| DELETE | `{base_url}/db/SMPT/{id}` | 删除沉降组 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 沉降组名称 | `"NAME"` | String | - | Required |
| 2 | 沉降位移 | `"SETTLE"` | Number | - | Required |
| 3 | 节点列表 | `"ITEMS"` | Array [Integer] | - | Required |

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

### Python 示例代码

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

## 2. /db/SMLC — Settlement Load Cases（沉降荷载工况）<a id="db-smlc"></a>

定义沉降荷载工况（Settlement Load Cases）。引用沉降组，设置最小值/最大值组数和比例系数。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/SMLC` | 创建沉降荷载工况 |
| GET | `{base_url}/db/SMLC` | 全部查询 |
| GET | `{base_url}/db/SMLC/{id}` | 查询指定工况 |
| PUT | `{base_url}/db/SMLC/{id}` | 修改 |
| DELETE | `{base_url}/db/SMLC/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 沉降荷载工况编号 | `"KEY"` | Integer | - | **Required** |
| 2 | 沉降荷载工况名称 | `"NAME"` | String | - | Required |
| 3 | 说明 | `"DESC"` | String | - | Required |
| 4 | 沉降比例系数 | `"FACTOR"` | Number | - | Required |
| 5 | 沉降 - 最小组数 | `"MIN"` | Integer | - | **Required** |
| 6 | 沉降 - 最大组数 | `"MAX"` | Integer | - | **Required** |
| 7 | 所选沉降组名称 | `"ST_GROUPS"` | Array [String] | - | **Required** |

> **参考**：`MIN` / `MAX` 表示荷载工况中所含沉降组的最小/最大数量。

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

### Python 示例代码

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

## 3. /db/PLCB — Pre-composite Section（组合前截面）<a id="db-plcb"></a>

指定在组合前（Pre-composite）阶段作用的静力荷载工况列表。用于组合结构分析时，设置在浇筑楼板前仅由主梁承担的荷载工况。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/PLCB` | 设置 Pre-composite 荷载工况 |
| GET | `{base_url}/db/PLCB` | 全部查询 |
| GET | `{base_url}/db/PLCB/{id}` | 查询指定项 |
| PUT | `{base_url}/db/PLCB/{id}` | 修改 |
| DELETE | `{base_url}/db/PLCB/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 静力荷载工况名称 | `"LCNAME_ITEM"` | Array [String] | - | **Required** |

> **参考**：Assign Key `"1"` 是唯一的记录，整个系统只有一个 Pre-composite 列表。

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

### Python 示例代码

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

## 4. /db/LDSQ — Load Sequence for Nonlinear（非线性荷载顺序）<a id="db-ldsq"></a>

定义非线性分析中使用的荷载顺序（Load Sequence）。控制非线性分析中荷载的施加顺序。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/LDSQ` | 创建非线性荷载顺序 |
| GET | `{base_url}/db/LDSQ` | 全部查询 |
| GET | `{base_url}/db/LDSQ/{id}` | 查询指定项 |
| PUT | `{base_url}/db/LDSQ/{id}` | 修改 |
| DELETE | `{base_url}/db/LDSQ/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME_ITEM"` | Array [String] | - | **Required** |

> **参考**：Assign Key 为荷载顺序集编号。`LCNAME_ITEM` 数组的顺序即为非线性分析中荷载的施加顺序。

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

### Python 示例代码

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

## 5. /db/WVLD — Wave Loads（波浪荷载）<a id="db-wvld"></a>

定义作用于海洋结构物的波浪荷载（Wave Loads）。基于 Morison 方程，包含阻力·惯性力系数、波浪特性、海流剖面、海生物附着等。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/WVLD` | 创建波浪荷载 |
| GET | `{base_url}/db/WVLD` | 全部查询 |
| GET | `{base_url}/db/WVLD/{id}` | 查询指定波浪荷载 |
| PUT | `{base_url}/db/WVLD/{id}` | 修改 |
| DELETE | `{base_url}/db/WVLD/{id}` | 删除 |

### 参数 — 基本设置

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 波浪荷载名称 | `"NAME"` | String | - | Required |
| 2 | 说明 | `"DESC"` | String | Blank | Optional |
| 3 | 使用静力荷载生成 | `"bSTLD"` | Boolean | - | - |
| 4 | 使用时程荷载生成 | `"bTHIS"` | Boolean | - | - |
| 5 | 时程荷载工况名称 | `"NAME_THIS"` | String | - | - |
| 6 | 竖向坐标 · 整体 Y: "GLOBAL_Y" · 整体 Z: "GLOBAL_Z" | `"VERT_COORD"` | String | - | - |
| 7 | 水容重 | `"DENSITY"` | Number | - | - |
| 8 | 水深 | `"DEPTH"` | Number | - | - |
| 9 | 使用自重 | `"bSELFW"` | Boolean | - | - |
| 10 | 使用浮力荷载 | `"bBUOYANT"` | Boolean | - | - |

> ⚠️ **2026-08-25 确认：** 原文 Specifications 表仅以项目符号给出 `VERT_COORD` 的 `"GLOBAL_Y"`/`"GLOBAL_Z"` 2 个选项（JSON Schema·示例中也没有 enum 列表），`"GLOBAL_X"` 在原文任何位置都没有依据。自 2026-12-12 起，表中的说明按原文只写这两个值（文章 id `35988728179097`）。

### 参数 — COEF 对象（阻力·惯性力系数）

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 类型（`"CONST"`（Constant）/ ⚠️未确认（Linear Interpolation，字面值原文未公开）） | `"TYPE"` | String | - |
| 2 | 系数 – 细长单元数组（Slender Element Array） | `"COEF_S"` | Array [Object] | - |
| 3 | 系数 – 刚性单元数组（Rigid Element Array） | `"COEF_R"` | Array [Object] | - |
| 4 | 用结构组覆盖系数 | `"bOVER"` | Boolean | - |
| 5 | 覆盖细长单元数组 | `"OVER_S"` | Array [Object] | - |
| 6 | 覆盖刚性单元数组 | `"OVER_R"` | Array [Object] | - |

> ⚠️ **2026-08-25 确认：** 原文 Specifications 表仅用“Constant”/“Linear Interpolation”描述 `TYPE` 的两个选项，表和 JSON Schema 中都没有字面字符串。示例中可确认的值仅有 `"CONST"` 一个，因此删除了此前文档中的 `"GROUP"` 写法（推测是与按结构组覆盖的功能 `bOVER` 混淆），更正为未确认（文章 id `35988728179097`）。

**COEF_S / COEF_R / OVER_S / OVER_R 项结构：**

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"GRUP"` | String | 结构组名称 |
| `"DIA"` | Number | 直径 |
| `"DRAG_COEF_X"` | Number | 阻力系数 X |
| `"DRAG_COEF_Y"` | Number | 阻力系数 Y |
| `"DRAG_COEF_Z"` | Number | 阻力系数 Z |
| `"INER_COEF_X"` | Number | 惯性力系数 X |
| `"INER_COEF_Y"` | Number | 惯性力系数 Y |
| `"INER_COEF_Z"` | Number | 惯性力系数 Z |

### 参数 — CHAR 对象（波浪特性）

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 理论类型（`"AIRY"` / `"STOKES"` / `"STREAM"`） | `"THEORY"` | String | - |
| 2 | 函数阶数（Stokes/Stream 理论中使用） | `"FUNC"` | Integer | - |
| 3 | 波浪方向（度） | `"DIR"` | Number | - |
| 4 | 波高 | `"HEIGHT"` | Number | - |
| 5 | 选择波长 / 波周期（`"LENGTH"` / `"PERIOD"`） | `"CHAR_TYPE"` | String | - |
| 6 | 波长 | `"LENGTH"` | Number | - |
| 7 | 波周期 | `"PERIOD"` | Number | - |
| 8 | 运动学系数 | `"K_FACTOR"` | Number | - |
| 9 | 海流表面流速 | `"SURFACE_V"` | Number | - |
| 10 | 海流底部流速 | `"BOTTOM_Y"` | Number | - |

### 参数 — PROF 对象（海流剖面）

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 海流方向（度） | `"CUR_DIR"` | Number | - |
| 2 | 海流阻塞系数 | `"CUR_FACTOR"` | Number | - |
| 3 | 网格数据（标高 × 流速点） | `"GRID_DATA"` | Array [Object] | - |

**GRID_DATA 项结构：**

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"D"` | Number | 标高 |
| `"V"` | Number | 速度 |

### 参数 — 其他设置

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 洪水条件（结构组名称） | `"FLOOD_GRUP"` | Array [String] | - |
| 2 | 海生物附着数据（Marine Growth Data） | `"GROWTH"` | Array [Object] | - |
| 3 | 网格 X 尺寸 | `"GRID_X"` | Integer | - |
| 4 | 网格 Y 尺寸 | `"GRID_Z"` | Integer | - |
| 5 | 用户定义网格数据（2D 数组） | `"USERGRID"` | Array [Array [Object]] | - |
| 6 | 轨迹网格数据（2D 数组） | `"TRAJ"` | Array [Array [Object]] | Optional |
| 7 | 波峰临界位置（字面值原文未公开，示例中确认的值为 `"MXM"`） | `"CREST"` | String | - |
| 8 | 波峰位置单位（字面值原文未公开，示例中确认的值为 `"PHASE"`） | `"UNIT"` | String | - |
| 9 | 初始位置 | `"INITAL_POS"` | Number | - |
| 10 | 增加步长 | `"STEP"` | Number | - |
| 11 | 位置数 | `"POS"` | Integer | - |

> ⚠️ **2026-08-25 确认：** Key `"GRID_Z"` 的说明在原文 Specifications 表和 JSON Schema 中都一致写作“Grid Y Size”（并非笔误，而是原文本身就这样命名），故予以更正。`"CREST"`/ `"UNIT"` 在原文表中没有选项项目符号，因此确认此前文档中的 `"MAX"`/`"MANUAL"`/`"m"` 写法是无依据的推测 — 已改为官方 Request Example 中实际确认的值（`"MXM"`/`"PHASE"`），下方示例·Python 代码也一并更正（文章 id `35988728179097`）。

**GROWTH 项结构：**

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"Z"` | Number | 标高 |
| `"T"` | Number | 厚度 |

**USERGRID / TRAJ 项结构（各网格点）：**

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"X"` | Number | X 坐标 |
| `"Z"` | Number | Z 坐标 |
| `"ELEV"` | Number | 标高 |
| `"VX"` | Number | 速度 X |
| `"VCX"` | Number | 海流速度 X |
| `"VT"` | Number | 总速度 |
| `"VZ"` | Number | 速度 Z |
| `"AX"` | Number | 加速度 X |
| `"AZ"` | Number | 加速度 Z |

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

### Python 示例代码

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

## 6. /db/IELC — Ignore Elements for Load Cases（荷载工况忽略单元）<a id="db-ielc"></a>

设置在指定的荷载工况中忽略特定单元。用于在非线性分析等中控制特定单元不参与荷载传递。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/IELC` | 创建忽略单元设置 |
| GET | `{base_url}/db/IELC` | 全部查询 |
| GET | `{base_url}/db/IELC/{id}` | 查询指定项 |
| PUT | `{base_url}/db/IELC/{id}` | 修改 |
| DELETE | `{base_url}/db/IELC/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 单元 | `"ELEMENT"` | Integer | - | **Required** |
| 2 | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| 3 | 忽略选项 | `"OPT_IGNORE"` | Boolean | - | Required |

> **参考**：每条记录表示一个（单元，荷载工况）组合。若要对同一单元忽略多个荷载工况，请注册多条记录。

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

### Python 示例代码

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

## 7. /db/IFGS — Large Displacement – Initial Forces for Geometric Stiffness（大位移 – 几何刚度初始力）<a id="db-ifgs"></a>

按单元定义大位移（Large Displacement）分析中计算几何刚度矩阵所用的初始力（Initial Force）。Assign Key 为单元（Element）ID。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/IFGS` | 创建初始力 |
| GET | `{base_url}/db/IFGS` | 全部查询 |
| GET | `{base_url}/db/IFGS/{element_id}` | 查询指定单元 |
| PUT | `{base_url}/db/IFGS/{element_id}` | 修改 |
| DELETE | `{base_url}/db/IFGS/{element_id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 方向 | `"DIR"` | String | - | **Required** |
| 2 | 初始力 | `"INIT_FORCE"` | Number | - | Required |

> **参考**：Assign Key 为单元编号（Element ID）。`"DIR"` 为初始力的作用方向，`"AXIAL"` 表示轴向。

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

### Python 示例代码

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

## 8. /db/EFCT — Small Displacement – Initial Force Control Data（小位移 – 初始力控制数据）<a id="db-efct"></a>

定义小位移（Small Displacement）分析中的初始力控制数据。将荷载工况或荷载组合设为初始力，并控制是否反映到几何刚度中。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/EFCT` | 创建初始力控制数据 |
| GET | `{base_url}/db/EFCT` | 全部查询 |
| GET | `{base_url}/db/EFCT/{id}` | 查询指定项 |
| PUT | `{base_url}/db/EFCT/{id}` | 修改 |
| DELETE | `{base_url}/db/EFCT/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 使用将初始力叠加到单元内力 | `"bADDLC"` | Boolean | false | Optional |
| 2 | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| 3 | 使用初始力组合 | `"bUSECOMB"` | Boolean | false | Optional |
| 4 | 荷载工况 · 以对象形式输入数据 | `"COMB_LIST"` | Array [Object] | - | **Required** |
| (1) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (2) | 比例系数 | `"FACTOR"` | Number | - | Required |
| 5 | 勾选后将初始轴力反映到几何刚度中 | `"bCHECK_GEOM_STIFF"` | Boolean | false | Optional |

> **参考**：
> - `bADDLC = true`：将初始力叠加到单元内力上。
> - `bUSECOMB = true`：不使用单个荷载工况（`LCNAME`），而使用 `COMB_LIST` 中的组合作为初始力。
> - `bCHECK_GEOM_STIFF = true`：将初始轴力反映到几何刚度矩阵中。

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

### Python 示例代码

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

## 9. /db/INMF — Small Displacement – Initial Element Force（小位移 – 初始单元内力）<a id="db-inmf"></a>

在小位移分析中按单元直接指定初始单元内力（Initial Element Force）。内力数组的大小随单元类型而不同。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/INMF` | 创建初始单元内力 |
| GET | `{base_url}/db/INMF` | 全部查询 |
| GET | `{base_url}/db/INMF/{id}` | 查询指定项 |
| PUT | `{base_url}/db/INMF/{id}` | 修改 |
| DELETE | `{base_url}/db/INMF/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 单元类型 | `"ELEM_TYPE"` | String | - | Required |
| 2 | 单元 ID | `"ELEM_KEY"` | Integer | - | Required |
| 3 | 单元内力 | `"ELEMENT_FORCES"` | Array [Number] | - | Required |

**ELEM_TYPE 值：**

| 值 | 说明 |
|-------|-------------|
| `"BEAM"` | 梁（Beam）单元 |
| `"TRUSS"` | 桁架（Truss）单元 |
| `"E-LINK"` | Elastic Link 单元 |
| `"G-LINK"` | General Link 单元 |

**ELEMENT_FORCES 数组结构（按单元类型）：**

| ELEM_TYPE | 数组大小 | 顺序 |
|-----------|-----------|------|
| `"BEAM"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |
| `"TRUSS"` | 2 | Axial-i, Axial-j |
| `"E-LINK"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |
| `"G-LINK"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |

> ⚠️ **类型标注依据（2026-09-06 确认）。** 原文 Specifications 表第 3 项将 `"ELEMENT_FORCES"` 写作 `Array [Number, 12]`（长度固定为 12），但同一原文的第二个示例对 `"ELEM_TYPE": "TRUSS"` 发送的是 `"ELEMENT_FORCES": [1, 2]`（2 个），两者相互矛盾。按照示例优先于表的原则，上表中写作无长度限制的 `Array [Number]`，实际大小已按单元类型整理在此表中 — 请勿还原。（TRUSS 的 `Axial-i, Axial-j` 顺序因原文只说明了 12 个分量的顺序，属于我们的推测。）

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

### Python 示例代码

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

## 10. /db/GALD — Grid Analysis Load（格栅分析荷载）<a id="db-gald"></a>

> **仅限 MIDAS Civil NX JP 版本**（官方目录中的 `ᴶ⁾` 标记）。定义格栅分析（Grid Model）用的荷载。

- **URL**：`{base url}/db/GALD`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**：[Grid Analysis Load ↗](https://support.midasuser.com/hc/en-us/articles/39236719728281)

> ⚠️ 2026-11-26 确认（article id `39236719728281`，仅存在 en-us·ja，没有 ko 译本）。官方原文存在以下不一致，因此保持原文写法不变。
>
> - `SUBTYPE` 在表中为 Required，但 enum 说明仅在 `LCTYPE = "VLL"` 时才有，Dead Load（`DL`）·Other Live Load（`OLL`）示例中没有该键。
> - Crowd Live Load（`CLL`）示例中的 `"SUBTYPE": "JAPANHW"` 不在表的 enum 中。
> - `LOAD` 的说明在 4 种荷载类型中均写作“Define Dead Load”。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 荷载工况名称 | `"LCNAME"` | String | - | **Required** |
| 2 | 荷载工况类型 · 恒载 : "DL" · 车辆活载 : "VLL" · 人群活载 : "CLL" · 其他活载 : "OLL" | `"LCTYPE"` | String | - | **Required** |
| 3 | 荷载子类型 <strong>· </strong>荷载工况类型 = "VLL" 时 / L 荷载 A 型（荷载范围 6m）: "L-LOAD-A" / L 荷载 B 型（荷载范围 10m）: "L-LOAD-B" / T 荷载 A 型 : "T-LOAD-A" / T 荷载 B 型 : "T-LOAD-B" | `"SUBTYPE"` | String | - | **Required**（参见上方 ⚠️） |
| 4 | 定义恒载 · 以对象形式输入数据 | `"LOAD"` | Array[Object] | - | **Required** |

#### `LOAD` 项 — Dead Load（`LCTYPE = "DL"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 恒载类型 · 点 : "POINT" · 线 : "LINE" · 面 : "AREA" | `"LTYPE"` | String | - | **Required** |
| (2) | └ 中心线 | `"CLINE"` | String | - | **Required** |
| (3) | └ 主线类型 - 起点 · 主梁 : "G" · 荷载线 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (4) | └ 主线类型 - 终点 · 主梁 : "G" · 荷载线 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (5) | └ 主线 - 起点 | `"SMLINE"` | String | - | **Required** |
| (6) | └ 主线 - 终点 | `"EMLINE"` | String | - | **Required** |
| (7) | └ 横梁 - 起点 | `"SCROSS"` | String | - | **Required** |
| (8) | └ 横线 - 终点 | `"ECROSS"` | String | - | **Required** |
| (9) | └ 荷载值 - 起点 | `"SLOAD"` | Number | - | **Required** |
| (10) | └ 荷载值 - 终点 | `"ELOAD"` | Number | - | **Required** |

#### `LOAD` 项 — Vehicle Live Load（`LCTYPE = "VLL"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 中心线 | `"CLINE"` | String | - | **Required** |
| (2) | └ 主线类型 - 起点 · 主梁 : "G" · 荷载线 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ 主线类型 - 终点 · 主梁 : "G" · 荷载线 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ 主线 - 起点 | `"SMLINE"` | String | - | **Required** |
| (5) | └ 主线 - 终点 | `"EMLINE"` | String | - | **Required** |
| (6) | └ 横梁 - 起点 | `"SCROSS"` | String | - | **Required** |
| (7) | └ 横线 - 终点 | `"ECROSS"` | String | - | **Required** |
| (8) | └ 中央分隔带 - 起点 · 无 : "None" · 荷载线 : 荷载线名称 | `"SMEDIAN"` | String | - | **Required** |
| (9) | └ 中央分隔带 - 终点 · 无 : "None" · 荷载线 : 荷载线名称 | `"EMEDIAN"` | String | - | **Required** |
| (10) | └ 主荷载宽度 · 荷载子类型为 L 荷载 A 型（荷载范围 6m）或 L 荷载 B 型（荷载范围 10m）时 | `"MLRANGE"` | Number | 0 | Optional |

#### `LOAD` 项 — Crowd Live Load（`LCTYPE = "CLL"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 中心线 | `"CLINE"` | String | - | **Required** |
| (2) | └ 主线类型 - 起点 · 主梁 : "G" · 荷载线 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ 主线类型 - 终点 · 主梁 : "G" · 荷载线 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ 主线 - 起点 | `"SMLINE"` | String | - | **Required** |
| (5) | └ 主线 - 终点 | `"EMLINE"` | String | - | **Required** |
| (6) | └ 横梁 - 起点 | `"SCROSS"` | String | - | **Required** |
| (7) | └ 横线 - 终点 | `"ECROSS"` | String | - | **Required** |

#### `LOAD` 项 — Other Live Load（`LCTYPE = "OLL"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 中心线 | `"CLINE"` | String | - | **Required** |
| (2) | └ 主线类型 - 起点 · 主梁 : "G" · 荷载线 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ 主线类型 - 终点 · 主梁 : "G" · 荷载线 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ 主线 - 起点 | `"SMLINE"` | String | - | **Required** |
| (5) | └ 主线 - 终点 | `"EMLINE"` | String | - | **Required** |
| (6) | └ 横梁 - 起点 | `"SCROSS"` | String | - | **Required** |
| (7) | └ 横线 - 终点 | `"ECROSS"` | String | - | **Required** |
| (8) | └ 荷载值 | `"LLOAD"` | Number | - | **Required** |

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

### Python 示例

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

## End-to-End 工作流示例<a id="workflow-example"></a>

沉降分析及其他荷载设置的整体流程：**SMPT → SMLC → PLCB → LDSQ → WVLD → IELC → EFCT → INMF**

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

*下一部分：[111_DB_Analysis_Control.md](111_DB_Analysis_Control.md)*
