# 109. DB – Construction Stage / Heat of Hydration（施工阶段 / 水化热）

> **非官方参考译文**，原文为 [109_DB_Construction_Stage.md](../109_DB_Construction_Stage.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

与施工阶段 (Construction Stage) 及水化热 (Heat of Hydration) 相关的数据库 API。

> **Base URL**
> - MIDAS CIVIL NX : `https://moa-engineers.midasit.com:443/civil`
> - MIDAS GEN NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **认证** : 所有请求头都要包含 `MAPI-Key: <your-api-key>`

---

## 目录<a id="contents"></a>

### Construction Stage Loads（施工阶段荷载）

| # | Endpoint | 说明 |
|---|----------|------|
| 1 | [/db/STAG](#db-stag) | 施工阶段定义 |
| 2 | [/db/CSCS](#db-cscs) | 施工阶段组合截面 |
| 3 | [/db/TMLD](#db-tmld) | 施工阶段时间荷载 |
| 4 | [/db/STBK](#db-stbk) | 非线性施工阶段 Set-Back 荷载 |
| 5 | [/db/CMCS](#db-cmcs) | 施工阶段预拱度 |
| 6 | [/db/CRPC](#db-crpc) | 施工阶段徐变系数 |

### Heat of Hydration Loads（水化热荷载）

| # | Endpoint | 说明 |
|---|----------|------|
| 7 | [/db/ETFC](#db-etfc) | 环境温度函数 |
| 8 | [/db/CCFC](#db-ccfc) | 对流系数函数 |
| 9 | [/db/HECB](#db-hecb) | 单元对流边界 |
| 10 | [/db/HSPT](#db-hspt) | 指定温度 |
| 11 | [/db/HSFC](#db-hsfc) | 热源函数 |
| 12 | [/db/HAHS](#db-hahs) | 热源分配 |
| 13 | [/db/HPCE](#db-hpce) | 管冷 |
| 14 | [/db/HSTG](#db-hstg) | 水化热施工阶段定义 |
| 15 | [/db/SLER](#db-sler) | 施工阶段楼板长期弹性模量比 |

---

## 1. /db/STAG – Define Construction Stage（定义施工阶段）<a id="db-stag"></a>

定义施工阶段。按阶段设置结构组、边界组、荷载组的激活/钝化。

### 1-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/STAG` | 查询全部施工阶段 |
| `GET` | `{base_url}/db/STAG/{id}` | 查询指定 ID 的施工阶段 |
| `POST` | `{base_url}/db/STAG` | 创建施工阶段 |
| `PUT` | `{base_url}/db/STAG` | 整体修改施工阶段 |
| `PUT` | `{base_url}/db/STAG/{id}` | 修改指定 ID 的施工阶段 |
| `DELETE` | `{base_url}/db/STAG` | 删除全部施工阶段 |
| `DELETE` | `{base_url}/db/STAG/{id}` | 删除指定 ID 的施工阶段 |

### 1-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 施工阶段名称 | `NAME` | String | - | Required |
| 2 | 施工阶段持续时间（天） | `DURATION` | Number | - | Required |
| 3 | 保存结果 – 阶段 | `bSV_RSLT` | Boolean | false | Optional |
| 4 | 保存结果 – 追加步 | `bSV_STEP` | Boolean | false | Optional |
| 5 | 是否为材料非线性分析使用荷载增量步 | `bLOAD_STEP` | Boolean | false | Optional |
| 6 | 荷载增量步数 (bLOAD_STEP=true 时) | `INCRE_STEP` | Integer | - | Required |
| 7 | 追加步列表 | `ADD_STEP` | Array[Number] | Empty | Optional |
| 8 | 结构组激活列表 | `ACT_ELEM` | Array[Object] | Empty | Optional |
| (1) | 待激活的结构组名称 | `GRUP_NAME` | String | - | Required |
| (2) | 材龄（天） | `AGE` | Number | 0 | Optional |
| 9 | 结构组钝化列表 | `DACT_ELEM` | Array[Object] | Empty | Optional |
| (1) | 待钝化的结构组名称 | `GRUP_NAME` | String | - | Required |
| (2) | 单元力重分配 (%) | `REDIST` | Number | 0 | Optional |
| 10 | 边界组激活列表 | `ACT_BNGR` | Array[Object] | Empty | Optional |
| (1) | 待激活的边界组名称 | `BNGR_NAME` | String | - | Required |
| (2) | 支座/弹簧位置 (`"DEFORMED"` / `"ORIGINAL"`) | `POS` | String | - | Required |
| 11 | 待钝化的边界组名称列表 | `DACT_BNGR` | Array[String] | Empty | Optional |
| 12 | 荷载组激活列表 | `ACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 待激活的荷载组名称 | `LOAD_NAME` | String | - | Required |
| (2) | 激活天数 (`"FIRST"` / `"LAST"` / 数字字符串) | `DAY` | String | `"FIRST"` | Optional |
| 13 | 荷载组钝化列表 | `DACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 待钝化的荷载组名称 | `LOAD_NAME` | String | - | Required |
| (2) | 钝化天数 (`"FIRST"` / `"LAST"` / 数字字符串) | `DAY` | String | `"FIRST"` | Optional |

### 1-3. Request Body 示例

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

### 1-4. Python 示例代码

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

## 2. /db/CSCS – Composite Section for Construction Stage（施工阶段组合截面）<a id="db-cscs"></a>

定义各施工阶段的组合截面。设置各部分的材料、材龄、刚度信息。

### 2-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CSCS` | 全部查询 |
| `GET` | `{base_url}/db/CSCS/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/CSCS` | 创建 |
| `PUT` | `{base_url}/db/CSCS` | 全部修改 |
| `PUT` | `{base_url}/db/CSCS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CSCS` | 全部删除 |
| `DELETE` | `{base_url}/db/CSCS/{id}` | 删除指定 ID |

### 2-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 截面 ID | `SEC` | Integer | - | Required |
| 2 | 激活施工阶段名称 | `ASTAGE` | String | - | Required |
| 3 | 组合类型 (`"GENERAL"` / `"USER"`) | `TYPE` | String | - | Required |
| 4 | 是否为变截面类型 | `bTAP` | Boolean | false | Optional |
| 5 | 各部分信息列表 | `vPARTINFO` | Array[Object] | - | Required |
| (1) | 组合截面部分编号 | `PART` | Integer | - | Required |
| (2) | 材料类型 (`"ELEM"` / `"MATL"`) | `MTYPE` | String | - | Required |
| (3) | 材料 ID (MATL 类型: 材料编号字符串, ELEM 类型: 空字符串) | `MAT` | String | - | Optional |
| (4) | 组合阶段 (激活阶段: 空字符串, 目标阶段: 施工阶段名称) | `CSTAGE` | String | Blank | Optional |
| (5) | 材龄（天） | `AGE` | Number | 0 | Optional |
| (6) | 构件的名义尺寸 (h) | `PARTINFO_H` | Number | AUTO | Optional |
| (7) | 体积-表面积比 (v/s) | `PARTINFO_VS` | Number | 0 | Optional |
| (8) | 暴露表面的模数 (M) | `PARTINFO_M` | Number | 0 | Optional |
| (9) | 截面面积刚度缩放系数 | `AREA` | Number | 1 | Optional |
| (10) | 有效剪切面积 (y 轴) 刚度缩放系数 | `ASY` | Number | 1 | Optional |
| (11) | 有效剪切面积 (z 轴) 刚度缩放系数 | `ASZ` | Number | 1 | Optional |
| (12) | 抗扭刚度缩放系数 | `IXX` | Number | 1 | Optional |
| (13) | 惯性矩 (y 轴) 刚度缩放系数 | `IYY` | Number | 1 | Optional |
| (14) | 惯性矩 (z 轴) 刚度缩放系数 | `IZZ` | Number | 1 | Optional |
| (15) | 自重刚度缩放系数 | `WAREA` | Number | 1 | Optional |
| (16) | 翘曲常数刚度缩放系数 | `IW` | Number | 1 | Optional |
| 6 | 名义尺寸 (h) 自动计算选项 | `OPT_UPDATE_ALL_H` | Boolean | - | Optional |

> ⚠️ **2026-08-25 确认：** `WAREA`（自重缩放系数）在原文 Specifications 表格中，(14) `IZZ` 之后直接接 (15) `IW`，所以完全缺失，但 JSON Schema 和 Request Example（下方 2-3 示例的每个部分中都有 `"WAREA": 1`）中明确位于 `IZZ` 与 `IW` 之间——这是原文表格本身的遗漏，且示例优先于表格（CLAUDE.md 原则），故已采纳（文章 id `35987625234201`）。`OPT_UPDATE_ALL_H` 在原文表格和示例中均没有，仅存在于 JSON Schema——特此说明这是未经示例确认、仅见于 Schema 的字段。

`vPARTINFO` 的每个部分中，另有下列仅存在于 JSON Schema、原文表格和示例中均未出现的字段。其用途（推测：到中和轴的距离为 GET 响应时的计算结果，`STIFF_USER*` 3 种为 `TYPE="USER"` 时的用户自定义刚度输入）是根据字段名和说明推测的，官方文档中没有说明，因此并非确定内容。

| 说明 | Key | 值类型 | 备注 |
| --- | --- | --- | --- |
| 到 Y 轴中和轴的距离 | `CY` | Number | （推测）查询结果时的值 |
| 到 Z 轴中和轴的距离 | `CZ` | Number | （推测）查询结果时的值 |
| 到 Y 轴中和轴的距离 – I 端 (变截面) | `CYI` | Number | （推测）查询结果时的值 |
| 到 Z 轴中和轴的距离 – I 端 (变截面) | `CZI` | Number | （推测）查询结果时的值 |
| 到 Y 轴中和轴的距离 – J 端 (变截面) | `CYJ` | Number | （推测）查询结果时的值 |
| 到 Z 轴中和轴的距离 – J 端 (变截面) | `CZJ` | Number | （推测）查询结果时的值 |
| 用户自定义刚度 (一般) | `STIFF_USER` | Object | （推测）`TYPE="USER"` 时使用 |
| 用户自定义刚度 – I 端 (变截面) | `STIFF_USER_TAPERED_I` | Object | （推测）`TYPE="USER"`+变截面时使用 |
| 用户自定义刚度 – J 端 (变截面) | `STIFF_USER_TAPERED_J` | Object | （推测）`TYPE="USER"`+变截面时使用 |

`STIFF_USER`/`STIFF_USER_TAPERED_I`/`STIFF_USER_TAPERED_J` 3 种的子结构完全相同（`AREA`/`ASY`/`ASZ`/`IXX`/`IYY`/`IZZ`/`CYP`/`CYM`/`CZP`/`CZM`/`QYB`/`QZB`/`X1`~`X4`/`Y1`~`Y4`/`IW`，均为 Number，Schema 中说明仅写作 "Partial stiffness"）。

### 2-3. Request Body 示例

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

### 2-4. Python 示例代码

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
**OM 原文补充字段 — Composite Section for Construction Stage ([35987625234201](https://support.midasuser.com/hc/en-us/articles/35987625234201))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`X2`, `X3`, `Y2`, `Y3`

<!-- /om-fields -->


---

## 3. /db/TMLD – Time Loads for Construction Stage（施工阶段时间荷载）<a id="db-tmld"></a>

定义施工阶段中的时间荷载。为指定施工阶段 (ID) 指定荷载组和施加天数。

### 3-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/TMLD` | 全部查询 |
| `GET` | `{base_url}/db/TMLD/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/TMLD` | 创建 |
| `PUT` | `{base_url}/db/TMLD` | 全部修改 |
| `PUT` | `{base_url}/db/TMLD/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/TMLD` | 全部删除 |
| `DELETE` | `{base_url}/db/TMLD/{id}` | 删除指定 ID |

### 3-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 施工阶段时间荷载列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序号 | `ID` | Integer | 0 | Optional |
| (2) | 荷载组名称 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 时间荷载（天） | `DAY` | Number | - | Required |

> **注意**：Assign 的键 (ID) 为施工阶段编号。时间荷载将施加到对应的施工阶段。

### 3-3. Request Body 示例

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

### 3-4. Python 示例代码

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

## 4. /db/STBK – Set-Back Loads for Nonlinear Construction Stage（非线性施工阶段 Set-Back 荷载）<a id="db-stbk"></a>

定义非线性施工阶段分析中的 Set-Back 荷载（基于节点位移）。

### 4-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/STBK` | 全部查询 |
| `GET` | `{base_url}/db/STBK/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/STBK` | 创建 |
| `PUT` | `{base_url}/db/STBK` | 全部修改 |
| `PUT` | `{base_url}/db/STBK/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/STBK` | 全部删除 |
| `DELETE` | `{base_url}/db/STBK/{id}` | 删除指定 ID |

### 4-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 节点 1 | `NODE1` | Integer | - | Required |
| 2 | 节点 2 | `NODE2` | Integer | - | Required |
| 3 | X 方向位移 | `DX` | Number | 0 | Optional |
| 4 | Y 方向位移 | `DY` | Number | 0 | Optional |
| 5 | Z 方向位移 | `DZ` | Number | 0 | Optional |
| 6 | 荷载工况名称 | `LCNAME` | String | - | Required |
| 7 | 荷载组名称 | `GROUP_NAME` | String | Blank | Optional |

### 4-3. Request Body 示例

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

### 4-4. Python 示例代码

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

## 5. /db/CMCS – Camber for Construction Stage（施工阶段预拱度）<a id="db-cmcs"></a>

定义各施工阶段的节点预拱度（初始变形）。

### 5-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CMCS` | 全部查询 |
| `GET` | `{base_url}/db/CMCS/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/CMCS` | 创建 |
| `PUT` | `{base_url}/db/CMCS` | 全部修改 |
| `PUT` | `{base_url}/db/CMCS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CMCS` | 全部删除 |
| `DELETE` | `{base_url}/db/CMCS/{id}` | 删除指定 ID |

### 5-2. 参数

> Assign 的键 (ID) 为节点号。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 变形预拱度 | `DEFORM` | Number | - | Required |
| 2 | 用户自定义预拱度 | `USER` | Number | - | Required |

### 5-3. Request Body 示例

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

### 5-4. Python 示例代码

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

## 6. /db/CRPC – Creep Coefficient for Construction Stage（施工阶段徐变系数）<a id="db-crpc"></a>

定义各施工阶段的徐变系数。

### 6-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CRPC` | 全部查询 |
| `GET` | `{base_url}/db/CRPC/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/CRPC` | 创建 |
| `PUT` | `{base_url}/db/CRPC` | 全部修改 |
| `PUT` | `{base_url}/db/CRPC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CRPC` | 全部删除 |
| `DELETE` | `{base_url}/db/CRPC/{id}` | 删除指定 ID |

### 6-2. 参数

> Assign 的键 (ID) 为施工阶段编号。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 徐变系数列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序号 | `ID` | Integer | 0 | Optional |
| (2) | 荷载组名称 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 徐变系数 | `CREEP` | Number | - | Required |

### 6-3. Request Body 示例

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

### 6-4. Python 示例代码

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

## 7. /db/ETFC – Ambient Temperature Functions（环境温度函数）<a id="db-etfc"></a>

定义水化热分析中使用的环境温度函数。

### 7-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/ETFC` | 全部查询 |
| `GET` | `{base_url}/db/ETFC/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/ETFC` | 创建 |
| `PUT` | `{base_url}/db/ETFC` | 全部修改 |
| `PUT` | `{base_url}/db/ETFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/ETFC` | 全部删除 |
| `DELETE` | `{base_url}/db/ETFC/{id}` | 删除指定 ID |

### 7-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函数名称 | `NAME` | String | - | Required |
| 2 | 函数类型 (`"CONST"` / `"SINE"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant 类型 (TYPE="CONST") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 温度 | `TEMP` | Number | 0 | Optional |

**Sine Function 类型 (TYPE="SINE") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 最高温度 (T) | `MAX_TEMP` | Number | 0 | Optional |
| 平均温度 (To) | `MEAN_TEMP` | Number | 0 | Optional |
| 延迟时间 (to) | `DELAY_TIME` | Number | 0 | Optional |

**User 类型 (TYPE="USER") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 比例系数 | `SCALE_FACTOR` | Number | - | Required |
| 函数数据列表 | `ITEM` | Array[Object] | - | Required |
| - 时间 | `TIME` | Number | - | Required |
| - 温度 | `VALUE` | Number | - | Required |

### 7-3. Request Body 示例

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

### 7-4. Python 示例代码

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

## 8. /db/CCFC – Convection Coefficient Functions（对流系数函数）<a id="db-ccfc"></a>

定义水化热分析中使用的对流系数函数。

### 8-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CCFC` | 全部查询 |
| `GET` | `{base_url}/db/CCFC/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/CCFC` | 创建 |
| `PUT` | `{base_url}/db/CCFC` | 全部修改 |
| `PUT` | `{base_url}/db/CCFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CCFC` | 全部删除 |
| `DELETE` | `{base_url}/db/CCFC/{id}` | 删除指定 ID |

### 8-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函数名称 | `NAME` | String | - | Required |
| 2 | 函数类型 (`"CONST"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant 类型 (TYPE="CONST") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 对流系数 | `COEF` | Number | - | Required |

**User 类型 (TYPE="USER") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 比例系数 | `SCALE_FACTOR` | Number | - | Required |
| 函数数据列表 | `ITEM` | Array[Object] | - | Required |
| - 时间 | `TIME` | Number | - | Required |
| - 对流系数 | `VALUE` | Number | - | Required |

### 8-3. Request Body 示例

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

### 8-4. Python 示例代码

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

## 9. /db/HECB – Element Convection Boundary（单元对流边界）<a id="db-hecb"></a>

定义水化热分析中单元的对流边界条件。

### 9-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HECB` | 全部查询 |
| `GET` | `{base_url}/db/HECB/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/HECB` | 创建 |
| `PUT` | `{base_url}/db/HECB` | 全部修改 |
| `PUT` | `{base_url}/db/HECB/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HECB` | 全部删除 |
| `DELETE` | `{base_url}/db/HECB/{id}` | 删除指定 ID |

### 9-2. 参数

> Assign 的键 (ID) 为施工阶段编号。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 单元对流边界列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序号 | `ID` | Integer | 0 | Optional |
| (2) | 边界组名称 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 面号 (Face#1 ~ Face#6) | `FACE_NO` | Integer | - | Required |
| (4) | 对流系数函数名称 | `CCFC_NAME` | String | - | Required |
| (5) | 环境温度函数名称 | `ETFC_NAME` | String | - | Required |

### 9-3. Request Body 示例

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

### 9-4. Python 示例代码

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

## 10. /db/HSPT – Prescribed Temperature（指定温度）<a id="db-hspt"></a>

定义水化热分析中节点的指定温度。

### 10-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HSPT` | 全部查询 |
| `GET` | `{base_url}/db/HSPT/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/HSPT` | 创建 |
| `PUT` | `{base_url}/db/HSPT` | 全部修改 |
| `PUT` | `{base_url}/db/HSPT/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HSPT` | 全部删除 |
| `DELETE` | `{base_url}/db/HSPT/{id}` | 删除指定 ID |

### 10-2. 参数

> Assign 的键 (ID) 为施工阶段编号。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 指定温度列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序号 | `ID` | Integer | 0 | Optional |
| (2) | 边界组名称 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 温度 | `TEMPER` | Number | - | Required |

### 10-3. Request Body 示例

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

### 10-4. Python 示例代码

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

## 11. /db/HSFC – Heat Source Functions（热源函数）<a id="db-hsfc"></a>

定义水化热分析中使用的热源函数。支持 Constant、Code（函数）、User 类型。

### 11-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HSFC` | 全部查询 |
| `GET` | `{base_url}/db/HSFC/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/HSFC` | 创建 |
| `PUT` | `{base_url}/db/HSFC` | 全部修改 |
| `PUT` | `{base_url}/db/HSFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HSFC` | 全部删除 |
| `DELETE` | `{base_url}/db/HSFC/{id}` | 删除指定 ID |

### 11-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函数名称 | `NAME` | String | - | Required |
| 2 | 函数类型 (`"CONST"` / `"FUNC"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant 类型 (TYPE="CONST") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 热源温度 | `TEMP_CONST` | Number | 0 | Optional |

**Code 类型 (TYPE="FUNC") – 不使用混凝土数据时的追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 是否使用混凝土数据 (`false`) | `OPT_USE_CONC_DATA` | Boolean | false | Optional |
| 最大绝热温升 (K) | `K` | Number | 0 | Optional |
| 反应速率系数 (a) | `ALPHA` | Number | 0 | Optional |

**Code 类型 (TYPE="FUNC") – 使用混凝土数据时的追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 是否使用混凝土数据 (`true`) | `OPT_USE_CONC_DATA` | Boolean | false | Optional |
| 水泥类型 (0=普通, 1=中热, 2=早强, 3=高炉矿渣, 4=粉煤灰) | `CEMENT_TYPE` | Integer | 0 | Optional |
| 温度 (0=10°C, 1=20°C, 2=30°C) | `TEMP_FUNC` | Integer | 0 | Optional |
| 水泥含量 | `CEMENT_CONT` | Number | 0 | Optional |

**User 类型 (TYPE="USER") 追加参数**

| 说明 | Key | 值类型 | 默认值 | 必填 |
|------|-----|------------|---------|----------|
| 数据类型 (false=热源, true=温度) | `IS_ADIABATIC_TEMP` | Boolean | true | Optional |
| 比例系数 | `SCALE_FACTOR` | Number | - | Required |
| 函数数据列表 | `ITEM` | Array[Object] | - | Required |
| - 时间 | `TIME` | Number | - | Required |
| - 值（温度或热源） | `VALUE` | Number | - | Required |

### 11-3. Request Body 示例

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

### 11-4. Python 示例代码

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

## 12. /db/HAHS – Assign Heat Source（分配热源）<a id="db-hahs"></a>

为单元指定热源函数。

### 12-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HAHS` | 全部查询 |
| `GET` | `{base_url}/db/HAHS/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/HAHS` | 创建 |
| `PUT` | `{base_url}/db/HAHS` | 全部修改 |
| `PUT` | `{base_url}/db/HAHS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HAHS` | 全部删除 |
| `DELETE` | `{base_url}/db/HAHS/{id}` | 删除指定 ID |

### 12-2. 参数

> Assign 的键 (ID) 为单元号。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 热源函数名称 | `FUNC_NAME` | String | - | Required |

### 12-3. Request Body 示例

```json
{
  "Assign": {
    "358": {"FUNC_NAME": "HSF_Adiabatic"},
    "359": {"FUNC_NAME": "HSF_Adiabatic"},
    "360": {"FUNC_NAME": "HSF_UserDefined"}
  }
}
```

### 12-4. Python 示例代码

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

## 13. /db/HPCE – Pipe Cooling（管冷）<a id="db-hpce"></a>

定义水化热分析中的管冷系统。

### 13-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HPCE` | 全部查询 |
| `GET` | `{base_url}/db/HPCE/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/HPCE` | 创建 |
| `PUT` | `{base_url}/db/HPCE` | 全部修改 |
| `PUT` | `{base_url}/db/HPCE/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HPCE` | 全部删除 |
| `DELETE` | `{base_url}/db/HPCE/{id}` | 删除指定 ID |

### 13-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 管冷名称 | `NAME` | String | - | Required |
| 2 | 管道直径 | `DIAMETER` | Number | 0 | Optional |
| 3 | 对流系数 | `COEF` | Number | 0 | Optional |
| 4 | 比热 | `HEAT` | Number | 0 | Optional |
| 5 | 单位重量密度 | `DENSITY` | Number | 0 | Optional |
| 6 | 进水温度 | `TEMPER` | Number | 0 | Optional |
| 7 | 流量 | `FLOW_RATE` | Number | 0 | Optional |
| 8 | 进水开始时间 | `START_TIME` | Integer | 0 | Optional |
| 9 | 进水结束时间 | `END_TIME` | Integer | 0 | Optional |
| 10 | 节点列表 | `ITEMS` | Array[Integer] | - | Required |

### 13-3. Request Body 示例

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

### 13-4. Python 示例代码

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

## 14. /db/HSTG – Define Construction Stage for Hydration（定义水化热施工阶段）<a id="db-hstg"></a>

定义水化热分析专用的施工阶段。

### 14-1. HTTP 方法及 URL

| 方法 | URL | 说明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HSTG` | 全部查询 |
| `GET` | `{base_url}/db/HSTG/{id}` | 查询指定 ID |
| `POST` | `{base_url}/db/HSTG` | 创建 |
| `PUT` | `{base_url}/db/HSTG` | 全部修改 |
| `PUT` | `{base_url}/db/HSTG/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HSTG` | 全部删除 |
| `DELETE` | `{base_url}/db/HSTG/{id}` | 删除指定 ID |

### 14-2. 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 水化热阶段名称 | `NAME` | String | - | Required |
| 2 | 是否使用初始温度 | `bINITAL_TEMP` | Boolean | false | Optional |
| 3 | 初始温度 | `INITIAL_TEMP` | Number | - | Optional |
| 4 | 追加步列表 | `ADD_STEP` | Array[Number] | - | Required |
| 5 | 激活结构组列表 | `ACT_ELEM` | Array[String] | - | Required |
| 6 | 激活边界组列表 | `ACT_BNGR` | Array[String] | - | Required |
| 7 | 钝化边界组列表 | `DACT_BNGR` | Array[String] | - | Required |
| 8 | 激活荷载组列表 | `ACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 荷载工况名称 | `LOAD_NAME` | String | - | Optional |
| (2) | 激活天数 | `DAY` | String | - | Optional |
| 9 | 钝化荷载组列表 | `DACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 荷载工况名称 | `LOAD_NAME` | String | - | Optional |
| (2) | 钝化天数 | `DAY` | String | - | Optional |

### 14-3. Request Body 示例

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

### 14-4. Python 示例代码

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

## 15. /db/SLER – Slab Long-Term Elastic Modulus Ratio for Construction Stage（施工阶段楼板长期弹性模量比）<a id="db-sler"></a>

以边界组 (Boundary Group) 为单位，定义各施工阶段的楼板长期弹性模量比。（2026-11-30 官方新增）

**Source:** [Slab Long-Term Elastic Modulus Ratio for Construction Stage ↗](https://support.midasuser.com/hc/en-us/articles/64860357625113)

### 15-1. HTTP 方法及 URL

| 方法 | URL |
| --- | --- |
| `POST` | `{base_url}/db/SLER` |
| `GET` | `{base_url}/db/SLER` |
| `PUT` | `{base_url}/db/SLER` |
| `DELETE` | `{base_url}/db/SLER` |

### 15-2. 参数

> Assign 的键 (ID) 为组合截面 (composite section) 编号。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary)。每个属性名是以字符串表示的组合截面编号（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | Slab Long-Term Elastic Modulus Ratio(CS) 范围: 1 个以上的项 | `"ITEMS"` | array [object] | - | **Required** |
| (1) | └ 边界组名称 | `"GROUP_NAME"` | string | - | Optional |
| (2) | └ 比值 范围: \> 0 | `"RATIO"` | number | - | **Required** |

### 15-3. Request Body 示例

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

### 15-4. Python 示例代码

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

## End-to-End 工作流示例<a id="workflow-example"></a>

这是桥梁施工阶段分析 + 水化热分析的典型设置流程。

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

*下一部分：[110_DB_Settlement_Misc_Loads.md](110_DB_Settlement_Misc_Loads.md)*
