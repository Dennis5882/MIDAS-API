# 115. DB – Design（設計輸入）

> **非官方參考譯文**，原文為 [115_DB_Design.md](../115_DB_Design.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本章涉及在執行設計之前需要輸入到模型中的**設計輸入 DB**。包括 RC/鋼結構設計規範、檢核用鋼筋輸入、無支撐長度、設計構件分配、框架定義、細長比限值、構件類型及標記修改，以及梁/柱/牆/支撐的鋼筋資料修改，共 **14 個端點**。

> **參考 1 — Load Combination（設計用載重組合）：** 與 Concrete / Steel / SRC / Composite / Seismic Design 載重組合相關的端點不在本章，而在 **112 章（Load Combinations）**中介紹。本章僅說明定義設計計算所需"輸入記錄（input DB）"的 CRUD 端點。
>
> **參考 2 — `/db/MEMB` vs `/ope/MEMB`：** 本章的 `/db/MEMB`（第 5 項）是保存、查詢設計構件分配資訊的 **DB 記錄（CRUD）**。而對單元實際執行構件分配的**操作（operation）**端點 `/ope/MEMB` 在 **201 章（OPE）**中介紹。這兩個端點的 URI 相似，但互不相同。

> **通用約定 — `"Assign"` 包裝：** POST/PUT 請求始終在頂層放置 `"Assign"` 物件，並在其中以目標 ID（單元、斷面、牆 ID 等）作為**字符串鍵**來承載各條記錄。GET 回應的頂層鍵會變為對應端點的 Schema 名稱（例：`REBB`、`LTSR`），以相同結構返回。

---

## Endpoint 列表<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/DCON`](#db-dcon) | RC 設計規範 | POST, GET, PUT, DELETE |
| 2 | [`/db/DSTL`](#db-dstl) | 鋼結構（Steel）設計規範 | POST, GET, PUT, DELETE |
| 3 | [`/db/RCHK`](#db-rchk) | 檢核用鋼筋輸入 (Beam/Column) | POST, GET, PUT, DELETE |
| 4 | [`/db/LENG`](#db-leng) | 無支撐長度 (Unbraced Length) | POST, GET, PUT, DELETE |
| 5 | [`/db/MEMB`](#db-memb) | 設計構件分配 (Member Assignment) | POST, GET, PUT, DELETE |
| 6 | [`/db/DCTL`](#db-dctl) | 框架定義 (Definition of Frame) | POST, GET, PUT, DELETE |
| 7 | [`/db/LTSR`](#db-ltsr) | 細長比限值 (Limiting Slenderness Ratio) | POST, GET, PUT, DELETE |
| 8 | [`/db/MBTP`](#db-mbtp) | 修改構件類型 (Modify Member Type) | POST, GET, PUT, DELETE |
| 9 | [`/db/WMAK`](#db-wmak) | 修改牆標記設計 (Modify Wall Mark) | POST, GET, PUT, DELETE |
| 10 | [`/db/REBB`](#db-rebb) | 修改梁鋼筋資料 (Modify Beam Rebar) | POST, GET, PUT, DELETE |
| 11 | [`/db/REBC`](#db-rebc) | 修改柱鋼筋資料 (Modify Column Rebar) | POST, GET, PUT, DELETE |
| 12 | [`/db/REBW`](#db-rebw) | 修改牆鋼筋資料 (Modify Wall Rebar) | POST, GET, PUT, DELETE |
| 13 | [`/db/REBR`](#db-rebr) | 修改支撐鋼筋資料 (Modify Brace Rebar) | POST, GET, PUT, DELETE |
| 14 | [`/db/ULCT`](#db-ulct) | 地下載重組合類型 (Underground Load Combination Type) | POST, GET, PUT, DELETE |

> ✅ **第 11 項 `/db/REBC` 的"僅 POST"標註已因 2026-09-28 官方修訂失去依據而刪除。** 官方 Active Methods 明確為 POST · GET · PUT · DELETE。

---

## 1. `/db/DCON` — RC Design Code（RC 設計規範）<a id="db-dcon"></a>

> **功能：** 指定用于 RC（鋼筋混凝土）構件設計的設計規範（Design Code）。以字符串設置 KDS·KCI·ACI·Eurocode·AASHTO 等多個國家/版本的規範。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 設計規範 ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**主要 `DGNCODE` 值（部分摘錄 — 按原文共 64 種）：**

| 設計規範 | DGNCODE |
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

> 上表僅摘錄了代表性的值。此外還支持 KSCE-USD·AIK·BS·IRC·TWN·SNiP·SP 系列等眾多規範。准確的字符串請參閱在線手冊的 "Available Design Code" 表。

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

### Python 範例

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

## 2. `/db/DSTL` — Design Steel Code（鋼結構設計規範）<a id="db-dstl"></a>

> **功能：** 指定用于鋼結構（Steel）構件設計的設計規範。以字符串設置 KDS·KSSC·AISC·Eurocode3·AASHTO 等。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 設計規範 ¹⁾ | `"DGNCODE"` | String | — | **Required** |

**主要 `DGNCODE` 值（部分摘錄 — 按原文共 66 種）：**

| 設計規範 | DGNCODE |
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

> 上表僅摘錄了代表性的值。此外還支持 KSCE·AIK·BS5950·JTJ·TWN·NSCP·Japan Road 系列等眾多規範。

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

### Python 範例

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

## 3. `/db/RCHK` — Rebar Input for Checking - Beam/Column（檢核用鋼筋輸入）<a id="db-rchk"></a>

> **功能：** 按構件（單元）輸入設計檢核（Checking）時使用的實際配筋資訊。根據 `MEMBTYPE` 填寫 **BEAM（梁）**或 **COLUMN（柱）**樹結構之一，詳細包含主筋層、副筋（抗剪/抗扭/並筋）資訊。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 構件類型 · 梁："BEAM" · 柱："COLUMN" | `"MEMBTYPE"` | String | — | **Required** |
| 2 | 裂縫檢核 · Class 1 暴露條件：0 · Class 2 暴露條件：1 | `"ENVTYPE"` | Integer | — | **Required** |

**MEMBTYPE == `"BEAM"` 時 — `"BEAM"` 物件**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | [構件類型為梁時] 縱向鋼筋 · 以物件形式輸入資料 · [I, J, M] | `"vMAIN"` | Array[Object] | — | **Required** |
| i | [構件類型為梁時] 區段 · I 端: "I" · J 端: "J" · 中間: "M" | `"SECTOR"` | String | — | **Required** |
| ii | [構件類型為梁時] 頂層 ¹⁾ · 頂面鋼筋資訊¹⁾ | `"POS_TOP_LAYERS"` | Array[Object] | — | **Required** |
| iii | [構件類型為梁時] 底層 ¹⁾ · 頂面鋼筋資訊¹⁾ | `"POS_BOT_LAYERS"` | Array[Object] | — | **Required** |
| (2) | [構件類型為梁時] 橫向鋼筋 · 以物件形式輸入資料 · [I, J, M] | `"vSUB_BAR"` | Array[Object] | — | **Required** |
| i | [構件類型為梁時] 區段 · I 端: "I" · J 端: "J" · 中間: "M" | `"SECTOR"` | String | — | **Required** |
| ii | [構件類型為梁時] 鋼筋根數 | `"dSUB_BARNUM"` | Integer | — | **Required** |
| iii | [構件類型為梁時] 鋼筋規格 | `"SUB_BARNAME"` | String | — | **Required** |
| iv | [構件類型為梁時] 鋼筋間距 | `"dSUB_BARDIST"` | Number | — | **Required** |
| v | [構件類型為梁時] 與構件的夾角 | `"dSUB_BARANGLE"` | Number | — | **Required** |
| vi | 是否使用抗扭鋼筋 | `"bTORSIONAL_BAR"` | Boolean | — | Optional |
| vii | 抗扭鋼筋規格 | `"sTRTORBARNA"` | String | — | Optional |
| viii | 抗扭鋼筋間距 | `"dTORBAR_SPACING"` | Number | — | Optional |
| ix | 是否使用並筋（Bundled） | `"bBUNDLEDBAR"` | Boolean | — | Optional |
| x | 並筋根數 | `"dBUNDLEDBARNUM"` | Number | — | Optional |
| xi | 縱向鋼筋規格 | `"LONGIBARNA"` | String | — | Optional |
| xii | 縱向鋼筋根數 | `"dLONGIBARNUM"` | Number | — | Optional |

> ⚠️ 2026-08-26 確認（article id `35993850335897`）：`vi`~`xii`（抗扭、並筋、縱向鋼筋相關的 7 個字段）存在于官方 JSON Schema 中，但完全沒有記載在官方 Specifications 表中（表從 `dSUB_BARANGLE` 直接跳到 `COLM` 物件）。由于也沒有指定 Required 陣列，按 Optional 記錄。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `POS_TOP_LAYERS` 類型（文檔 `Array[Object]`，官方表 `Array [Obejct]`）— 官方 Value 類型的拼寫或括號不一致。依據同一篇文章的 Schema 和請求範例附註。
> - `POS_BOT_LAYERS` 類型（文檔 `Array[Object]`，官方表 `Array [Obejct]`）— 官方 Value 類型的拼寫或括號不一致。依據同一篇文章的 Schema 和請求範例附註。
> - `vPOSITION` 類型（文檔 `Array[Object]`，官方表 `Array [Obejct]`）— 官方 Value 類型的拼寫或括號不一致。依據同一篇文章的 Schema 和請求範例附註。
> - `SUB_BAR` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 35993850335897 JSON Schema 的 `RCHK.properties.COLM.SUB_BAR` 中明確為 `type: object`。
> - `POSITION` 類型（文檔 `String`，官方表 `Integer`）— 官方文章 35993850335897 的請求範例「Rebar Input for Checking」中，`Assign.1.COLM.vLAYER.vPOSITION.POSITION` 使用 `"P1"`（string）。

**MEMBTYPE == `"COLUMN"` 時 — `"COLM"` 物件**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | [構件類型為柱時] 縱向鋼筋 · 以物件形式輸入資料 | `"vLAYER"` | Array[Object] | — | **Required** |
| i | [構件類型為柱時] 層索引 · 1 至 5 | `"INDEX"` | Integer | — | **Required** |
| ii | [構件類型為柱時] 從表面到鋼筋中心的保護層距離 | `"dDc"` | Number | — | **Required** |
| iii | [構件類型為柱時] 鋼筋層 ²⁾ | `"vPOSITION"` | Array[Object] | — | **Required** |
| (2) | [構件類型為柱時] 橫向鋼筋 · 以物件形式輸入資料 | `"SUB_BAR"` | Object | — | **Required** |
| i | [構件類型為柱時] 鋼筋規格 | `"SUBBAR_NAME"` | String | — | **Required** |
| ii | [構件類型為柱時] 鋼筋間距 | `"SUBBAR_DIST"` | Number | — | **Required** |
| iii | [構件類型為柱時] 鋼筋根數 | `"SUBBAR_NUM"` | Integer | — | **Required** |
| iv | [構件類型為柱時] Y 方向鋼筋規格 | `"SUBBAR_NAME_Y"` | String | — | **Required** |
| v | [構件類型為柱時] Z 方向鋼筋規格 | `"SUBBAR_NAME_Z"` | String | — | **Required** |
| vi | [構件類型為柱時] Y 方向鋼筋根數 | `"SUBBAR_NUM_Y"` | Integer | — | **Required** |
| vii | [構件類型為柱時] Z 方向鋼筋根數 | `"SUBBAR_NUM_Z"` | Integer | — | **Required** |

**¹⁾ 梁鋼筋層（`POS_TOP_LAYERS` / `POS_BOT_LAYERS` 項結構）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | 層數 | `"LAYER"` | Integer | — | **Required** |
| (2) | 從表面到鋼筋中心的保護層距離 | `"dD"` | Number | — | **Required** |
| (3) | 鋼筋根數 | `"BAR_NUM"` | Integer | — | **Required** |
| (4) | 鋼筋 1 規格 | `"BAR_NAME1"` | String | — | **Required** |
| (5) | 鋼筋 2 規格 | `"BAR_NAME2"` | String | Blank | Optional |

**²⁾ 柱鋼筋層（`vPOSITION` 項結構）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | 表面位置 · 圓形："P1" · 矩形："P1"/"P2" | `"POSITION"` | String | — | **Required** |
| (2) | 鋼筋根數 | `"BAR_NUM"` | Number | — | **Required** |
| (3) | 鋼筋 1 規格 | `"BAR_NAME1"` | String | — | **Required** |
| (4) | 鋼筋 2 規格 | `"BAR_NAME2"` | String | Blank | Optional |

### Request / Response JSON

**POST / PUT 請求本文（柱 + 梁混合）**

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

### Python 範例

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

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅存在于 Schema·請求範例中的 Key（可能含原文筆誤）：`OPTION_IMJSAME`

<!-- /om-fields -->


---

## 4. `/db/LENG` — Unbraced Length（無支撐長度）<a id="db-leng"></a>

> **功能：** 按單元輸入用于構件挫屈檢核的無支撐長度（Unbraced Length）。可指定強軸/弱軸（Ly、Lz）、側向扭轉挫屈長度（Lb、Lt），也可設置按規範自動計算。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 無支撐長度 Ly | `"LY"` | Number | `0` | Optional |
| 2 | 無支撐長度 Lz | `"LZ"` | Number | `0` | Optional |
| 3 | 側向無支撐長度 | `"LB"` | Number | `0` | Optional |
| 4 | 不考慮側向無支撐長度 | `"bNOTUSE"` | Boolean | `false` | Optional |
| 5 | 按規範計算 | `"bAUTOCALC"` | Boolean | `false` | Optional |
| 6 | 扭轉無支撐長度 | `"LT"` | Number | `0` | Optional |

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

### Python 範例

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

## 5. `/db/MEMB` — Member Assignment（設計構件分配）<a id="db-memb"></a>

> **功能：** 將多個單元合併為一個設計構件（Design Member）進行分配。在 `AELEM` 中放入單元編號陣列，必要時反轉局部座標方向（`bREVERSE`）。
>
> ⚠️ 這是 **DB 記錄（CRUD）**。請勿與實際執行分配的操作端點 `/ope/MEMB`（201 章）混淆。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 單元列表 | `"AELEM"` | Array[Integer] | — | **Required** |
| 2 | 反轉局部方向 | `"bREVERSE"` | Boolean | `false` | Optional |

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

### Python 範例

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

## 6. `/db/DCTL` — Definition of Frame（框架定義）<a id="db-dctl"></a>

> **功能：** 定義設計時框架的挫屈行為（有側移/無側移）、是否自動計算有效長度係數 (K)，以及設計平面（Design Type）。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 框架 X 方向 · Unbraced \| Sway: “Unbraced Sway” · Braced \| Non-sway: “Braced Non-sway” | `"FRAMEX"` | String | “Braced Non-sway” | Optional |
| 2 | 框架 Y 方向 · Unbraced \| Sway: “Unbraced Sway” · Braced \| Non-sway: “Braced Non-sway” | `"FRAMEY"` | String | “Braced Non-sway” | Optional |
| 3 | 自動計算有效長度係數 | `"bAUTOKF"` | Boolean | `false` | Optional |
| 4 | 設計類型 · 3-D : “3D” · X-Z 平面 : “XZ” · Y-Z 平面 : “YZ” · X-Y 平面 : “XY” | `"DT"` | String | “3D” | Optional |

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

### Python 範例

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

## 7. `/db/LTSR` — Limiting Slenderness Ratio（細長比限值）<a id="db-ltsr"></a>

> **功能：** 按單元指定構件的受壓/受拉極限細長比（Limiting Slenderness Ratio），或跳過檢核（`bNOTCHECK`）。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 不檢核細長比 | `"bNOTCHECK"` | Boolean | `false` | Optional |
| 2 | 受壓極限細長比 | `"COMP"` | Number | — | **Required** |
| 3 | 受拉極限細長比 | `"TENS"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

> 原文範例使用 `"LTSR"` 作為頂層鍵，但建議與本章的通用約定（以及其他端點）一樣使用 `"Assign"` 包裝。以下是整理為 `"Assign"` 格式的範例。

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

### Python 範例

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

## 8. `/db/MBTP` — Modify Member Type（修改構件類型）<a id="db-mbtp"></a>

> **功能：** 指定、變更單元的設計構件類型（Column / Beam / Brace）。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 構件類型 · 柱 : "COLUMN" · 梁 : "BEAM" · 支撐 : "BRACE" | `"TYPE"` | String | — | **Required** |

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

### Python 範例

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

## 9. `/db/WMAK` — Modify Wall Mark Design（修改牆標記設計）<a id="db-wmak"></a>

> **功能：** 定義設計用牆標記（Wall Mark）。指定標記名稱和屬于該標記的牆 ID 列表。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 牆標記名稱 | `"MARKNAME"` | String | — | **Required** |
| 2 | 牆 ID 列表 | `"WID_LIST"` | Array[Integer] | — | **Required** |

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

### Python 範例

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

## 10. `/db/REBB` — Modify Beam Rebar Data（修改梁鋼筋資料）<a id="db-rebb"></a>

> **功能：** 按斷面（`KEY`）編號修改混凝土梁的鋼筋資料。每個 `ITEMS` 項包含 I·M·J 三個區段（`BAR_SECTOR_I/M/J`）的上下部主筋（`vMAIN_BAR_TOP`/`vMAIN_BAR_BOT`）、抗剪鋼筋（`SHEAR_BAR`）、腰筋（`SKIN_BAR_NAME`/`SKIN_BAR_NUM`）和保護層距離（`MAIN_BAR_DC_TOP`/`MAIN_BAR_DC_BOT`）。
>
> ✅ **已反映 2026-09-28 官方修訂。** 官方英文文章（`49513985245849`）在本次修訂中更新了正文，韓文頁面也變為相同的鍵集合。本節以修訂後的官方正文為准，上一代（`CREATE_SUB_SECTION`·`ELEMS`·`LAYER1`/`LAYER2`·`DT`/`DB` 系列）已不再存在于官方文檔中。

### Input URI

```
{base url}/db/REBB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 規格 enum（`D4`~`D57`）按官方原文以 `NAME` 字符串接收。官方 JSON Schema 的頂層是 `Argument` 包裝，但官方範例和實際請求使用 `Assign` 包裝，因此下面按範例書寫。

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

### 參數

**Root / Item**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是斷面編號字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | 混凝土梁鋼筋項 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID（子斷面編號） | `"ID"` | Integer | — | Required |
| 4 | Bar Sector-I（上下部鋼筋各 1 或 2 層） | `"BAR_SECTOR_I"` | Object | — | **Required** |
| 5 | Bar Sector-M（上下部鋼筋各 1 或 2 層） | `"BAR_SECTOR_M"` | Object | — | **Required** |
| 6 | Bar Sector-J（上下部鋼筋各 1 或 2 層） | `"BAR_SECTOR_J"` | Object | — | **Required** |
| 7 | Dc Top：上部鋼筋中心~混凝土面（頂面） | `"MAIN_BAR_DC_TOP"` | Number | — | **Required** |
| 8 | Dc Bottom：下部鋼筋中心~混凝土面（底面） | `"MAIN_BAR_DC_BOT"` | Number | — | **Required** |
| 9 | 上下部主筋規格相同（複選框選項） | `"bSAME_SIZE_TOP_BOT"` | Boolean | — | **Required** |
| 10 | I、M、J 主筋規格相同（複選框選項） | `"bSAME_SIZE_IMJ"` | Boolean | — | **Required** |
| 11 | 各層主筋規格相同（複選框選項） | `"bSAME_SIZE_LAYER"` | Boolean | — | **Required** |

**`BAR_SECTOR_I/M/J` 區段物件**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | 上部鋼筋列表 | `"vMAIN_BAR_TOP"` | Array[Object] | — | **Required** |
| b | 下部鋼筋列表 | `"vMAIN_BAR_BOT"` | Array[Object] | — | **Required** |
| c | 抗剪鋼筋列表 | `"SHEAR_BAR"` | Object | — | **Required** |
| d | 腰筋名稱 | `"SKIN_BAR_NAME"` | String | — | **Required** |
| e | 腰筋根數 | `"SKIN_BAR_NUM"` | Integer | — | **Required** |

**主筋列表元素（`vMAIN_BAR_TOP` / `vMAIN_BAR_BOT`）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| i | 鋼筋規格（名稱） | `"NAME"` | String | — | **Required** |
| ii | 鋼筋根數 | `"NUM"` | Integer | — | **Required** |

**`SHEAR_BAR` 物件**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| i | 鋼筋規格（名稱） | `"NAME"` | String | — | **Required** |
| ii | 肢數 | `"LEG"` | Integer | — | **Required** |
| iii | 鋼筋間距 | `"DIST"` | Number | — | **Required** |

> ⚠️ **官方標記不一致（2026-10-04 確認）。** 官方 Specifications 表將 `DIST` 記為 Integer，並將腰筋根數鍵寫成 `"SKIN_BAR"NUM"`（引號誤寫），但官方 JSON Schema 和範例中 `DIST` 為 number（例：`0.15`），鍵為 `SKIN_BAR_NUM`。上表遵循 Schema 和範例。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `BAR_SECTOR_I` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的請求範例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_I` 使用 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`（object）。
> - `BAR_SECTOR_M` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的請求範例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_M` 使用 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":4}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`（object）。
> - `BAR_SECTOR_J` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的請求範例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_J` 使用 `{"vMAIN_BAR_TOP":[{"NAME":"D25","NUM":3},{"NAME":"D25","NUM":3}],"vMAIN_BAR_BOT":[{"NAME":"D25","NUM":3}],"SHEAR_BAR":{"NAME":"D13","LEG":3,"DIST":0.15},"SKIN_BAR_NAME":"","SKIN_BAR_NUM":0}`（object）。
> - `SHEAR_BAR` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49513985245849 的請求範例「Modify Beam Rebar Data」中，`Assign.211.ITEMS.BAR_SECTOR_I.SHEAR_BAR` 使用 `{"NAME":"D13","LEG":3,"DIST":0.15}`（object）。

### Request / Response JSON

**POST / PUT 請求本文**（官方範例）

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

### Python 範例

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

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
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

## 11. `/db/REBC` — Modify Column Rebar Data（修改柱鋼筋資料）<a id="db-rebc"></a>

> **功能：** 按斷面（`KEY`）編號修改混凝土柱的鋼筋資料。包含主筋（`vMAIN_BAR`）、端部/中部抗剪鋼筋（`SHEAR_BAR_END`/`SHEAR_BAR_CEN`）、箍筋形式（`HOOP_TYPE`）、梁柱節點鋼筋數（`NUM_BAR_BC_JOINT`）。
>
> ✅ **已反映 2026-09-28 官方修訂。** 官方英文文章（`49513980544793`）經修訂，明確也支持 `GET`/`PUT`/`DELETE`。此前版本的"僅 POST"標註因本次修訂失去官方依據而刪除。

### Input URI

```
{base url}/db/REBC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 規格 enum（`D4`~`D57`）以 `NAME` 字符串接收。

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

### 參數

**Root / Item**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是斷面編號字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | 混凝土柱鋼筋項 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID（子斷面編號） | `"ID"` | Integer | — | **Required** |
| 4 | 主筋列表 | `"vMAIN_BAR"` | Array[Object] | — | **Required** |
| 5 | 端部抗剪鋼筋列表 | `"SHEAR_BAR_END"` | Object | — | **Required** |
| 6 | 中部抗剪鋼筋列表 | `"SHEAR_BAR_CEN"` | Object | — | **Required** |
| 7 | ["USE_CORNER" 為 true 時] 箍筋類型 · Ties: "Ties" · Spirals: "Spirals" | `"HOOP_TYPE"` | Integer (enum) | — | **Required** |
| 8 | 端部與中部鋼筋間距相同（複選框選項） | `"bSAME_SPACE_END_CEN"` | Boolean | — | **Required** |
| 9 | 梁柱節點鋼筋根數（適用于特定設計規範 + 特殊耐震規定） · Eurocode2:04 · ACI318-14 / ACI318M-14 · ACI318-19 / ACI318M-19 · NSR-10 · NSCP 2015 · KDS41 30 : 2018 · KDS41 20 : 2022 · IS456:2000 | `"NUM_BAR_BC_JOINT"` | Integer | — | **Required** |

**`vMAIN_BAR` 元素**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | 鋼筋規格（名稱） | `"NAME"` | String | — | **Required** |
| b | 鋼筋總根數 | `"NUM"` | Integer | — | **Required** |
| c | 鋼筋的柱列數 | `"ROW"` | Integer | — | **Required** |
| d | 從混凝土面到鋼筋中心的距離 | `"D0"` | Number | — | **Required** |
| e | 使用角筋 | `"bUSE_CORNER"` | Boolean | — | **Required** |
| f | 角筋名稱 | `"NAME_CORNER"` | String | — | **Required** |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` 物件（通用結構）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | 鋼筋規格（名稱） | `"NAME"` | String | — | **Required** |
| b | 肢數（局部 Y 方向） | `"LEG_Y"` | Integer | — | **Required** |
| c | 肢數（局部 Z 方向） | `"LEG_Z"` | Integer | — | **Required** |
| d | 鋼筋間距 | `"DIST"` | Number | — | **Required** |

> ⚠️ **官方標記不一致（2026-10-04 確認）。** 官方表將混凝土面距離鍵寫作 `"DO"`（英文字母 O），將箍筋形式鍵寫作 `"HOOP TYPE"`（含空格），但官方 JSON Schema 和範例使用 `"D0"`（數字 0，位于 `vMAIN_BAR` 元素內）和 `"HOOP_TYPE"`。上表遵循 Schema 和範例。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `SHEAR_BAR_END` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49513980544793 的請求範例「Modify Column Rebar Data」中，`Assign.101.ITEMS.SHEAR_BAR_END` 使用 `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}`（object）。
> - `SHEAR_BAR_CEN` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49513980544793 的請求範例「Modify Column Rebar Data」中，`Assign.101.ITEMS.SHEAR_BAR_CEN` 使用 `{"NAME":"D10","LEG_Y":3,"LEG_Z":3,"DIST":0.15}`（object）。

### Request / Response JSON

**POST 請求本文**（官方範例）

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

### Python 範例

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

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1.1 | [General] Create Sub Section | `"CREATE_SUB_SECTION"` | boolean | false | Optional |
| 1.2 | Main Rebar | `"MAIN_BAR"` | object | - | **Required** |
| 1.8 | [When "CREATE_SUB_SECTION" is true] Element List | `"ELEMS"` | object | - | **Required** |
| 1.8.1 | [oneOf Choose exactly one of the following keys: "KEYS", "TO", or "STRUCTURE_GROUP_NAME".] Specify Each ID | `"KEYS"` | Array [integer] | - | Optional |
| 1.8.2 | Specify ID Range | `"TO"` | string | - | Optional |
| 1.8.3 | Structure Group Name | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |

<!-- /om-fields -->


---

## 12. `/db/REBW` — Modify Wall Rebar Data（修改牆鋼筋資料）<a id="db-rebw"></a>

> **功能：** 按牆編號修改鋼筋資料。包含豎向/水平鋼筋（`VER_BAR`/`HOR_BAR`）、端部鋼筋（`END_BAR`/`NUM_END_BAR`）、邊緣構件水平鋼筋（`BE_HOR_BAR`）及長度（`BE_LENGTH`）、保護層距離（`DW`/`DE`）、厚度、適用樓層列表（`vSTORY_KEY`）。
>
> ✅ **已反映 2026-09-28 官方修訂。** 官方英文文章（`49514033006745`）在本次修訂中更新了正文，韓文頁面也變為相同的鍵集合。此前版本的 `CREATE_SUB_WALL_ID`·`STORY`·`VERTICAL_REBAR`·`HORIZONTAL_REBAR`·`END_REBAR` 系列在官方文檔中不存在，已刪除。

### Input URI

```
{base url}/db/REBW
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 規格 enum（`D4`~`D57`）以 `NAME` 字符串接收。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是牆 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [一般] 牆鋼筋項。約束： · 項數：至少 1 | `"ITEMS"` | Array[Object] | — | **Required** |
| 3 | ID（子斷面編號） | `"ID"` | Integer | — | **Required** |
| 4 | 使用模型厚度 | `"bUSE_MODEL_THICK"` | Boolean | — | **Required** |
| 5 | 厚度（取消勾選 Use Model Thickness 後輸入） | `"THICK"` | Number | — | **Required** |
| 6 | 從混凝土面到鋼筋中心的距離（面外） | `"DW"` | Number | — | **Required** |
| 7 | 從混凝土面到鋼筋中心的距離（面內） | `"DE"` | Number | — | **Required** |
| 8 | 豎向鋼筋列表 | `"VER_BAR"` | Object | — | **Required** |
| 9 | 水平鋼筋列表 | `"HOR_BAR"` | Object | — | **Required** |
| 10 | 端部鋼筋列表 | `"END_BAR"` | Object | — | **Required** |
| 11 | 端部鋼筋根數 | `"NUM_END_BAR"` | Integer | — | **Required** |
| 12 | 邊緣構件水平鋼筋 | `"BE_HOR_BAR"` | Object | — | **Required** |
| 13 | 邊緣構件長度 | `"BE_LENGTH"` | Number | — | **Required** |
| 14 | 樓層 Key 列表 | `"vSTORY_KEY"` | Integer | — | **Required** |

> ⚠️ **官方標記不一致（2026-10-04 確認）。** 官方表將豎向、水平、端部、邊緣構件鋼筋的規格鍵寫作 `"NUM"`（String），但官方 JSON Schema 和範例使用 `"NAME"`。上表遵循 Schema 和範例。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `VER_BAR` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的請求範例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.VER_BAR` 使用 `{"NAME":"D13","DIST":0.35}`（object）。
> - `HOR_BAR` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的請求範例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.HOR_BAR` 使用 `{"NAME":"D10","DIST":0.28}`（object）。
> - `END_BAR` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的請求範例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.END_BAR` 使用 `{"NAME":"D13","DIST":0.1}`（object）。
> - `BE_HOR_BAR` 類型（文檔 `Object`，官方表 `Array [Object]`）— 官方文章 49514033006745 的請求範例「Modify Wall Rebar Data」中，`Assign.1.ITEMS.BE_HOR_BAR` 使用 `{"NAME":"","DIST":0.2}`（object）。

### Request / Response JSON

**POST 請求本文**（官方範例）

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

### Python 範例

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

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Section No. | `"KEY"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:59359110968345 -->
**OM 原文附加字段 — Modify Wall Rebar Data ([59359110968345](https://support.midasuser.com/hc/en-us/articles/59359110968345))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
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

## 13. `/db/REBR` — Modify Brace Rebar Data（修改支撐鋼筋資料）<a id="db-rebr"></a>

> **功能：** 按斷面編號修改混凝土支撐（Brace）的鋼筋資料。結構與柱（REBC）相似，但沒有 `USE_CORNER`/`HOOK_TYPE`，由主筋（`MAIN_BAR`）、端部/中部抗剪鋼筋、保護層（`DO`）、箍筋類型（`HOOP_TYPE`）構成。

### Input URI

```
{base url}/db/REBR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

> 規格 enum（`D4`~`D57`）從略。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是斷面編號字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 1 | [一般] 混凝土支撐鋼筋項。約束： · 項數：至少 1 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | [一般] 創建子斷面 | `"CREATE_SUB_SECTION"` | Boolean | `false` | Optional |
| (2) | [一般] 主筋 | `"MAIN_BAR"` | Object | — | **Required** |
| (2)a | [一般] 主筋規格 · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| (2)b | [一般] 根數 | `"NUM"` | Integer | — | **Required** |
| (2)c | [一般] 排數 | `"ROW"` | Integer | — | **Required** |
| (3) | [一般] 端部抗剪鋼筋 | `"SHEAR_BAR_END"` | Object | — | **Required** |
| (4) | [一般] 中部抗剪鋼筋 | `"SHEAR_BAR_CEN"` | Object | — | **Required** |
| (5) | [一般] 混凝土面到鋼筋中心 (do) | `"DO"` | Number | — | **Required** |
| (6) | [一般] 箍筋類型 · Ties: "Ties" · Spirals: "Spirals" | `"HOOP_TYPE"` | String | `"Ties"` | Optional |

**`SHEAR_BAR_END` / `SHEAR_BAR_CEN` 物件（通用結構）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| a | [一般] 端部箍筋規格 / 中部箍筋規格 · D4: "D4" · D5: "D5" · D6: "D6" · D7: "D7" · D8: "D8" · D10: "D10" · D13: "D13" · D16: "D16" · D19: "D19" · D22: "D22" · D25: "D25" · D29: "D29" · D32: "D32" · D35: "D35" · D38: "D38" · D41: "D41" · D43: "D43" · D51: "D51" · D57: "D57" | `"NAME"` | String | — | **Required** |
| b | [一般] 端部(I & J) y / 中部(M) y | `"LEG_Y"` | Integer | — | **Required** |
| c | [一般] 端部(I & J) z / 中部(M) z | `"LEG_Z"` | Integer | — | **Required** |
| d | [一般] 鋼筋間距 端部(I & J) @ / 鋼筋間距 中部(M) @ | `"DIST"` | Number | — | **Required** |

**`CREATE_SUB_SECTION == true` 時 — `ELEMS`（KEYS / TO / STRUCTURE_GROUP_NAME 中選 1 個）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| (1) | ["CREATE_SUB_SECTION" 為 true 時] 子斷面 ID 只讀 | `"ID"` | Integer | — | Optional |
| a | [oneOf 以下鍵中恰好選擇一個："KEYS"、"TO" 或 "STRUCTURE_GROUP_NAME"。] 逐個指定 ID | `"KEYS"` | Array[Integer] | — | Optional |
| b | [oneOf 以下鍵中恰好選擇一個："KEYS"、"TO" 或 "STRUCTURE_GROUP_NAME"。] 指定 ID 範圍 | `"TO"` | String | — | Optional |
| c | [oneOf 以下鍵中恰好選擇一個："KEYS"、"TO" 或 "STRUCTURE_GROUP_NAME"。] 結構群組名稱 | `"STRUCTURE_GROUP_NAME"` | String | — | Optional |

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

### Python 範例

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

## 14. `/db/ULCT` — Underground Load Combination Type（地下載重組合類型）<a id="db-ulct"></a>

> **功能：** 按構件指定是否應用地下載重組合（Underground Loads）。
>
> 2026-12-07 官方原文的 Input URI 更正為 `db/ULCT`，與本節的地址一致（article id `49513792356505`）。此前正文在 en-us·ko·ja 中都是 `db/LTSR`（正是緊鄰上一行 [Limiting Slenderness Ratio ↗](https://support.midasuser.com/hc/en-us/articles/49513681377689) 文章的地址），本倉庫依據官方目錄（Design 第 8 行）和字段寫作 `/db/ULCT`。設計規範命名空間中的同類功能（`DESIGN/STEEL/KDS-41-30-2022/ULCT`、`DESIGN/RC/KDS-41-20-2022/ULCT`）是另外的文章。

### Input URI

```
{base url}/db/ULCT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 分配構件 · 地下載重用 : true · 非地下載重用 : false | `"bUNDERLOADTYPE"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT 請求本文**（鍵為構件編號）

```json
{"Assign": {"2": {"bUNDERLOADTYPE": true}, "397": {"bUNDERLOADTYPE": false}}}
```

### Python 範例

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

以下腳本展示了依次構建設計輸入 DB 的典型流程：**設置 RC 設計規範 (DCON) → 設置鋼結構設計規範 (DSTL) → 設計構件分配 (MEMB) → 設置無支撐長度 (LENG) → 分配柱鋼筋 (REBC)**，然後重新查詢 (GET) 一個項目進行驗證。最後還包含一個簡單的 CRUD 輔助函數。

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
