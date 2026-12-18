# 115. DB – Design（设计输入）

> **非官方参考译文**，原文为 [115_DB_Design.md](../115_DB_Design.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **认证请求头：** `MAPI-Key: <발급된 키>`  
> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本章涉及在执行设计之前需要输入到模型中的**设计输入 DB**。包括 RC/钢结构设计规范、验算用钢筋输入、无支撑长度、设计构件分配、框架定义、长细比限值、构件类型及标记修改，以及梁/柱/墙/支撑的钢筋数据修改，共 **14 个端点**。

> **参考 1 — Load Combination（设计用荷载组合）：** 与 Concrete / Steel / SRC / Composite / Seismic Design 荷载组合相关的端点不在本章，而在 **112 章（Load Combinations）**中介绍。本章仅说明定义设计计算所需"输入记录（input DB）"的 CRUD 端点。
>
> **参考 2 — `/db/MEMB` vs `/ope/MEMB`：** 本章的 `/db/MEMB`（第 5 项）是保存、查询设计构件分配信息的 **DB 记录（CRUD）**。而对单元实际执行构件分配的**操作（operation）**端点 `/ope/MEMB` 在 **201 章（OPE）**中介绍。这两个端点的 URI 相似，但互不相同。

> **通用约定 — `"Assign"` 包装：** POST/PUT 请求始终在顶层放置 `"Assign"` 对象，并在其中以目标 ID（单元、截面、墙 ID 等）作为**字符串键**来承载各条记录。GET 响应的顶层键会变为对应端点的 Schema 名称（例：`REBB`、`LTSR`），以相同结构返回。

---

## Endpoint 列表<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/DCON`](#db-dcon) | RC 设计规范 | POST, GET, PUT, DELETE |
| 2 | [`/db/DSTL`](#db-dstl) | 钢结构（Steel）设计规范 | POST, GET, PUT, DELETE |
| 3 | [`/db/RCHK`](#db-rchk) | 验算用钢筋输入 (Beam/Column) | POST, GET, PUT, DELETE |
| 4 | [`/db/LENG`](#db-leng) | 无支撑长度 (Unbraced Length) | POST, GET, PUT, DELETE |
| 5 | [`/db/MEMB`](#db-memb) | 设计构件分配 (Member Assignment) | POST, GET, PUT, DELETE |
| 6 | [`/db/DCTL`](#db-dctl) | 框架定义 (Definition of Frame) | POST, GET, PUT, DELETE |
| 7 | [`/db/LTSR`](#db-ltsr) | 长细比限值 (Limiting Slenderness Ratio) | POST, GET, PUT, DELETE |
| 8 | [`/db/MBTP`](#db-mbtp) | 修改构件类型 (Modify Member Type) | POST, GET, PUT, DELETE |
| 9 | [`/db/WMAK`](#db-wmak) | 修改墙标记设计 (Modify Wall Mark) | POST, GET, PUT, DELETE |
| 10 | [`/db/REBB`](#db-rebb) | 修改梁钢筋数据 (Modify Beam Rebar) | POST, GET, PUT, DELETE |
| 11 | [`/db/REBC`](#db-rebc) | 修改柱钢筋数据 (Modify Column Rebar) | POST, GET, PUT, DELETE |
| 12 | [`/db/REBW`](#db-rebw) | 修改墙钢筋数据 (Modify Wall Rebar) | POST, GET, PUT, DELETE |
| 13 | [`/db/REBR`](#db-rebr) | 修改支撑钢筋数据 (Modify Brace Rebar) | POST, GET, PUT, DELETE |
| 14 | [`/db/ULCT`](#db-ulct) | 地下荷载组合类型 (Underground Load Combination Type) | POST, GET, PUT, DELETE |

> ✅ **第 11 项 `/db/REBC` 的"仅 POST"标注已因 2026-09-28 官方修订失去依据而删除。** 官方 Active Methods 明确为 POST · GET · PUT · DELETE。

---

## 1. `/db/DCON` — RC Design Code（RC 设计规范）<a id="db-dcon"></a>

> **功能：** 指定用于 RC（钢筋混凝土）构件设计的设计规范（Design Code）。以字符串设置 KDS·KCI·ACI·Eurocode·AASHTO 等多个国家/版本的规范。

### Input URI

```
{base url}/db/DCON
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "DCON": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "DGNCODE": { "description": "Design Code", "type": "string" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 设计规范 ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**主要 `DGNCODE` 值（部分摘录 — 按原文共 64 种）：**

| 设计规范 | DGNCODE |
|-------------|---------|
| KDS 24 14 21 : 2021 | `"KDS 24 14 21 : 2021"` |
| KDS 41 30 : 2018 | `"KDS 41 30 : 2018"` |
| KSCE-LSD15 | `"KSCE-LSD15"` |
| KCI-USD12 | `"KCI-USD12"` |
| KCI-USD07 | `"KCI-USD07"` |
| ACI318-19 / ACI318M-19 | `"ACI318-19"` / `"ACI318M-19"` |
| ACI318-14 / ACI318M-14 | `"ACI318-14"` / `"ACI318M-14"` |
| Eurocode2-2:05 / Eurocode2:04 / Eurocode2 | `"Eurocode2-2:05"` / `"Eurocode2:04"` / `"Eurocode2"` |
| AASHTO-LRFD20(US) | `"AASHTO-LRFD20"` |
| CSA-S6-19 | `"CSA-S6-19"` |
| GB/T50010-10 | `"GB/T50010-10"` |
| IS456:2000 | `"IS456:2000"` |
| NSCP 2015 | `"NSCP 2015"` |
| AREMA-2023 | `"AREMA-2023"` |

> 上表仅摘录了代表性的值。此外还支持 KSCE-USD·AIK·BS·IRC·TWN·SNiP·SP 系列等众多规范。准确的字符串请参阅在线手册的 "Available Design Code" 表。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "KCI-USD12"
    }
  }
}
```

**GET Response Body**

```json
{
  "DCON": {
    "1": {
      "DGNCODE": "KCI-USD12"
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 1) RC 설계 코드 설정 (생성/설정)
payload = {
    "Assign": {
        "1": {"DGNCODE": "KCI-USD12"}   # RC 설계 기준
    }
}
res = requests.post(f"{BASE_URL}/db/DCON", headers=HEADERS, json=payload)
print("POST 결과:", res.status_code, res.json())

# 2) 설정된 RC 설계 코드 조회
res = requests.get(f"{BASE_URL}/db/DCON", headers=HEADERS)
print("현재 설계 코드:", res.json())

# 3) 코드 변경 (PUT) / 삭제 (DELETE)
# requests.put(f"{BASE_URL}/db/DCON", headers=HEADERS,
#              json={"Assign": {"1": {"DGNCODE": "ACI318-19"}}})
# requests.delete(f"{BASE_URL}/db/DCON", headers=HEADERS)
```

---

## 2. `/db/DSTL` — Design Steel Code（钢结构设计规范）<a id="db-dstl"></a>

> **功能：** 指定用于钢结构（Steel）构件设计的设计规范。以字符串设置 KDS·KSSC·AISC·Eurocode3·AASHTO 等。

### Input URI

```
{base url}/db/DSTL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "DGNCODE": { "description": "Design Code", "type": "string" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 设计规范 ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**主要 `DGNCODE` 值（部分摘录 — 按原文共 66 种）：**

| 设计规范 | DGNCODE |
|-------------|---------|
| KDS 41 30 : 2022 | `"KDS 41 30 : 2022"` |
| KDS 24 14 31 : 2018 | `"KDS 24 14 31 : 2018"` |
| KSSC-LSD16 | `"KSSC-LSD16"` |
| KSSC-ASD03 | `"KSSC-ASD03"` |
| AISC(16th)-LRFD22 / AISC(16th)-ASD22 | `"AISC(16th)-LRFD22"` / `"AISC(16th)-ASD22"` |
| AISC(15th)-LRFD16 / AISC(15th)-ASD16 | `"AISC(15th)-LRFD16"` / `"AISC(15th)-ASD16"` |
| AISC-LRFD93 / AISC-ASD89 | `"AISC-LRFD93"` / `"AISC-ASD89"` |
| Eurocode3-2:05 / Eurocode3:05 / Eurocode3 | `"Eurocode3-2:05"` / `"Eurocode3:05"` / `"Eurocode3"` |
| AASHTO-LRFD20(US) | `"AASHTO-LRFD20(US)"` |
| CSA-S6-19 | `"CSA-S6-19"` |
| GB50017-03 | `"GB50017-03"` |
| IS:800-2007 | `"IS:800-2007"` |
| SP 16.13330.2017 | `"SP 16.13330.2017"` |

> 上表仅摘录了代表性的值。此外还支持 KSCE·AIK·BS5950·JTJ·TWN·NSCP·Japan Road 系列等众多规范。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "Eurocode3-2:05"
    }
  }
}
```

**GET Response Body**

```json
{
  "DSTL": {
    "1": {
      "DGNCODE": "Eurocode3-2:05"
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 강재 설계 코드 설정
payload = {"Assign": {"1": {"DGNCODE": "AISC(16th)-LRFD22"}}}
res = requests.post(f"{BASE_URL}/db/DSTL", headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 조회
print("현재 강재 코드:", requests.get(f"{BASE_URL}/db/DSTL", headers=HEADERS).json())
```

---

## 3. `/db/RCHK` — Rebar Input for Checking - Beam/Column（验算用钢筋输入）<a id="db-rchk"></a>

> **功能：** 按构件（单元）输入设计验算（Checking）时使用的实际配筋信息。根据 `MEMBTYPE` 填写 **BEAM（梁）**或 **COLUMN（柱）**树结构之一，详细包含主筋层、副筋（抗剪/抗扭/并筋）信息。

### Input URI

```
{base url}/db/RCHK
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "RCHK": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "MEMBTYPE": { "description": "MEMBTYPE (BEAM / COLUMN)", "type": "string" },
      "ENVTYPE":  { "description": "Environment Type (crack checking)", "type": "integer" },
      "BEAM": {
        "description": "BEAM (MEMBTYPE == BEAM 일 때)",
        "type": "object",
        "properties": {
          "vMAIN": {
            "description": "Main Rebar Datas [I, M, J]",
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "SECTOR": { "type": "string" },
                "POS_TOP_LAYERS": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "LAYER":     { "type": "integer" },
                      "dD":        { "type": "number" },
                      "BAR_NUM":   { "type": "integer" },
                      "BAR_NAME1": { "type": "string" },
                      "BAR_NAME2": { "type": "string" }
                    }
                  }
                },
                "POS_BOT_LAYERS": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "LAYER":     { "type": "integer" },
                      "dD":        { "type": "number" },
                      "BAR_NUM":   { "type": "integer" },
                      "BAR_NAME1": { "type": "string" },
                      "BAR_NAME2": { "type": "string" }
                    }
                  }
                }
              }
            }
          },
          "vSUB_BAR": {
            "description": "Sub Rebar Data [I, M, J]",
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "SECTOR":          { "type": "string" },
                "dSUB_BARNUM":     { "type": "number" },
                "SUB_BARNAME":     { "type": "string" },
                "dSUB_BARDIST":    { "type": "number" },
                "dSUB_BARANGLE":   { "type": "number" },
                "bTORSIONAL_BAR":  { "type": "boolean" },
                "sTRTORBARNA":     { "type": "string" },
                "dTORBAR_SPACING": { "type": "number" },
                "bBUNDLEDBAR":     { "type": "boolean" },
                "dBUNDLEDBARNUM":  { "type": "number" },
                "LONGIBARNA":      { "type": "string" },
                "dLONGIBARNUM":    { "type": "number" }
              }
            }
          }
        }
      },
      "COLM": {
        "description": "COLM (MEMBTYPE == COLUMN 일 때)",
        "type": "object",
        "properties": {
          "vLAYER": {
            "description": "Main Rebar Layers",
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "INDEX": { "type": "integer" },
                "dDc":   { "type": "number" },
                "vPOSITION": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "POSITION":  { "type": "string" },
                      "BAR_NUM":   { "type": "integer" },
                      "BAR_NAME1": { "type": "string" },
                      "BAR_NAME2": { "type": "string" }
                    }
                  }
                }
              }
            }
          },
          "SUB_BAR": {
            "type": "object",
            "properties": {
              "SUBBAR_NAME":   { "type": "string" },
              "SUBBAR_DIST":   { "type": "number" },
              "SUBBAR_NUM":    { "type": "number" },
              "SUBBAR_NAME_Y": { "type": "string" },
              "SUBBAR_NAME_Z": { "type": "string" },
              "SUBBAR_NUM_Y":  { "type": "number" },
              "SUBBAR_NUM_Z":  { "type": "number" }
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 构件类型 · 梁："BEAM" · 柱："COLUMN" | `"MEMBTYPE"` | String | — | **Required** |
| 2 | 裂缝验算 · Class 1 暴露条件：0 · Class 2 暴露条件：1 | `"ENVTYPE"` | Integer | — | **Required** |

**MEMBTYPE == `"BEAM"` 时 — `"BEAM"` 对象**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | [构件类型为梁时] 纵向钢筋 · 以对象形式输入数据 · [I, J, M] | `"vMAIN"` | Array[Object] | — | **Required** |
| i | [构件类型为梁时] 区段 · I 端: "I" · J 端: "J" · 中间: "M" | `"SECTOR"` | String | — | **Required** |
| ii | [构件类型为梁时] 顶层 ¹⁾ · 顶面钢筋信息¹⁾ | `"POS_TOP_LAYERS"` | Array[Object] | — | **Required** |
| iii | [构件类型为梁时] 底层 ¹⁾ · 顶面钢筋信息¹⁾ | `"POS_BOT_LAYERS"` | Array[Object] | — | **Required** |
| (2) | [构件类型为梁时] 横向钢筋 · 以对象形式输入数据 · [I, J, M] | `"vSUB_BAR"` | Array[Object] | — | **Required** |
| i | [构件类型为梁时] 区段 · I 端: "I" · J 端: "J" · 中间: "M" | `"SECTOR"` | String | — | **Required** |
| ii | [构件类型为梁时] 钢筋根数 | `"dSUB_BARNUM"` | Integer | — | **Required** |
| iii | [构件类型为梁时] 钢筋规格 | `"SUB_BARNAME"` | String | — | **Required** |
| iv | [构件类型为梁时] 钢筋间距 | `"dSUB_BARDIST"` | Number | — | **Required** |
| v | [构件类型为梁时] 与构件的夹角 | `"dSUB_BARANGLE"` | Number | — | **Required** |
| vi | 是否使用抗扭钢筋 | `"bTORSIONAL_BAR"` | Boolean | — | Optional |
| vii | 抗扭钢筋规格 | `"sTRTORBARNA"` | String | — | Optional |
| viii | 抗扭钢筋间距 | `"dTORBAR_SPACING"` | Number | — | Optional |
| ix | 是否使用并筋（Bundled） | `"bBUNDLEDBAR"` | Boolean | — | Optional |
| x | 并筋根数 | `"dBUNDLEDBARNUM"` | Number | — | Optional |
| xi | 纵向钢筋规格 | `"LONGIBARNA"` | String | — | Optional |
| xii | 纵向钢筋根数 | `"dLONGIBARNUM"` | Number | — | Optional |

> ⚠️ 2026-08-26 确认（article id `35993850335897`）：`vi`~`xii`（抗扭、并筋、纵向钢筋相关的 7 个字段）存在于官方 JSON Schema 中，但完全没有记载在官方 Specifications 表中（表从 `dSUB_BARANGLE` 直接跳到 `COLM` 对象）。由于也没有指定 Required 数组，按 Optional 记录。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `POS_TOP_LAYERS` 类型（文档 `Array[Object]`，官方表 `Array [Obejct]`）— 官方 Value 类型的拼写或括号不一致。依据同一篇文章的 Schema 和请求示例附注。
> - `POS_BOT_LAYERS` 类型（文档 `Array[Object]`，官方表 `Array [Obejct]`）— 官方 Value 类型的拼写或括号不一致。依据同一篇文章的 Schema 和请求示例附注。
> - `vPOSITION` 类型（文档 `Array[Object]`，官方表 `Array [Obejct]`）— 官方 Value 类型的拼写或括号不一致。依据同一篇文章的 Schema 和请求示例附注。
> - `SUB_BAR` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 35993850335897 JSON Schema 的 `RCHK.properties.COLM.SUB_BAR` 中明确为 `type: object`。
> - `POSITION` 类型（文档 `String`，官方表 `Integer`）— 官方文章 35993850335897 的请求示例「Rebar Input for Checking」中，`Assign.1.COLM.vLAYER.vPOSITION.POSITION` 使用 `"P1"`（string）。

**MEMBTYPE == `"COLUMN"` 时 — `"COLM"` 对象**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | [构件类型为柱时] 纵向钢筋 · 以对象形式输入数据 | `"vLAYER"` | Array[Object] | — | **Required** |
| i | [构件类型为柱时] 层索引 · 1 至 5 | `"INDEX"` | Integer | — | **Required** |
| ii | [构件类型为柱时] 从表面到钢筋中心的保护层距离 | `"dDc"` | Number | — | **Required** |
| iii | [构件类型为柱时] 钢筋层 ²⁾ | `"vPOSITION"` | Array[Object] | — | **Required** |
| (2) | [构件类型为柱时] 横向钢筋 · 以对象形式输入数据 | `"SUB_BAR"` | Object | — | **Required** |
| i | [构件类型为柱时] 钢筋规格 | `"SUBBAR_NAME"` | String | — | **Required** |
| ii | [构件类型为柱时] 钢筋间距 | `"SUBBAR_DIST"` | Number | — | **Required** |
| iii | [构件类型为柱时] 钢筋根数 | `"SUBBAR_NUM"` | Integer | — | **Required** |
| iv | [构件类型为柱时] Y 方向钢筋规格 | `"SUBBAR_NAME_Y"` | String | — | **Required** |
| v | [构件类型为柱时] Z 方向钢筋规格 | `"SUBBAR_NAME_Z"` | String | — | **Required** |
| vi | [构件类型为柱时] Y 方向钢筋根数 | `"SUBBAR_NUM_Y"` | Integer | — | **Required** |
| vii | [构件类型为柱时] Z 方向钢筋根数 | `"SUBBAR_NUM_Z"` | Integer | — | **Required** |

**¹⁾ 梁钢筋层（`POS_TOP_LAYERS` / `POS_BOT_LAYERS` 项结构）**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | 层数 | `"LAYER"` | Integer | — | **Required** |
| (2) | 从表面到钢筋中心的保护层距离 | `"dD"` | Number | — | **Required** |
| (3) | 钢筋根数 | `"BAR_NUM"` | Integer | — | **Required** |
| (4) | 钢筋 1 规格 | `"BAR_NAME1"` | String | — | **Required** |
| (5) | 钢筋 2 规格 | `"BAR_NAME2"` | String | Blank | Optional |

**²⁾ 柱钢筋层（`vPOSITION` 项结构）**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | 表面位置 · 圆形："P1" · 矩形："P1"/"P2" | `"POSITION"` | String | — | **Required** |
| (2) | 钢筋根数 | `"BAR_NUM"` | Number | — | **Required** |
| (3) | 钢筋 1 规格 | `"BAR_NAME1"` | String | — | **Required** |
| (4) | 钢筋 2 规格 | `"BAR_NAME2"` | String | Blank | Optional |

### Request / Response JSON

**POST / PUT 请求体（柱 + 梁混合）**

```json
{
  "Assign": {
    "1": {
      "MEMBTYPE": "COLUMN",
      "ENVTYPE": 0,
      "COLM": {
        "vLAYER": [
          {
            "INDEX": 1,
            "dDc": 0.1,
            "vPOSITION": [
              { "POSITION": "P1", "BAR_NUM": 24, "BAR_NAME1": "#4", "BAR_NAME2": "" }
            ]
          },
          {
            "INDEX": 2,
            "dDc": 0.2,
            "vPOSITION": [
              { "POSITION": "P1", "BAR_NUM": 24, "BAR_NAME1": "#4", "BAR_NAME2": "" }
            ]
          }
        ],
        "SUB_BAR": {
          "SUBBAR_NAME": "#4",
          "SUBBAR_DIST": 0.1,
          "SUBBAR_NUM": 12,
          "SUBBAR_NAME_Y": "#4",
          "SUBBAR_NAME_Z": "#4",
          "SUBBAR_NUM_Y": 12,
          "SUBBAR_NUM_Z": 12
        }
      }
    },
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 1,
      "BEAM": {
        "vMAIN": [
          {
            "SECTOR": "I",
            "POS_TOP_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": "" }
            ],
            "POS_BOT_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": "" }
            ]
          },
          {
            "SECTOR": "M",
            "POS_TOP_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": "" }
            ],
            "POS_BOT_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": "" }
            ]
          },
          {
            "SECTOR": "J",
            "POS_TOP_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": "" }
            ],
            "POS_BOT_LAYERS": [
              { "LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": "" }
            ]
          }
        ],
        "vSUB_BAR": [
          { "SECTOR": "I", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6", "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90 },
          { "SECTOR": "M", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6", "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90 },
          { "SECTOR": "J", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6", "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90 }
        ]
      }
    }
  }
}
```

**GET Response Body**

```json
{
  "RCHK": {
    "1": {
      "MEMBTYPE": "COLUMN",
      "ENVTYPE": 0,
      "COLM": {
        "vLAYER": [
          {
            "INDEX": 1,
            "dDc": 0.1,
            "vPOSITION": [
              { "POSITION": "P1", "BAR_NUM": 24, "BAR_NAME1": "#4", "BAR_NAME2": "" }
            ]
          }
        ],
        "SUB_BAR": {
          "SUBBAR_NAME": "#4",
          "SUBBAR_DIST": 0.1,
          "SUBBAR_NUM": 12,
          "SUBBAR_NAME_Y": "#4",
          "SUBBAR_NAME_Z": "#4",
          "SUBBAR_NUM_Y": 12,
          "SUBBAR_NUM_Z": 12
        }
      }
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 요소 2(보)에 검토용 철근 입력
beam_rebar = {
    "Assign": {
        "2": {
            "MEMBTYPE": "BEAM",
            "ENVTYPE": 1,
            "BEAM": {
                "vMAIN": [
                    {
                        "SECTOR": "I",
                        "POS_TOP_LAYERS": [
                            {"LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#5", "BAR_NAME2": ""}
                        ],
                        "POS_BOT_LAYERS": [
                            {"LAYER": 1, "dD": 0.1, "BAR_NUM": 12, "BAR_NAME1": "#7", "BAR_NAME2": ""}
                        ],
                    }
                ],
                "vSUB_BAR": [
                    {"SECTOR": "I", "dSUB_BARNUM": 2, "SUB_BARNAME": "#6",
                     "dSUB_BARDIST": 0.1, "dSUB_BARANGLE": 90}
                ],
            },
        }
    }
}
res = requests.post(f"{BASE_URL}/db/RCHK", headers=HEADERS, json=beam_rebar)
print("POST:", res.status_code)

# 조회
print(requests.get(f"{BASE_URL}/db/RCHK", headers=HEADERS).json())
```

<!-- om-fields:35993850335897 -->
**OM 原文附加字段 — Rebar Input for Checking - Beam/Column ([35993850335897](https://support.midasuser.com/hc/en-us/articles/35993850335897))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅存在于 Schema·请求示例中的 Key（可能含原文笔误）：`OPTION_IMJSAME`

<!-- /om-fields -->


---

## 4. `/db/LENG` — Unbraced Length（无支撑长度）<a id="db-leng"></a>

> **功能：** 按单元输入用于构件屈曲验算的无支撑长度（Unbraced Length）。可指定强轴/弱轴（Ly、Lz）、侧向扭转屈曲长度（Lb、Lt），也可设置按规范自动计算。

### Input URI

```
{base url}/db/LENG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "LY":        { "description": "Unbraced Length Ly", "type": "number" },
      "LZ":        { "description": "Unbraced Length Lz", "type": "number" },
      "LB":        { "description": "Laterally Unbraced Length", "type": "number" },
      "bNOTUSE":   { "description": "Do not consider", "type": "boolean" },
      "bAUTOCALC": { "description": "Calculate by Code", "type": "boolean" },
      "LT":        { "description": "Torsional Unbraced Length", "type": "number" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 无支撑长度 Ly | `"LY"` | Number | `0` | Optional |
| 2 | 无支撑长度 Lz | `"LZ"` | Number | `0` | Optional |
| 3 | 侧向无支撑长度 | `"LB"` | Number | `0` | Optional |
| 4 | 不考虑侧向无支撑长度 | `"bNOTUSE"` | Boolean | `false` | Optional |
| 5 | 按规范计算 | `"bAUTOCALC"` | Boolean | `false` | Optional |
| 6 | 扭转无支撑长度 | `"LT"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "21": {
      "LY": 9.464111,
      "LZ": 4,
      "LB": 4,
      "bNOTUSE": false,
      "bAUTOCALC": false,
      "LT": 9.464111
    }
  }
}
```

**GET Response Body**

```json
{
  "LENG": {
    "21": {
      "LY": 9.464111,
      "LZ": 4,
      "LB": 4,
      "bNOTUSE": false,
      "bAUTOCALC": false,
      "LT": 9.464111
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 요소 21에 비지지 길이 지정
payload = {
    "Assign": {
        "21": {"LY": 9.464111, "LZ": 4, "LB": 4,
               "bNOTUSE": False, "bAUTOCALC": False, "LT": 9.464111}
    }
}
res = requests.post(f"{BASE_URL}/db/LENG", headers=HEADERS, json=payload)
print("POST:", res.status_code)

# 조회 / 삭제
print(requests.get(f"{BASE_URL}/db/LENG", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/LENG", headers=HEADERS)
```

---

## 5. `/db/MEMB` — Member Assignment（设计构件分配）<a id="db-memb"></a>

> **功能：** 将多个单元合并为一个设计构件（Design Member）进行分配。在 `AELEM` 中放入单元编号数组，必要时反转局部坐标方向（`bREVERSE`）。
>
> ⚠️ 这是 **DB 记录（CRUD）**。请勿与实际执行分配的操作端点 `/ope/MEMB`（201 章）混淆。

### Input URI

```
{base url}/db/MEMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "AELEM": {
        "description": "Element Lists",
        "type": "array",
        "items": { "type": "integer" }
      },
      "bREVERSE": {
        "description": "Reverse Local Direction",
        "type": "boolean"
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 单元列表 | `"AELEM"` | Array[Integer] | — | **Required** |
| 2 | 反转局部方向 | `"bREVERSE"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "AELEM": [36, 48, 46, 49, 47]
    },
    "2": {
      "AELEM": [32, 43],
      "bREVERSE": true
    }
  }
}
```

**GET Response Body**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [36, 48, 46, 49, 47],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [32, 43],
      "bREVERSE": true
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

# 설계 부재 배정 (2개 부재)
payload = {
    "Assign": {
        "1": {"AELEM": [36, 48, 46, 49, 47]},
        "2": {"AELEM": [32, 43], "bREVERSE": True},
    }
}
res = requests.post(f"{BASE_URL}/db/MEMB", headers=HEADERS, json=payload)
print("POST:", res.status_code)

# 조회
print(requests.get(f"{BASE_URL}/db/MEMB", headers=HEADERS).json())
```

---

## 6. `/db/DCTL` — Definition of Frame（框架定义）<a id="db-dctl"></a>

> **功能：** 定义设计时框架的屈曲行为（有侧移/无侧移）、是否自动计算有效长度系数 (K)，以及设计平面（Design Type）。

### Input URI

```
{base url}/db/DCTL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "FRAMEX": { "description": "X-Direction of Frame", "type": "string" },
      "FRAMEY": { "description": "Y-Direction of Frame", "type": "string" },
      "bAUTOKF": { "description": "Auto Calculate Effective Length Factor", "type": "boolean" },
      "DT": { "description": "Design Type", "type": "string" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 框架 X 方向 · Unbraced \| Sway: “Unbraced Sway” · Braced \| Non-sway: “Braced Non-sway” | `"FRAMEX"` | String | “Braced Non-sway” | Optional |
| 2 | 框架 Y 方向 · Unbraced \| Sway: “Unbraced Sway” · Braced \| Non-sway: “Braced Non-sway” | `"FRAMEY"` | String | “Braced Non-sway” | Optional |
| 3 | 自动计算有效长度系数 | `"bAUTOKF"` | Boolean | `false` | Optional |
| 4 | 设计类型 · 3-D : “3D” · X-Z 平面 : “XZ” · Y-Z 平面 : “YZ” · X-Y 平面 : “XY” | `"DT"` | String | “3D” | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XY"
    }
  }
}
```

**GET Response Body**

```json
{
  "DCTL": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XY"
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "FRAMEX": "Braced Non-sway",
            "FRAMEY": "Unbraced Sway",
            "bAUTOKF": True,
            "DT": "3D",
        }
    }
}
res = requests.post(f"{BASE_URL}/db/DCTL", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/DCTL", headers=HEADERS).json())
```

---

## 7. `/db/LTSR` — Limiting Slenderness Ratio（长细比限值）<a id="db-ltsr"></a>

> **功能：** 按单元指定构件的受压/受拉极限长细比（Limiting Slenderness Ratio），或跳过验算（`bNOTCHECK`）。

### Input URI

```
{base url}/db/LTSR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "Argument": {
    "type": "object",
    "properties": {
      "bNOTCHECK": { "description": "Do not check", "type": "boolean" },
      "COMP": { "description": "Compression", "type": "number" },
      "TENS": { "description": "Tension", "type": "number" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 不验算长细比 | `"bNOTCHECK"` | Boolean | `false` | Optional |
| 2 | 受压极限长细比 | `"COMP"` | Number | — | **Required** |
| 3 | 受拉极限长细比 | `"TENS"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

> 原文示例使用 `"LTSR"` 作为顶层键，但建议与本章的通用约定（以及其他端点）一样使用 `"Assign"` 包装。以下是整理为 `"Assign"` 格式的示例。

```json
{
  "Assign": {
    "602": { "bNOTCHECK": false, "COMP": 150, "TENS": 400 },
    "651": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 },
    "734": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 }
  }
}
```

**GET Response Body**

```json
{
  "LTSR": {
    "602": { "bNOTCHECK": false, "COMP": 150, "TENS": 400 },
    "651": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 },
    "734": { "bNOTCHECK": false, "COMP": 200, "TENS": 300 }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "602": {"bNOTCHECK": False, "COMP": 150, "TENS": 400},
        "651": {"bNOTCHECK": False, "COMP": 200, "TENS": 300},
    }
}
res = requests.post(f"{BASE_URL}/db/LTSR", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/LTSR", headers=HEADERS).json())
```

---

## 8. `/db/MBTP` — Modify Member Type（修改构件类型）<a id="db-mbtp"></a>

> **功能：** 指定、变更单元的设计构件类型（Column / Beam / Brace）。

### Input URI

```
{base url}/db/MBTP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "Argument": {
      "type": "object",
      "properties": {
        "TYPE": { "description": "Member Type", "type": "string" }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 构件类型 · 柱 : "COLUMN" · 梁 : "BEAM" · 支撑 : "BRACE" | `"TYPE"` | String | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "160": { "TYPE": "COLUMN" },
    "174": { "TYPE": "COLUMN" },
    "188": { "TYPE": "BEAM" },
    "306": { "TYPE": "BEAM" },
    "376": { "TYPE": "BRACE" },
    "377": { "TYPE": "BRACE" }
  }
}
```

**GET Response Body**

```json
{
  "MBTP": {
    "160": { "TYPE": "COLUMN" },
    "188": { "TYPE": "BEAM" },
    "376": { "TYPE": "BRACE" }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "160": {"TYPE": "COLUMN"},
        "188": {"TYPE": "BEAM"},
        "376": {"TYPE": "BRACE"},
    }
}
res = requests.post(f"{BASE_URL}/db/MBTP", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/MBTP", headers=HEADERS).json())
```

---

## 9. `/db/WMAK` — Modify Wall Mark Design（修改墙标记设计）<a id="db-wmak"></a>

> **功能：** 定义设计用墙标记（Wall Mark）。指定标记名称和属于该标记的墙 ID 列表。

### Input URI

```
{base url}/db/WMAK
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "WMAK": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "MARKNAME": { "description": "Wall Mark Name", "type": "string" },
      "WID_LIST": {
        "description": "Wall ID List",
        "type": "array",
        "items": { "type": "integer" }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 墙标记名称 | `"MARKNAME"` | String | — | **Required** |
| 2 | 墙 ID 列表 | `"WID_LIST"` | Array[Integer] | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": { "MARKNAME": "W1", "WID_LIST": [1, 5, 8] },
    "2": { "MARKNAME": "W2", "WID_LIST": [2, 3, 4, 6, 7] },
    "3": { "MARKNAME": "W3", "WID_LIST": [9, 10, 11] }
  }
}
```

**GET Response Body**

```json
{
  "WMAK": {
    "1": { "MARKNAME": "W1", "WID_LIST": [1, 5, 8] },
    "2": { "MARKNAME": "W2", "WID_LIST": [2, 3, 4, 6, 7] }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {"MARKNAME": "W1", "WID_LIST": [1, 5, 8]},
        "2": {"MARKNAME": "W2", "WID_LIST": [2, 3, 4, 6, 7]},
    }
}
res = requests.post(f"{BASE_URL}/db/WMAK", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/WMAK", headers=HEADERS).json())
```

---

## 10. `/db/REBB` — Modify Beam Rebar Data（修改梁钢筋数据）<a id="db-rebb"></a>

> **功能：** 按截面（`KEY`）编号修改混凝土梁的钢筋数据。每个 `ITEMS` 项包含 I·M·J 三个区段（`BAR_SECTOR_I/M/J`）的上下部主筋（`vMAIN_BAR_TOP`/`vMAIN_BAR_BOT`）、抗剪钢筋（`SHEAR_BAR`）、腰筋（`SKIN_BAR_NAME`/`SKIN_BAR_NUM`）和保护层距离（`MAIN_BAR_DC_TOP`/`MAIN_BAR_DC_BOT`）。
>
> ✅ **已反映 2026-09-28 官方修订。** 官方英文文章（`49513985245849`）在本次修订中更新了正文，韩文页面也变为相同的键集合。本节以修订后的官方正文为准，上一代（`CREATE_SUB_SECTION`·`ELEMS`·`LAYER1`/`LAYER2`·`DT`/`DB` 系列）已不再存在于官方文档中。

### Input URI

```
{base url}/db/REBB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 规格 enum（`D4`~`D57`）按官方原文以 `NAME` 字符串接收。官方 JSON Schema 的顶层是 `Argument` 包装，但官方示例和实际请求使用 `Assign` 包装，因此下面按示例书写。

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 섹션 번호 문자열 (예: \"211\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "ID": { "type": "integer" },
                  "BAR_SECTOR_I": { "$ref": "#/definitions/BarSector" },
                  "BAR_SECTOR_M": { "$ref": "#/definitions/BarSector" },
                  "BAR_SECTOR_J": { "$ref": "#/definitions/BarSector" },
                  "MAIN_BAR_DC_TOP": { "type": "number" },
                  "MAIN_BAR_DC_BOT": { "type": "number" },
                  "bSAME_SIZE_TOP_BOT": { "type": "boolean" },
                  "bSAME_SIZE_IMJ": { "type": "boolean" },
                  "bSAME_SIZE_LAYER": { "type": "boolean" }
                }
              }
            }
          }
        }
      }
    }
  },
  "definitions": {
    "BarSector": {
      "type": "object",
      "properties": {
        "vMAIN_BAR_TOP": { "type": "array", "items": { "$ref": "#/definitions/MainBar" } },
        "vMAIN_BAR_BOT": { "type": "array", "items": { "$ref": "#/definitions/MainBar" } },
        "SHEAR_BAR": { "type": "object", "properties": { "NAME": { "type": "string" }, "LEG": { "type": "integer" }, "DIST": { "type": "number" } } },
        "SKIN_BAR_NAME": { "type": "string" },
        "SKIN_BAR_NUM": { "type": "integer" }
      }
    },
    "MainBar": {
      "type": "object",
      "properties": { "NAME": { "type": "string" }, "NUM": { "type": "integer" } }
    }
  }
}
```

### 参数

**Root / Item**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是截面编号字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | 混凝土梁钢筋项 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID（子截面编号） | `"ID"` | Integer | — | Required |
| 4 | Bar Sector-I（上下部钢筋各 1 或 2 层） | `"BAR_SECTOR_I"` | Object | — | **Required** |
| 5 | Bar Sector-M（上下部钢筋各 1 或 2 层） | `"BAR_SECTOR_M"` | Object | — | **Required** |
| 6 | Bar Sector-J（上下部钢筋各 1 或 2 层） | `"BAR_SECTOR_J"` | Object | — | **Required** |
| 7 | Dc Top：上部钢筋中心~混凝土面（顶面） | `"MAIN_BAR_DC_TOP"` | Number | — | **Required** |
| 8 | Dc Bottom：下部钢筋中心~混凝土面（底面） | `"MAIN_BAR_DC_BOT"` | Number | — | **Required** |
| 9 | 上下部主筋规格相同（复选框选项） | `"bSAME_SIZE_TOP_BOT"` | Boolean | — | **Required** |
| 10 | I、M、J 主筋规格相同（复选框选项） | `"bSAME_SIZE_IMJ"` | Boolean | — | **Required** |
| 11 | 各层主筋规格相同（复选框选项） | `"bSAME_SIZE_LAYER"` | Boolean | — | **Required** |

**`BAR_SECTOR_I/M/J` 区段对象**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | 上部钢筋列表 | `"vMAIN_BAR_TOP"` | Array[Object] | — | **Required** |
| b | 下部钢筋列表 | `"vMAIN_BAR_BOT"` | Array[Object] | — | **Required** |
| c | 抗剪钢筋列表 | `"SHEAR_BAR"` | Object | — | **Required** |
| d | 腰筋名称 | `"SKIN_BAR_NAME"` | String | — | **Required** |
| e | 腰筋根数 | `"SKIN_BAR_NUM"` | Integer | — | **Required** |

**主筋列表元素（`vMAIN_BAR_TOP` / `vMAIN_BAR_BOT`）**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| i | 钢筋规格（名称） | `"NAME"` | String | — | **Required** |
| ii | 钢筋根数 | `"NUM"` | Integer | — | **Required** |

**`SHEAR_BAR` 对象**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| i | 钢筋规格（名称） | `"NAME"` | String | — | **Required** |
| ii | 肢数 | `"LEG"` | Integer | — | **Required** |
| iii | 钢筋间距 | `"DIST"` | Number | — | **Required** |

> ⚠️ **官方标记不一致（2026-10-04 确认）。** 官方 Specifications 表将 `DIST` 记为 Integer，并将腰筋根数键写成 `"SKIN_BAR"NUM"`（引号误写），但官方 JSON Schema 和示例中 `DIST` 为 number（例：`0.15`），键为 `SKIN_BAR_NUM`。上表遵循 Schema 和示例。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `BAR_SECTOR_I` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的请求示例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_I` 使用 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`（object）。
> - `BAR_SECTOR_M` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的请求示例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_M` 使用 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":4}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`（object）。
> - `BAR_SECTOR_J` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的请求示例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_J` 使用 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`（object）。
> - `SHEAR_BAR` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的请求示例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_I.SHEAR_BAR` 使用 `{"NAME":"D13","LEG":3,"DIST":0.15}`（object）。

### Request / Response JSON

**POST / PUT 请求体**（官方示例）

```json
{
  "Assign": {
    "211": {
      "ITEMS": [
        {
          "ID": 0,
          "BAR_SECTOR_I": {
            "vMAIN_BAR_TOP": [{ "NAME": "D25", "NUM": 3 }, { "NAME": "D25", "NUM": 3 }],
            "vMAIN_BAR_BOT": [{ "NAME": "D25", "NUM": 3 }],
            "SHEAR_BAR": { "NAME": "D13", "LEG": 3, "DIST": 0.15 },
            "SKIN_BAR_NAME": "",
            "SKIN_BAR_NUM": 0
          },
          "BAR_SECTOR_M": {
            "vMAIN_BAR_TOP": [{ "NAME": "D25", "NUM": 3 }],
            "vMAIN_BAR_BOT": [{ "NAME": "D25", "NUM": 4 }],
            "SHEAR_BAR": { "NAME": "D13", "LEG": 3, "DIST": 0.15 },
            "SKIN_BAR_NAME": "",
            "SKIN_BAR_NUM": 0
          },
          "BAR_SECTOR_J": {
            "vMAIN_BAR_TOP": [{ "NAME": "D25", "NUM": 3 }, { "NAME": "D25", "NUM": 3 }],
            "vMAIN_BAR_BOT": [{ "NAME": "D25", "NUM": 3 }],
            "SHEAR_BAR": { "NAME": "D13", "LEG": 3, "DIST": 0.15 },
            "SKIN_BAR_NAME": "",
            "SKIN_BAR_NUM": 0
          },
          "MAIN_BAR_DC_TOP": 0.07,
          "MAIN_BAR_DC_BOT": 0.07,
          "bSAME_SIZE_TOP_BOT": true,
          "bSAME_SIZE_IMJ": true,
          "bSAME_SIZE_LAYER": true
        }
      ]
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

sector_i = {
    "vMAIN_BAR_TOP": [{"NAME": "D25", "NUM": 3}, {"NAME": "D25", "NUM": 3}],
    "vMAIN_BAR_BOT": [{"NAME": "D25", "NUM": 3}],
    "SHEAR_BAR": {"NAME": "D13", "LEG": 3, "DIST": 0.15},
    "SKIN_BAR_NAME": "",
    "SKIN_BAR_NUM": 0,
}
payload = {
    "Assign": {
        "211": {
            "ITEMS": [
                {
                    "ID": 0,
                    "BAR_SECTOR_I": sector_i,
                    "BAR_SECTOR_M": sector_i,
                    "BAR_SECTOR_J": sector_i,
                    "MAIN_BAR_DC_TOP": 0.07,
                    "MAIN_BAR_DC_BOT": 0.07,
                    "bSAME_SIZE_TOP_BOT": True,
                    "bSAME_SIZE_IMJ": True,
                    "bSAME_SIZE_LAYER": True,
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBB", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBB", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBB", headers=HEADERS)
```

<!-- om-fields:59358984494233 -->
**OM 原文附加字段 — Modify Beam Rebar Data ([59358984494233](https://support.midasuser.com/hc/en-us/articles/59358984494233))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1.2.1 | [General] Top Rebar | `"MAIN_BAR_TOP"` | object | - | **Required** |
| 1.2.2 | Bottom Rebar | `"MAIN_BAR_BOT"` | object | - | **Required** |
| 1.3.1 | Top Rebar | `"MAIN_BAR_TOP"` | object | - | **Required** |
| 1.3.2 | Bottom Rebar | `"MAIN_BAR_BOT"` | object | - | **Required** |
| 1.4.1 | Top Rebar | `"MAIN_BAR_TOP"` | object | - | **Required** |
| 1.4.2 | Bottom Rebar | `"MAIN_BAR_BOT"` | object | - | **Required** |
| 1.8.1 | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array [integer] | - | Optional |
| 1.8.2 | Specify ID Range | `"TO"` | string | - | Optional |
| 1.8.3 | Structure Group Name | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |

<!-- /om-fields -->


---

## 11. `/db/REBC` — Modify Column Rebar Data（修改柱钢筋数据）<a id="db-rebc"></a>

> **功能：** 按截面（`KEY`）编号修改混凝土柱的钢筋数据。包含主筋（`vMAIN_BAR`）、端部/中部抗剪钢筋（`SHEAR_BAR_END`/`SHEAR_BAR_CEN`）、箍筋形式（`HOOP_TYPE`）、梁柱节点钢筋数（`NUM_BAR_BC_JOINT`）。
>
> ✅ **已反映 2026-09-28 官方修订。** 官方英文文章（`49513980544793`）经修订，明确也支持 `GET`/`PUT`/`DELETE`。此前版本的"仅 POST"标注因本次修订失去官方依据而删除。

### Input URI

```
{base url}/db/REBC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 规格 enum（`D4`~`D57`）以 `NAME` 字符串接收。

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 섹션 번호 문자열 (예: \"101\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "ID": { "type": "integer" },
                  "vMAIN_BAR": {
                    "type": "array",
                    "items": {
                      "type": "object",
                      "properties": {
                        "NAME": { "type": "string" },
                        "NUM": { "type": "integer" },
                        "ROW": { "type": "integer" },
                        "D0": { "type": "number" },
                        "bUSE_CORNER": { "type": "boolean" },
                        "NAME_CORNER": { "type": "string" }
                      }
                    }
                  },
                  "SHEAR_BAR_END": { "$ref": "#/definitions/Shear" },
                  "SHEAR_BAR_CEN": { "$ref": "#/definitions/Shear" },
                  "HOOP_TYPE": { "type": "integer", "description": "1=Tied, 2=Spiral" },
                  "bSAME_SPACE_END_CEN": { "type": "boolean" },
                  "NUM_BAR_BC_JOINT": { "type": "integer" }
                }
              }
            }
          }
        }
      }
    }
  },
  "definitions": {
    "Shear": {
      "type": "object",
      "properties": {
        "NAME": { "type": "string" },
        "LEG_Y": { "type": "integer" },
        "LEG_Z": { "type": "integer" },
        "DIST": { "type": "number" }
      }
    }
  }
}
```

### 参数

**Root / Item**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是截面编号字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | 混凝土柱钢筋项 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID（子截面编号） | `"ID"` | Integer | — | **Required** |
| 4 | 主筋列表 | `"vMAIN_BAR"` | Array[Object] | — | **Required** |
| 5 | 端部抗剪钢筋列表 | `"SHEAR_BAR_END"` | Object | — | **Required** |
| 6 | 中部抗剪钢筋列表 | `"SHEAR_BAR_CEN"` | Object | — | **Required** |
| 7 | ["USE_CORNER" 为 true 时] 箍筋类型 · Ties: "Ties" · Spirals: "Spirals" | `"HOOP_TYPE"` | Integer (enum) | — | **Required** |
| 8 | 端部与中部钢筋间距相同（复选框选项） | `"bSAME_SPACE_END_CEN"` | Boolean | — | **Required** |
| 9 | 梁柱节点钢筋根数（适用于特定设计规范 + 特殊抗震规定） · Eurocode2:04 · ACI318-14 / ACI318M-14 · ACI318-19 / ACI318M-19 · NSR-10 · NSCP 2015 · KDS41 30 : 2018 · KDS41 20 : 2022 · IS456:2000 | `"NUM_BAR_BC_JOINT"` | Integer | — | **Required** |

**`vMAIN_BAR` 元素**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | 钢筋规格（名称） | `"NAME"` | String | — | **Required** |
| b | 钢筋总根数 | `"NUM"` | Integer | — | **Required** |
| c | 钢筋的柱列数 | `"ROW"` | Integer | — | **Required** |
| d | 从混凝土面到钢筋中心的距离 | `"D0"` | Number | — | **Required** |
| e | 使用角筋 | `"bUSE_CORNER"` | Boolean | — | **Required** |
| f | 角筋名称 | `"NAME_CORNER"` | String | — | **Required** |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` 对象（通用结构）**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | 钢筋规格（名称） | `"NAME"` | String | — | **Required** |
| b | 肢数（局部 Y 方向） | `"LEG_Y"` | Integer | — | **Required** |
| c | 肢数（局部 Z 方向） | `"LEG_Z"` | Integer | — | **Required** |
| d | 钢筋间距 | `"DIST"` | Number | — | **Required** |

> ⚠️ **官方标记不一致（2026-10-04 确认）。** 官方表将混凝土面距离键写作 `"DO"`（英文字母 O），将箍筋形式键写作 `"HOOP TYPE"`（含空格），但官方 JSON Schema 和示例使用 `"D0"`（数字 0，位于 `vMAIN_BAR` 元素内）和 `"HOOP_TYPE"`。上表遵循 Schema 和示例。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `SHEAR_BAR_END` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49513980544793 的请求示例「Modify Column Rebar Data」中，`Assign.101.ITEMS.SHEAR_BAR_END` 使用 `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}`（object）。
> - `SHEAR_BAR_CEN` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49513980544793 的请求示例「Modify Column Rebar Data」中，`Assign.101.ITEMS.SHEAR_BAR_CEN` 使用 `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}`（object）。

### Request / Response JSON

**POST 请求体**（官方示例）

```json
{
  "Assign": {
    "101": {
      "ITEMS": [
        {
          "ID": 0,
          "vMAIN_BAR": [
            { "NAME": "D22", "NUM": 14, "ROW": 5, "D0": 0.0762, "bUSE_CORNER": false, "NAME_CORNER": "D22" }
          ],
          "SHEAR_BAR_END": { "NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15 },
          "SHEAR_BAR_CEN": { "NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15 },
          "HOOP_TYPE": 1,
          "bSAME_SPACE_END_CEN": true,
          "NUM_BAR_BC_JOINT": 0
        }
      ]
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "101": {
            "ITEMS": [
                {
                    "ID": 0,
                    "vMAIN_BAR": [
                        {"NAME": "D22", "NUM": 14, "ROW": 5, "D0": 0.0762, "bUSE_CORNER": False, "NAME_CORNER": "D22"}
                    ],
                    "SHEAR_BAR_END": {"NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15},
                    "SHEAR_BAR_CEN": {"NAME": "D10", "LEG_Y": 3, "LEG_Z": 3, "DIST": 0.15},
                    "HOOP_TYPE": 1,
                    "bSAME_SPACE_END_CEN": True,
                    "NUM_BAR_BC_JOINT": 0,
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBC", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBC", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBC", headers=HEADERS)
```

<!-- om-fields:59359088215065 -->
**OM 原文附加字段 — Modify Column Rebar Data ([59359088215065](https://support.midasuser.com/hc/en-us/articles/59359088215065))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1.1 | [General] Create Sub Section | `"CREATE_SUB_SECTION"` | boolean | false | Optional |
| 1.2 | Main Rebar | `"MAIN_BAR"` | object | - | **Required** |
| 1.8 | [When "CREATE_SUB_SECTION" is true] Element List | `"ELEMS"` | object | - | **Required** |
| 1.8.1 | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array [integer] | - | Optional |
| 1.8.2 | Specify ID Range | `"TO"` | string | - | Optional |
| 1.8.3 | Structure Group Name | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |

<!-- /om-fields -->


---

## 12. `/db/REBW` — Modify Wall Rebar Data（修改墙钢筋数据）<a id="db-rebw"></a>

> **功能：** 按墙编号修改钢筋数据。包含竖向/水平钢筋（`VER_BAR`/`HOR_BAR`）、端部钢筋（`END_BAR`/`NUM_END_BAR`）、边缘构件水平钢筋（`BE_HOR_BAR`）及长度（`BE_LENGTH`）、保护层距离（`DW`/`DE`）、厚度、适用楼层列表（`vSTORY_KEY`）。
>
> ✅ **已反映 2026-09-28 官方修订。** 官方英文文章（`49514033006745`）在本次修订中更新了正文，韩文页面也变为相同的键集合。此前版本的 `CREATE_SUB_WALL_ID`·`STORY`·`VERTICAL_REBAR`·`HORIZONTAL_REBAR`·`END_REBAR` 系列在官方文档中不存在，已删除。

### Input URI

```
{base url}/db/REBW
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 规格 enum（`D4`~`D57`）以 `NAME` 字符串接收。

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 벽체 번호 문자열 (예: \"1\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "ID": { "type": "integer" },
                  "bUSE_MODEL_THICK": { "type": "boolean" },
                  "THICK": { "type": "number" },
                  "DW": { "type": "number" },
                  "DE": { "type": "number" },
                  "VER_BAR": { "$ref": "#/definitions/Bar" },
                  "HOR_BAR": { "$ref": "#/definitions/Bar" },
                  "END_BAR": { "$ref": "#/definitions/Bar" },
                  "NUM_END_BAR": { "type": "integer" },
                  "BE_HOR_BAR": { "$ref": "#/definitions/Bar" },
                  "BE_LENGTH": { "type": "number" },
                  "vSTORY_KEY": { "type": "array", "items": { "type": "integer" } }
                }
              }
            }
          }
        }
      }
    }
  },
  "definitions": {
    "Bar": {
      "type": "object",
      "properties": {
        "NAME": { "type": "string" },
        "DIST": { "type": "number" }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是墙 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [一般] 墙钢筋项。约束： · 项数：至少 1 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID（子截面编号） | `"ID"` | Integer | — | **Required** |
| 4 | 使用模型厚度 | `"bUSE_MODEL_THICK"` | Boolean | — | **Required** |
| 5 | 厚度（取消勾选 Use Model Thickness 后输入） | `"THICK"` | Number | — | **Required** |
| 6 | 从混凝土面到钢筋中心的距离（面外） | `"DW"` | Number | — | **Required** |
| 7 | 从混凝土面到钢筋中心的距离（面内） | `"DE"` | Number | — | **Required** |
| 8 | 竖向钢筋列表 | `"VER_BAR"` | Object | — | **Required** |
| 9 | 水平钢筋列表 | `"HOR_BAR"` | Object | — | **Required** |
| 10 | 端部钢筋列表 | `"END_BAR"` | Object | — | **Required** |
| 11 | 端部钢筋根数 | `"NUM_END_BAR"` | Integer | — | **Required** |
| 12 | 边缘构件水平钢筋 | `"BE_HOR_BAR"` | Object | — | **Required** |
| 13 | 边缘构件长度 | `"BE_LENGTH"` | Number | — | **Required** |
| 14 | 楼层 Key 列表 | `"vSTORY_KEY"` | Integer | — | **Required** |

> ⚠️ **官方标记不一致（2026-10-04 确认）。** 官方表将竖向、水平、端部、边缘构件钢筋的规格键写作 `"NUM"`（String），但官方 JSON Schema 和示例使用 `"NAME"`。上表遵循 Schema 和示例。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `VER_BAR` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的请求示例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.VER_BAR` 使用 `{"NAME":"D13","DIST":0.35}`（object）。
> - `HOR_BAR` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的请求示例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.HOR_BAR` 使用 `{"NAME":"D10","DIST":0.28}`（object）。
> - `END_BAR` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的请求示例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.END_BAR` 使用 `{"NAME":"D13","DIST":0.1}`（object）。
> - `BE_HOR_BAR` 类型（文档 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的请求示例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.BE_HOR_BAR` 使用 `{"NAME":"","DIST":0.2}`（object）。

### Request / Response JSON

**POST 请求体**（官方示例）

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 0,
          "bUSE_MODEL_THICK": true,
          "THICK": 0,
          "DW": 0.05,
          "DE": 0.05,
          "VER_BAR": { "NAME": "D13", "DIST": 0.35 },
          "HOR_BAR": { "NAME": "D10", "DIST": 0.28 },
          "END_BAR": { "NAME": "D13", "DIST": 0.1 },
          "NUM_END_BAR": 24,
          "BE_HOR_BAR": { "NAME": "", "DIST": 0.2 },
          "BE_LENGTH": 0
        }
      ]
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "ID": 0,
                    "bUSE_MODEL_THICK": True,
                    "THICK": 0,
                    "DW": 0.05,
                    "DE": 0.05,
                    "VER_BAR": {"NAME": "D13", "DIST": 0.35},
                    "HOR_BAR": {"NAME": "D10", "DIST": 0.28},
                    "END_BAR": {"NAME": "D13", "DIST": 0.1},
                    "NUM_END_BAR": 24,
                    "BE_HOR_BAR": {"NAME": "", "DIST": 0.2},
                    "BE_LENGTH": 0,
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBW", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBW", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBW", headers=HEADERS)
```

<!-- om-fields:49514033006745 -->
**OM 原文附加字段 — Modify Wall Rebar Data ([49514033006745](https://support.midasuser.com/hc/en-us/articles/49514033006745))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Section No. | `"KEY"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:59359110968345 -->
**OM 原文附加字段 — Modify Wall Rebar Data ([59359110968345](https://support.midasuser.com/hc/en-us/articles/59359110968345))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1.4 | [General] End Rebar | `"USE_END_REBAR"` | boolean | false | Optional |
| 1.5 | BE Horizontal Rebar | `"BE_HORIZONTAL_REBAR"` | object | - | Optional |
| 1.6 | Boundary Element Length | `"BOUNDARY_ELEMENT_LENGTH"` | number | 0 | Optional |
| 1.7 | Concrete Face to Center of Rebar (dw, de) | `"CONCRETE_FACE_TO_CENTER_OF_REBAR"` | object | - | **Required** |
| 1.8 | Use Model Thickness | `"USE_MODEL_THICKNESS"` | boolean | true | Optional |
| 1.9 | [When "CREATE_SUB_WALL_ID" is true] Sub Wall ID Read Only | `"SUB_WALL_ID"` | integer | - | **Required** |
| 1.10.1 | Story From | `"FROM"` | string | - | **Required** |
| 1.10.2 | Story To | `"TO"` | string | - | **Required** |
| 1.12 | [When "USE_MODEL_THICKNESS" is false] Thickness | `"THICKNESS"` | number | - | **Required** |

<!-- /om-fields -->


---

## 13. `/db/REBR` — Modify Brace Rebar Data（修改支撑钢筋数据）<a id="db-rebr"></a>

> **功能：** 按截面编号修改混凝土支撑（Brace）的钢筋数据。结构与柱（REBC）相似，但没有 `USE_CORNER`/`HOOK_TYPE`，由主筋（`MAIN_BAR`）、端部/中部抗剪钢筋、保护层（`DO`）、箍筋类型（`HOOP_TYPE`）构成。

### Input URI

```
{base url}/db/REBR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 规格 enum（`D4`~`D57`）从略。

```json
{
  "type": "object",
  "required": ["Assign"],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "키는 단면 번호 문자열 (예: \"1\")",
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": ["ITEMS"],
          "properties": {
            "ITEMS": {
              "type": "array",
              "minItems": 1,
              "items": {
                "type": "object",
                "properties": {
                  "CREATE_SUB_SECTION": { "type": "boolean", "default": false },
                  "ID": { "type": "integer", "description": "read only" },
                  "ELEMS": {
                    "type": "object",
                    "description": "CREATE_SUB_SECTION=true 일 때. KEYS / TO / STRUCTURE_GROUP_NAME 중 택1",
                    "properties": {
                      "KEYS": { "type": "array", "items": { "type": "integer" } },
                      "TO": { "type": "string" },
                      "STRUCTURE_GROUP_NAME": { "type": "string" }
                    }
                  },
                  "MAIN_BAR": {
                    "type": "object",
                    "properties": {
                      "NAME": { "type": "string", "description": "D4~D57" },
                      "NUM": { "type": "integer", "description": "min 4" },
                      "ROW": { "type": "integer" }
                    }
                  },
                  "SHEAR_BAR_END": {
                    "type": "object",
                    "properties": {
                      "NAME": { "type": "string", "description": "D4~D57" },
                      "LEG_Y": { "type": "integer" },
                      "LEG_Z": { "type": "integer" },
                      "DIST": { "type": "number" }
                    }
                  },
                  "SHEAR_BAR_CEN": {
                    "type": "object",
                    "properties": {
                      "NAME": { "type": "string", "description": "D4~D57" },
                      "LEG_Y": { "type": "integer" },
                      "LEG_Z": { "type": "integer" },
                      "DIST": { "type": "number" }
                    }
                  },
                  "DO": { "type": "number", "description": "Concrete face to center of rebar" },
                  "HOOP_TYPE": {
                    "type": "string",
                    "default": "Ties",
                    "oneOf": [
                      { "title": "Ties", "const": "Ties" },
                      { "title": "Spirals", "const": "Spirals" }
                    ]
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是截面编号字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 1 | [一般] 混凝土支撑钢筋项。约束： · 项数：至少 1 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | [一般] 创建子截面 | `"CREATE_SUB_SECTION"` | Boolean | `false` | Optional |
| (2) | [一般] 主筋 | `"MAIN_BAR"` | Object | — | **Required** |
| (2)a | [一般] 主筋规格 · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| (2)b | [一般] 根数 | `"NUM"` | Integer | — | **Required** |
| (2)c | [一般] 排数 | `"ROW"` | Integer | — | **Required** |
| (3) | [一般] 端部抗剪钢筋 | `"SHEAR_BAR_END"` | Object | — | **Required** |
| (4) | [一般] 中部抗剪钢筋 | `"SHEAR_BAR_CEN"` | Object | — | **Required** |
| (5) | [一般] 混凝土面到钢筋中心 (do) | `"DO"` | Number | — | **Required** |
| (6) | [一般] 箍筋类型 · Ties: "Ties" · Spirals: "Spirals" | `"HOOP_TYPE"` | String | `"Ties"` | Optional |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` 对象（通用结构）**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | [一般] 端部箍筋规格 / 中部箍筋规格 · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| b | [一般] 端部(I & J) y / 中部(M) y | `"LEG_Y"` | Integer | — | **Required** |
| c | [一般] 端部(I & J) z / 中部(M) z | `"LEG_Z"` | Integer | — | **Required** |
| d | [一般] 钢筋间距 端部(I & J) @ / 钢筋间距 中部(M) @ | `"DIST"` | Number | — | **Required** |

**`CREATE_SUB_SECTION == true` 时 — `ELEMS`（KEYS / TO / STRUCTURE_GROUP_NAME 中选 1 个）**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | ["CREATE_SUB_SECTION" 为 true 时] 子截面 ID 只读 | `"ID"` | Integer | — | Optional |
| a | [oneOf 以下键中恰好选择一个："KEYS"、"TO" 或 "STRUCTURE_GROUP_NAME"。] 逐个指定 ID | `"KEYS"` | Array[Integer] | — | Optional |
| b | [oneOf 以下键中恰好选择一个："KEYS"、"TO" 或 "STRUCTURE_GROUP_NAME"。] 指定 ID 范围 | `"TO"` | String | — | Optional |
| c | [oneOf 以下键中恰好选择一个："KEYS"、"TO" 或 "STRUCTURE_GROUP_NAME"。] 结构组名称 | `"STRUCTURE_GROUP_NAME"` | String | — | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "CREATE_SUB_SECTION": false,
          "MAIN_BAR": { "NAME": "D22", "NUM": 4, "ROW": 2 },
          "SHEAR_BAR_END": { "NAME": "D7", "LEG_Y": 2, "LEG_Z": 2, "DIST": 300 },
          "SHEAR_BAR_CEN": { "NAME": "D22", "LEG_Y": 3, "LEG_Z": 3, "DIST": 300 },
          "DO": 0.05,
          "HOOP_TYPE": "Spirals"
        }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "REBR": {
    "1": {
      "ITEMS": [
        {
          "CREATE_SUB_SECTION": false,
          "MAIN_BAR": { "NAME": "D22", "NUM": 4, "ROW": 2 },
          "SHEAR_BAR_END": { "NAME": "D7", "LEG_Y": 2, "LEG_Z": 2, "DIST": 300 },
          "SHEAR_BAR_CEN": { "NAME": "D22", "LEG_Y": 3, "LEG_Z": 3, "DIST": 300 },
          "DO": 0.05,
          "HOOP_TYPE": "Spirals"
        }
      ]
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "CREATE_SUB_SECTION": False,
                    "MAIN_BAR": {"NAME": "D22", "NUM": 4, "ROW": 2},
                    "SHEAR_BAR_END": {"NAME": "D7", "LEG_Y": 2, "LEG_Z": 2, "DIST": 300},
                    "SHEAR_BAR_CEN": {"NAME": "D22", "LEG_Y": 3, "LEG_Z": 3, "DIST": 300},
                    "DO": 0.05,
                    "HOOP_TYPE": "Spirals",
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/REBR", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/REBR", headers=HEADERS).json())
# requests.delete(f"{BASE_URL}/db/REBR", headers=HEADERS)
```

---

## 14. `/db/ULCT` — Underground Load Combination Type（地下荷载组合类型）<a id="db-ulct"></a>

> **功能：** 按构件指定是否应用地下荷载组合（Underground Loads）。
>
> 2026-12-07 官方原文的 Input URI 更正为 `db/ULCT`，与本节的地址一致（article id `49513792356505`）。此前正文在 en-us·ko·ja 中都是 `db/LTSR`（正是紧邻上一行 [Limiting Slenderness Ratio ↗](https://support.midasuser.com/hc/en-us/articles/49513681377689) 文章的地址），本仓库依据官方目录（Design 第 8 行）和字段写作 `/db/ULCT`。设计规范命名空间中的同类功能（`DESIGN/STEEL/KDS-41-30-2022/ULCT`、`DESIGN/RC/KDS-41-20-2022/ULCT`）是另外的文章。

### Input URI

```
{base url}/db/ULCT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 分配构件 · 地下荷载用 : true · 非地下荷载用 : false | `"bUNDERLOADTYPE"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT 请求体**（键为构件编号）

```json
{"Assign": {"2": {"bUNDERLOADTYPE": true}, "397": {"bUNDERLOADTYPE": false}}}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {"Assign": {"2": {"bUNDERLOADTYPE": True}, "397": {"bUNDERLOADTYPE": False}}}
res = requests.post(f"{BASE_URL}/db/ULCT", headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(requests.get(f"{BASE_URL}/db/ULCT", headers=HEADERS).json())
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下脚本展示了依次构建设计输入 DB 的典型流程：**设置 RC 设计规范 (DCON) → 设置钢结构设计规范 (DSTL) → 设计构件分配 (MEMB) → 设置无支撑长度 (LENG) → 分配柱钢筋 (REBC)**，然后重新查询 (GET) 一个项目进行验证。最后还包含一个简单的 CRUD 辅助函数。

```python
import requests

# ─────────────────────────────────────────────
# 공통 설정
# ─────────────────────────────────────────────
BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (교량: /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}


def api(method, uri, body=None):
    """DB 엔드포인트용 간단 CRUD 헬퍼."""
    url = f"{BASE_URL}{uri}"
    res = requests.request(method, url, headers=HEADERS, json=body)
    print(f"[{method:6}] {uri:12} -> {res.status_code}")
    try:
        return res.json()
    except ValueError:
        return res.text


# ─────────────────────────────────────────────
# 1) RC 설계 코드 설정 (DCON)
# ─────────────────────────────────────────────
api("POST", "/db/DCON", {"Assign": {"1": {"DGNCODE": "KCI-USD12"}}})

# ─────────────────────────────────────────────
# 2) 강재 설계 코드 설정 (DSTL)
# ─────────────────────────────────────────────
api("POST", "/db/DSTL", {"Assign": {"1": {"DGNCODE": "AISC(16th)-LRFD22"}}})

# ─────────────────────────────────────────────
# 3) 설계 부재 배정 (MEMB) — 여러 요소를 하나의 설계 부재로 묶음
#    ※ 실제 배정 '작업'은 /ope/MEMB (201장). 여기서는 DB 레코드 저장.
# ─────────────────────────────────────────────
api("POST", "/db/MEMB", {
    "Assign": {
        "1": {"AELEM": [36, 48, 46, 49, 47]},
        "2": {"AELEM": [32, 43], "bREVERSE": True},
    }
})

# ─────────────────────────────────────────────
# 4) 비지지 길이 설정 (LENG)
# ─────────────────────────────────────────────
api("POST", "/db/LENG", {
    "Assign": {
        "1": {"LY": 9.464111, "LZ": 4, "LB": 4,
              "bNOTUSE": False, "bAUTOCALC": False, "LT": 9.464111}
    }
})

# ─────────────────────────────────────────────
# 5) 기둥 철근 배정 (REBC)
# ─────────────────────────────────────────────
api("POST", "/db/REBC", {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "ID": 0,
                    "vMAIN_BAR": [
                        {"NAME": "D19", "NUM": 8, "ROW": 3, "D0": 0.04,
                         "bUSE_CORNER": False, "NAME_CORNER": "D19"}
                    ],
                    "SHEAR_BAR_END": {"NAME": "D10", "LEG_Y": 2, "LEG_Z": 2, "DIST": 0.1},
                    "SHEAR_BAR_CEN": {"NAME": "D10", "LEG_Y": 2, "LEG_Z": 2, "DIST": 0.2},
                    "HOOP_TYPE": 1,
                    "bSAME_SPACE_END_CEN": False,
                    "NUM_BAR_BC_JOINT": 0,
                }
            ]
        }
    }
})

# ─────────────────────────────────────────────
# 6) 검증: 기둥 철근 레코드를 다시 조회
# ─────────────────────────────────────────────
result = api("GET", "/db/REBC")
print("검증 결과 (REBC):", result)

# ─────────────────────────────────────────────
# (선택) CRUD 예시 — 수정/삭제
# ─────────────────────────────────────────────
# api("PUT",    "/db/DCON", {"Assign": {"1": {"DGNCODE": "ACI318-19"}}})
# api("DELETE", "/db/LENG")
```
