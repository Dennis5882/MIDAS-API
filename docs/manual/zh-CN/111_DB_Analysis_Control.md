# 111. DB – Analysis Control（分析控制）

> **非官方参考译文**，原文为 [111_DB_Analysis_Control.md](../111_DB_Analysis_Control.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

分析控制（Analysis Control）相关的数据库 API。定义主控制、P-Delta、屈曲、特征值、水化热、移动荷载、沉降、非线性、施工阶段、边界变更等分析选项。

> **Base URL**
> - Civil NX : `https://moa-engineers.midasit.com:443/civil`
> - Gen NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **认证请求头** : 所有请求都必须包含 `MAPI-Key: <your_api_key>` 请求头。
>
> **Hyper-S (`-M1`) 端点**：用于基于 MIDAS Engineering Core（MEC）的新一代求解器的控制数据。使用嵌套对象结构和基于 `enum` 的字符串值，部分端点仅支持 `GET, PUT, DELETE`（不支持 POST）。

---

## 目录<a id="contents"></a>

| No. | Endpoint | 说明 | 备注 |
|-----|----------|------|------|
| 1 | [/db/ACTL](#db-actl) | Main Control Data（主控制数据） | |
| 2 | [/db/ACTL-M1](#db-actl-m1) | Main Control Data（主控制数据） | Hyper-S |
| 3 | [/db/PDEL](#db-pdel) | P-Delta Analysis Control（P-Delta 分析控制） | |
| 4 | [/db/BUCK](#db-buck) | Buckling Analysis Control（屈曲分析控制） | |
| 5 | [/db/EIGV](#db-eigv) | Eigenvalue Analysis Control（特征值分析控制） | |
| 6 | [/db/EIGV-M1](#db-eigv-m1) | Eigenvalue Analysis Control（特征值分析控制） | Hyper-S |
| 7 | [/db/HHCT](#db-hhct) | Heat of Hydration Analysis Control（水化热分析控制） | |
| 8 | [/db/HHCT-M1](#db-hhct-m1) | Heat of Hydration Analysis Control（水化热分析控制） | Hyper-S |
| 9 | [/db/MVCT](#db-mvct) | Moving Load Analysis Control（移动荷载分析控制） | |
| 10 | [/db/MVCTch](#db-mvctch) | Moving Load Analysis Control – China（移动荷载分析控制 – 中国） | |
| 11 | [/db/MVCTid](#db-mvctid) | Moving Load Analysis Control – India（移动荷载分析控制 – 印度） | |
| 12 | [/db/MVCTbs](#db-mvctbs) | Moving Load Analysis Control – BS（移动荷载分析控制 – BS） | |
| 13 | [/db/MVCTtr](#db-mvcttr) | Moving Load Analysis Control – Transverse（移动荷载分析控制 – 横向） | |
| 14 | [/db/SMCT](#db-smct) | Settlement Analysis Control Data（沉降分析控制数据） | |
| 15 | [/db/NLCT](#db-nlct) | Nonlinear Analysis Control Data（非线性分析控制数据） | |
| 16 | [/db/NLCT-M1](#db-nlct-m1) | Nonlinear Analysis Control（非线性分析控制） | Hyper-S |
| 17 | [/db/STCT](#db-stct) | Construction Stage Analysis Control Data（施工阶段分析控制数据） | |
| 18 | [/db/STCT-M1](#db-stct-m1) | Construction Stage Analysis Control Data（施工阶段分析控制数据） | Hyper-S |
| 19 | [/db/BCCT](#db-bcct) | Boundary Change Assignment（边界变更分配） | |
| 20 | [/db/BCGD-M1](#db-bcgd-m1) | Define Boundary Combination（定义边界组合） | Hyper-S |
| 21 | [/db/BCGA-M1](#db-bcga-m1) | Assign Boundary Combination（分配边界组合） | Hyper-S |

---

## 1. /db/ACTL — Main Control Data（主控制数据）<a id="db-actl"></a>

定义分析的基本控制数据。设置自动约束、迭代次数、收敛容差等。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/ACTL` | 创建主控制数据 |
| GET | `{base_url}/db/ACTL` | 查询 |
| PUT | `{base_url}/db/ACTL/{id}` | 修改 |
| DELETE | `{base_url}/db/ACTL/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 桁架/平面应力/实体单元的自动转动自由度约束 | `"ARDC"` | Boolean | false | Optional |
| 2 | 板单元的自动法向转动约束 | `"ANRC"` | Boolean | false | Optional |
| 3 | 应力计算时考虑截面刚度折减系数 | `"CSECF"` | Boolean | false | Optional |
| 4 | 将从节点的反力传递给主节点 | `"TRS"` | Boolean | false | Optional |
| 5 | 计算等效梁应力（Von-Mises 和最大剪应力） | `"BMSTRESS"` | Boolean | false | Optional |
| 6 | 计算截面刚度时考虑钢筋 | `"CRBAR"` | Boolean | false | Optional |
| 7 | 为计算内力/应力而变更变截面的局部坐标轴 | `"CLATS"` | Boolean | false | Optional |
| 8 | 迭代次数 / 荷载工况 | `"ITER"` | Number | - | Required |
| 9 | 收敛容差 | `"TOL"` | Number | - | Required |

> ⚠️ **仅 ja 语言版本中存在的第 10 个字段 `ACWC` — 尚未收录（2026-09-24 确认）。** 原文文章（id `35409287717657`）的**日文译本于 2026-09-24 更新**，新增了 `| 5 | Auto Constraint for Wall Elements Connectivity | "ACWC" | Boolean | false | Optional |` 行（ja 10 行 / en-us·ko 9 行）。在 ja 中该行插入到第 5 位，原来的第 5~9 项顺延为第 6~10 项。
>
> | 语言版本 | 最后编辑 | 表格行数 | `ACWC` |
> | --- | --- | --- | --- |
> | ja | 2026-09-24 | 10 | 有（第 5 行） |
> | en-us | 2025-11-04 | 9 | 无 |
> | ko | 2025-09-17 | 9 | 无 |
>
> 本仓库以 en-us 为准，因此**上表保持 9 行不变。**
>
> en-us·ko 表中没有的字段究竟是遗漏，还是仅适用于 ja 的字段，仅凭官方文档无法判断，因此只在此注释中记录。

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

### Python 示例代码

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

## 2. /db/ACTL-M1 — Main Control Data (Hyper-S)（主控制数据 (Hyper-S)）<a id="db-actl-m1"></a>

用于 Hyper-S (MEC) 求解器的主控制数据。以嵌套对象形式包含拉/压桁架单元（Tension/Compression Truss）的高级非线性参数（`TCELEM`）。

> **Active Methods**：`GET, PUT, DELETE`（不支持 POST）。原文中没有说明为何没有 POST — ⚠️ 2026-08-30 确认：此前曾以“自动创建默认记录”为依据添加说明，但原文任何位置都没有这样的说明，确认为无依据的推测，故予以删除。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| GET | `{base_url}/db/ACTL-M1` | 查询 |
| PUT | `{base_url}/db/ACTL-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/ACTL-M1/{id}` | 删除 |

### 参数 — 基本设置

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 自动转动自由度约束 | `"ARCD"` | Boolean | true | Optional |
| 2 | 自动法向转动约束 | `"ANRC"` | Boolean | true | Optional |
| 3 | 考虑截面刚度折减系数 | `"CSECF"` | Boolean | false | Optional |
| 4 | 截面刚度考虑钢筋 | `"CRBAR"` | Boolean | false | Optional |
| 5 | 将反力传递给主节点 | `"TRS"` | Boolean | true | Optional |
| 6 | 变更变截面的局部坐标轴 | `"CLATS"` | Boolean | false | Optional |
| 7 | 计算等效梁应力 | `"BMSTRESS"` | Boolean | false | Optional |
| 8 | 实体单元经典公式 | `"CLFORM"` | Boolean | false | Optional |
| 9 | 梁截面特性变化 · 常数: CONSTANT · 变化: CHANGE | `"BSCHG"` | String (enum) | "CHANGE" | Optional |
| 10 | 考虑索单元的初始拉力 | `"CABINIT"` | Boolean | true | Optional |
| 11 | 拉/压桁架单元 | `"TCELEM"` | Object | - | Optional |

### 参数 — TCELEM 对象（拉/压桁架）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 增量数 | `"NUMINC"` | Integer | 1 | Optional |
| 2 | 中间输出请求 · 每个增量: EVERY · 最后一个增量: LAST | `"INTOUT"` | String (enum) | "LAST" | Optional |
| 3 | 位移 | `"CONVERGENCE"` | Object | - | Optional |

**CONVERGENCE 对象** — `DISPL`（位移 U）/ `LOAD`（荷载 P）/ `WORK`（功 W），各自包含：

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"OPT_USE"` | Boolean | 是否使用该准则 |
| `"VALUE"` | Number | 容差（OPT_USE = true 时必填） |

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

### Python 示例代码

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

## 3. /db/PDEL — P-Delta Analysis Control（P-Delta 分析控制）<a id="db-pdel"></a>

定义 P-Delta（2 阶效应）分析控制数据。设置迭代次数、收敛容差和目标荷载工况。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/PDEL` | 创建 P-Delta 控制 |
| GET | `{base_url}/db/PDEL` | 查询 |
| PUT | `{base_url}/db/PDEL/{id}` | 修改 |
| DELETE | `{base_url}/db/PDEL/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 迭代次数 | `"ITER"` | Number | - | Required |
| 2 | 收敛容差 | `"TOL"` | Number | 0 | Optional |
| 3 | 荷载工况 · 以对象形式输入数据 | `"PDEL_CASES"` | Array [Object] | - | **Required** |
| (1) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (2) | 比例系数 | `"FACTOR"` | Number | - | Required |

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

### Python 示例代码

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

## 4. /db/BUCK — Buckling Analysis Control（屈曲分析控制）<a id="db-buck"></a>

定义屈曲（Buckling）分析控制数据。设置模态数、荷载系数范围、Sturm Sequence 检查和屈曲组合。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/BUCK` | 创建屈曲控制 |
| GET | `{base_url}/db/BUCK` | 查询 |
| PUT | `{base_url}/db/BUCK/{id}` | 修改 |
| DELETE | `{base_url}/db/BUCK/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 模态数 | `"MODE_NUM"` | Integer | - | Required |
| 2 | 荷载系数范围类型 · 仅正值: true · 搜索: false | `"OPT_POSITIVE"` | Boolean | false | Optional |
| 3 | 搜索起点 · "OPT_POSITIVE" 为 false 时 | `"LOAD_FACTOR_FROM"` | Number | 0 | Optional |
| 4 | 搜索终点 · "OPT_POSITIVE" 为 false 时 | `"LOAD_FACTOR_TO"` | Number | 0 | Optional |
| 5 | 检查 Sturm Sequence | `"OPT_STURM_SEQ"` | Boolean | false | Optional |
| 6 | 框架几何刚度选项 · 仅考虑轴向 | `"OPT_CONSIDER_AXIAL_ONLY"` | Boolean | false | Optional |
| 7 | 荷载工况 · 以对象形式输入数据 | `"ITEMS"` | Array [Object] | - | **Required** |
| (1) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (2) | 比例系数 | `"FACTOR"` | Number | 0 | Optional |
| (3) | 荷载类型 · 变量: 0 · 常量: 1 | `"LOAD_TYPE"` | Integer | 0 | Optional |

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

### Python 示例代码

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

## 5. /db/EIGV — Eigenvalue Analysis Control（特征值分析控制）<a id="db-eigv"></a>

定义特征值（Eigenvalue）分析控制数据。参数随分析类型（`TYPE`）而异：Subspace Iteration（`EIGEN`）、Lanczos（`LANCZOS`）、Ritz Vectors（`RITZ`）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/EIGV` | 创建特征值控制 |
| GET | `{base_url}/db/EIGV` | 查询 |
| PUT | `{base_url}/db/EIGV/{id}` | 修改 |
| DELETE | `{base_url}/db/EIGV/{id}` | 删除 |

### 参数 — 通用

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 分析类型（Subspace Iteration: `"EIGEN"` / Lanczos: `"LANCZOS"` / Ritz Vectors: `"RITZ"`） | `"TYPE"` | String | - | Required |

### 参数 — Eigen Vectors（Subspace Iteration，`TYPE = "EIGEN"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 频率数 | `"iFREQ"` | Integer | - | Required |
| 3 | 迭代次数 | `"iITER"` | Integer | - | Required |
| 4 | 子空间维数 | `"iDIM"` | Integer | 0 | Optional |
| 5 | 收敛容差 | `"TOL"` | Number | 0 | Optional |

### 参数 — Eigen Vectors（Lanczos，`TYPE = "LANCZOS"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 频率数 | `"iFREQ"` | Integer | - | Required |
| 3 | 关注的频率范围 | `"bMINMAX"` | Boolean | false | Optional |
| 4 | [Eigen Vectors - Lanczos] 搜索起点 [cps] · "bMINMAX" 为 true 时 · "FRMIN" < "FRMAX" | `"FRMIN"` | Number | - | **Required** |
| 5 | [Eigen Vectors - Lanczos] 搜索终点 [cps] · "bMINMAX" 为 true 时 · "FRMIN" < "FRMAX" | `"FRMAX"` | Number | - | **Required** |
| 6 | Sturm Sequence 检查 | `"bSTRUM"` | Boolean | false | Optional |

### 参数 — Ritz Vectors（`TYPE = "RITZ"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 包含 GL-link 力向量 | `"bINCNL"` | Boolean | false | Optional |
| 3 | 每个 GL-link 力的生成数 | `"iGNUM"` | Integer | - | Required |
| 4 | [Ritz Vectors] 荷载工况 · 以对象形式输入数据 | `"vRITZ"` | Array [Object] | - | **Required** |
| (1) | [Ritz Vectors] 荷载工况类型 · 地面加速度: "GROUND" · 一般: "CASE" | `"KIND"` | String | - | **Required** |
| (2) | [Ritz Vectors] 荷载工况名称 · 一般: 已定义的荷载工况名称 | `"CASE"` | String | - | Required |
| (3) | [Ritz Vectors] 荷载工况名称 · 地面加速度 X: "ACCX" · 地面加速度 Y: "ACCY" · 地面加速度 Z: "ACCZ" | `"GROUND"` | String | - | Required |
| (4) | 生成数 | `"iNOG"` | Integer | Blank | Optional |

> ⚠️ **2026-08-25 确认：** 原文 Specifications 表将第 (2) 项的 Key 仅写作 `"CASE"` 一个，把 General/Ground Acc. 两个分支混为一谈，但 JSON Schema 将 `CASE` 和 `GROUND` 声明为各自独立的属性，且原文示例和下方本地示例中的 Ground Acc. 项均使用 `"GROUND"` 键（表与其自身示例也相互矛盾）。按照示例·Schema 优先原则，将表拆分后予以更正（文章 id `35989224565273`）。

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

> ⚠️ **2026-08-25 确认：** 此前的示例中错误混入了 Subspace Iteration（`TYPE="EIGEN"`）专用字段 `iITER`/ `iDIM`/`TOL`（上方 Lanczos 参数表中也没有这些字段）。由于原文 Lanczos 示例中没有这些字段，故予以删除（文章 id `35989224565273`）。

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

### Python 示例代码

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

## 6. /db/EIGV-M1 — Eigenvalue Analysis Control (Hyper-S)（特征值分析控制 (Hyper-S)）<a id="db-eigv-m1"></a>

用于 Hyper-S (MEC) 求解器的特征值分析控制。UI 中的 Subspace Iteration 在 MEC 中已并入 Lanczos。分析类型为 `LANCZOS` 或 `RITZ`，并使用嵌套对象（`FREQ_RANGE`、`GLINK_VECTOR`、`RITZ_LOAD`）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| GET | `{base_url}/db/EIGV-M1` | 查询 |
| PUT | `{base_url}/db/EIGV-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/EIGV-M1/{id}` | 删除 |

### 参数 — 通用

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 特征向量 · 特征向量 (Lanczos): LANCZOS · Ritz 向量: RITZ | `"ANAL_TYPE"` | String (enum) | - | **Required** |

### 参数 — Lanczos（`ANAL_TYPE = "LANCZOS"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | [ANAL_TYPE = "LANCZOS" 时] 频率数 | `"FREQ_NO"` | Integer | - | **Required** |
| 3 | 关注的频率范围 | `"FREQ_RANGE"` | Object | - | Optional |
| (1) | 使用选项 | `"OPT_USE"` | Boolean | false | Required |
| (2) | [ANAL_TYPE = "LANCZOS" 时] 搜索起点 OPT_USE = true 时 | `"FREQ_MIN"` | Number | - | Optional |
| (3) | [ANAL_TYPE = "LANCZOS" 时] 搜索终点 OPT_USE = true 时 | `"FREQ_MAX"` | Number | - | Optional |
| 4 | Sturm Sequence 检查 | `"STURM_SEQ"` | Boolean | false | Optional |

> 官方 JSON Schema 约束：`FREQ_NO` 为 `"minimum": 1`、`"maximum": 1000`。

### 参数 — Ritz Vectors（`ANAL_TYPE = "RITZ"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 包含 GL-link 力向量 | `"GLINK_VECTOR"` | Object | - | Optional |
| (1) | 使用选项 | `"OPT_USE"` | Boolean | - | Required |
| (2) | 每个 GL-link 力向量的生成数 OPT_USE = true 时 | `"GLINK_NUMBER"` | Integer | - | Optional |
| 3 | [ANAL_TYPE = "RITZ" 时] 荷载工况 / 生成数 / 起始荷载向量 | `"RITZ_LOAD"` | Array [Object] | - | **Required** |
| (1) | [ANAL_TYPE = "RITZ" 时] 荷载工况类型 · 静力荷载工况 : LOAD · 地面加速度 : GROUND | `"TYPE"` | String (enum) | - | **Required** |
| (2) | [ANAL_TYPE = "RITZ" 时] 荷载工况名称 | `"LOAD_NAME"` | String | - | **Required** |
| (3) | 生成数 | `"NUM_OF_GEN"` | Integer | - | Required |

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

### Python 示例代码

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

## 7. /db/HHCT — Heat of Hydration Analysis Control（水化热分析控制）<a id="db-hhct"></a>

定义水化热（Heat of Hydration）分析控制数据。设置积分系数、初始温度、应力评估位置、徐变·收缩选项。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/HHCT` | 创建水化热控制 |
| GET | `{base_url}/db/HHCT` | 查询 |
| PUT | `{base_url}/db/HHCT/{id}` | 修改 |
| DELETE | `{base_url}/db/HHCT/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最终阶段 · 最后阶段: true · 其他阶段: false | `"FINAL_STAGE"` | Boolean | false | Optional |
| 2 | 水化热对应的施工阶段 · "FINAL_STAGE" 为 false 时 | `"STAGE_NAME"` | String | - | **Required** |
| 3 | 积分系数 | `"THETA"` | Number | 0 | Optional |
| 4 | 初始温度 | `"INIT_TEMP"` | Number | 0 | Optional |
| 5 | 单元应力评估 · 中心: "CENTER" · 高斯点: "GAUSS" · 节点: "NODAL" | `"EVAL"` | String | "CENTER" | Optional |
| 6 | 徐变与收缩选项 | `"OPT_IS_CREEP_SHRINKAGE"` | Boolean | false | Optional |
| 7 | 徐变与收缩 · 以对象形式输入数据 | `"ITEM"` | Object | - | Optional |
| (1) | 类型 · 徐变: "CREEP" · 收缩: "SHRINK" · 徐变与收缩: "BOTH" | `"TYPE"` | String | "CREEP" | Optional |
| (2) | 徐变计算方法 · 一般: 0 · 有效模量: 1 | `"CREEP_CALC_METHOD"` | Integer | 0 | Optional |
| (3) | [徐变计算方法 - 一般] 一般数据 | `"M_GENERAL"` | Object | - | Optional |
| i | 迭代次数 | `"ITER"` | Integer | 0 | Optional |
| ii | 容差 | `"TOL"` | Number | 0 | Optional |
| (3) | [徐变计算方法 - 有效模量] 有效模量数据 | `"M_EFF_MOD"` | Object | - | **Required** |
| i | Phi1 | `"PHI1"` | Number | - | Required |
| ii | Day1 | `"DAY1"` | Integer | - | Required |
| iii | Phi2 | `"PHI2"` | Number | - | Required |
| iv | Day2 | `"DAY2"` | Integer | - | Required |
| 8 | 使用时间与温度等效龄期 | `"OPT_USE_EQUI_AGE"` | Boolean | false | Optional |
| 9 | 包含自重荷载 | `"OPT_INCL_SELF_WEIGHT"` | Boolean | false | Optional |
| 10 | 自重系数 | `"SELF_WEIGHT_FACTOR"` | Number | 0 | Optional |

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

### Python 示例代码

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
**OM 原文新增字段 — Heat of Hydration Analysis Control ([35989317531417](https://support.midasuser.com/hc/en-us/articles/35989317531417))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅存在于 Schema·请求示例中的 Key（可能包含原文笔误）：`OPT_USE_CREEP_SHRINKAGE`

<!-- /om-fields -->


---

## 8. /db/HHCT-M1 — Heat of Hydration Analysis Control (Hyper-S)（水化热分析控制 (Hyper-S)）<a id="db-hhct-m1"></a>

用于 Hyper-S (MEC) 求解器的水化热分析控制。新增了迭代次数（`ITER`）和收敛准则（`CONVERGENCE`）对象。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| GET | `{base_url}/db/HHCT-M1` | 查询 |
| PUT | `{base_url}/db/HHCT-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/HHCT-M1/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最终阶段 · 最后阶段: true · 其他阶段: false | `"FINAL_STAGE"` | boolean (enum) | true | Optional |
| 2 | [FINAL_STAGE = false 时] 阶段名称 | `"STAGE_NAME"` | String | - | **Required** |
| 3 | 初始温度 | `"INIT_TEMP"` | Number | 20 | Optional |
| 4 | [FINAL_STAGE = false 时] 单元应力评估 · 中心: CENTER · 高斯点: GAUSS · 节点: NODAL | `"EVAL"` | String (enum) | "GAUSS" | Optional |
| 5 | 徐变与收缩 | `"OPT_IS_CREEP_SHRINKAGE"` | Boolean | true | Optional |
| 6 | [OPT_IS_CREEP_SHRINKAGE = true 时] 徐变与收缩设置 | `"ITEM"` | Object | - | **Required** |
| (1) | [OPT_IS_CREEP_SHRINKAGE = true 时] 徐变与收缩类型 · 徐变: CREEP · 收缩: SHRINKAGE · 徐变与收缩: BOTH | `"TYPE"` | String (enum) | "BOTH" | Optional |
| (2) | [OPT_IS_CREEP_SHRINKAGE = true 时] 徐变计算方法 · 一般: 0 · 有效模量: 1 | `"CREEP_CALC_METHOD"` | Integer (enum) | 0 | Optional |
| (3) | [OPT_IS_CREEP_SHRINKAGE = true 时] 有效模量输入参数 CREEP_CALC_METHOD = 1 时 | `"M_EFF_MOD"` | Object | - | **Required** |
| a | phi 1 | `"PHI1"` | Number | - | Required |
| b | day 1 | `"DAY1"` | Integer | - | Required |
| c | phi 2 | `"PHI2"` | Number | - | Required |
| d | day 2 | `"DAY2"` | Integer | - | Required |
| 7 | 使用时间与温度等效龄期 | `"OPT_USE_EQUI_AGE"` | Boolean | true | Optional |
| 8 | 包含自重荷载 | `"OPT_INCL_SELF_WEIGHT"` | Boolean | false | Optional |
| 9 | [OPT_INCL_SELF_WEIGHT = true 时] 自重系数 | `"SELF_WEIGHT_FACTOR"` | Number | - | **Required** |
| 10 | 每个增量的最大迭代次数 | `"ITER"` | Integer | 50 | Optional |
| 11 | [OPT_INCL_SELF_WEIGHT = true 时] 收敛准则 / 误差容差 DISP、LOAD、WORK 中至少需要一个。 | `"CONVERGENCE"` | Object | - | Optional |
| (1) | 位移 (U) | `"DISP"` | Object | - | Optional |
| (2) | 荷载 (P) | `"LOAD"` | Object | - | Optional |
| (3) | 功 (W) | `"WORK"` | Object | - | Optional |
| a | 使用选项 | `"OPT_CHECK"` | Boolean | - | Required |
| b | 容差（`OPT_CHECK` 为 true 时） | `"VALUE"` | Number | - | Required |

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

### Python 示例代码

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

## 9. /db/MVCT — Moving Load Analysis Control（移动荷载分析控制）<a id="db-mvct"></a>

定义移动荷载（Moving Load）分析控制数据。设置分析方法、影响线生成点、板/框架/连接的结果选项，以及计算过滤器（反力/位移/构件内力/连接）。

> **¹⁾** `METHOD`（Analysis Method）为 MIDAS Civil NX 专用项。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCT` | 创建移动荷载控制 |
| GET | `{base_url}/db/MVCT` | 查询 |
| PUT | `{base_url}/db/MVCT/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCT/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 分析方法 ¹⁾ · 精确: "EXACT" · 枢轴: "PIVOT" · 快速: "QUICK" | `"METHOD"` | String | "EXACT" | Optional |
| 2 | 荷载点选择 ¹⁾ · 与影响线相关的点: "INF" · 所有点: "ALL" | `"POINT"` | String | - | **Required** |
| 3 | 影响线生成点 · 数量/线单元: 0 · 点间距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 4 | 数量/线单元 · "iIGP" 为 0 时 | `"iIGPN"` | Integer | - | **Required** |
| 5 | 点间距 · "iIGP" 为 1 时 | `"DIST"` | Number | - | **Required** |
| 6 | [分析结果 - 板] 选项 · 中心: "CENTER" · 中心 + 节点: "NODAL" | `"PLATE"` | String | - | **Required** |
| 7 | [分析结果 - 板] 应力 · 启用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 8 | [分析结果 - 板] 同时内力 · 启用/禁用 | `"bCONCURRENT"` | Boolean | false | Optional |
| 9 | [分析结果 - 框架] 选项 · 一般: "NORMAL" · 一般 + 同时内力/应力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 10 | [分析结果 - 框架] 组合应力 · 启用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 11 | [分析结果 - 连接] 连接选项 · 弹性/一般连接的同时内力 | `"bCONCLINK"` | Boolean | false | Optional |
| 12 | [计算过滤器 - 反力] 反力 · 启用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 13 | [计算过滤器 - 反力] 选项 · 全部: false · 结构组: true | `"bRG"` | Boolean | false | Optional |
| 14 | [计算过滤器 - 反力] 结构组名称 · "bRG" 为 true 时 | `"RGN"` | String | - | **Required** |
| 15 | [计算过滤器 - 位移] 位移 · 启用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 16 | [计算过滤器 - 位移] 选项 · 全部: false · 结构组: true | `"bDG"` | Boolean | false | Optional |
| 17 | [计算过滤器 - 位移] 结构组名称 · "bDG" 为 true 时 | `"DGN"` | String | - | **Required** |
| 18 | [计算过滤器 - 内力/弯矩] 内力/弯矩 · 启用/禁用 | `"bFM"` | Boolean | false | Optional |
| 19 | [计算过滤器 - 内力/弯矩] 选项 · 全部: false · 结构组: true | `"bFG"` | Boolean | false | Optional |
| 20 | [计算过滤器 - 内力/弯矩] 结构组名称 · "bFG" 为 true 时 | `"FGN"` | String | - | **Required** |
| 21 | [计算过滤器 - 弹性/一般连接] 弹性/一般连接 · 启用/禁用 | `"bL"` | Boolean | false | Optional |
| 22 | [计算过滤器 - 弹性/一般连接] 选项 · 全部: false · 边界组: true | `"bLG"` | Boolean | false | Optional |
| 23 | [计算过滤器 - 弹性/一般连接] 边界组名称 · "bLG" 为 true 时 | `"LGN"` | String | - | **Required** |

> 应用 **Russia 规范**时的附加参数：`MATTYPE`、`BRIDGETYPE`、`AKMATTYPE`、`AKBRIDGETYPE`（Integer）、`MINFACTS2`（Number，最小系数）、`MAXV`（Integer，最大连续车辆数）、`INCV`（Integer，车辆增量）、`MAXSPACE`（Number，列车最大间距）。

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

### Python 示例代码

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

## 10. /db/MVCTch — Moving Load Analysis Control – China（移动荷载分析控制 – 中国）<a id="db-mvctch"></a>

中国规范（JTG 等）专用的移动荷载分析控制。包含冲击系数（`bIF`）、规范类型、自振频率方法、频率数据（`FREQ`）、桥梁数据（`BRIDGE1`）等。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTch` | 创建 |
| GET | `{base_url}/db/MVCTch` | 查询 |
| PUT | `{base_url}/db/MVCTch/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTch/{id}` | 删除 |

### 参数 — 基本（与 MVCT 通用的结果选项）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 荷载点选择 · 与影响线相关的点: "INF" · 所有点: "ALL" | `"POINT"` | String | - | **Required** |
| 2 | 影响线生成点 · 数量/线单元: 0 · 点间距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 3 | 数量/线单元 · "iIGP" 为 0 时 | `"UNUMT"` | Integer | - | **Required** |
| 4 | 点间距 · "iIGP" 为 1 时 | `"DIST"` | Number | - | **Required** |
| 5 | [分析结果 - 板] 选项 · 中心: "CENTER" · 中心 + 节点: "NODAL" | `"PLATE"` | String | - | **Required** |
| 6 | [分析结果 - 板] 应力 · 启用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 7 | [分析结果 - 框架] 选项 · 一般: "NORMAL" · 一般 + 同时内力/应力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 8 | [分析结果 - 框架] 组合应力 · 启用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 9 | [计算过滤器 - 反力] 反力 · 启用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 10 | [计算过滤器 - 反力] 选项 · 全部: false · 结构组: true | `"bRG"` | Boolean | false | Optional |
| 11 | [计算过滤器 - 反力] 结构组名称 · "bRG" 为 true 时 | `"RGN"` | String | - | **Required** |
| 12 | [计算过滤器 - 位移] 位移 · 启用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 13 | [计算过滤器 - 位移] 选项 · 全部: false · 结构组: true | `"bDG"` | Boolean | false | Optional |
| 14 | [计算过滤器 - 位移] 结构组名称 · "bDG" 为 true 时 | `"DGN"` | String | - | **Required** |
| 15 | [计算过滤器 - 内力/弯矩] 弹性/一般连接 · 启用/禁用 | `"bFM"` | Boolean | false | Optional |
| 16 | [计算过滤器 - 内力/弯矩] 选项 · 全部: false · 边界组: true | `"bFG"` | Boolean | false | Optional |
| 17 | [计算过滤器 - 内力/弯矩] 边界组名称 · "bLG" 为 true 时 | `"FGN"` | String | - | **Required** |
| 18 | [计算过滤器 - 弹性/一般连接] 弹性/一般连接 · 启用/禁用 | `"bL"` | Boolean | false | Optional |
| 19 | [计算过滤器 - 弹性/一般连接] 选项 · 全部: false · 边界组: true | `"bLG"` | Boolean | false | Optional |
| 20 | [计算过滤器 - 弹性/一般连接] 边界组名称 · "bLG" 为 true 时 | `"LGN"` | String | - | **Required** |

### 参数 — 冲击系数（Impact Factor）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 21 | 冲击系数 · 启用/禁用 | `"bIF"` | Boolean | false | Optional |
| 22 | 规范类型（`0`=JTG D60-2015/JTG04 / `1`=其他规范 / `2`=TB 10002-2017 / `3`=Q/CR 9300-2018） | `"iCODETYPE"` | Integer | - | Required |
| 23 | [规范类型为 JTG D60-2015/JTG04 时] 自振频率方法 · 用户输入: 0 · 简支梁: 1 · 连续梁: 2 · 拱桥: 3 · 斜拉桥: 4 · 悬索桥: 5 | `"iNFM"` | Integer | - | **Required** |
| 24 | 跨度（`0`=按车道输入的跨度 / `1`=按影响线的加载长度） | `"iSLCM"` | Integer | - | Required |
| 25 | 车辆荷载等级 · 启用/禁用 | `"bBC"` | Boolean | false | Optional |
| 26 | 车辆荷载等级类型（`0`=I 级 / `1`=II 级） | `"iBC"` | Integer | 0 | Required |
| 27 | [规范类型为 JTG D60-2015/JTG04 时] 自振频率数据 | `"FREQ"` | Object | - | **Required** |
| 28 | [规范类型为其他规范时] 桥梁数据 | `"BRIDGE1"` | Object | - | **Required** |
| 29 | [规范类型为 TB 10002-2017 或 Q/CR 8200-2018 时] 桥梁数据 | `"BRIDGE2"` | Object | - | **Required** |

> ⚠️ **2026-08-25 确认：** `iCODETYPE`/`iNFM`/`iSLCM`/`iBC` 这 4 个字段在原文 Specifications 表中均有 enum 值列表，但此前文档中遗漏了；Required 与否实际上也是（有条件的）Required，却被错误地记为 Optional。`BRIDGE2` 对象（仅适用于 TB 10002-2017/Q·CR 9300-2018 规范）整体遗漏，已在下方新增单独的表格（文章 id `35989644995609`）。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `RC_bCASE2` 类型（文档 `Boolean (기본 false)`，官方表 `Boolean`）— 该表中没有填写 false 默认值的栏，若从类型中去掉默认值标注，信息就会丢失。
> - `STL_bCASE2` 类型（文档 `Boolean (기본 false)`，官方表 `Boolean`）— 该表中没有填写 false 默认值的栏，若从类型中去掉默认值标注，信息就会丢失。
> - `bCHECK` 类型（文档 `Boolean (기본 false)`，官方表 `Boolean`）— 该表中没有填写 false 默认值的栏，若从类型中去掉默认值标注，信息就会丢失。
> - `bLFAI` 类型（文档 `Boolean (기본 false)`，官方表 `Boolean`）— 该表中没有填写 false 默认值的栏，若从类型中去掉默认值标注，信息就会丢失。
> - `bLENGTH` 类型（文档 `Boolean (기본 false)`，官方表 `Boolean`）— 该表中没有填写 false 默认值的栏，若从类型中去掉默认值标注，信息就会丢失。

**FREQ 对象主要键**（按桥型的频率计算参数）：

| Key | 说明 | Key | 说明 |
|-----|------|-----|------|
| `"USER_F"` | f [Hz] | `"SBEM_L"`/`"SBEM_E"`/`"SBEM_IC"`/`"SBEM_MC"` | 简支梁 L/E/Ic/mc |
| `"CBEM_A"`/`"CBEM_B"`/`"CBEM_L"`/`"CBEM_E"`/`"CBEM_IC"`/`"CBEM_MC"` | 连续梁 a/b/L/E/Ic/mc | `"iARCH_TYPE"` | 拱桥形式 |
| `"ARCH_N"`/`"ARCH_F"`/`"ARCH_L"`/`"ARCH_E"`/`"ARCH_IC"`/`"ARCH_MC"` | 拱桥 n/f/L/E/Ic/mc | `"CABL_A"`/`"CABL_L"` | 斜拉桥 a/L |
| `"SUSP_L"`/`"SUSP_E"`/`"SUSP_I"`/`"SUSP_HG"`/`"SUSP_M"` | 悬索桥 L/E/I/Hg/m | | |

**BRIDGE1 对象 — 按 `"BTYPE"`（Bridge Type：`"RC"` / `"STEEL"` / `"MBRG"`（Old Urban Bridge）/ `"TRAIN"`（Train·Subway））划分的字段：**

| Key | 说明 | 值类型 |
| --- | --- | --- |
| `"RC_C1L1"`/`"RC_C1F1"`/`"RC_C1L2"`/`"RC_C1F2"` | RC — Case 1 L1/F1/L2/F2 | Number |
| `"RC_bCASE2"` | RC — 是否使用 Case 2 | Boolean (기본 false) |
| `"RC_C2L1"`/`"RC_C2F1"`/`"RC_C2L2"`/`"RC_C2F2"` | RC — Case 2 L1/F1/L2/F2（`RC_bCASE2`=true 时） | Number |
| `"RC_GROUP"` | RC — 结构组名称 | String |
| `"STL_C1V1"`/`"STL_C1V2"` | Steel — Case 1 V1/V2 | Number |
| `"STL_bCASE2"` | Steel — 是否使用 Case 2 | Boolean (기본 false) |
| `"STL_C2V1"`/`"STL_C2V2"` | Steel — Case 2 V1/V2（`STL_bCASE2`=true 时） | Number |
| `"STL_GROUP"` | Steel — 结构组名称 | String |
| `"MBRG_RL1"`/`"MBRG_RF1"`/`"MBRG_RL2"`/`"MBRG_RF2"`/`"MBRG_RF3"`/`"MBRG_RF4"` | Old Urban Bridge — 车道荷载冲击系数 L1/F1/L2/F2/F3/F4 | Number |
| `"MBRG_CF1"`/`"MBRG_CF2"`/`"MBRG_CF3"` | Old Urban Bridge — 车辆荷载冲击系数 F1/F2/F3 | Number |
| `"TRAIN_SUB_TYPE"` | Train — Sub-Type（`"SIMPLE"`/`"COMPOSITE"`/`"RCCONC"`/`"RCARCH"`） | String |
| `"TRAIN_NUMERATOR"`/`"TRAIN_DENOMINATOR"` | Train — Value 1 / Value 2 | Number |
| `"TRAIN_H"` | Train — Surcharge Thickness（仅限 `TRAIN_SUB_TYPE="RCCONC"`） | Number |
| `"TRAIN_bCLSL"` | Train — Apply Loaded Span Length（仅限 `RCCONC`，`0`=不考虑/`1`=考虑） | Integer |
| `"TRAIN_LAMBDA"`/`"TRAIN_F"` | Train — Lambda / f（仅限 `RCARCH`） | Number |
| `"TRAIN_bALSL"` | Train — Apply Loaded Span Length（仅限 `RCARCH`，`0`=不考虑/`1`=考虑） | Integer |
| `"TRAIN_GROUP"` | Train — 结构组名称 | String |

**BRIDGE2 对象**（仅适用于 `iCODETYPE`=2 TB 10002-2017 / 3 Q·CR 9300-2018）— 按 `"BTYPE"`（Bridge Type：`"RAILWAY"`（Passenger-Freight Mixed Line·Heavy Haul Railway Bridge）/ `"RAILBRG"`（High Speed· Intercity Railway Bridge）/ `"RAILCUL"`（High Speed·Intercity Railway Culvert））划分的字段：

| Key | 说明 | 值类型 |
| --- | --- | --- |
| `"METHOD"` | RAILWAY — Sub-Type（`"SIMPLE"`/`"COMPOSITE"`/`"RCCONC"`/`"RCARCH"`） | String |
| `"SIMPLE_U"`/`"SIMPLE_L"` | RAILWAY（`METHOD="SIMPLE"`）— Value 1/2 | Number |
| `"COMPO_U"`/`"COMPO_L"` | RAILWAY（`METHOD="COMPOSITE"`）— Value 1/2 | Number |
| `"CONC_U"`/`"CONC_L"`/`"CONC_H"` | RAILWAY（`METHOD="RCCONC"`）— Value 1/2，Surcharge Thickness | Number |
| `"ARCH_U"`/`"ARCH_L"`/`"ARCH_LAMBDA"`/`"ARCH_F"` | RAILWAY（`METHOD="RCARCH"`）— Value 1/2，Lambda，f | Number |
| `"bCHECK"` | RAILWAY（`RCCONC`/`RCARCH`）— 是否 Apply Loaded Span Length | Boolean (기본 false) |
| `"GROUP"` | RAILWAY（`RCCONC`/`RCARCH`）— 结构组名称 | String |
| `"MU1"`/`"MU2"`/`"MU3"` | RAILBRG·RAILCUL 通用 — 用于计算 mu 的 Value 1/2/3 | Number |
| `"bLFAI"` | RAILBRG·RAILCUL 通用 — 是否 Apply Loaded Span Length | Boolean (기본 false) |
| `"LFAI"` | RAILBRG·RAILCUL 通用 — Lfai（`bLFAI`=false 时） | Number |
| `"bCHECK"` | 仅限 RAILBRG — Apply Loaded Span Length（`bLFAI`=true 时） | Boolean (기본 false) |
| `"bLENGTH"` | 仅限 RAILCUL — Apply Loaded Span Length（`bLFAI`=true 时） | Boolean (기본 false) |
| `"MUR1"`/`"MUR2"`/`"MUR3"` | 仅限 RAILCUL — 用于计算 mu Reduction 的 Value 1/2/3 | Number |
| `"HC"` | 仅限 RAILCUL — Surcharge Thickness | Number |
| `"GROUP"` | RAILBRG·RAILCUL 通用 — 结构组名称 | String |

> `BRIDGE2.bCHECK`/`GROUP` 键在 RAILWAY 分支与 RAILBRG 分支中同名（原文表中也以相同 Key 重复使用）— 请通过 `BTYPE` 区分分支后再解读。

### Request Body（摘要示例）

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

### Python 示例代码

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

## 11. /db/MVCTid — Moving Load Analysis Control – India（移动荷载分析控制 – 印度）<a id="db-mvctid"></a>

印度规范（IRC/IRS）专用的移动荷载分析控制。包含冲击/CDA 计算用的桥梁类型、铁路桥信息（轨道、轨枕宽度、填土深度）等。计算过滤器的组键使用 `*GP` 后缀。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTid` | 创建 |
| GET | `{base_url}/db/MVCTid` | 查询 |
| PUT | `{base_url}/db/MVCTid/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTid/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 影响线生成点 · 数量/线单元: 0 · 点间距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 2 | 数量/线单元 · "iIGP" 为 0 时 | `"UNUMT"` | Integer | - | **Required** |
| 3 | 点间距 · "iIGP" 为 1 时 | `"DIST"` | Number | - | **Required** |
| 4 | [分析结果 - 板] 选项 · 中心: "CENTER" · 中心 + 节点: "NODAL" | `"PLATE"` | String | - | **Required** |
| 5 | [分析结果 - 板] 应力 · 启用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 6 | [分析结果 - 框架] 选项 · 一般: "NORMAL" · 一般 + 同时内力/应力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 7 | [分析结果 - 框架] 组合应力 · 启用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 8 | [计算过滤器 - 反力] 反力 · 启用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 9 | 反力选项（全部/组） | `"bRGP"` | Boolean | false | Optional |
| 10 | 反力组名称 | `"RGP"` | String | - | Required |
| 11 | [计算过滤器 - 位移] 位移 · 启用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 12 | 位移选项（全部/组） | `"bDGP"` | Boolean | false | Optional |
| 13 | 位移组名称 | `"DGP"` | String | - | Required |
| 14 | [计算过滤器 - 内力/弯矩] 内力/弯矩 · 启用/禁用 | `"bFM"` | Boolean | false | Optional |
| 15 | [计算过滤器 - 内力/弯矩] 选项 · 全部: false · 结构组: true | `"bFGP"` | Boolean | false | Optional |
| 16 | [计算过滤器 - 内力/弯矩] 结构组名称 · "bFG" 为 true 时 | `"FGP"` | String | - | **Required** |
| 17 | [计算过滤器 - 弹性/一般连接] 弹性/一般连接 · 启用/禁用 | `"bL"` | Boolean | false | Optional |
| 18 | [计算过滤器 - 弹性/一般连接] 选项 · 全部: false · 边界组: true | `"bLG"` | Boolean | false | Optional |
| 19 | [计算过滤器 - 弹性/一般连接] 边界组名称 · "bLG" 为 true 时 | `"LGP"` | String | - | **Required** |
| 20 | [冲击/CDA 计算] 桥梁类型 · 钢: 0 · RC: 1 | `"BRIDGE"` | Integer | 0 | Optional |
| 21 | [铁路桥信息] 轨道 · 单线: 0 · 双线: 1 · 多线: 2 | `"TRACKS"` | Integer | 0 | Optional |
| 22 | [铁路桥信息] 轨枕宽度类型 · 类型 1: 0 · 类型 2: 1 · 用户: 2 | `"WIDTHTYPE"` | Integer | 0 | Optional |
| 23 | 用户定义的轨枕宽度 | `"WIDTH"` | Number | 0 | Optional |
| 24 | 填土深度 | `"DEPTH"` | Number | 0 | Optional |
| 25 | 最大连续车辆数 | `"VHMAX"` | Integer | - | Required |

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

### Python 示例代码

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

## 12. /db/MVCTbs — Moving Load Analysis Control – BS（移动荷载分析控制 – BS）<a id="db-mvctbs"></a>

英国规范（BS 5400 / BD 37/01 / CS 454）专用的移动荷载分析控制。另外还需指定标准车道（Notional Lanes）数。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTbs` | 创建 |
| GET | `{base_url}/db/MVCTbs` | 查询 |
| PUT | `{base_url}/db/MVCTbs/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTbs/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 影响线生成点 · 数量/线单元: 0 · 点间距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 2 | 数量/线单元 · "iIGP" 为 0 时 | `"UNUMT"` | Integer | - | **Required** |
| 3 | 点间距 · "iIGP" 为 1 时 | `"DIST"` | Number | - | **Required** |
| 4 | [分析结果 - 板] 选项 · 中心: "CENTER" · 中心 + 节点: "NODAL" | `"PLATE"` | String | - | **Required** |
| 5 | [分析结果 - 板] 应力 · 启用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 6 | [分析结果 - 板] 同时内力 · 启用/禁用 | `"bCONCURRENT"` | Boolean | false | Optional |
| 7 | [分析结果 - 框架] 选项 · 一般: "NORMAL" · 一般 + 同时内力/应力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 8 | [分析结果 - 框架] 组合应力 · 启用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 9 | [计算过滤器 - 反力] 反力 · 启用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 10 | [计算过滤器 - 反力] 选项 · 全部: false · 结构组: true | `"bRGP"` | Boolean | false | Optional |
| 11 | [计算过滤器 - 反力] 结构组名称 · "bRG" 为 true 时 | `"RGP"` | String | - | **Required** |
| 12 | [计算过滤器 - 位移] 位移 · 启用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 13 | 位移选项（全部/组） | `"bDGP"` | Boolean | false | Optional |
| 14 | 位移组名称 | `"DGP"` | String | - | Required |
| 15 | [计算过滤器 - 内力/弯矩] 内力/弯矩 · 启用/禁用 | `"bFM"` | Boolean | false | Optional |
| 16 | [计算过滤器 - 内力/弯矩] 选项 · 全部: false · 结构组: true | `"bFGP"` | Boolean | false | Optional |
| 17 | [计算过滤器 - 内力/弯矩] 结构组名称 · "bFG" 为 true 时 | `"FGP"` | String | - | **Required** |
| 18 | [计算过滤器 - 弹性/一般连接] 弹性/一般连接 · 启用/禁用 | `"bL"` | Boolean | false | Optional |
| 19 | [计算过滤器 - 弹性/一般连接] 选项 · 全部: false · 边界组: true | `"bLG"` | Boolean | false | Optional |
| 20 | [计算过滤器 - 弹性/一般连接] 边界组名称 · "bLG" 为 true 时 | `"LGP"` | String | - | **Required** |
| 21 | [标准车道数] HA 车道系数 (BD/37/01) 或 ALL Model 2 (CS 454) 的 N · N < 6: 0 · N >= 6: 1 | `"NUMLANE"` | Integer | 0 | Optional |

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

### Python 示例代码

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
**OM 原文新增字段 — Moving Load Analysis Control - BS ([35989838706969](https://support.midasuser.com/hc/en-us/articles/35989838706969))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 13 | [Calculation Fiters - Displacements] Option · All: false · Structure Group: true | `"bDP"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 13. /db/MVCTtr — Moving Load Analysis Control – Transverse（移动荷载分析控制 – 横向）<a id="db-mvcttr"></a>

横向（Transverse）移动荷载分析控制。设置单位荷载数、分析结果类型和结果选项（组合应力/反力/位移/构件内力）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTtr` | 创建 |
| GET | `{base_url}/db/MVCTtr` | 查询 |
| PUT | `{base_url}/db/MVCTtr/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTtr/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 荷载点选择 · 与影响线相关的点: 1 · 所有点: 2 | `"LOAD_POINT_SEL"` | Integer | - | **Required** |
| 2 | 影响线生成方法 · 数量/线单元: 0 · 点间距: 1 | `"INFL_GEN_POINT"` | Integer | 0 | Optional |
| 3 | 数量/线单元 · "INFL_GEN_POINT" 为 0 时 | `"NUM_UNIT_LOAD"` | Integer | - | **Required** |
| 4 | 点间距 · "INFL_GEN_POINT" 为 1 时 | `"DISTANCE"` | Number | - | **Required** |
| 5 | 分析结果类型 · 一般: 1 · 一般 + 同时内力/应力: 2 | `"ANALYSIS_RESULT"` | Integer | - | **Required** |
| 6 | 组合应力 · 启用/禁用 | `"OPT_COMBINED_STR"` | Boolean | false | Optional |
| 7 | 反力 · 启用/禁用 | `"OPT_REACTIONS"` | Boolean | false | Optional |
| 8 | 位移 · 启用/禁用 | `"OPT_DISPLACEMENTS"` | Boolean | false | Optional |
| 9 | 内力/弯矩 · 启用/禁用 | `"OPT_FORCE"` | Boolean | false | Optional |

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

### Python 示例代码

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

## 14. /db/SMCT — Settlement Analysis Control Data（沉降分析控制数据）<a id="db-smct"></a>

定义沉降（Settlement）分析控制数据。设置是否启用板/连接单元的同时内力（Concurrent Force）计算。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/SMCT` | 创建 |
| GET | `{base_url}/db/SMCT` | 查询 |
| PUT | `{base_url}/db/SMCT/{id}` | 修改 |
| DELETE | `{base_url}/db/SMCT/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 板同时内力 · 启用: true · 禁用: false | `"CONCURRENT_CALC"` | Boolean | false | Optional |
| 2 | 弹性/一般连接同时内力 · 启用: true · 禁用: false | `"CONCURRENT_LINK"` | Boolean | false | Optional |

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

### Python 示例代码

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

## 15. /db/NLCT — Nonlinear Analysis Control Data（非线性分析控制数据）<a id="db-nlct"></a>

定义非线性（Nonlinear）分析控制数据。根据非线性类型和迭代方法（Newton-Raphson/Arc-Length/Displacement-Control），使用按荷载工况划分的控制项（`NEWTON_ITEMS`/`ARCLEN_ITEMS`/`DISPCT_ITEMS`）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/NLCT` | 创建 |
| GET | `{base_url}/db/NLCT` | 查询 |
| PUT | `{base_url}/db/NLCT/{id}` | 修改 |
| DELETE | `{base_url}/db/NLCT/{id}` | 删除 |

### 参数 — 通用

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 非线性类型 · 几何非线性: "GEOM" · 材料非线性: "MATL" · 几何/材料非线性: "GEOM+MATL" | `"NONLINEAR_TYPE"` | String | "GEOM" | Optional |
| 2 | 迭代方法 · Newton-Raphson: "NEWTON" · Arc-Length: "ARC" · Displacement-Control: "DISP" | `"ITERATION_METHOD"` | String | "NEWTON" | Optional |
| 3 | 能量范数 · 启用/禁用 | `"OPT_ENERGY_NORM"` | Boolean | false | Optional |
| 4 | 能量范数 | `"ENERGY_NORM"` | Number | - | Required |
| 5 | 位移范数 · 启用/禁用 | `"OPT_DISPLACEMENT_NORM"` | Boolean | false | Optional |
| 6 | 位移范数 | `"DISPLACEMENT_NORM"` | Number | - | Required |
| 7 | 力范数 · 启用/禁用 | `"OPT_FORCE_NORM"` | Boolean | false | Optional |
| 8 | 力范数 | `"FORCE_NORM"` | Number | - | Required |

### 参数 — Newton-Raphson（`ITERATION_METHOD = "NEWTON"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 9 | 荷载步数 | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | 每个荷载步的最大迭代次数 | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | [迭代方法: Newton-Raphson] 按荷载工况的非线性分析控制数据 - Newton-Raphson · 以对象形式输入数据 | `"NEWTON_ITEMS"` | Array [Object] | - | **Required** |
| (1) | 迭代方法（`"NEWTON"`） | `"ITERATION_METHOD"` | String | "NEWTON" | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载步数 | `"NUMBER_STEPS"` | Number | - | Required |
| (4) | 每个荷载步的最大迭代次数 | `"MAX_ITERATIONS"` | Integer | - | Required |
| (5) | 荷载系数（索引: 步） | `"LOAD_FACTORS"` | Array [Number] | 1 | Optional |

### 参数 — Arc-Length（`ITERATION_METHOD = "ARC"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 9 | 荷载步数 | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | 每个荷载步的最大迭代次数 | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | 单位弧长的初始力比 | `"INITIAL_FORCE_RATIO_ARC_LEN"` | Number | - | Required |
| 12 | 最大位移界限 | `"MAXIMUM_DISPLACEMENT"` | Number | 0 | Optional |
| 13 | 按荷载工况的数据 | `"ARCLEN_ITEMS"` | Array [Object] | - | Required |
| (1) | 迭代方法（`"ARC"`） | `"ITERATION_METHOD"` | String | "ARC" | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 单位弧长的初始力比 | `"INITIAL_FORCE_RATIO_ARC_LEN"` | Number | - | Required |
| (4) | 步数 | `"NUMBER_STEPS"` | Number | - | Required |
| (5) | 每个增量步的最大迭代次数 | `"MAX_ITERATIONS"` | Integer | - | Required |
| (6) | 最大位移 | `"MAXIMUM_DISPLACEMENT"` | Number | 0 | Optional |

> ⚠️ **2026-08-25 确认：** `MAXIMUM_DISPLACEMENT`（上方第 12 项，`ARCLEN_ITEMS`(6) 全部）在原文 Specifications 表和示例中默认值均为 `0`/Optional，但此前被错误记为 Required（文章 id `35990229420441`）。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `INITIAL_FORCE_RATIO_ARC_LEN` 类型（文档 `Number`，官方表 `Integer`）— 官方文章 35990229420441 的 JSON Schema 中 `NLCT.INITIAL_FORCE_RATIO_ARC_LEN` 明确为 `type: number`。

### 参数 — Displacement-Control（`ITERATION_METHOD = "DISP"`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 9 | 步数 | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | 每个荷载步的最大迭代次数 | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | [迭代方法: Displacement-Control] 主节点 ID 编号 | `"MASTER_NODE"` | Integer | - | **Required** |
| 12 | [迭代方法: Displacement-Control] 方向 · Dx: 0 · Dy: 1 · Dz: 2 | `"DIRECTION"` | Integer | 0 | Optional |
| 13 | 最大位移 | `"MAXIMUM_DISPLACEMENT"` | Number | - | Required |
| 14 | 按荷载工况的数据 | `"DISPCT_ITEMS"` | Array [Object] | - | Required |
| (1) | 迭代方法（`"DISP"`） | `"ITERATION_METHOD"` | String | "DISP" | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 步数 | `"NUMBER_STEPS"` | Integer | - | Required |
| (4) | 每个荷载步的最大迭代次数 | `"MAX_ITERATIONS"` | Number | - | Required |
| (5) | 主节点 ID | `"MASTER_NODE"` | Integer | - | Required |
| (6) | 方向（Dx: 0 / Dy: 1 / Dz: 2） | `"DIRECTION"` | Integer | 0 | Optional |
| (7) | 最大位移 | `"MAXIMUM_DISPLACEMENT"` | Number | - | Required |
| (8) | 主节点位移（索引: 步） | `"LOAD_FACTORS"` | Array [Number] | 1 | Optional |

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

### Python 示例代码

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

## 16. /db/NLCT-M1 — Nonlinear Analysis Control (Hyper-S)（非线性分析控制 (Hyper-S)）<a id="db-nlct-m1"></a>

用于 Hyper-S (MEC) 求解器的非线性分析控制。通过 `LC_SCOPE` 指定适用范围，并以嵌套对象形式使用 `LOAD_STEPS`（步模式/输出）和 `CONV_CRITERIA`（收敛准则）。迭代方法支持 Force Control（`FORCE`）、Arc Length（`ARC`）、Displacement Control（`DISP`）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| GET | `{base_url}/db/NLCT-M1` | 查询 |
| PUT | `{base_url}/db/NLCT-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/NLCT-M1/{id}` | 删除 |

### 参数 — 通用

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 非线性分析类型 · 全局: ALL · 荷载工况: SELECT | `"LC_SCOPE"` | String (enum) | "ALL" | Optional |
| 6 | [LC_SCOPE = "SELECT" 时] 荷载工况名称 | `"LOAD_CASE"` | String | - | **Required** |
| 2 | [LC_SCOPE = "SELECT" 时] 几何非线性 · 几何: GEOM · 材料: MATL · 几何 + 材料: GEOM_MATL | `"NONLINEAR_TYPE"` | String (enum) | - | **Required** |
| 3 | [LC_SCOPE = "SELECT" 时] 迭代方法 · Force Control: FORCE · Arc-Length: ARC · Displacement Control: DISP | `"ITER_METHOD"` | String (enum) | - | **Required** |
| 4 | 荷载步配置 | `"LOAD_STEPS"` | Object | - | Required |
| 5 | 收敛准则 | `"CONV_CRITERIA"` | Object | - | **Required** |
| 7 | 高级非线性设置 | `"ADVANCED"` | Object | - | Optional |

> ⚠️ **2026-08-25 确认：** `LOAD_CASE`（第 6 项）此前文档中完全没有 — 这是以 `LC_SCOPE="SELECT"` 新建项时必填的字段。`ADVANCED`（第 7 项）对象也整体遗漏（文章 id `56506850582425`）。原文 JSON Schema 中附有异常详细的实现注释，据此予以收录。根据 Schema 注释，修改已有项时若不指定 `LOAD_CASE`，则保留原值。

### 参数 — LOAD_STEPS 对象（按 `ITER_METHOD` 使用的字段不同）

| Key | 值类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `"STEP_MODE"` | string (enum) | - | 步模式（Required）。`ITER_METHOD="ARC"` 时 UI 上固定为 `"AUTO"` |
| `"NUMBER_STEPS"` | integer | 1 | 步数（`STEP_MODE="AUTO"` 时必填） |
| `"OUTPUT"` | string (enum) | "EVERY" | 中间输出（`STEP_MODE="AUTO"` 时必填） |
| `"MANUAL_STEPS"` | array | - | 用户定义的步列表（`STEP_MODE="MANUAL"` 时） |
| `"MIN_ARC_RATIO"` | number | - | （`ITER_METHOD="ARC"`）最小弧长调整比例 |
| `"MAX_ARC_RATIO"` | number | - | （`ITER_METHOD="ARC"`）最大弧长调整比例 |
| `"MAX_ARC_INCREMENTS"` | integer | - | （`ITER_METHOD="ARC"`）最大弧长增量数 |
| `"MASTER_NODE"` | Integer | - | （`ITER_METHOD="DISP"`）主节点 ID |
| `"MAX_DISP"` | number | - | （`ITER_METHOD="DISP"`）最大位移 — 若由服务器填充 0 则验证失败，因此必须显式指定值 |
| `"DIRECTION"` | string (enum) | "DX" | （`ITER_METHOD="DISP"`）方向 |
| `"REF_NODE"` | Object | - | （`ITER_METHOD="DISP"`）基准（相对）节点 — 下级 `OPT_USE`（Boolean，Required）/`NODE`（Integer，`OPT_USE=false` 时默认 0） |

### 参数 — CONV_CRITERIA 对象

`DISP`（位移）/ `LOAD`（荷载）/ `WORK`（功）各自 — 至少 1 个须为 `OPT_USE=true`：

| Key | 值类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `"OPT_USE"` | Boolean | - | 是否使用该准则（Required） |
| `"VALUE"` | number | - | 容差（`OPT_USE=true` 时必填） |

### 参数 — ADVANCED 对象（高级非线性设置，全部 Optional — 未指定时使用服务器默认值）

| Key | 值类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `"OPT_USE_DEFAULT"` | Boolean | - | 是否使用默认设置（Required — 为 true 时可不指定以下所有字段） |
| `"STIFF_UPDATE_SCHEME"` | string (enum) | - | 刚度更新方式 |
| `"ITER_BEFORE_STIFF_UPDATE"` | Integer | - | 刚度更新前的迭代次数（非 `CUSTOM` 时按方式由服务器自动取值） |
| `"OPT_TERMINATE_ON_FAILED_CONV"` | Boolean | - | 收敛失败时是否终止分析 |
| `"MAX_ITER_PER_INCREMENT"` | Integer | - | 每个增量的最大迭代次数 |
| `"MAX_BISECTION_LEVEL"` | integer | - | 最大二分（Bisection）级数 |
| `"OPT_SMART_BISECTION"` | Boolean | - | 是否使用 Smart Bisection |
| `"DIVERGENCE_THRESHOLD"` | Number | - | 发散判定阈值 |
| `"OPT_ENABLE_LINE_SEARCH"` | Boolean | - | 是否使用 Line Search |
| `"LINE_SEARCH_OPTION"` | string (enum) | - | Line Search 方式 |
| `"MAX_LINE_SEARCH_PER_ITER"` | Integer | - | 每次迭代的最大 Line Search 次数 |
| `"LINE_SEARCH_TOL"` | Number | - | Line Search 容差 |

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

### Python 示例代码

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

## 17. /db/STCT — Construction Stage Analysis Control Data（施工阶段分析控制数据）<a id="db-stct"></a>

定义施工阶段（Construction Stage）分析控制数据。所用参数随分析类型（`iINC_NLA`：线性/非线性/材料非线性）和阶段选项（`iNLA_TYPE`：独立/累加）而不同。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/STCT` | 创建 |
| GET | `{base_url}/db/STCT` | 查询 |
| PUT | `{base_url}/db/STCT/{id}` | 修改 |
| DELETE | `{base_url}/db/STCT/{id}` | 删除 |

### 参数 — 通用 / 核心

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最终阶段选项 · 最后阶段: true · 其他阶段: false | `"bLAST_FINAL"` | Boolean | false | Optional |
| 2 | 施工阶段名称 · "bLAST_FINAL" 为 false 时 | `"FINAL_STAGE"` | String | - | **Required** |
| 3 | 分析类型 · 线性分析: 0 · 非线性分析 ¹⁾: 1 · 材料非线性分析 ¹⁾: 2 | `"iINC_NLA"` | Integer | 0 | Optional |
| 4 | 阶段选项 · 独立阶段: 0 · 累加阶段: 1 | `"iNLA_TYPE"` | Integer | 0 | Optional |

> **¹⁾** 非线性/材料非线性分析为 MIDAS Civil NX 专用。

### 参数 — Erection Load（C.S. 输出用恒载分类）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 6 | 施工阶段的架设荷载（Erection Load） | `"vEREC"` | Array [Object] | Empty | Optional |
| (1) | 架设荷载工况名称 | `"LTYPECC"` | String | - | Required |
| (2) | C.S 荷载类型 ⁴⁾ | `"EREC"` | String | - | Required |
| (3) | 荷载工况名称列表 | `"vLCNAME"` | Array [String] | - | Required |
| 8 | 格栅模型的二次恒载效应 ᴶ⁾ | `"bSDLE"` | Boolean | false | Optional |
| 9 | 荷载工况名称列表（格栅分析荷载）ᴶ⁾ | `"vSDLE"` | Array [String] | - | Required |

> ᴶ⁾ = 仅限 MIDAS Civil NX JP 版本 ([jp_only.json](.././jp_only.json))

> **⁴⁾ `EREC` 值列表**（Erection Load Type for C.S.）：Dead Load: `"D"` / Dead Load of Component and Attachments: `"DC"` / Dead Load of Wearing Surfaces and Utilities: `"DW"` / Earth Pressure: `"EP"` / Live Load: `"L"` / Wind Load on Structure: `"W"` / Temperature: `"T"` / Temperature Gradient: `"TPG"` / Earthquake: `"E"` / Erection Load: `"ER"`。
>
> ⚠️ **2026-08-25 确认：** `bSDLE`/`vSDLE`（第 9 项）以及 `EREC` 的值列表（脚注 ⁴⁾）此前文档中没有 — `bSDLE`/`vSDLE` 在 STCT-M1 一节中已有，但 STCT 正文一节中遗漏了（文章 id `35990281053465`）。

### 参数 — Cable-Pretension / Initial Force Control

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 7 | [- 索预张力控制] 索预张力类型 · 内力: "INTERNAL" · 外力: "EXTERNAL" | `"CPFC"` | String | "INTERNAL" | Optional |
| - | [- 索预张力控制] 外力类型 · 叠加: false · 替换: true | `"bEXT_REPL"` | Boolean | false | Optional |
| 8 | 将最终阶段构件内力转换为后续 C.S 的初始内力 | `"bCONV"` | Boolean | false | Optional |
| 9 | 桁架（`bCONV` 为 true 时） | `"bTRUSS"` | Boolean | false | Optional |
| 10 | 梁（`bCONV` 为 true 时） | `"bBEAM"` | Boolean | false | Optional |
| 11 | 将索单元转换为后续 C.S 的等效桁架 | `"bCHANGE_CABLE"` | Boolean | false | Optional |
| 12 | 对 C.S 施加初始构件内力 | `"bAPPLY_IMF"` | Boolean | false | Optional |

### 参数 — Initial Displacement / Camber / 其他

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| - | [- C.S. 初始位移] 已架设结构的初始切向位移 | `"bITD"` | Boolean | false | Optional |
| - | 初始切向位移类型（全部: `"ALL"` / 结构组: `"GROUP"`） | `"ITD"` | String | "ALL" | Optional |
| - | [- C.S. 初始位移] 初始切向位移的结构组名称 · "ITD" 为 "GROUP" 时 | `"GROUP"` | String | - | **Required** |
| - | [- C.S. 初始位移] 强制安装力控制（Lack-of-Fit Force Control） | `"bLFFC"` | Boolean | false | Optional |
| - | [- C.S. 初始位移] 结构组名称 · "bLFFC" 为 True 时 | `"LFFGR"` | String | - | **Required** |
| - | 对 C.S. 施加预拱度位移 | `"bCAMBER"` | Boolean | false | Optional |
| - | 计算框架的同时内力 | `"bCALC_CFF"` | Boolean | false | Optional |
| - | 计算组合截面各部分的输出 | `"bCALC_CSP"` | Boolean | false | Optional |
| - | 自约束内力与应力 | `"bSELFCONS"` | Boolean | false | Optional |
| - | 保存施工阶段输出 | `"bSAVE_OCS"` | Boolean | false | Optional |
| - | [- 后张法传递长度区应力折减] 后张法传递长度区应力折减 | `"bSD"` | Boolean | false | Optional |
| - | [- 后张法传递长度区应力折减] 应力折减方法 · 线性插值: 0 · 常应力: 1 | `"iSDOPT"` | Integer | 0 | Optional |
| - | [- 后张法传递长度区应力折减] 常数类型的比值 · "iSDOPT" 为 1 时 | `"SDCONST"` | Number | 0 | Optional |
| - | 梁截面特性选项（常数: 0 / 随钢束变化: 1） | `"iBSC"` | Integer | 0 | Optional |

> ⚠️ **2026-08-25 确认：** `iBSC` 此前文档中被错误标注为“Bi-Section Control”（二分法迭代控制），但原文表中为“Beam Section Property Option”（梁截面特性变更方式，0=Constant/1=Change with Tendon），是完全不同的概念 — 与二分法相关的控制由另外的 `BSSTEP`/`ADSTEP`（下方 Nonlinear Analysis 一节）负责。`ITD` 默认值也由 `-` 更正为 `"ALL"`，`GROUP`/`LFFGR` 分别更正为有条件的 Required（文章 id `35990281053465`）。

### 参数 — 线性与独立阶段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 5 | 包含 P-Delta 效应 ²⁾ | `"bINC_PDL"` | Boolean | false | Optional |
| - | 迭代次数 | `"iITER"` | Integer | - | **Required** |
| - | 收敛容差 | `"TOL"` | Number | - | **Required** |

### 参数 — 非线性分析（`iINC_NLA` = 1 或 2）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| - | 荷载步数 | `"iLSTEP"` | Integer | - | **Required** |
| - | 每个荷载步的最大迭代次数 | `"iMAXITER"` | Integer | - | **Required** |
| - | 收敛失败 | `"CF"` | Boolean | - | - |
| - | 单个荷载步的最大二分级数 | `"BSSTEP"` | Integer | - | - |
| - | 最大允许发散步数 | `"ADSTEP"` | Integer | - | - |
| - | 考虑能量范数 | `"bENEG"` | Boolean | false | Optional |
| - | 能量范数 | `"EV"` | Number | - | **Required** |
| - | 考虑位移范数 | `"bDISP"` | Boolean | false | Optional |
| - | 位移范数 | `"DV"` | Number | - | **Required** |
| - | 考虑力范数 | `"bFORC"` | Boolean | false | Optional |
| - | 力范数 | `"FV"` | Number | - | **Required** |
| - | 包含平衡单元节点力 | `"bIEMF"` | Boolean | false | Optional |

### 参数 — 时间相关效应（累加阶段，`iNLA_TYPE` = 1）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| - | 包含时间相关效应 | `"bINC_TDE"` | Boolean | false | Optional |
| - | 徐变与收缩 | `"bCNS"` | Boolean | false | Optional |
| - | 类型 · 徐变: "CREEP" · 收缩: "SHRINK" · 徐变与收缩: "BOTH" | `"TYPE"` | String | - | **Required** |
| - | 迭代次数 | `"iITER_CR"` | Integer | - | **Required** |
| - | 徐变容差 | `"TOL_CR"` | Number | 0 | Optional |
| - | 仅使用用户徐变系数 | `"bOUCC"` | Boolean | false | Optional |
| - | 徐变内部时间步 | `"bITS"` | Boolean | false | Optional |
| - | 时间步 | `"iITS"` | Integer | - | Required |
| - | 大时间间隔时自动生成时间步 | `"bATS"` | Boolean | false | Optional |
| - | 时间间隔步数（T>10 / >100 / >1000 / >5000 / >10000） | `"iT10"` / `"iT100"` / `"iT1K"` / `"iT5K"` / `"iT10K"` | Integer | - | Optional |
| - | 钢束张拉损失效应（徐变与收缩） | `"bTTLE_CS"` | Boolean | false | Optional |
| - | 考虑钢筋约束效应 | `"bRCE"` | Boolean | false | Optional |
| - | 抗压强度变化 | `"bVAR"` | Boolean | false | Optional |
| - | 钢束张拉荷载效应（弹性缩短） | `"bTTLE_ES"` | Boolean | false | Optional |
| - | 损失选项 · 随钢束力变化: 0 · 常数: 1 | `"iTTLE_ES"` | Integer | 0 | Optional |
| - | 对后续 C.S 应用时间相关效应弹性模量 | `"bAPPLY_ELA"` | Boolean | false | Optional |

> ⚠️ **2026-08-25 确认：** `TOL_CR` 默认值由 `-` 更正为 `0`；`iITS` 在原文表中是与 `bITS` 分开的独立行并标为 Required（此前将 `bITS`/`iITS` 合并成一行并错误记为 `-`/Optional），已予更正（文章 id `35990281053465`）。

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

### Python 示例代码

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

## 18. /db/STCT-M1 — Construction Stage Analysis Control Data (Hyper-S)（施工阶段分析控制数据 (Hyper-S)）<a id="db-stct-m1"></a>

用于 Hyper-S (MEC) 求解器的施工阶段分析控制。按功能重构为嵌套对象（`ANAL_TYPE`、`RESTART_CS_ANAL`、`ERECTION_LOAD`、`TIME_DEP_CONTROL`、`CABLE_CONTROL`、`INITIAL_CONTROL`、`INITIAL_DISP`、`STRESS_DECREASE`）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| GET | `{base_url}/db/STCT-M1` | 查询 |
| PUT | `{base_url}/db/STCT-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/STCT-M1/{id}` | 删除 |

### 参数 — 顶层

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最终阶段 | `"bLAST_FINAL"` | Boolean | true | **Required** |
| 2 | 分析类型对象 | `"ANAL_TYPE"` | Object | - | Optional |
| 3 | [bLAST_FINAL = false 时] 重启施工阶段分析 | `"RESTART_CS_ANAL"` | Object | - | Optional |
| 4 | C.S. 输出中需与恒载区分的荷载工况 | `"ERECTION_LOAD"` | Array [Object] | - | Optional |
| 5 | 格栅模型的二次恒载效应 / 荷载工况名称列表 | `"bSDLE"` / `"vSDLE"` | Boolean / Array [String] | false / - | Optional（`vSDLE` 在 `bSDLE` 为 true 时为 **Required**） |
| 6 | 时间相关控制 | `"TIME_DEP_CONTROL"` | Object | - | Optional |
| 7 | 索预张力控制 | `"CABLE_CONTROL"` | Object | - | Optional |
| 8 | 初始内力控制 | `"INITIAL_CONTROL"` | Object | - | Optional |
| 9 | C.S. 初始位移 | `"INITIAL_DISP"` | Object | - | Optional |
| 10 | 考虑后张法传递长度区的应力折减 | `"STRESS_DECREASE"` | Object | - | Optional |
| 11 | 梁截面特性选项（常数: 0 / 随钢束变化: 1） | `"iBSC"` | integer (enum) | 1 | Optional |
| 12 | 框架输出 | `"FRAME_OUTPUT"` | Object | - | Optional |
| 13 | 保存当前阶段输出（梁/桁架） | `"bSAVE_OCS"` | Boolean | false | Optional |
| 14 | NONL_CONTROL | `"NONL_CONTROL"` | Object | - | Optional |

> ⚠️ **2026-08-25 确认：** `iBSC`/`FRAME_OUTPUT`/`bSAVE_OCS`/`NONL_CONTROL` 这 4 个字段整体遗漏。尤其是 `iBSC` 虽与旧版 `STCT`（第 17 节）同名，但**默认值不同**（STCT 为 0，STCT-M1 为 1）（文章 id `57053813627673`）。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `NONL_CONTROL` 默认值（文档 `-`，官方表 `[object Object]`）— 官方表默认值栏将对象值显示为 `[object Object]`。

### 参数 — ANAL_TYPE 对象

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"iINC_NLA"` | integer (enum) | 分析类型（Linear: 0 / Geometric Nonlinear: 1 / Material Nonlinear: 2 / Geometric+Material Nonlinear: 3） |
| `"iNLA_TYPE"` | integer (enum) | 阶段选项（Independent: 0 / Accumulative: 1）— `iINC_NLA`=2 或 3 时仅允许 `iNLA_TYPE`=1 |
| `"bIEMF"` | Boolean | Include Equilibrium Element Nodal Forces（仅当 `iINC_NLA`=1 且 `iNLA_TYPE`=0 时） |
| `"bINC_PDL"` | Boolean | Include P-Delta Effect（仅当 `iINC_NLA`=0 时） |
| `"bINC_TDE"` | Boolean | Include Time Dependent Effect（仅当 `iNLA_TYPE`=1 且 `iINC_NLA`∈{0,1} 时） |

> ⚠️ **2026-08-25 确认：** `iINC_NLA` 新增了第 4 个值（3 = 同时考虑 Geometric+Material Nonlinear），`bIEMF` 也整体遗漏（文章 id `57053813627673`）。

### 参数 — RESTART_CS_ANAL 对象

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"OPT_USE"` | Boolean | 是否使用 Restart 分析 |
| `"RESTART_STAGE"` | array | Restart 目标施工阶段列表 |

### 参数 — ERECTION_LOAD 项

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"LTYPECC"` | String | 架设荷载工况名称 |
| `"EREC"` | string (enum) | Load Type for C.S（`"D"`、`"W"` 等） |
| `"vLCNAME"` | array | 荷载工况名称列表 |

### 参数 — TIME_DEP_CONTROL 对象

| Key | 值类型 | 说明 |
|-----|------------|-------------|
| `"CREEP_SHRINKAGE"` | Object | 徐变·收缩设置 |
| `"CREEP_SHRINKAGE.OPT_USE"` | Boolean | 是否使用 |
| `"CREEP_SHRINKAGE.TYPE"` | string (enum) | (`"CREEP"`/`"SHRINKAGE"`/`"BOTH"`) |
| `"CREEP_SHRINKAGE.bOUCC"` | Boolean | 仅使用用户徐变系数 |
| `"CREEP_SHRINKAGE.INTERNAL_STEP"` | Object | `{ "OPT_USE": bool, "iITS": int }` |
| `"CREEP_SHRINKAGE.AUTO_TIME_STEP"` | Object | `{ "OPT_USE": bool, "iT10","iT100","iT1K","iT5K","iT10K": int }` |
| `"CREEP_SHRINKAGE.bTTLE_CS"` | Boolean | 钢束张拉损失效应 |
| `"CREEP_SHRINKAGE.bRCE"` | Boolean | 钢筋约束效应 |
| `"bVAR"` | Boolean | 抗压强度变化 |
| `"bAPPLY_ELA"` | Boolean | 对后续 C.S 应用时间相关弹性模量 |
| `"bTTLE_ES"` / `"iTTLE_ES"` | Boolean / Integer | 钢束张拉损失（弹性缩短）/ 类型 |

> ⚠️ **2026-08-25 确认：** `CREEP_SHRINKAGE.TYPE` 的第二个 enum 值与旧版 `STCT`（第 17 节）中的 `"SHRINK"` 不同，在 STCT-M1 中写作 **`"SHRINKAGE"`** — 原文 JSON Schema 和 Specifications 表两处均一致确认（文章 id `57053813627673`）。此前文档与 STCT 相同，被错误地写成 `"SHRINK"`。

### 参数 — NONL_CONTROL 对象（`iINC_NLA` ≠ 0 时使用 — 对应旧版 `NLCT`/`NLCT-M1`）

| Key | 值类型 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `"iLSTEP"` | integer | - | 增量步数 |
| `"INTOUT"` | string (enum) | "LAST" | 中间输出请求 |
| `"ADVANCED"` | Object | - | 高级设置 — 下级 `USE_DEF_SETTINGS`（Boolean，Required，默认 true）/`STIFF_UPD_SCHEME`（Integer enum 0=Custom·1=Full Newton-Raphson·2=Initial Stiffness，`USE_DEF_SETTINGS=false` 时）/`ITER_BEF_UPDATE`（Integer，仅 `STIFF_UPD_SCHEME=0` 时）/`TERMINATE_ON_FAIL_CONV`（Boolean）/`MAX_ITER_INCREMENT`（Integer）/`MAX_BISECT_LEVEL`（Integer）/`SMART_BISECT`（Boolean）/`DIVERG_THRESH`（Number）/`ENABLE_LINE_SEARCH`（Boolean，默认 true）/`LINE_SEARCH`（Object，`ENABLE_LINE_SEARCH=true` 时必填 — 下级 `OPT_USE`（Boolean,Required）/`LINE_SEARCH_TYPE`（enum `"AUTO"`/`"USER"`，默认 AUTO）/`MAX_LN_SRCH_ITER`（Integer，`LINE_SEARCH_TYPE="USER"` 时）/`LN_SEARCH_TOL`（Number，同上）） |
| `"DISP"`/`"LOAD"`/`"WORK"` | Object | - | 位移/荷载/功收敛准则 — 各自下级 `OPT_USE`（Boolean，Required，默认 false）/`VALUE`（Number >0，`OPT_USE=true` 时必填） |

> `ADVANCED` 的 Key 名称与 §16 `NLCT-M1` 的 `ADVANCED` 对象（`STIFF_UPDATE_SCHEME`/`ITER_BEFORE_STIFF_UPDATE`/…，字符串 enum）相似，但**名称和类型都不同**（STCT-M1 为 `STIFF_UPD_SCHEME`/`ITER_BEF_UPDATE`/… 及整数 enum，`LINE_SEARCH` 也是嵌套对象）— 即使是同一概念，各端点的序列化方式也不同，请勿混用（文章 id `57053813627673`）。

### 参数 — 其余对象

| Object | Key | 值类型 | 说明 |
|--------|-----|------------|-------------|
| `CABLE_CONTROL` | `"CPFC"` | string (enum) | 索预张力类型（`"INTERNAL"`/`"EXTERNAL"`） |
| `CABLE_CONTROL` | `"bEXT_REPL"` | Boolean | External Force Replace |
| `INITIAL_CONTROL` | `"bCONV"` | Boolean | Convert Final Stage Forces to Initial Forces |
| `INITIAL_CONTROL` | `"bTRUSS"` / `"bBEAM"` | Boolean | 桁架 / 梁 |
| `INITIAL_CONTROL` | `"bCHANGE_CABLE"` | Boolean | Change Cable to Equivalent Truss |
| `INITIAL_CONTROL` | `"bAPPLY_IMF"` | Boolean | 对 C.S 施加初始构件内力 |
| `INITIAL_DISP` | `"ITD_CONTROL"` | Object | `{ "OPT_USE", "ITD", "GROUP", "LFFC_OPT_USE", "LFFGR" }` |
| `INITIAL_DISP` | `"bCAMBER"` | Boolean | Apply Camber Displacement |
| `STRESS_DECREASE` | `"OPT_USE"` / `"iSDOPT"` / `"SDCONST"` | Boolean / Integer / Number | Stress Decrease 使用 / 选项 / 常数 |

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

### Python 示例代码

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

## 19. /db/BCCT — Boundary Change Assignment（边界变更分配）<a id="db-bcct"></a>

> ⚠️ 对照官方表格及英文、韩文原文后，保留以下写法。
> - `vBG` 类型（文档 `Array [String]`，官方表 `String`）— 官方文章 35736960800281 请求示例「Boundary Change Assignment」中的 `Assign.1.vBOUNDARY.vBG` 使用 `["BG1","BG2"]`（array）。

定义边界变更（Boundary Change）分配数据。选择要变更的边界数据种类（支座/弹簧/连接/刚度系数/端部释放等），并指定边界组组合（`vBOUNDARY`）以及按分析/荷载工况的应用（`vLOADANAL`）。

> `bWSSF`、`bESSF` 等部分项目可能仅适用于 Civil NX 或 Gen NX。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/BCCT` | 创建 |
| GET | `{base_url}/db/BCCT` | 查询 |
| PUT | `{base_url}/db/BCCT/{id}` | 修改 |
| DELETE | `{base_url}/db/BCCT/{id}` | 删除 |

### 参数 — 数据选择标志

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 支座 | `"bSPT"` | Boolean | false | Optional |
| 2 | 点弹簧支座 | `"bSPR"` | Boolean | false | Optional |
| 3 | 一般弹簧支座 | `"bGSPR"` | Boolean | false | Optional |
| 4 | 更改一般连接特性 | `"bCGLINK"` | Boolean | false | Optional |
| 5 | 截面刚度折减系数 | `"bSSSF"` | Boolean | false | Optional |
| 6 | 板刚度折减系数 | `"bPSSF"` | Boolean | false | Optional |
| 7 | 梁端释放 | `"bRLS"` | Boolean | false | Optional |
| 8 | 墙刚度折减系数 | `"bWSSF"` | Boolean | false | Optional |
| 9 | 单元刚度比例系数 | `"bESSF"` | Boolean | false | Optional |
| 12 | 按边界组组合约束与指定位移 / 沉降相关的自由度 | `"bCDOF"` | Boolean | false | Optional |

### 参数 — Boundary List（`vBOUNDARY`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 10 | 边界列表 · 以对象形式输入数据 | `"vBOUNDARY"` | Array [Object] | - | **Required** |
| (1) | 边界组组合名称 | `"BGCNAME"` | String | - | Required |
| (2) | 边界组列表 | `"vBG"` | Array [String] | - | Required |

### 参数 — Load Cases & Analysis List（`vLOADANAL`）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 11 | 荷载工况与分析列表 | `"vLOADANAL"` | Array [Object] | - | Optional |
| (1) | 荷载工况与分析 · 静力荷载工况: "ST" · 未列出的分析类型: "ULAT" · 时程/反应谱分析/特征值: "THRSEV" · 时程非线性静力分析: "THNS" · Pushover 分析: "PO" · 移动荷载分析: "MV" · 沉降分析: "SM" | `"TYPE"` | String | - | **Required** |
| (2) | 边界组组合名称 | `"BGCNAME"` | String | - | **Required** |
| (3) | 静力荷载工况 | `"LCNAME"` | String | - | Required |

**`vLOADANAL.TYPE` 值：**

| 值 | 说明 |
|-------|-------------|
| `"ST"` | 静力荷载工况 |
| `"ULAT"` | 未列出的分析类型 |
| `"THRSEV"` | 时程 / 反应谱分析 / 特征值 |
| `"THNS"` | 时程非线性静力分析 |
| `"PO"` | Pushover 分析 |
| `"MV"` | 移动荷载分析 |
| `"SM"` | 沉降分析 |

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

### Python 示例代码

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

## 20. /db/BCGD-M1 — Define Boundary Combination (Hyper-S)（定义边界组合 (Hyper-S)）<a id="db-bcgd-m1"></a>

用于 Hyper-S (MEC) 求解器，定义边界组组合（Boundary Group Combination）。指定组合名称和要包含的边界组列表。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/BCGD-M1` | 创建边界组合 |
| GET | `{base_url}/db/BCGD-M1` | 查询 |
| PUT | `{base_url}/db/BCGD-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/BCGD-M1/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 边界组合名称 | `"BCG_NAME"` | String | - | **Required** |
| 2 | 边界组列表 | `"GROUP_LIST"` | array | - | **Required** |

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

### Python 示例代码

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

## 21. /db/BCGA-M1 — Assign Boundary Combination (Hyper-S)（分配边界组合 (Hyper-S)）<a id="db-bcga-m1"></a>

用于 Hyper-S (MEC) 求解器的边界组合分配数据。将边界组合（BCGD）分配给分析类型·荷载工况（`BC_ASSIGN`），并指定要应用的边界变更项（`BC_SELECT`）。

### HTTP 方法

| 方法 | URL | 说明 |
|--------|-----|------|
| POST | `{base_url}/db/BCGA-M1` | 创建边界组合分配 |
| GET | `{base_url}/db/BCGA-M1` | 查询 |
| PUT | `{base_url}/db/BCGA-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/BCGA-M1/{id}` | 删除 |

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 将边界组合分配给分析与荷载工况 | `"BC_ASSIGN"` | Array [Object] | - | Required |
| (1) | ANAL_TYPE · 静力荷载工况: ST · 移动荷载 (): MV · 静力模态 (): SM · 特征值 (): EIGV · 反应谱 (): RS · 线性时程 (): LTH · 非线性时程 (荷载工况 ): NLTH · Pushover (荷载工况 ): PO | `"ANAL_TYPE"` | String (enum) | - | **Required** |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | **Required** |
| (3) | 边界组合名称 | `"BGCNAME"` | String | "" | Optional |
| 2 | 选择边界变更所用的边界条件 | `"BC_SELECT"` | array | - | **Required** |

**`BC_ASSIGN.ANAL_TYPE` 值（enum）：**

| 值 | 说明 |
|-------|-------------|
| `"ST"` | 静力 |
| `"MV"` | 移动荷载 |
| `"SM"` | 沉降 |
| `"EIGV"` | 特征值 |
| `"RS"` | 反应谱 |
| `"LTH"` | 线性时程 |
| `"NLTH"` | 非线性时程 |
| `"PO"` | Pushover |

> **有条件必填**：`ANAL_TYPE` 为 `ST`、`NLTH`、`PO` 时，`LCNAME` 为必填。其他分析类型为单一集合分析，因此不需要 `LCNAME`。

**`BC_SELECT` 值（enum）— 要应用的边界变更项：**

| 值 | 说明 | 值 | 说明 |
|-------|-------------|-------|-------------|
| `"SECF"` | 截面刚度折减系数 | `"ESSF"` | 单元刚度比例系数 |
| `"EWSF"` | （单元）墙刚度折减系数 | `"PSSF"` | 板刚度折减系数 |
| `"WSSF"` | 墙刚度折减系数 | `"CONS"` | 约束 |
| `"NSPR"` | 点（节点）弹簧支座 | `"GSPR"` | 一般弹簧支座 |
| `"SSPS"` | 面弹簧支座 | `"ELNK"` | 弹性连接 |
| `"RIGD"` | 刚性连接 | `"NLNK"` | 非线性连接 |
| `"CGLP"` | 更改一般连接特性 | `"FRLS"` | 框架（梁）端释放 |
| `"OFFS"` | 梁偏移 | `"PRLS"` | 板端释放 |
| `"MCON"` | 多重约束 | | |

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

### Python 示例代码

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

## End-to-End 工作流示例<a id="workflow-example"></a>

分析控制数据设置的整体流程：**ACTL → EIGV → PDEL → BUCK → MVCT → NLCT → STCT → BCCT**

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

*下一部分：[112_DB_Load_Combinations.md](112_DB_Load_Combinations.md)*
