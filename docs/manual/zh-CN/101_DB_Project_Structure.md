# 101. DB – Project / View / Structure Endpoints（项目 / 视图 / 结构端点）

> **非官方参考译文**，原文为 [101_DB_Project_Structure.md](../101_DB_Project_Structure.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)  
> **官方最后编辑：** 2025.11.04 · **本文件同步：** 2026-06-29  
> **适用产品：** MIDAS Civil NX · MIDAS Gen NX

---

## 概述<a id="overview"></a>

本节端点用于处理项目基本信息、单位制、结构类型、组、视图颜色、跨径·楼层（Story）数据。

**通用规则：**
- **请求体：** 以 `"Assign"` 键开头，结构为编号键(ID) → 数据
- 单位(`/db/UNIT`)·结构类型(`/db/STYP`)等新建文件必需的数据**仅支持 `GET` / `PUT`**
- 其他一般数据均支持 `POST / GET / PUT / DELETE`

| No. | Endpoint | 功能 | 方法 |
|-----|----------|------|--------|
| 1 | [`/db/PJCF`](#db-pjcf) | 项目信息 | POST, GET, PUT, DELETE |
| 2 | [`/db/UNIT`](#db-unit) | 单位制 | **GET, PUT** |
| 3 | [`/db/STYP`](#db-styp) | 结构类型 | **GET, PUT** |
| 4 | [`/db/STYP-M1`](#db-styp-m1) | 结构类型 (Hyper-S) | **GET, PUT, DELETE** |
| 5 | [`/db/GRUP`](#db-grup) | 结构组 | POST, GET, PUT |
| 6 | [`/db/BNGR`](#db-bngr) | 边界组 | POST, GET, PUT |
| 7 | [`/db/LDGR`](#db-ldgr) | 荷载组 | POST, GET, PUT, DELETE |
| 8 | [`/db/TDGR`](#db-tdgr) | 钢束组 | POST, GET, PUT, DELETE |
| 9 | [`/db/NPLN`](#db-npln) | 命名平面 | POST, GET, PUT, DELETE |
| 10 | [`/db/CO_M`](#db-co_m) | 材料颜色 | **GET, PUT** |
| 11 | [`/db/CO_S`](#db-co_s) | 截面颜色 | **GET, PUT** |
| 12 | [`/db/CO_T`](#db-co_t) | 厚度颜色 | **GET, PUT** |
| 13 | [`/db/CO_F`](#db-co_f) | 楼面荷载颜色 | **GET, PUT** |
| 14 | [`/db/SPAN`](#db-span) | 跨径信息 | POST, GET, PUT, DELETE |
| 15 | [`/db/STOR`](#db-stor) | 楼层数据 | POST, GET, PUT, DELETE |

---

## 通用辅助函数 (Python)<a id="python-helpers"></a>

```python
import requests
import os

BASE_URL = os.getenv("MIDAS_BASE_URL", "https://moa-engineers.midasit.com:443/gen")
MAPI_KEY = os.getenv("MIDAS_MAPI_KEY", "your-mapi-key-here")

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {
        "Content-Type": "application/json",
        "MAPI-Key": MAPI_KEY,
    }
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. `/db/PJCF` — Project Information（项目信息）<a id="db-pjcf"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/PJCF` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文档** | [Project Information ↗](https://support.midasuser.com/hc/en-us/articles/35801869341337) |

### JSON Schema

```json
{
  "PJCF": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "PROJECT":  { "description": "ProjectName",   "type": "string" },
      "REVISION": { "description": "RevisionInfo",  "type": "string" },
      "USER":     { "description": "User",           "type": "string" },
      "EMAIL":    { "description": "E-mail",         "type": "string" },
      "ADDRESS":  { "description": "Address",        "type": "string" },
      "TEL":      { "description": "Telephone",      "type": "string" },
      "FAX":      { "description": "Fax",            "type": "string" },
      "CLIENT":   { "description": "Client",         "type": "string" },
      "TITLE":    { "description": "Title",          "type": "string" },
      "ENGINEER": { "description": "ReviewName",     "type": "string" },
      "EDATE":    { "description": "ReviewDate",     "type": "string" },
      "CHECK1":   { "description": "ReviewName",     "type": "string" },
      "CDATE1":   { "description": "ReviewDate",     "type": "string" },
      "CHECK2":   { "description": "ReviewName",     "type": "string" },
      "CDATE2":   { "description": "ReviewDate",     "type": "string" },
      "CHECK3":   { "description": "ReviewName",     "type": "string" },
      "CDATE3":   { "description": "ReviewDate",     "type": "string" },
      "APPROVE":  { "description": "ReviewName",     "type": "string" },
      "ADATE":    { "description": "ReviewDate",     "type": "string" },
      "COMMENT":  { "description": "Comments",       "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "PROJECT":  "Cable",
      "REVISION": "940",
      "USER":     "LJW",
      "EMAIL":    "cle1123",
      "ADDRESS":  "MIDASIT",
      "TEL":      "031789",
      "FAX":      "031789",
      "CLIENT":   "MIDASIT",
      "TITLE":    "CableBridge",
      "ENGINEER": "A",
      "EDATE":    "23.11",
      "CHECK1":   "B",
      "CDATE1":   "24.11",
      "CHECK2":   "C",
      "CDATE2":   "24.12",
      "CHECK3":   "D",
      "CDATE3":   "24.12",
      "APPROVE":  "E",
      "ADATE":    "14.2",
      "COMMENT":  "Good"
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 项目名称 | `"PROJECT"` | String | - | Optional |
| 2 | 修订信息 | `"REVISION"` | String | - | Optional |
| 3 | 用户名 | `"USER"` | String | - | Optional |
| 4 | E-mail | `"EMAIL"` | String | - | Optional |
| 5 | 地址 | `"ADDRESS"` | String | - | Optional |
| 6 | 电话号码 | `"TEL"` | String | - | Optional |
| 7 | 传真号码 | `"FAX"` | String | - | Optional |
| 8 | 客户信息 | `"CLIENT"` | String | - | Optional |
| 9 | 标题 | `"TITLE"` | String | - | Optional |
| 10 | 审核人姓名 1 | `"ENGINEER"` | String | - | Optional |
| 11 | 审核日期 1 | `"EDATE"` | String | - | Optional |
| 12 | 审核人姓名 2 | `"CHECK1"` | String | - | Optional |
| 13 | 审核日期 2 | `"CDATE1"` | String | - | Optional |
| 14 | 审核人姓名 3 | `"CHECK2"` | String | - | Optional |
| 15 | 审核日期 3 | `"CDATE2"` | String | - | Optional |
| 16 | 审核人姓名 4 | `"CHECK3"` | String | - | Optional |
| 17 | 审核日期 4 | `"CDATE3"` | String | - | Optional |
| 18 | 审核人姓名 5 | `"APPROVE"` | String | - | Optional |
| 19 | 审核日期 5 | `"ADATE"` | String | - | Optional |
| 20 | 备注 | `"COMMENT"` | String | - | Optional |

> ✅ **2026-09-06 确认已解决：** 原文 Specifications 表第 18 项 Key 曾为 `"APROVE"`（只有 1 个 P）的笔误，在 2026-09-01 原文更新中已更正为 `"APPROVE"`（2 个 P）（文章 id `35801869341337`，重新确认时 `APPROVE` 出现 3 次、`APROVE` 0 次）。我们的文档一开始就是正确写法，因此表格没有修改。

### Python 示例

```python
# 프로젝트 정보 설정
result = midas_api("POST", "/db/pjcf", {
    "Assign": {
        "1": {
            "PROJECT":  "My Building Project",
            "USER":     "Dennis",
            "CLIENT":   "ABC Corp",
            "TITLE":    "10-Story RC Frame",
            "ENGINEER": "Dennis",
            "EDATE":    "2026-06-29",
            "COMMENT":  "Initial modeling"
        }
    }
})

# 프로젝트 정보 조회
result = midas_api("GET", "/db/pjcf")
print(result)
```

---

## 2. `/db/UNIT` — Unit System（单位制）<a id="db-unit"></a>

> ⚠️ **新建文件的必需数据：** 仅 `GET` / `PUT` 可用。

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/UNIT` |
| **Methods** | `GET`, `PUT` |
| **官方文档** | [Unit System ↗](https://support.midasuser.com/hc/en-us/articles/35802155483801) |

### JSON Schema

```json
{
  "UNIT": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "FORCE":  { "description": "Force",       "type": "string" },
      "DIST":   { "description": "Distance",    "type": "string" },
      "HEAT":   { "description": "Heat",        "type": "string" },
      "TEMPER": { "description": "TemperUnit",  "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "FORCE":  "KN",
      "DIST":   "M",
      "HEAT":   "KJ",
      "TEMPER": "C"
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 力（质量） · N (kg): "N" · kN (ton): "KN" · kgf (kg): "KGF" · tonf (ton): "TONF" · lbf (lb): "LBF" · kips (kips/g): "KIPS" | `"FORCE"` | String | - | Optional |
| 2 | 长度 · m: "M" · cm: "CM" · mm: "MM" · ft: "FT" · in: "IN" | `"DIST"` | String | - | Optional |
| 3 | 热量 · cal: "CAL" · kcal: "KCAL" · J: "J" · kJ: "KJ" · Btu: "BTU" | `"HEAT"` | String | - | Optional |
| 4 | 温度单位 · 摄氏: "C" · 华氏: "F" | `"TEMPER"` | String | - | Optional |

#### Force 单位详情

| 值 | 力单位 | 质量单位 |
|----|---------|----------|
| `"N"` | N | kg |
| `"KN"` | kN | ton |
| `"KGF"` | kgf | kg |
| `"TONF"` | tonf | ton |
| `"LBF"` | lbf | lb |
| `"KIPS"` | kips | kips/g |

#### Length 单位详情

| 值 | 长度单位 |
|----|----------|
| `"M"` | m |
| `"CM"` | cm |
| `"MM"` | mm |
| `"FT"` | ft |
| `"IN"` | in |

### Python 示例

```python
# 단위 설정 (SI: kN, m — 한국 건축구조 기준)
result = midas_api("PUT", "/db/unit", {
    "Assign": {
        "1": {
            "FORCE":  "KN",
            "DIST":   "M",
            "HEAT":   "KJ",
            "TEMPER": "C"
        }
    }
})

# 단위 설정 (tonf, m — 대만 RC 설계 기준)
result = midas_api("PUT", "/db/unit", {
    "Assign": {
        "1": {
            "FORCE":  "TONF",
            "DIST":   "M",
            "HEAT":   "KCAL",
            "TEMPER": "C"
        }
    }
})

# 현재 단위 조회
result = midas_api("GET", "/db/unit")
print(result)
```

---

## 3. `/db/STYP` — Structure Type（结构类型）<a id="db-styp"></a>

> ⚠️ **新建文件的必需数据：** 仅 `GET` / `PUT` 可用。

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/STYP` |
| **Methods** | `GET`, `PUT` |
| **官方文档** | [Structure Type ↗](https://support.midasuser.com/hc/en-us/articles/35802404495257) |

### JSON Schema

```json
{
  "STYP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "STYP":        { "description": "StructureType",            "type": "integer" },
      "MASS":        { "description": "MassType",                 "type": "integer" },
      "bMASSOFFSET": { "description": "ConsiderOffset",           "type": "boolean" },
      "bSELFWEIGHT": { "description": "ConvertSelfWeight",        "type": "boolean" },
      "SMASS":       { "description": "StructureMassType",        "type": "integer" },
      "GRAV":        { "description": "Gravity",                  "type": "number"  },
      "TEMP":        { "description": "InitialTemperature",       "type": "number"  },
      "bALIGNBEAM":  { "description": "AlignTopofBeamSection",    "type": "boolean" },
      "bALIGNSLAB":  { "description": "AlignTopofSlab(Plate)",    "type": "boolean" },
      "bROTRIGID":   { "description": "ConsideringRotationalRigid","type": "boolean" }
    }
  }
}
```

### Request Examples

**基本 3-D 结构（不转换自重）**

```json
{
  "Assign": {
    "1": {
      "STYP":        0,
      "MASS":        1,
      "bMASSOFFSET": false,
      "bSELFWEIGHT": false,
      "GRAV":        9.806,
      "TEMP":        0,
      "bALIGNBEAM":  false,
      "bALIGNSLAB":  false,
      "bROTRIGID":   false
    }
  }
}
```

**3-D 结构（自重 → 质量转换，考虑转动刚体）**

```json
{
  "Assign": {
    "1": {
      "STYP":        0,
      "MASS":        2,
      "bMASSOFFSET": false,
      "bSELFWEIGHT": true,
      "SMASS":       2,
      "GRAV":        9.806,
      "TEMP":        0,
      "bALIGNBEAM":  false,
      "bALIGNSLAB":  false,
      "bROTRIGID":   true
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 结构类型 · 3-D: 0 · X-Z Plane: 1 · Y-Z Plane: 2 · X-Y Plane: 3 · Constraint RZ: 4 | `"STYP"` | Integer | System | Optional |
| 2 | 质量类型 · 集中质量: 1 · 一致质量: 2 | `"MASS"` | Integer | - | Optional |
| 3 | 考虑非对角质量 | `"bMASSOFFSET"` | Boolean | `false` | Optional |
| 4 | 将自重转换为质量 | `"bSELFWEIGHT"` | Boolean | `false` | Optional |
| 5 | [当 Convert Self-weight into Masses 即 "bSELFWEIGHT" 为 True 时] 结构质量类型 · 转换为 X, Y, Z: 1 · 转换为 X, Y: 2 · 转换为 Z: 3 | `"SMASS"` | Integer | `1` | Optional |
| 6 | 重力加速度 | `"GRAV"` | Number | System | Optional |
| 7 | 初始温度 | `"TEMP"` | Number | 0 | Optional |
| 8 | 对齐梁截面顶部 | `"bALIGNBEAM"` | Boolean | `false` | Optional |
| 9 | 对齐楼板（板）顶部 | `"bALIGNSLAB"` | Boolean | `false` | Optional |
| 10 | 考虑转动刚体 | `"bROTRIGID"` | Boolean | `false` | Optional |

> ⚠️ **2026-08-25 复核更正：** `bMASSOFFSET`/`bSELFWEIGHT`/`bALIGNBEAM`/`bALIGNSLAB`/`bROTRIGID` 的默认值此前为 `-`（未注明），但原文 Specifications 表（文章 id `35802404495257`）中均明确为 `false`，故已更正。`SMASS` 也明确了默认值 `1`，一并反映。

#### Structure Type（`STYP`）详情

| 值 | 结构类型 |
|----|----------|
| `0` | 3-D（默认） |
| `1` | X-Z Plane |
| `2` | Y-Z Plane |
| `3` | X-Y Plane |
| `4` | Constraint RZ |

### Python 示例

```python
# 구조 타입 설정 (3-D, Lumped Mass, 자중 변환 없음)
result = midas_api("PUT", "/db/styp", {
    "Assign": {
        "1": {
            "STYP":        0,       # 3-D
            "MASS":        1,       # Lumped Mass
            "bMASSOFFSET": False,
            "bSELFWEIGHT": False,
            "GRAV":        9.806,
            "TEMP":        0,
            "bALIGNBEAM":  False,
            "bALIGNSLAB":  False,
            "bROTRIGID":   False
        }
    }
})

# 현재 구조 타입 조회
result = midas_api("GET", "/db/styp")
print(result)
```

---

## 4. `/db/STYP-M1` — Structure Type (Hyper-S)（结构类型 (Hyper-S)）<a id="db-styp-m1"></a>

> ⚠️ **仅限 Hyper-S(MEC) 求解器。** 该端点与经典的 `/db/STYP` 是各自独立的文章和 Schema。**Active Methods:** `GET`, `PUT`, `DELETE`（不支持 POST）。原文没有说明为何不支持 POST，也没有说明 DELETE 的实际行为（例如是重置为默认值，还是变为完全空白状态），因此无法确认 — 考虑到它与经典的 `/db/UNIT`·`/db/STYP` 一样是新建文件必然存在的数据，这一组合令人费解，建议实际使用前先用 GET 确认响应。

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/STYP-M1` |
| **Methods** | `GET`, `PUT`, `DELETE` |
| **官方文档** | [Structure Type (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56375311138201) |

### JSON Schema

```json
{
  "STYP-M1": {
    "Assign": {
      "<ID>": {
        "STYPE": { "description": "Structure Type", "type": "string (enum)" },
        "MASS_CONTROL": {
          "description": "Mass Control Parameter (Required)",
          "type": "object",
          "properties": {
            "MASS_TYPE":  { "description": "Lumped Mass(LUMPED) / Consistent Mass(CONSISTENT)", "type": "string (enum)" },
            "MASS_POS":   { "description": "MASS_TYPE=LUMPED일 때 필수 — Centroid(CENTROID) / Offset(OFFSET). MASS_TYPE=CONSISTENT면 불가", "type": "string (enum)" },
            "SELFWEIGHT": { "description": "자중을 질량으로 변환할지 여부", "type": "boolean" },
            "MASS_AXIS":  { "description": "SELFWEIGHT=true일 때 필수 — XYZ / XY / Z (SELFWEIGHT=false면 불가. MASS_TYPE=CONSISTENT & SELFWEIGHT=true면 XYZ만 허용)", "type": "string (enum)" }
          }
        },
        "GRAV":      { "description": "Gravity Acceleration", "type": "number" },
        "TEMP":      { "description": "Initial Temperature", "type": "number" },
        "ALIGNBEAM": { "description": "Align Top of Beam Section with Center Line (X-Y Plane) for Display", "type": "boolean" },
        "ALIGNSLAB": { "description": "Align Top of Slab(Plate) Section with Center Line (X-Y Plane) for Display", "type": "boolean" }
      }
    }
  }
}
```

> ⚠️ 原文 JSON Schema 将 `STYPE` enum 定义为 `["_3D", "XZ", "YZ", "XY", "RZ"]`（带前导下划线），但同一文章的 Request Examples 和 Specifications 表一律写作 `"3D"`（无下划线）。依据本仓库原则（示例优先于表），下方示例·表中使用 `"3D"`。

### Request Examples

**Lumped Mass**

```json
{
  "Assign": {
    "1": {
      "STYPE": "3D",
      "MASS_CONTROL": {
        "MASS_TYPE": "LUMPED",
        "MASS_POS": "CENTROID",
        "SELFWEIGHT": true,
        "MASS_AXIS": "XYZ"
      },
      "GRAV": 9.806,
      "TEMP": 0,
      "ALIGNBEAM": false,
      "ALIGNSLAB": false
    }
  }
}
```

**Consistent Mass**

```json
{
  "Assign": {
    "1": {
      "STYPE": "3D",
      "MASS_CONTROL": {
        "MASS_TYPE": "CONSISTENT",
        "SELFWEIGHT": true,
        "MASS_AXIS": "XYZ"
      },
      "GRAV": 9.806,
      "TEMP": 0,
      "ALIGNBEAM": false,
      "ALIGNSLAB": false
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结构类型 · 3-D: `3D` / X-Z Plane: `XZ` / Y-Z Plane: `YZ` / X-Y Plane: `XY` / Constraint RZ: `RZ` | `"STYPE"` | String (enum) | `"3D"` | Optional |
| 2 | 质量控制参数 | `"MASS_CONTROL"` | Object | – | Required |
| 2-(1) | └ 质量类型 · 集中质量: LUMPED · 一致质量: CONSISTENT | `"MASS_TYPE"` | String (enum) | – | **Required** |
| 2-(2) | └ [当 MASS_TYPE = "LUMPED" 时] 质量位置 · 按截面形心考虑质量: CENTROID · 按偏移位置考虑质量: OFFSET | `"MASS_POS"` | String (enum) | – | **Required** |
| 2-(3) | └ 将自重转换为质量 | `"SELFWEIGHT"` | Boolean | – | Required |
| 2-(4) | └ [当 SELFWEIGHT = true 时] 转换为 X, Y, Z / 转换为 X, Y / 转换为 Z · X, Y, Z: XYZ · X, Y: XY · Z: Z 当 MASS_TYPE = "CONSISTENT" 时，仅 XZY | `"MASS_AXIS"` | String (enum) | – | **Required** |
| 3 | 重力加速度 | `"GRAV"` | Number | System | Optional |
| 4 | 初始温度 | `"TEMP"` | Number | `0` | Optional |
| 5 | 显示时将梁截面顶部与中心线对齐 (X-Y Plane) | `"ALIGNBEAM"` | Boolean | `false` | Optional |
| 6 | 显示时将楼板（板）截面顶部与中心线对齐 (X-Y Plane) | `"ALIGNSLAB"` | Boolean | `false` | Optional |

### Python 示例

```python
# 구조 타입 설정 (Hyper-S, 3-D, Lumped Mass, 자중 변환 있음)
payload = {
    "Assign": {
        "1": {
            "STYPE": "3D",
            "MASS_CONTROL": {
                "MASS_TYPE": "LUMPED",
                "MASS_POS": "CENTROID",
                "SELFWEIGHT": True,
                "MASS_AXIS": "XYZ"
            },
            "GRAV": 9.806,
            "TEMP": 0,
            "ALIGNBEAM": False,
            "ALIGNSLAB": False
        }
    }
}
result = midas_api("PUT", "/db/STYP-M1", payload)

# 현재 구조 타입(Hyper-S) 조회
result = midas_api("GET", "/db/STYP-M1")
print(result)
```

---

## 5. `/db/GRUP` — Structure Group（结构组）<a id="db-grup"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/GRUP` |
| **Methods** | `POST`, `GET`, `PUT` |
| **官方文档** | [Structure Group ↗](https://support.midasuser.com/hc/en-us/articles/35802441712921) |

### JSON Schema

```json
{
  "GRUP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":   { "description": "GroupName",    "type": "string" },
      "P_TYPE": { "description": "PlaneType",    "type": "integer" },
      "N_LIST": {
        "description": "NodeList",
        "type": "array",
        "items": { "type": "integer" }
      },
      "E_LIST": {
        "description": "ElementList",
        "type": "array",
        "items": { "type": "integer" }
      }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "NAME":   "CENTER_",
      "P_TYPE": 0,
      "N_LIST": [1, 2, 3, 4, 5],
      "E_LIST": [1, 2, 3, 4, 5]
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 结构组名称 | `"NAME"` | String | - | **Required** |
| 2 | 平面类型 | `"P_TYPE"` | Integer | 0 | Optional |
| 3 | 节点列表 | `"N_LIST"` | Array [Integer] | - | Optional |
| 4 | 单元列表 | `"E_LIST"` | Array [Integer] | - | Optional |

### Python 示例

```python
# 구조 그룹 생성 (노드·요소 포함)
result = midas_api("POST", "/db/grup", {
    "Assign": {
        "1": {
            "NAME":   "Column_Group",
            "P_TYPE": 0,
            "N_LIST": [1, 2, 3, 4],
            "E_LIST": [1, 2, 3, 4]
        },
        "2": {
            "NAME":   "Beam_Group",
            "P_TYPE": 0,
            "N_LIST": [5, 6, 7, 8],
            "E_LIST": [5, 6, 7, 8]
        }
    }
})

# 전체 그룹 조회
result = midas_api("GET", "/db/grup")
print(result)
```

---

## 6. `/db/BNGR` — Boundary Group（边界组）<a id="db-bngr"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/BNGR` |
| **Methods** | `POST`, `GET`, `PUT` |
| **官方文档** | [Boundary Group ↗](https://support.midasuser.com/hc/en-us/articles/35804937452313) |

### JSON Schema

```json
{
  "BNGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":     { "description": "BoundaryGroupName", "type": "string" },
      "AUTOTYPE": { "description": "AutoType",          "type": "integer" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": { "NAME": "fix1", "AUTOTYPE": 0 },
    "2": { "NAME": "fix2", "AUTOTYPE": 0 },
    "3": { "NAME": "fix3", "AUTOTYPE": 0 }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 边界组名称 | `"NAME"` | String | - | **Required** |
| 2 | 组合截面中 CR/SH 的自动生成边界组 ¹⁾ · Creep Boundary Group: 0 · Shrinkage Boundary Group: 1 | `"AUTOTYPE"` | Integer | Auto | Optional |

> ¹⁾ 组合截面（Composite Section）的徐变（Creep）/收缩（Shrinkage）自动边界组

### Python 示例

```python
# 경계 그룹 생성
result = midas_api("POST", "/db/bngr", {
    "Assign": {
        "1": { "NAME": "Foundation_BG", "AUTOTYPE": 0 },
        "2": { "NAME": "Stage1_BG",     "AUTOTYPE": 0 }
    }
})
print(result)
```

---

## 7. `/db/LDGR` — Load Group（荷载组）<a id="db-ldgr"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/LDGR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文档** | [Load Group ↗](https://support.midasuser.com/hc/en-us/articles/35804975346841) |

### JSON Schema

```json
{
  "LDGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "LoadGroupName", "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": { "NAME": "SW" },
    "2": { "NAME": "WetConcrete" }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 荷载组名称 | `"NAME"` | String | - | **Required** |

### Python 示例

```python
# 하중 그룹 생성
result = midas_api("POST", "/db/ldgr", {
    "Assign": {
        "1": { "NAME": "Dead_Load_Group" },
        "2": { "NAME": "Live_Load_Group" },
        "3": { "NAME": "Wind_Load_Group" }
    }
})

# 특정 하중 그룹 삭제
result = midas_api("DELETE", "/db/ldgr", {
    "Assign": { "3": {} }
})
print(result)
```

---

## 8. `/db/TDGR` — Tendon Group（钢束组）<a id="db-tdgr"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/TDGR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文档** | [Tendon Group ↗](https://support.midasuser.com/hc/en-us/articles/35805198736793) |

### JSON Schema

```json
{
  "TDGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "Name", "type": "string" }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": { "NAME": "TGR1" },
    "2": { "NAME": "TGR2" }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 钢束组名称 | `"NAME"` | String | - | **Required** |

### Python 示例

```python
# 텐던 그룹 생성 (PSC 교량 등에서 사용)
result = midas_api("POST", "/db/tdgr", {
    "Assign": {
        "1": { "NAME": "Tendon_Span1" },
        "2": { "NAME": "Tendon_Span2" }
    }
})
print(result)
```

---

## 9. `/db/NPLN` — Named Plane（命名平面）<a id="db-npln"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/NPLN` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文档** | [Named Plane ↗](https://support.midasuser.com/hc/en-us/articles/35805287066649) |

### JSON Schema

```json
{
  "NPLN": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "PlaneName", "type": "string" },
      "TYPE": { "description": "PlaneType", "type": "integer" },
      "TOL":  { "description": "Tolerance", "type": "number" },
      "POINT": {
        "description": "Point",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ITEM": {
              "description": "PointItem",
              "type": "array",
              "items": { "type": "number" }
            }
          }
        }
      },
      "COORD": { "description": "Coord", "type": "number" }
    }
  }
}
```

### Request Example

```json
{
  "NPLN": {
    "1": {
      "NAME": "NP11",
      "TYPE": 1,
      "TOL":  1,
      "POINT": [
        { "ITEM": [0,     235,  0] },
        { "ITEM": [0,     9710, 0] },
        { "ITEM": [15250, 9710, 0] }
      ]
    },
    "2": {
      "NAME":  "NP12",
      "TYPE":  2,
      "TOL":   1,
      "COORD": -12000
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 平面名称 | `"NAME"` | String | - | **Required** |
| 2 | 平面类型 · `1`=3 点 / `2`=X-Y 平面 / `3`=X-Z 平面 / `4`=Y-Z 平面 | `"TYPE"` | Integer | - | **Required** |
| 3 | 容差 | `"TOL"` | Number | `0` | Optional |
| 4 | [当 Plane Type 即 "TYPE" 为 1 时] 点数据 | `"POINT"[].ITEM"` | Array [Number] | - | Required (TYPE=1) |
| 5 | [当 Plane Type 即 "TYPE" 为 2 至 4 时] 坐标 | `"COORD"` | Number | `0` | Optional |

> ⚠️ **2026-08-25 复核更正：** `TOL` 默认值 `-`→`0`；`COORD` 在原文 Specifications 表中并非 Required，而是明确为 **Optional（默认值 0）**，故已更正（文章 id `35805287066649`）。由于它在 TYPE=1 时不会被使用，实务上看起来像「条件必填」，但原文写法为 Optional。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `POINT` 类型（本文 `Array [Number]`，官方表 `Object`）— 官方文章 35805287066649 的请求示例「Named Plane」中 `NPLN.1.POINT` 使用 `[{"ITEM":[0,235,0]},{"ITEM":[0,9710,0]},{"ITEM":[15250,9710,0]}]`（array）。

#### Plane Type 详情

| 值 | 类型 | 所需数据 |
|----|------|------------|
| `1` | 3 Points | `POINT`（3 个点的坐标） |
| `2` | X-Y Plane | `COORD`（Z 位置） |
| `3` | X-Z Plane | `COORD`（Y 位置） |
| `4` | Y-Z Plane | `COORD`（X 位置） |

### Python 示例

```python
# 3점으로 정의하는 평면
result = midas_api("POST", "/db/npln", {
    "NPLN": {
        "1": {
            "NAME": "FloorPlane_1F",
            "TYPE": 2,       # X-Y Plane
            "TOL":  1,
            "COORD": 0       # Z = 0 (1층 바닥)
        },
        "2": {
            "NAME": "FloorPlane_2F",
            "TYPE": 2,
            "TOL":  1,
            "COORD": 3200    # Z = 3200mm (2층 바닥)
        }
    }
})
print(result)
```

---

## 10. `/db/CO_M` — Material Color（材料颜色）<a id="db-co_m"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_M` |
| **Methods** | `GET`, `PUT` |
| **官方文档** | [Material Color ↗](https://support.midasuser.com/hc/en-us/articles/35805703171353) |

### JSON Schema

```json
{
  "CO_M": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "W_R":    { "description": "WireFrameRed",    "type": "integer" },
      "W_G":    { "description": "WireFrameGreen",  "type": "integer" },
      "W_B":    { "description": "WireFrameBlue",   "type": "integer" },
      "HF_R":   { "description": "HiddenFillRed",   "type": "integer" },
      "HF_G":   { "description": "HiddenFillGreen", "type": "integer" },
      "HF_B":   { "description": "HiddenFillBlue",  "type": "integer" },
      "HE_R":   { "description": "HiddenEdgeRed",   "type": "integer" },
      "HE_G":   { "description": "HiddenEdgeGreen", "type": "integer" },
      "HE_B":   { "description": "HiddenEdgeBlue",  "type": "integer" },
      "bBLEMD": { "description": "OpacityBoolean",  "type": "boolean" },
      "FACT":   { "description": "OpacityValue",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "W_R": 131, "W_G": 131, "W_B": 131,
      "HF_R": 178, "HF_G": 178, "HF_B": 178,
      "HE_R": 131, "HE_G": 131, "HE_B": 131,
      "bBLEMD": false,
      "FACT": 0.5
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 线框红色 | `"W_R"` | Integer | - | Optional |
| 2 | 线框绿色 | `"W_G"` | Integer | - | Optional |
| 3 | 线框蓝色 | `"W_B"` | Integer | - | Optional |
| 4 | 消隐填充红色 | `"HF_R"` | Integer | - | Optional |
| 5 | 消隐填充绿色 | `"HF_G"` | Integer | - | Optional |
| 6 | 消隐填充蓝色 | `"HF_B"` | Integer | - | Optional |
| 7 | 消隐边缘红色 | `"HE_R"` | Integer | - | Optional |
| 8 | 消隐边缘绿色 | `"HE_G"` | Integer | - | Optional |
| 9 | 消隐边缘蓝色 | `"HE_B"` | Integer | - | Optional |
| 10 | 不透明度选项 | `"bBLEMD"` | Boolean | - | Optional |
| 11 | 不透明度值 · 当 Opacity Option 即 "bBLEMD" 为 True 时 | `"FACT"` | Number | - | Optional |

### Python 示例

```python
# 재료 색상 설정 (재료 ID 1번 = 회색 계열)
result = midas_api("PUT", "/db/co_m", {
    "Assign": {
        "1": {
            "W_R": 131, "W_G": 131, "W_B": 131,
            "HF_R": 178, "HF_G": 178, "HF_B": 178,
            "HE_R": 131, "HE_G": 131, "HE_B": 131,
            "bBLEMD": False,
            "FACT": 0.5
        }
    }
})
print(result)
```

---

## 11. `/db/CO_S` — Section Color（截面颜色）<a id="db-co_s"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_S` |
| **Methods** | `GET`, `PUT` |
| **官方文档** | [Section Color ↗](https://support.midasuser.com/hc/en-us/articles/35805763514393) |

### JSON Schema

```json
{
  "CO_S": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "W_R":    { "description": "WireFrameRed",    "type": "integer" },
      "W_G":    { "description": "WireFrameGreen",  "type": "integer" },
      "W_B":    { "description": "WireFrameBlue",   "type": "integer" },
      "HF_R":   { "description": "HiddenFillRed",   "type": "integer" },
      "HF_G":   { "description": "HiddenFillGreen", "type": "integer" },
      "HF_B":   { "description": "HiddenFillBlue",  "type": "integer" },
      "HE_R":   { "description": "HiddenEdgeRed",   "type": "integer" },
      "HE_G":   { "description": "HiddenEdgeGreen", "type": "integer" },
      "HE_B":   { "description": "HiddenEdgeBlue",  "type": "integer" },
      "bBLEMD": { "description": "OpacityBoolean",  "type": "boolean" },
      "FACT":   { "description": "OpacityValue",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "2": {
      "W_R": 111, "W_G": 142, "W_B": 91,
      "HF_R": 159, "HF_G": 205, "HF_B": 131,
      "HE_R": 111, "HE_G": 142, "HE_B": 91,
      "bBLEMD": false,
      "FACT": 0.5
    }
  }
}
```

### Specifications

与 CO_M 字段结构相同（键名相同）。按 Section ID 指定颜色。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1–9 | 线框 / 消隐填充 / 消隐边缘 RGB (0–255) | `"W_R"` ~ `"HE_B"` | Integer | - | Optional |
| 10 | 不透明度选项 | `"bBLEMD"` | Boolean | - | Optional |
| 11 | 不透明度值 · 当 Opacity Option 即 "bBLEMD" 为 True 时 | `"FACT"` | Number | - | Optional |

### Python 示例

```python
# 단면 색상 설정 (단면 ID 2번 = 녹색 계열)
result = midas_api("PUT", "/db/co_s", {
    "Assign": {
        "2": {
            "W_R": 111, "W_G": 142, "W_B": 91,
            "HF_R": 159, "HF_G": 205, "HF_B": 131,
            "HE_R": 111, "HE_G": 142, "HE_B": 91,
            "bBLEMD": False,
            "FACT": 0.5
        }
    }
})
print(result)
```

---

## 12. `/db/CO_T` — Thickness Color（厚度颜色）<a id="db-co_t"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_T` |
| **Methods** | `GET`, `PUT` |
| **官方文档** | [Thickness Color ↗](https://support.midasuser.com/hc/en-us/articles/35805833925785) |

### JSON Schema

与 CO_M、CO_S 字段结构相同。

```json
{
  "CO_T": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "W_R":    { "description": "WireFrameRed",    "type": "integer" },
      "W_G":    { "description": "WireFrameGreen",  "type": "integer" },
      "W_B":    { "description": "WireFrameBlue",   "type": "integer" },
      "HF_R":   { "description": "HiddenFillRed",   "type": "integer" },
      "HF_G":   { "description": "HiddenFillGreen", "type": "integer" },
      "HF_B":   { "description": "HiddenFillBlue",  "type": "integer" },
      "HE_R":   { "description": "HiddenEdgeRed",   "type": "integer" },
      "HE_G":   { "description": "HiddenEdgeGreen", "type": "integer" },
      "HE_B":   { "description": "HiddenEdgeBlue",  "type": "integer" },
      "bBLEMD": { "description": "OpacityBoolean",  "type": "boolean" },
      "FACT":   { "description": "OpacityValue",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "W_R": 111, "W_G": 142, "W_B": 91,
      "HF_R": 159, "HF_G": 205, "HF_B": 131,
      "HE_R": 111, "HE_G": 142, "HE_B": 91,
      "bBLEMD": false,
      "FACT": 0.5
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1–9 | 线框 / 消隐填充 / 消隐边缘 RGB (0–255) | `"W_R"` ~ `"HE_B"` | Integer | - | Optional |
| 10 | 不透明度选项 | `"bBLEMD"` | Boolean | - | Optional |
| 11 | 不透明度值 · 当 Opacity Option 即 "bBLEMD" 为 True 时 | `"FACT"` | Number | - | Optional |

### Python 示例

```python
# 두께 색상 설정 (두께 ID 1번)
result = midas_api("PUT", "/db/co_t", {
    "Assign": {
        "1": {
            "W_R": 111, "W_G": 142, "W_B": 91,
            "HF_R": 159, "HF_G": 205, "HF_B": 131,
            "HE_R": 111, "HE_G": 142, "HE_B": 91,
            "bBLEMD": False, "FACT": 0.5
        }
    }
})
print(result)
```

---

## 13. `/db/CO_F` — Floor Load Color（楼面荷载颜色）<a id="db-co_f"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_F` |
| **Methods** | `GET`, `PUT` |
| **官方文档** | [Floor Load Color ↗](https://support.midasuser.com/hc/en-us/articles/35805846236441) |

### JSON Schema

```json
{
  "CO_F": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":         { "description": "FloorLoadTypeName", "type": "string"  },
      "WF_R":         { "description": "WireFrame_Red",     "type": "integer" },
      "WF_G":         { "description": "WireFrame_Green",   "type": "integer" },
      "WF_B":         { "description": "WireFrame_Blue",    "type": "integer" },
      "HF_R":         { "description": "HiddenFill_Red",    "type": "integer" },
      "HF_G":         { "description": "HiddenFill_Green",  "type": "integer" },
      "HF_B":         { "description": "HiddenFill_Blue",   "type": "integer" },
      "HE_R":         { "description": "HiddenEdge_Red",    "type": "integer" },
      "HE_G":         { "description": "HiddenEdge_Green",  "type": "integer" },
      "HE_B":         { "description": "HiddenEdge_Blue",   "type": "integer" },
      "OPT_BLEND":    { "description": "Blending",          "type": "boolean" },
      "BLEND_FACTOR": { "description": "BlendingFactor",    "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "NAME": "FL",
      "WF_R": 166, "WF_G": 202, "WF_B": 240,
      "HF_R": 166, "HF_G": 202, "HF_B": 240,
      "HE_R": 166, "HE_G": 202, "HE_B": 240,
      "OPT_BLEND":    true,
      "BLEND_FACTOR": 0.25
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 楼面荷载类型名称 | `"NAME"` | String | - | **Required** |
| 2 | 线框红色 (0–255) | `"WF_R"` | Integer | - | Optional |
| 3 | 线框绿色 (0–255) | `"WF_G"` | Integer | - | Optional |
| 4 | 线框蓝色 (0–255) | `"WF_B"` | Integer | - | Optional |
| 5 | 消隐填充红色 | `"HF_R"` | Integer | - | Optional |
| 6 | 消隐填充绿色 | `"HF_G"` | Integer | - | Optional |
| 7 | 消隐填充蓝色 | `"HF_B"` | Integer | - | Optional |
| 8 | 消隐边缘红色 | `"HE_R"` | Integer | - | Optional |
| 9 | 消隐边缘绿色 | `"HE_G"` | Integer | - | Optional |
| 10 | 消隐边缘蓝色 | `"HE_B"` | Integer | - | Optional |
| 11 | 混合选项 | `"OPT_BLEND"` | Boolean | - | Optional |
| 12 | 混合系数 · 当 Blending Option 即 "OPT_BLEND" 为 True 时 | `"BLEND_FACTOR"` | Number | - | Optional |

### Python 示例

```python
# 바닥하중 타입 색상 설정
result = midas_api("PUT", "/db/co_f", {
    "Assign": {
        "1": {
            "NAME": "Residential_Floor",
            "WF_R": 166, "WF_G": 202, "WF_B": 240,
            "HF_R": 166, "HF_G": 202, "HF_B": 240,
            "HE_R": 166, "HE_G": 202, "HE_B": 240,
            "OPT_BLEND": True,
            "BLEND_FACTOR": 0.25
        }
    }
})
print(result)
```

<!-- om-fields:35805846236441 -->
**OM 原文补充字段 — Floor Load Color ([35805846236441](https://support.midasuser.com/hc/en-us/articles/35805846236441))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 2 | Wire Frame Red | `"W_R"` | Integer | - | Optional |
| 3 | Wire Frame Green | `"W_G"` | Integer | - | Optional |
| 4 | Wire Frame Blue | `"W_B"` | Integer | - | Optional |

<!-- /om-fields -->


---

## 14. `/db/SPAN` — Span Information（跨径信息）<a id="db-span"></a>

> ⚠️ 对照官方表格及英文、韩文原文后，保留以下写法。
> - `SPAN_LIST` 类型（本文 `Array [Number]`，官方表 `Number`）— 官方文章 35805957502233 的请求示例「Span Information」中 `Assign.1.SPAN_LIST` 使用 `[2.5,5,32.5]`（array）。
> - `SPAN_BASE_ITEMS` 类型（本文 `Integer`，官方表 `Object`）— 官方示例中的 SPAN_BASE_ITEMS 是数组，该行说明的是数组元素的整数 ELEM_KEY。无法套用上层的 Object 写法。
> - `SPAN_BASE_ITEMS` 类型（本文 `Integer`，官方表 `Object`）— 官方示例中的 SPAN_BASE_ITEMS 是数组，该行说明的是数组元素的整数 SUPPORT。无法套用上层的 Object 写法。

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/SPAN` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文档** | [Span Information ↗](https://support.midasuser.com/hc/en-us/articles/35805957502233) |

### JSON Schema

```json
{
  "SPAN": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":       { "description": "Name",       "type": "string"  },
      "bEXACTSPAN": { "description": "bExactSpan", "type": "boolean" },
      "DIRECTION":  { "description": "nDirection", "type": "integer" },
      "SECTTYPE":   { "description": "nSectType",  "type": "integer" },
      "SPAN_LIST":  {
        "description": "Span",
        "type": "array",
        "items": { "type": "number" }
      },
      "SPAN_BASE_ITEMS": {
        "description": "SpanBaseItems",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "ELEM_KEY": { "description": "Element", "type": "integer" },
            "SUPPORT":  { "description": "Support", "type": "integer" }
          }
        }
      }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "NAME":       "s1",
      "bEXACTSPAN": true,
      "DIRECTION":  0,
      "SECTTYPE":   0,
      "SPAN_LIST":  [2.5, 5, 32.5],
      "SPAN_BASE_ITEMS": [
        { "ELEM_KEY": 1,  "SUPPORT": 1 },
        { "ELEM_KEY": 2,  "SUPPORT": 1 },
        { "ELEM_KEY": 3,  "SUPPORT": 2 },
        { "ELEM_KEY": 4,  "SUPPORT": 0 }
      ]
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 跨径名称 | `"NAME"` | String | - | **Required** |
| 2 | 精确跨径选项 | `"bEXACTSPAN"` | Boolean | - | **Required** |
| 3 | 多主梁的内侧方向 · (-) 局部 y: 0 · (+) 局部 y: 1 · 两侧: 2 · 无: 3 | `"DIRECTION"` | Integer | - | **Required** |
| 4 | 分配单元 · 按选择: 0 · 按编号: 1 | `"SECTTYPE"` | Integer | - | **Required** |
| 5 | [当 Exact Span Option 即 "bEXACTSPAN" 为 True 时] 按单元长度划分跨径 | `"SPAN_LIST"` | Array [Number] | - | **Required** |
| 6 | [当 Exact Span Option 即 "bEXACTSPAN" 为 True 时] 单元号 | `"SPAN_BASE_ITEMS"[].ELEM_KEY"` | Integer | - | Required (bEXACTSPAN=true) |
| 7 | 跨径基准项 · 支承类型 · `0`=无 / `1`=起点 / `2`=终点 | `"SPAN_BASE_ITEMS"[].SUPPORT"` | Integer | - | Required (bEXACTSPAN=true) |

### Python 示例

```python
# 스팬 정보 설정 (교량 등)
result = midas_api("POST", "/db/span", {
    "Assign": {
        "1": {
            "NAME":       "Main_Span",
            "bEXACTSPAN": True,
            "DIRECTION":  0,
            "SECTTYPE":   0,
            "SPAN_LIST":  [40.0, 60.0, 40.0],
            "SPAN_BASE_ITEMS": [
                {"ELEM_KEY": 1, "SUPPORT": 1},
                {"ELEM_KEY": 5, "SUPPORT": 2},
            ]
        }
    }
})
print(result)
```

---

## 15. `/db/STOR` — Story Data（楼层数据）<a id="db-stor"></a>

### 基本信息

| 项目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/STOR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文档** | [Story Data ↗](https://support.midasuser.com/hc/en-us/articles/49513466793113) |

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "STORY_NAME":               { "description": "StoryName",                            "type": "string"  },
      "STORY_LEVEL":              { "description": "StoryLevel",                           "type": "number"  },
      "bFLOOR_DIAPHRAGM":         { "description": "FloorDiaphragm",                      "type": "boolean" },
      "WIND_FLOOR_WIDTH_X":       { "description": "WindFloorWidthX-Dir",                 "type": "number"  },
      "WIND_FLOOR_WIDTH_Y":       { "description": "WindFloorWidthY-Dir",                 "type": "number"  },
      "WIND_CENTER_X":            { "description": "WindFloorCenterXc",                   "type": "number"  },
      "WIND_CENTER_Y":            { "description": "WindFloorCenterYc",                   "type": "number"  },
      "WIND_ECCENT_X":            { "description": "WindEccentricityX-Dir",               "type": "number"  },
      "WIND_ECCENT_Y":            { "description": "WindEccentricityY-Dir",               "type": "number"  },
      "SEIS_ACC_ECCENT_X":        { "description": "SeismicAccidentalEccentricityX-Dir",  "type": "number"  },
      "SEIS_ACC_ECCENT_Y":        { "description": "SeismicAccidentalEccentricityY-Dir",  "type": "number"  },
      "SEIS_INHERENT_ECCENT_X":   { "description": "SeismicInherentEccentricityX-Dir",    "type": "number"  },
      "SEIS_INHERENT_ECCENT_Y":   { "description": "SeismicInherentEccentricityY-Dir",    "type": "number"  },
      "SEIS_TORSIONAL_AMP_FACTOR_X": { "description": "SeismicTorsionalAmpFactorX-Dir",  "type": "number"  },
      "SEIS_TORSIONAL_AMP_FACTOR_Y": { "description": "SeismicTorsionalAmpFactorY-Dir",  "type": "number"  }
    }
  }
}
```

### Request Example

```json
{
  "Assign": {
    "1": {
      "STORY_NAME":               "1F",
      "STORY_LEVEL":              0,
      "bFLOOR_DIAPHRAGM":         false,
      "WIND_FLOOR_WIDTH_X":       36,
      "WIND_FLOOR_WIDTH_Y":       27.6,
      "WIND_CENTER_X":            18,
      "WIND_CENTER_Y":            13.8,
      "WIND_ECCENT_X":            5.4,
      "WIND_ECCENT_Y":            4.14,
      "SEIS_ACC_ECCENT_X":        1.8,
      "SEIS_ACC_ECCENT_Y":        1.38,
      "SEIS_INHERENT_ECCENT_X":   0,
      "SEIS_INHERENT_ECCENT_Y":   0,
      "SEIS_TORSIONAL_AMP_FACTOR_X": 1,
      "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
    },
    "2": {
      "STORY_NAME":               "2F",
      "STORY_LEVEL":              5,
      "bFLOOR_DIAPHRAGM":         true,
      "WIND_FLOOR_WIDTH_X":       36,
      "WIND_FLOOR_WIDTH_Y":       29.1,
      "WIND_CENTER_X":            18,
      "WIND_CENTER_Y":            14.55,
      "WIND_ECCENT_X":            5.4,
      "WIND_ECCENT_Y":            4.365,
      "SEIS_ACC_ECCENT_X":        1.8,
      "SEIS_ACC_ECCENT_Y":        1.455,
      "SEIS_INHERENT_ECCENT_X":   0,
      "SEIS_INHERENT_ECCENT_Y":   0,
      "SEIS_TORSIONAL_AMP_FACTOR_X": 1,
      "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
    }
  }
}
```

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 楼层名称 | `"STORY_NAME"` | String | - | **Required** |
| 2 | 楼层高度（标高） | `"STORY_LEVEL"` | Number | - | **Required** |
| 3 | 在水平荷载分配中，某一楼层标高处的楼板是否假定为刚性隔板。 | `"bFLOOR_DIAPHRAGM"` | Boolean | false | **Required** |
| 4 | 承受 GCS Y 方向风荷载时，建筑物在 X 轴方向的有效宽度 | `"WIND_FLOOR_WIDTH_X"` | Number | - | **Required** |
| 5 | 承受 GCS X 方向风荷载时，建筑物在 Y 轴方向的有效宽度 | `"WIND_FLOOR_WIDTH_Y"` | Number | - | **Required** |
| 6 | 风荷载作用位置在 GCS X 方向上的坐标 | `"WIND_CENTER_X"` | Number | - | **Required** |
| 7 | 风荷载作用位置在 GCS Y 方向上的坐标 | `"WIND_CENTER_Y"` | Number | - | **Required** |
| 8 | GCS Y 方向风荷载作用下各楼层 X 方向的偏心距 | `"WIND_ECCENT_X"` | Number | - | **Required** |
| 9 | GCS X 方向风荷载作用下各楼层 Y 方向的偏心距 | `"WIND_ECCENT_Y"` | Number | - | **Required** |
| 10 | GCS Y 方向地震荷载作用下各楼层 X 方向的偶然偏心距 | `"SEIS_ACC_ECCENT_X"` | Number | - | **Required** |
| 11 | GCS X 方向地震荷载作用下各楼层 Y 方向的偶然偏心距 | `"SEIS_ACC_ECCENT_Y"` | Number | - | **Required** |
| 12 | GCS Y 方向地震荷载作用下各楼层 X 方向的固有偏心距 | `"SEIS_INHERENT_ECCENT_X"` | Number | - | **Required** |
| 13 | GCS X 方向地震荷载作用下各楼层 Y 方向的固有偏心距 | `"SEIS_INHERENT_ECCENT_Y"` | Number | - | **Required** |
| 14 | X 方向地震扭转放大系数 | `"SEIS_TORSIONAL_AMP_FACTOR_X"` | Number | - | **Required** |
| 15 | Y 方向地震扭转放大系数 | `"SEIS_TORSIONAL_AMP_FACTOR_Y"` | Number | - | **Required** |

### Python 示例 — 自动生成多层建筑的楼层数据

```python
def create_story_data(story_heights: list, floor_width_x: float, floor_width_y: float,
                       eccentricity_ratio: float = 0.05) -> dict:
    """
    다층 건물 층 데이터를 자동 생성합니다.

    Args:
        story_heights  : 각 층의 절대 높이(elevation) 리스트. 예: [0, 4, 8, 12]
        floor_width_x  : 바닥판 X 방향 폭 (m)
        floor_width_y  : 바닥판 Y 방향 폭 (m)
        eccentricity_ratio: 편심률 (기본 5%)

    Returns:
        dict: /db/STOR에 전달할 Assign 딕셔너리
    """
    story_names = ["B1F", "1F"] + [f"{i}F" for i in range(2, len(story_heights))]
    story_names[-1] = "Roof"

    assign = {}
    for i, (name, level) in enumerate(zip(story_names, story_heights), start=1):
        eccent_x = floor_width_x * eccentricity_ratio
        eccent_y = floor_width_y * eccentricity_ratio
        assign[str(i)] = {
            "STORY_NAME":               name,
            "STORY_LEVEL":              level,
            "bFLOOR_DIAPHRAGM":         (i > 1),   # 지상층부터 강성 다이아프램 적용
            "WIND_FLOOR_WIDTH_X":       floor_width_x,
            "WIND_FLOOR_WIDTH_Y":       floor_width_y,
            "WIND_CENTER_X":            floor_width_x / 2,
            "WIND_CENTER_Y":            floor_width_y / 2,
            "WIND_ECCENT_X":            eccent_x,
            "WIND_ECCENT_Y":            eccent_y,
            "SEIS_ACC_ECCENT_X":        eccent_x * 0.333,
            "SEIS_ACC_ECCENT_Y":        eccent_y * 0.333,
            "SEIS_INHERENT_ECCENT_X":   0,
            "SEIS_INHERENT_ECCENT_Y":   0,
            "SEIS_TORSIONAL_AMP_FACTOR_X": 1,
            "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
        }
    return assign


# 10층 건물 (층고 4m), 바닥판 36m × 27.6m
story_heights = [i * 4 for i in range(11)]  # [0, 4, 8, ..., 40]
story_heights[0] = 0  # 1F = GL

assign_data = create_story_data(
    story_heights=story_heights,
    floor_width_x=36.0,
    floor_width_y=27.6
)
result = midas_api("POST", "/db/stor", {"Assign": assign_data})
print(result)
```

---

## 整个项目初始设置工作流<a id="project-setup-workflow"></a>

```python
import requests, os

BASE_URL = os.getenv("MIDAS_BASE_URL", "https://moa-engineers.midasit.com:443/gen")
MAPI_KEY = os.getenv("MIDAS_MAPI_KEY", "your-mapi-key-here")

def midas_api(method, endpoint, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    res = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{res.status_code}] {method.upper()} {endpoint}")
    return res.json() if res.text else {}


# ── Step 1: 새 프로젝트 ──────────────────────────────────
midas_api("POST", "/doc/new", {"Argument": {}})

# ── Step 2: 단위 설정 (kN, m) ───────────────────────────
midas_api("PUT", "/db/unit", {
    "Assign": {"1": {"FORCE": "KN", "DIST": "M", "HEAT": "KJ", "TEMPER": "C"}}
})

# ── Step 3: 구조 타입 (3-D, Lumped Mass) ─────────────────
midas_api("PUT", "/db/styp", {
    "Assign": {"1": {
        "STYP": 0, "MASS": 1, "bMASSOFFSET": False,
        "bSELFWEIGHT": False, "GRAV": 9.806, "TEMP": 0,
        "bALIGNBEAM": False, "bALIGNSLAB": False, "bROTRIGID": False
    }}
})

# ── Step 4: 프로젝트 정보 ───────────────────────────────
midas_api("POST", "/db/pjcf", {
    "Assign": {"1": {
        "PROJECT": "10F RC Frame", "USER": "Dennis",
        "CLIENT": "ABC Corp", "TITLE": "Structural Analysis"
    }}
})

# ── Step 5: 층 데이터 (10층 @ 4m) ──────────────────────
story_names = [f"{i}F" for i in range(1, 11)] + ["Roof"]
assign = {}
for i, name in enumerate(story_names, start=1):
    assign[str(i)] = {
        "STORY_NAME": name, "STORY_LEVEL": (i - 1) * 4,
        "bFLOOR_DIAPHRAGM": (i > 1),
        "WIND_FLOOR_WIDTH_X": 36, "WIND_FLOOR_WIDTH_Y": 27.6,
        "WIND_CENTER_X": 18, "WIND_CENTER_Y": 13.8,
        "WIND_ECCENT_X": 1.8, "WIND_ECCENT_Y": 1.38,
        "SEIS_ACC_ECCENT_X": 1.8, "SEIS_ACC_ECCENT_Y": 1.38,
        "SEIS_INHERENT_ECCENT_X": 0, "SEIS_INHERENT_ECCENT_Y": 0,
        "SEIS_TORSIONAL_AMP_FACTOR_X": 1, "SEIS_TORSIONAL_AMP_FACTOR_Y": 1
    }
midas_api("POST", "/db/stor", {"Assign": assign})

# ── Step 6: 저장 ─────────────────────────────────────────
midas_api("POST", "/doc/save", {"Argument": {}})
```

---

## 相关文档<a id="related-docs"></a>

- [INDEX.md](.././INDEX.md) — 全部 Endpoint 目录
- [001_DOC.md](.././001_DOC.md) — 文档管理
- [102_DB_Node_Element.md](.././102_DB_Node_Element.md) — 节点·单元
- [MIDAS API Online Manual（官方）](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)
