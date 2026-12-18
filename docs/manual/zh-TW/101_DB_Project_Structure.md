# 101. DB – Project / View / Structure Endpoints（項目 / 視圖 / 結構端點）

> **非官方參考譯文**，原文為 [101_DB_Project_Structure.md](../101_DB_Project_Structure.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)  
> **官方最後編輯：** 2025.11.04 · **本檔案同步：** 2026-06-29  
> **適用產品：** MIDAS Civil NX · MIDAS Gen NX

---

## 概述<a id="overview"></a>

本節端點用于處理項目基本資訊、單位制、結構類型、組、視圖顏色、跨徑·樓層（Story）資料。

**通用規則：**
- **請求本文：** 以 `"Assign"` 鍵開頭，結構為編號鍵(ID) → 資料
- 單位(`/db/UNIT`)·結構類型(`/db/STYP`)等新建檔案必需的資料**僅支持 `GET` / `PUT`**
- 其他一般資料均支持 `POST / GET / PUT / DELETE`

| No. | Endpoint | 功能 | 方法 |
|-----|----------|------|--------|
| 1 | [`/db/PJCF`](#db-pjcf) | 項目資訊 | POST, GET, PUT, DELETE |
| 2 | [`/db/UNIT`](#db-unit) | 單位制 | **GET, PUT** |
| 3 | [`/db/STYP`](#db-styp) | 結構類型 | **GET, PUT** |
| 4 | [`/db/STYP-M1`](#db-styp-m1) | 結構類型 (Hyper-S) | **GET, PUT, DELETE** |
| 5 | [`/db/GRUP`](#db-grup) | 結構群組 | POST, GET, PUT |
| 6 | [`/db/BNGR`](#db-bngr) | 邊界群組 | POST, GET, PUT |
| 7 | [`/db/LDGR`](#db-ldgr) | 載重群組 | POST, GET, PUT, DELETE |
| 8 | [`/db/TDGR`](#db-tdgr) | 鋼束組 | POST, GET, PUT, DELETE |
| 9 | [`/db/NPLN`](#db-npln) | 命名平面 | POST, GET, PUT, DELETE |
| 10 | [`/db/CO_M`](#db-co_m) | 材料顏色 | **GET, PUT** |
| 11 | [`/db/CO_S`](#db-co_s) | 斷面顏色 | **GET, PUT** |
| 12 | [`/db/CO_T`](#db-co_t) | 厚度顏色 | **GET, PUT** |
| 13 | [`/db/CO_F`](#db-co_f) | 樓板載重顏色 | **GET, PUT** |
| 14 | [`/db/SPAN`](#db-span) | 跨徑資訊 | POST, GET, PUT, DELETE |
| 15 | [`/db/STOR`](#db-stor) | 樓層資料 | POST, GET, PUT, DELETE |

---

## 通用輔助函數 (Python)<a id="python-helpers"></a>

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

## 1. `/db/PJCF` — Project Information（項目資訊）<a id="db-pjcf"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/PJCF` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Project Information ↗](https://support.midasuser.com/hc/en-us/articles/35801869341337) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 項目名稱 | `"PROJECT"` | String | - | Optional |
| 2 | 修訂資訊 | `"REVISION"` | String | - | Optional |
| 3 | 使用者名 | `"USER"` | String | - | Optional |
| 4 | E-mail | `"EMAIL"` | String | - | Optional |
| 5 | 地址 | `"ADDRESS"` | String | - | Optional |
| 6 | 電話號碼 | `"TEL"` | String | - | Optional |
| 7 | 傳真號碼 | `"FAX"` | String | - | Optional |
| 8 | 客戶資訊 | `"CLIENT"` | String | - | Optional |
| 9 | 標題 | `"TITLE"` | String | - | Optional |
| 10 | 審核人姓名 1 | `"ENGINEER"` | String | - | Optional |
| 11 | 審核日期 1 | `"EDATE"` | String | - | Optional |
| 12 | 審核人姓名 2 | `"CHECK1"` | String | - | Optional |
| 13 | 審核日期 2 | `"CDATE1"` | String | - | Optional |
| 14 | 審核人姓名 3 | `"CHECK2"` | String | - | Optional |
| 15 | 審核日期 3 | `"CDATE2"` | String | - | Optional |
| 16 | 審核人姓名 4 | `"CHECK3"` | String | - | Optional |
| 17 | 審核日期 4 | `"CDATE3"` | String | - | Optional |
| 18 | 審核人姓名 5 | `"APPROVE"` | String | - | Optional |
| 19 | 審核日期 5 | `"ADATE"` | String | - | Optional |
| 20 | 備註 | `"COMMENT"` | String | - | Optional |

> ✅ **2026-09-06 確認已解決：** 原文 Specifications 表第 18 項 Key 曾為 `"APROVE"`（只有 1 個 P）的筆誤，在 2026-09-01 原文更新中已更正為 `"APPROVE"`（2 個 P）（文章 id `35801869341337`，重新確認時 `APPROVE` 出現 3 次、`APROVE` 0 次）。我們的文檔一開始就是正確寫法，因此表格沒有修改。

### Python 範例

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

## 2. `/db/UNIT` — Unit System（單位制）<a id="db-unit"></a>

> ⚠️ **新建檔案的必需資料：** 僅 `GET` / `PUT` 可用。

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/UNIT` |
| **Methods** | `GET`, `PUT` |
| **官方文檔** | [Unit System ↗](https://support.midasuser.com/hc/en-us/articles/35802155483801) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 力（質量） · N (kg): "N" · kN (ton): "KN" · kgf (kg): "KGF" · tonf (ton): "TONF" · lbf (lb): "LBF" · kips (kips/g): "KIPS" | `"FORCE"` | String | - | Optional |
| 2 | 長度 · m: "M" · cm: "CM" · mm: "MM" · ft: "FT" · in: "IN" | `"DIST"` | String | - | Optional |
| 3 | 熱量 · cal: "CAL" · kcal: "KCAL" · J: "J" · kJ: "KJ" · Btu: "BTU" | `"HEAT"` | String | - | Optional |
| 4 | 溫度單位 · 攝氏: "C" · 華氏: "F" | `"TEMPER"` | String | - | Optional |

#### Force 單位詳情

| 值 | 力單位 | 質量單位 |
|----|---------|----------|
| `"N"` | N | kg |
| `"KN"` | kN | ton |
| `"KGF"` | kgf | kg |
| `"TONF"` | tonf | ton |
| `"LBF"` | lbf | lb |
| `"KIPS"` | kips | kips/g |

#### Length 單位詳情

| 值 | 長度單位 |
|----|----------|
| `"M"` | m |
| `"CM"` | cm |
| `"MM"` | mm |
| `"FT"` | ft |
| `"IN"` | in |

### Python 範例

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

## 3. `/db/STYP` — Structure Type（結構類型）<a id="db-styp"></a>

> ⚠️ **新建檔案的必需資料：** 僅 `GET` / `PUT` 可用。

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/STYP` |
| **Methods** | `GET`, `PUT` |
| **官方文檔** | [Structure Type ↗](https://support.midasuser.com/hc/en-us/articles/35802404495257) |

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

**基本 3-D 結構（不轉換自重）**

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

**3-D 結構（自重 → 質量轉換，考慮轉動剛體）**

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 結構類型 · 3-D: 0 · X-Z Plane: 1 · Y-Z Plane: 2 · X-Y Plane: 3 · Constraint RZ: 4 | `"STYP"` | Integer | System | Optional |
| 2 | 質量類型 · 集中質量: 1 · 一致質量: 2 | `"MASS"` | Integer | - | Optional |
| 3 | 考慮非對角質量 | `"bMASSOFFSET"` | Boolean | `false` | Optional |
| 4 | 將自重轉換為質量 | `"bSELFWEIGHT"` | Boolean | `false` | Optional |
| 5 | [當 Convert Self-weight into Masses 即 "bSELFWEIGHT" 為 True 時] 結構質量類型 · 轉換為 X, Y, Z: 1 · 轉換為 X, Y: 2 · 轉換為 Z: 3 | `"SMASS"` | Integer | `1` | Optional |
| 6 | 重力加速度 | `"GRAV"` | Number | System | Optional |
| 7 | 初始溫度 | `"TEMP"` | Number | 0 | Optional |
| 8 | 對齊梁斷面頂部 | `"bALIGNBEAM"` | Boolean | `false` | Optional |
| 9 | 對齊樓板（板）頂部 | `"bALIGNSLAB"` | Boolean | `false` | Optional |
| 10 | 考慮轉動剛體 | `"bROTRIGID"` | Boolean | `false` | Optional |

> ⚠️ **2026-08-25 複核更正：** `bMASSOFFSET`/`bSELFWEIGHT`/`bALIGNBEAM`/`bALIGNSLAB`/`bROTRIGID` 的預設值此前為 `-`（未註明），但原文 Specifications 表（文章 id `35802404495257`）中均明確為 `false`，故已更正。`SMASS` 也明確了預設值 `1`，一併反映。

#### Structure Type（`STYP`）詳情

| 值 | 結構類型 |
|----|----------|
| `0` | 3-D（預設） |
| `1` | X-Z Plane |
| `2` | Y-Z Plane |
| `3` | X-Y Plane |
| `4` | Constraint RZ |

### Python 範例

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

## 4. `/db/STYP-M1` — Structure Type (Hyper-S)（結構類型 (Hyper-S)）<a id="db-styp-m1"></a>

> ⚠️ **僅限 Hyper-S(MEC) 求解器。** 該端點與經典的 `/db/STYP` 是各自獨立的文章和 Schema。**Active Methods:** `GET`, `PUT`, `DELETE`（不支援 POST）。原文沒有說明為何不支援 POST，也沒有說明 DELETE 的實際行為（例如是重置為預設值，還是變為完全空白狀態），因此無法確認 — 考慮到它與經典的 `/db/UNIT`·`/db/STYP` 一樣是新建檔案必然存在的資料，這一組合令人費解，建議實際使用前先用 GET 確認回應。

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/STYP-M1` |
| **Methods** | `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Structure Type (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56375311138201) |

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

> ⚠️ 原文 JSON Schema 將 `STYPE` enum 定義為 `["_3D", "XZ", "YZ", "XY", "RZ"]`（帶前導下劃線），但同一文章的 Request Examples 和 Specifications 表一律寫作 `"3D"`（無下劃線）。依據本倉庫原則（範例優先于表），下方範例·表中使用 `"3D"`。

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結構類型 · 3-D: `3D` / X-Z Plane: `XZ` / Y-Z Plane: `YZ` / X-Y Plane: `XY` / Constraint RZ: `RZ` | `"STYPE"` | String (enum) | `"3D"` | Optional |
| 2 | 質量控制參數 | `"MASS_CONTROL"` | Object | – | Required |
| 2-(1) | └ 質量類型 · 集中質量: LUMPED · 一致質量: CONSISTENT | `"MASS_TYPE"` | String (enum) | – | **Required** |
| 2-(2) | └ [當 MASS_TYPE = "LUMPED" 時] 質量位置 · 按斷面形心考慮質量: CENTROID · 按偏移位置考慮質量: OFFSET | `"MASS_POS"` | String (enum) | – | **Required** |
| 2-(3) | └ 將自重轉換為質量 | `"SELFWEIGHT"` | Boolean | – | Required |
| 2-(4) | └ [當 SELFWEIGHT = true 時] 轉換為 X, Y, Z / 轉換為 X, Y / 轉換為 Z · X, Y, Z: XYZ · X, Y: XY · Z: Z 當 MASS_TYPE = "CONSISTENT" 時，僅 XZY | `"MASS_AXIS"` | String (enum) | – | **Required** |
| 3 | 重力加速度 | `"GRAV"` | Number | System | Optional |
| 4 | 初始溫度 | `"TEMP"` | Number | `0` | Optional |
| 5 | 顯示時將梁斷面頂部與中心線對齊 (X-Y Plane) | `"ALIGNBEAM"` | Boolean | `false` | Optional |
| 6 | 顯示時將樓板（板）斷面頂部與中心線對齊 (X-Y Plane) | `"ALIGNSLAB"` | Boolean | `false` | Optional |

### Python 範例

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

## 5. `/db/GRUP` — Structure Group（結構群組）<a id="db-grup"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/GRUP` |
| **Methods** | `POST`, `GET`, `PUT` |
| **官方文檔** | [Structure Group ↗](https://support.midasuser.com/hc/en-us/articles/35802441712921) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 結構群組名稱 | `"NAME"` | String | - | **Required** |
| 2 | 平面類型 | `"P_TYPE"` | Integer | 0 | Optional |
| 3 | 節點列表 | `"N_LIST"` | Array [Integer] | - | Optional |
| 4 | 單元列表 | `"E_LIST"` | Array [Integer] | - | Optional |

### Python 範例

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

## 6. `/db/BNGR` — Boundary Group（邊界群組）<a id="db-bngr"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/BNGR` |
| **Methods** | `POST`, `GET`, `PUT` |
| **官方文檔** | [Boundary Group ↗](https://support.midasuser.com/hc/en-us/articles/35804937452313) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 邊界群組名稱 | `"NAME"` | String | - | **Required** |
| 2 | 組合斷面中 CR/SH 的自動生成邊界群組 ¹⁾ · Creep Boundary Group: 0 · Shrinkage Boundary Group: 1 | `"AUTOTYPE"` | Integer | Auto | Optional |

> ¹⁾ 組合斷面（Composite Section）的潛變（Creep）/乾縮（Shrinkage）自動邊界群組

### Python 範例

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

## 7. `/db/LDGR` — Load Group（載重群組）<a id="db-ldgr"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/LDGR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Load Group ↗](https://support.midasuser.com/hc/en-us/articles/35804975346841) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 載重群組名稱 | `"NAME"` | String | - | **Required** |

### Python 範例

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

## 8. `/db/TDGR` — Tendon Group（鋼束組）<a id="db-tdgr"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/TDGR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Tendon Group ↗](https://support.midasuser.com/hc/en-us/articles/35805198736793) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 鋼束組名稱 | `"NAME"` | String | - | **Required** |

### Python 範例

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

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/NPLN` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Named Plane ↗](https://support.midasuser.com/hc/en-us/articles/35805287066649) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 平面名稱 | `"NAME"` | String | - | **Required** |
| 2 | 平面類型 · `1`=3 點 / `2`=X-Y 平面 / `3`=X-Z 平面 / `4`=Y-Z 平面 | `"TYPE"` | Integer | - | **Required** |
| 3 | 容差 | `"TOL"` | Number | `0` | Optional |
| 4 | [當 Plane Type 即 "TYPE" 為 1 時] 點資料 | `"POINT"[].ITEM"` | Array [Number] | - | Required (TYPE=1) |
| 5 | [當 Plane Type 即 "TYPE" 為 2 至 4 時] 座標 | `"COORD"` | Number | `0` | Optional |

> ⚠️ **2026-08-25 複核更正：** `TOL` 預設值 `-`→`0`；`COORD` 在原文 Specifications 表中並非 Required，而是明確為 **Optional（預設值 0）**，故已更正（文章 id `35805287066649`）。由于它在 TYPE=1 時不會被使用，實務上看起來像「條件必填」，但原文寫法為 Optional。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `POINT` 類型（本文 `Array [Number]`，官方表 `Object`）— 官方文章 35805287066649 的請求範例「Named Plane」中 `NPLN.1.POINT` 使用 `[{"ITEM":[0,235,0]},{"ITEM":[0,9710,0]},{"ITEM":[15250,9710,0]}]`（array）。

#### Plane Type 詳情

| 值 | 類型 | 所需資料 |
|----|------|------------|
| `1` | 3 Points | `POINT`（3 個點的座標） |
| `2` | X-Y Plane | `COORD`（Z 位置） |
| `3` | X-Z Plane | `COORD`（Y 位置） |
| `4` | Y-Z Plane | `COORD`（X 位置） |

### Python 範例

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

## 10. `/db/CO_M` — Material Color（材料顏色）<a id="db-co_m"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_M` |
| **Methods** | `GET`, `PUT` |
| **官方文檔** | [Material Color ↗](https://support.midasuser.com/hc/en-us/articles/35805703171353) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 線框紅色 | `"W_R"` | Integer | - | Optional |
| 2 | 線框綠色 | `"W_G"` | Integer | - | Optional |
| 3 | 線框藍色 | `"W_B"` | Integer | - | Optional |
| 4 | 消隱填充紅色 | `"HF_R"` | Integer | - | Optional |
| 5 | 消隱填充綠色 | `"HF_G"` | Integer | - | Optional |
| 6 | 消隱填充藍色 | `"HF_B"` | Integer | - | Optional |
| 7 | 消隱邊緣紅色 | `"HE_R"` | Integer | - | Optional |
| 8 | 消隱邊緣綠色 | `"HE_G"` | Integer | - | Optional |
| 9 | 消隱邊緣藍色 | `"HE_B"` | Integer | - | Optional |
| 10 | 不透明度選項 | `"bBLEMD"` | Boolean | - | Optional |
| 11 | 不透明度值 · 當 Opacity Option 即 "bBLEMD" 為 True 時 | `"FACT"` | Number | - | Optional |

### Python 範例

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

## 11. `/db/CO_S` — Section Color（斷面顏色）<a id="db-co_s"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_S` |
| **Methods** | `GET`, `PUT` |
| **官方文檔** | [Section Color ↗](https://support.midasuser.com/hc/en-us/articles/35805763514393) |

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

與 CO_M 字段結構相同（鍵名相同）。按 Section ID 指定顏色。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1–9 | 線框 / 消隱填充 / 消隱邊緣 RGB (0–255) | `"W_R"` ~ `"HE_B"` | Integer | - | Optional |
| 10 | 不透明度選項 | `"bBLEMD"` | Boolean | - | Optional |
| 11 | 不透明度值 · 當 Opacity Option 即 "bBLEMD" 為 True 時 | `"FACT"` | Number | - | Optional |

### Python 範例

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

## 12. `/db/CO_T` — Thickness Color（厚度顏色）<a id="db-co_t"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_T` |
| **Methods** | `GET`, `PUT` |
| **官方文檔** | [Thickness Color ↗](https://support.midasuser.com/hc/en-us/articles/35805833925785) |

### JSON Schema

與 CO_M、CO_S 字段結構相同。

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1–9 | 線框 / 消隱填充 / 消隱邊緣 RGB (0–255) | `"W_R"` ~ `"HE_B"` | Integer | - | Optional |
| 10 | 不透明度選項 | `"bBLEMD"` | Boolean | - | Optional |
| 11 | 不透明度值 · 當 Opacity Option 即 "bBLEMD" 為 True 時 | `"FACT"` | Number | - | Optional |

### Python 範例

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

## 13. `/db/CO_F` — Floor Load Color（樓板載重顏色）<a id="db-co_f"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/CO_F` |
| **Methods** | `GET`, `PUT` |
| **官方文檔** | [Floor Load Color ↗](https://support.midasuser.com/hc/en-us/articles/35805846236441) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 樓板載重類型名稱 | `"NAME"` | String | - | **Required** |
| 2 | 線框紅色 (0–255) | `"WF_R"` | Integer | - | Optional |
| 3 | 線框綠色 (0–255) | `"WF_G"` | Integer | - | Optional |
| 4 | 線框藍色 (0–255) | `"WF_B"` | Integer | - | Optional |
| 5 | 消隱填充紅色 | `"HF_R"` | Integer | - | Optional |
| 6 | 消隱填充綠色 | `"HF_G"` | Integer | - | Optional |
| 7 | 消隱填充藍色 | `"HF_B"` | Integer | - | Optional |
| 8 | 消隱邊緣紅色 | `"HE_R"` | Integer | - | Optional |
| 9 | 消隱邊緣綠色 | `"HE_G"` | Integer | - | Optional |
| 10 | 消隱邊緣藍色 | `"HE_B"` | Integer | - | Optional |
| 11 | 混合選項 | `"OPT_BLEND"` | Boolean | - | Optional |
| 12 | 混合係數 · 當 Blending Option 即 "OPT_BLEND" 為 True 時 | `"BLEND_FACTOR"` | Number | - | Optional |

### Python 範例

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
**OM 原文補充字段 — Floor Load Color ([35805846236441](https://support.midasuser.com/hc/en-us/articles/35805846236441))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 2 | Wire Frame Red | `"W_R"` | Integer | - | Optional |
| 3 | Wire Frame Green | `"W_G"` | Integer | - | Optional |
| 4 | Wire Frame Blue | `"W_B"` | Integer | - | Optional |

<!-- /om-fields -->


---

## 14. `/db/SPAN` — Span Information（跨徑資訊）<a id="db-span"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `SPAN_LIST` 類型（本文 `Array [Number]`，官方表 `Number`）— 官方文章 35805957502233 的請求範例「Span Information」中 `Assign.1.SPAN_LIST` 使用 `[2.5,5,32.5]`（array）。
> - `SPAN_BASE_ITEMS` 類型（本文 `Integer`，官方表 `Object`）— 官方範例中的 SPAN_BASE_ITEMS 是陣列，該行說明的是陣列元素的整數 ELEM_KEY。無法套用上層的 Object 寫法。
> - `SPAN_BASE_ITEMS` 類型（本文 `Integer`，官方表 `Object`）— 官方範例中的 SPAN_BASE_ITEMS 是陣列，該行說明的是陣列元素的整數 SUPPORT。無法套用上層的 Object 寫法。

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/SPAN` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Span Information ↗](https://support.midasuser.com/hc/en-us/articles/35805957502233) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 跨徑名稱 | `"NAME"` | String | - | **Required** |
| 2 | 精確跨徑選項 | `"bEXACTSPAN"` | Boolean | - | **Required** |
| 3 | 多主梁的內側方向 · (-) 局部 y: 0 · (+) 局部 y: 1 · 兩側: 2 · 無: 3 | `"DIRECTION"` | Integer | - | **Required** |
| 4 | 分配單元 · 按選擇: 0 · 按編號: 1 | `"SECTTYPE"` | Integer | - | **Required** |
| 5 | [當 Exact Span Option 即 "bEXACTSPAN" 為 True 時] 按單元長度劃分跨徑 | `"SPAN_LIST"` | Array [Number] | - | **Required** |
| 6 | [當 Exact Span Option 即 "bEXACTSPAN" 為 True 時] 單元號 | `"SPAN_BASE_ITEMS"[].ELEM_KEY"` | Integer | - | Required (bEXACTSPAN=true) |
| 7 | 跨徑基准項 · 支承類型 · `0`=無 / `1`=起點 / `2`=終點 | `"SPAN_BASE_ITEMS"[].SUPPORT"` | Integer | - | Required (bEXACTSPAN=true) |

### Python 範例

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

## 15. `/db/STOR` — Story Data（樓層資料）<a id="db-stor"></a>

### 基本資訊

| 項目 | 值 |
|------|----|
| **Input URI** | `{base url}/db/STOR` |
| **Methods** | `POST`, `GET`, `PUT`, `DELETE` |
| **官方文檔** | [Story Data ↗](https://support.midasuser.com/hc/en-us/articles/49513466793113) |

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

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 樓層名稱 | `"STORY_NAME"` | String | - | **Required** |
| 2 | 樓層高度（標高） | `"STORY_LEVEL"` | Number | - | **Required** |
| 3 | 在水平載重分配中，某一樓層標高處的樓板是否假定為剛性隔板。 | `"bFLOOR_DIAPHRAGM"` | Boolean | false | **Required** |
| 4 | 承受 GCS Y 方向風力載重時，建築物在 X 軸方向的有效寬度 | `"WIND_FLOOR_WIDTH_X"` | Number | - | **Required** |
| 5 | 承受 GCS X 方向風力載重時，建築物在 Y 軸方向的有效寬度 | `"WIND_FLOOR_WIDTH_Y"` | Number | - | **Required** |
| 6 | 風力載重作用位置在 GCS X 方向上的座標 | `"WIND_CENTER_X"` | Number | - | **Required** |
| 7 | 風力載重作用位置在 GCS Y 方向上的座標 | `"WIND_CENTER_Y"` | Number | - | **Required** |
| 8 | GCS Y 方向風力載重作用下各樓層 X 方向的偏心距 | `"WIND_ECCENT_X"` | Number | - | **Required** |
| 9 | GCS X 方向風力載重作用下各樓層 Y 方向的偏心距 | `"WIND_ECCENT_Y"` | Number | - | **Required** |
| 10 | GCS Y 方向地震載重作用下各樓層 X 方向的偶然偏心距 | `"SEIS_ACC_ECCENT_X"` | Number | - | **Required** |
| 11 | GCS X 方向地震載重作用下各樓層 Y 方向的偶然偏心距 | `"SEIS_ACC_ECCENT_Y"` | Number | - | **Required** |
| 12 | GCS Y 方向地震載重作用下各樓層 X 方向的固有偏心距 | `"SEIS_INHERENT_ECCENT_X"` | Number | - | **Required** |
| 13 | GCS X 方向地震載重作用下各樓層 Y 方向的固有偏心距 | `"SEIS_INHERENT_ECCENT_Y"` | Number | - | **Required** |
| 14 | X 方向地震扭轉放大係數 | `"SEIS_TORSIONAL_AMP_FACTOR_X"` | Number | - | **Required** |
| 15 | Y 方向地震扭轉放大係數 | `"SEIS_TORSIONAL_AMP_FACTOR_Y"` | Number | - | **Required** |

### Python 範例 — 自動生成多層建築的樓層資料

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

## 整個項目初始設置工作流<a id="project-setup-workflow"></a>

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

## 相關文檔<a id="related-docs"></a>

- [INDEX.md](.././INDEX.md) — 全部 Endpoint 目錄
- [001_DOC.md](.././001_DOC.md) — 文檔管理
- [102_DB_Node_Element.md](.././102_DB_Node_Element.md) — 節點·單元
- [MIDAS API Online Manual（官方）](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)
