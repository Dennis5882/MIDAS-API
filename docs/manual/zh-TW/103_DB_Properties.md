# 103. DB – Properties（屬性）

> **非官方參考譯文**，原文為 [103_DB_Properties.md](../103_DB_Properties.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **Source**: [MIDAS API Online Manual](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)  
> **同步日期**: 2026-07-12  
> **涵蓋的端點**: `/db/MATL`, `/db/MATL-M1`, `/db/IMFM`, `/db/IMFM-M1`, `/db/TDMF`, `/db/TDMT`, `/db/TDME`, `/db/EDMP`, `/db/TMAT`, `/db/EPMT`, `/db/EPMT-M1`, `/db/SECT`, `/db/THIK`, `/db/TSGR`, `/db/SECF`, `/db/RPSC`, `/db/STRPSSM`, `/db/PSSF`, `/db/VBEM`, `/db/VSEC`, `/db/EWSF`, `/db/IEHC`, `/db/IEHG`, `/db/IEHG-BEAM-M1`, `/db/IEHG-TRUSS-M1`, `/db/IEHG-GL-M1`, `/db/IEHG-PSS-M1`, `/db/FIMP`, `/db/FIBR`, `/db/GRDP`, `/db/ESSF`, `/db/MATD`, `/db/SECV`, `DESIGN/SECT`, `/db/CSGR`

---

## 目錄<a id="contents"></a>

| No. | Endpoint | 功能 | Methods |
|-----|----------|------|---------|
| 1 | [`/db/MATL`](#db-matl) | 材料特性 | POST, GET, PUT, DELETE |
| 2 | [`/db/MATL-M1`](#db-matl-m1) | 材料特性 (Hyper-S) | POST, GET, PUT, DELETE |
| 3 | [`/db/IMFM`](#db-imfm) | 纖維模型非彈性材料特性 | POST, GET, PUT, DELETE |
| 4 | [`/db/IMFM-M1`](#db-imfm-m1) | 自動生成用非彈性材料鏈接 (Hyper-S) | POST, GET, PUT, DELETE |
| 5 | [`/db/TDMF`](#db-tdmf) | 時間依存材料 – 使用者自訂 | POST, GET, PUT, DELETE |
| 6 | [`/db/TDMT`](#db-tdmt) | 時間依存材料 – 潛變/乾縮 | POST, GET, PUT, DELETE |
| 7 | [`/db/TDME`](#db-tdme) | 時間依存材料 – 抗壓強度 | POST, GET, PUT, DELETE |
| 8 | [`/db/EDMP`](#db-edmp) | 變更特性 | POST, GET, PUT, DELETE |
| 9 | [`/db/TMAT`](#db-tmat) | 時間依存材料鏈接 | POST, GET, PUT, DELETE |
| 10 | [`/db/EPMT`](#db-epmt) | 塑性材料 | POST, GET, PUT, DELETE |
| 11 | [`/db/EPMT-M1`](#db-epmt-m1) | 塑性材料 (Hyper-S) | POST, GET, PUT, DELETE |
| 12 | [`/db/SECT`](#db-sect) | 斷面特性 | POST, GET, PUT, DELETE |
| 13 | [`/db/THIK`](#db-thik) | 厚度 | POST, GET, PUT, DELETE |
| 14 | [`/db/TSGR`](#db-tsgr) | 變斷面組 | POST, GET, PUT, DELETE |
| 15 | [`/db/SECF`](#db-secf) | 斷面管理器 – 勁度 | POST, GET, PUT, DELETE |
| 16 | [`/db/RPSC`](#db-rpsc) | 斷面管理器 – 鋼筋 | POST, GET, PUT, DELETE |
| 17 | [`/db/STRPSSM`](#db-strpssm) | 斷面管理器 – 應力點 | POST, GET, PUT, DELETE |
| 18 | [`/db/PSSF`](#db-pssf) | 斷面管理器 – 板勁度比例係數 | POST, GET, PUT, DELETE |
| 19 | [`/db/VBEM`](#db-vbem) | 虛擬梁 | POST, GET, PUT, DELETE |
| 20 | [`/db/VSEC`](#db-vsec) | 虛擬斷面 | POST, GET, PUT, DELETE |
| 21 | [`/db/EWSF`](#db-ewsf) | 有效寬度比例係數 | POST, GET, PUT, DELETE |
| 22 | [`/db/IEHC`](#db-iehc) | 非彈性鉸控制資料 | POST, GET, PUT, DELETE |
| 23 | [`/db/IEHG`](#db-iehg) | 分配非彈性鉸特性 | POST, GET, PUT, DELETE |
| 24 | [`/db/IEHG-BEAM-M1`](#db-iehg-beam-m1) | 分配非彈性鉸 – 梁 (Hyper-S) | POST, GET, PUT, DELETE |
| 25 | [`/db/IEHG-TRUSS-M1`](#db-iehg-truss-m1) | 分配非彈性鉸 – 桁架 (Hyper-S) | POST, GET, PUT, DELETE |
| 26 | [`/db/IEHG-GL-M1`](#db-iehg-gl-m1) | 分配非彈性鉸 – 一般連接 (Hyper-S) | POST, GET, PUT, DELETE |
| 27 | [`/db/IEHG-PSS-M1`](#db-iehg-pss-m1) | 分配非彈性鉸 – 點彈性支承 (Hyper-S) | POST, GET, PUT, DELETE |
| 28 | [`/db/FIMP`](#db-fimp) | 非彈性材料特性 | POST, GET, PUT, DELETE |
| 29 | [`/db/FIBR`](#db-fibr) | 斷面纖維劃分 | POST, GET, PUT, DELETE |
| 30 | [`/db/GRDP`](#db-grdp) | 組阻尼 | POST, GET, PUT, DELETE |
| 31 | [`/db/ESSF`](#db-essf) | 單元勁度比例係數 | POST, GET, PUT, DELETE |
| 32 | [`/db/MATD`](#db-matd) | 修改混凝土材料 | GET, PUT |
| 33 | [`/db/SECV`](#db-secv) | 設計用虛擬斷面 | POST, GET, PUT, DELETE |
| 34 | [`DESIGN/SECT`](#design-sect) | 設計用斷面 | POST, GET, PUT, DELETE |
| 35 | [`/db/CSGR`](#db-csgr) | 蜂窩梁斷面組（Castellated） | GET, POST, PUT, DELETE |

---

## 通用設置<a id="common-settings"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY"

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. `/db/MATL`<a id="db-matl"></a>

> **Material Properties** — 定義材料特性。支持 DB（標准）、Isotropic（各向同性）、Orthotropic（正交各向異性）3 種類型。

- **URL**: `{base url}/db/MATL`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Material Properties ↗](https://support.midasuser.com/hc/en-us/articles/35807411331993)

### JSON Schema

```json
{
  "MATL": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "TYPE":       { "description": "Material Type",    "type": "string" },
      "NAME":       { "description": "Material Name",   "type": "string" },
      "HE_SPEC":    { "description": "Specific Heat",   "type": "number" },
      "HE_COND":    { "description": "Heat Conduction", "type": "number" },
      "PLMT":       { "description": "Plasticity Key",  "type": "integer" },
      "P_NAME":     { "description": "Plasticity Name", "type": "string" },
      "bMASS_DENS": { "description": "Use Mass Density","type": "boolean" },
      "DAMP_RAT":   { "description": "Damping Ratio",   "type": "number" },
      "PARAM":      { "description": "Material Data",   "type": "array" }
    }
  }
}
```

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 材料類型 • 混凝土: `"CONC"` • 鋼材: `"STEEL"` • SRC: `"SRC"` • 鋁: `"ALUMINUM"` • 使用者自訂: `"USER"` | `"TYPE"` | String | - | **Required** |
| 2 | 材料名稱 | `"NAME"` | String | - | **Required** |
| 3 | 比熱 | `"HE_SPEC"` | Number | 0 | Optional |
| 4 | 熱傳導率 | `"HE_COND"` | Number | 0 | Optional |
| 5 | 塑性材料編號 | `"PLMT"` | Integer | 0 | Optional |
| 6 | 塑性材料名稱 | `"P_NAME"` | String | Blank | Optional |
| 7 | 使用質量密度 | `"bMASS_DENS"` | Boolean | false | Optional |
| 8 | 阻尼比 | `"DAMP_RAT"` | Number | 0 | Optional |
| 9 | 材料參數 | `"PARAM"` | Object | - | **Required** |
| (1) | 材料類型 · 標准: 1 · 各向同性: 2 · 正交各向異性: 3 | `"P_TYPE"` | Integer | - | **Required** |

> ⚠️ 官方 Specifications 表將 `TYPE` 的 User Defined 值寫為 `"User"`，但同一文章的請求範例使用 `"USER"`。已采用範例。

#### PARAM — P_TYPE = 1 (Standard / DB)

| 子編號 | 說明 | Key | 值類型 | 預設值 | 必填 |
|---------|-------------|-----|------------|---------|----------|
| (2) | 標准名稱 | `"STANDARD"` | String | - | **Required** |
| (3) | 規範名稱 | `"CODE"` | String | Blank | Optional |
| (4) | DB 名稱 | `"DB"` | String | - | **Required** |
| (5) | [當材料類型 "P_TYPE" 為 1（Standard）時] 使用者自訂選項的彈性模量 · JTG3362-18(S) | `"bELAST"` | Boolean | false | Optional |

#### PARAM — P_TYPE = 2 (Isotropic / User)

| 子編號 | 說明 | Key | 值類型 | 預設值 | 必填 |
|---------|-------------|-----|------------|---------|----------|
| (2) | 彈性模量 | `"ELAST"` | Number | - | **Required** |
| (3) | [當材料類型 "P_TYPE" 為 2（Isotropic）時] 泊松比 | `"POISN"` | Number | - | **Required** |
| (4) | 熱膨脹係數 | `"THERMAL"` | Number | - | **Required** |
| (5) | [當材料類型 "P_TYPE" 為 2（Isotropic）時] 重度 | `"DEN"` | Number | - | **Required** |
| (6) | 質量密度 | `"MASS"` | Number | - | **Required** |

#### PARAM — P_TYPE = 3 (Orthotropic / User)

| 子編號 | 說明 | Key | 值類型 | 預設值 | 必填 |
|---------|-------------|-----|------------|---------|----------|
| (2) | [當材料類型 "P_TYPE" 為 3（Orthotropic）時] 彈性模量 | `"ELAST_M"` | Array[Number] | - | **Required** |
| (3) | [當材料類型 "P_TYPE" 為 3（Orthotropic）時] 泊松比 | `"POISN_M"` | Array[Number] | - | **Required** |
| (4) | [當材料類型 "P_TYPE" 為 3（Orthotropic）時] 熱膨脹係數 | `"THERMAL_M"` | Array[Number] | - | **Required** |
| (5) | [當材料類型 "P_TYPE" 為 3（Orthotropic）時] 剪切模量 | `"SHEAR_M"` | Array[Number] | - | **Required** |
| (6) | [當材料類型 "P_TYPE" 為 3（Orthotropic）時] 重度 | `"DEN"` | Number | - | **Required** |
| (7) | 質量密度 | `"MASS"` | Number | - | **Required** |

### Request Body 範例

#### Standard DB 材料（鋼材 + 混凝土）

```json
{
  "Assign": {
    "1": {
      "TYPE": "STEEL",
      "NAME": "DB_Steel",
      "HE_SPEC": 0, "HE_COND": 0,
      "PLMT": 0, "P_NAME": "",
      "bMASS_DENS": false,
      "DAMP_RAT": 0.02,
      "PARAM": [{ "P_TYPE": 1, "STANDARD": "EN05(S)", "CODE": "", "DB": "S450", "bELAST": false }]
    },
    "2": {
      "TYPE": "CONC",
      "NAME": "DB_Conc",
      "HE_SPEC": 0, "HE_COND": 0,
      "PLMT": 0, "P_NAME": "",
      "bMASS_DENS": false,
      "DAMP_RAT": 0.05,
      "PARAM": [{ "P_TYPE": 1, "STANDARD": "KS21(RC)", "CODE": "", "DB": "C24", "bELAST": false }]
    }
  }
}
```

#### Isotropic User 材料

```json
{
  "Assign": {
    "5": {
      "TYPE": "USER",
      "NAME": "User_Steel",
      "HE_SPEC": 0, "HE_COND": 0,
      "PLMT": 0, "P_NAME": "",
      "bMASS_DENS": true,
      "DAMP_RAT": 0,
      "PARAM": [{
        "P_TYPE": 2,
        "ELAST": 205000000,
        "POISN": 0.3,
        "THERMAL": 6.667e-06,
        "DEN": 76.98,
        "MASS": 7.85
      }]
    }
  }
}
```

### Python 範例

```python
# --- GET: 전체 재료 조회 ---
result = midas_api("GET", "/db/MATL")
materials = result.get("MATL", {})
print(f"정의된 재료 수: {len(materials)}")
for mid, m in materials.items():
    print(f"  {mid}: {m['NAME']} ({m['TYPE']})")

# --- POST: DB 재료 생성 (KS 콘크리트 + 강재) ---
matl_data = {
    "Assign": {
        "1": {
            "TYPE": "CONC", "NAME": "C24",
            "bMASS_DENS": False, "DAMP_RAT": 0.05,
            "HE_SPEC": 0, "HE_COND": 0, "PLMT": 0, "P_NAME": "",
            "PARAM": [{"P_TYPE": 1, "STANDARD": "KS21(RC)", "CODE": "", "DB": "C24", "bELAST": False}]
        },
        "2": {
            "TYPE": "STEEL", "NAME": "SS400",
            "bMASS_DENS": False, "DAMP_RAT": 0.02,
            "HE_SPEC": 0, "HE_COND": 0, "PLMT": 0, "P_NAME": "",
            "PARAM": [{"P_TYPE": 1, "STANDARD": "KS21(S)", "CODE": "", "DB": "SS400", "bELAST": False}]
        }
    }
}
midas_api("POST", "/db/MATL", matl_data)

# --- DELETE ---
midas_api("DELETE", "/db/MATL", {"Assign": {"3": None}})
```

---

## 2. `/db/MATL-M1`<a id="db-matl-m1"></a>

> **Material Properties (Hyper-S)** — Hyper-S 求解器專用的材料特性定義。  
> ¹⁾ 使用相同的 `/db/MATL` 端點，但額外支持 Hyper-S 專用參數。

- **URL**: `{base url}/db/MATL-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Material Properties (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56396523438873)

> **Note**: 這是 Hyper-S 求解器專用端點。基本材料結構與 `/db/MATL` 相同，並額外支持 Hyper-S 專用的超彈性（Hyperelastic）材料模型。

```python
# Hyper-S 재료 조회
result = midas_api("GET", "/db/MATL-M1")
```

<!-- om-fields:56396523438873 -->
**OM 原文補充字段 — Material Properties ([56396523438873](https://support.midasuser.com/hc/en-us/articles/56396523438873))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Name | `"MATL_NAME"` | string | - | **Required** |
| 2 | Type of Design · Steel: STEEL · Concrete: CONC · SRC: SRC · User: USER | `"MATL_TYPE"` | string (enum) | - | **Required** |
| 3 | PARAM When MATL_TYPE is "SRC", enter both Concrete and Steel inputs. | `"PARAM"` | array [object] | - | **Required** |
| (1) | Isotropic / Orthotropic · Standard: 0 · Isotropic User Defined: 1 · Orthotropic User Defined: 2 When MATL_TYPE is "SRC", "2" is not available. | `"P_TYPE"` | integer (enum) | - | **Required** |
| (2) | [When P_TYPE = 0] Standard | `"STANDARD"` | string | - | **Required** |
| a | [When P_TYPE = 1] Modulus of Elasticity | `"bELAST"` | number | - | Optional |
| b | Poisson's Ratio | `"POISN"` | number | - | Optional |
| c | Thermal Coefficient | `"THERMAL"` | number | - | Optional |
| d | Weight Density | `"DEN"` | number | - | Optional |
| e | Use Mass Density | `"bMASS_DENS"` | boolean | false | Optional |
| f | [When bMASS_DENS = true] Mass Density | `"MASS"` | number | - | **Required** |
| a | [When P_TYPE = 2] Weight Density | `"DEN"` | number | - | Optional |
| b | Modulus of Elasticity | `"ELAST_M"` | array | - | Optional |
| c | Thermal Coefficient | `"THERMAL_M"` | array | - | Optional |
| d | Shear Modulus | `"SHEAR_M"` | array | - | Optional |
| e | Poisson's Ratio | `"POISN_M"` | array | - | Optional |
| f | Use Mass Density | `"bMASS_DENS"` | boolean | false | Optional |
| g | [When bMASS_DENS = true] Mass Density | `"MASS"` | number | - | **Required** |
| (7) | Plastic Material Name | `"PLASTIC_MATL_NAME"` | string | - | Optional |
| (8) | THERMAL_TRANS | `"THERMAL_TRANS"` | object | - | Optional |
| a | Specific Heat | `"HE_SPEC"` | number | 0 | Optional |
| b | Heat Conduction | `"HE_COND"` | number | 0 | Optional |
| 5 | Damping Ratio | `"DAMP_RAT"` | number | 0 | Optional |

<!-- /om-fields -->


---

## 3. `/db/IMFM`<a id="db-imfm"></a>

> **Inelastic Material Properties for Fiber Model** — 分配纖維模型（Fiber Model）非彈性材料特性。

- **URL**: `{base url}/db/IMFM`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Inelastic Material Properties for Fiber Model ↗](https://support.midasuser.com/hc/en-us/articles/35807475893401)

### JSON Schema

```json
{
  "IMFM": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "CONC_NAME":          { "description": "Fiber Model Property Name (Concrete)",         "type": "string" },
      "CONFINED_CONC_NAME": { "description": "Fiber Model Property Name (Confined Concrete)","type": "string" },
      "REBAR_NAME":         { "description": "Fiber Model Property Name (Rebar)",            "type": "string" },
      "STEEL_NAME":         { "description": "Fiber Model Property Name (Steel)",            "type": "string" }
    }
  }
}
```

### Specifications

#### 混凝土材料

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 混凝土非彈性材料 | `"CONC_NAME"` | String | Blank | Optional |
| 2 | 柱約束混凝土 | `"CONFINED_CONC_NAME"` | String | Blank | Optional |
| 3 | 鋼筋非彈性材料 | `"REBAR_NAME"` | String | Blank | Optional |

#### 鋼材材料

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 鋼材非彈性材料 | `"STEEL_NAME"` | String | Blank | Optional |

### Request Body

```json
{
  "Assign": {
    "1": {
      "CONC_NAME": "Concrete_KP",
      "CONFINED_CONC_NAME": "Confined_KP",
      "REBAR_NAME": "Rebar_Menegotto"
    },
    "2": {
      "STEEL_NAME": "Steel_Bilinear"
    }
  }
}
```

### Python 範例

```python
# 콘크리트 요소에 섬유 모델 재료 할당
imfm_data = {
    "Assign": {
        "3": {
            "CONC_NAME": "Conc_Kent&Park",
            "CONFINED_CONC_NAME": "Confined_Conc",
            "REBAR_NAME": "Rebar_MP"
        }
    }
}
midas_api("POST", "/db/IMFM", imfm_data)
```

---

## 4. `/db/IMFM-M1`<a id="db-imfm-m1"></a>

> **Inelastic Material Link for Auto Generation (Hyper-S)** — Hyper-S 專用的非彈性材料自動生成鏈接。

- **URL**: `{base url}/db/IMFM-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Inelastic Material Link for Auto Generation ↗](https://support.midasuser.com/hc/ko/articles/56375076523929)

```python
result = midas_api("GET", "/db/IMFM-M1")
```

<!-- om-fields:56375076523929 -->
**OM 原文補充字段 — Inelastic Material Link for Auto Generation ([56375076523929](https://support.midasuser.com/hc/en-us/articles/56375076523929))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Material Type - Concrete | `"CONCRETE"` | object | - | Optional |
| (1) | Inelastic Material Property - Unconfined Concrete | `"UN_CONC_NAME"` | string | - | **Required** |
| (2) | Inelastic Material Property - Confined Concrete | `"CONF_CONC_NAME"` | string | - | Optional |
| (3) | Inelastic Material Property - Rebar | `"REBAR_NAME"` | string | - | **Required** |
| 2 | Material Type - STEEL | `"STEEL"` | object | - | Optional |
| (1) | Inelastic Material Property - Steel | `"STEEL_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 5. `/db/TDMF`<a id="db-tdmf"></a>

> **Time Dependent Material – User Defined** — 定義潛變/乾縮/鬆弛的使用者自定義函數。

- **URL**: `{base url}/db/TDMF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Time Dependent Material Properties - User Defined ↗](https://support.midasuser.com/hc/en-us/articles/35807665049369)

### JSON Schema

```json
{
  "TDMF": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":       { "description": "Material Function Name", "type": "string" },
      "FTYPE":      { "description": "Material Func Type",    "type": "string" },
      "SCALE":      { "description": "Scale Factor",          "type": "number" },
      "CTYPE":      { "description": "Creep Type",            "type": "string" },
      "DESC":       { "description": "Description",           "type": "string" },
      "RELAXATION": { "description": "Relaxation Time",       "type": "integer" },
      "vDAY":       { "description": "Function Data",         "type": "array" }
    }
  }
}
```

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 材料函數名稱 | `"NAME"` | String | - | **Required** |
| 2 | 材料函數類型 • 潛變: `"CREEP"` • 乾縮應變: `"SHRINK"` • 鬆弛: `"RELAX"` | `"FTYPE"` | String | - | **Required** |
| 3 | 比例係數 | `"SCALE"` | Number | - | **Required** |
| 4 | 說明 | `"DESC"` | String | Blank | Optional |
| 5 | 函數資料 · 以物件形式輸入資料 | `"vDAY"` | Array[Object] | - | **Required** |
| (1) | 時間 | `"DAY"` | Number | - | **Required** |
| (2) | 值 | `"VALUE"` | Number | - | **Required** |
| 6 (Creep only) | 潛變類型 • 比潛變: `"SC"` • 潛變函數: `"CF"` • 潛變係數: `"CC"` | `"CTYPE"` | String | - | **Required** |
| 6 (Relax only) | 鬆弛時間 • 小時: 0 • 天: 1 | `"RELAXATION"` | Integer | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "CreepFunc_1",
      "FTYPE": "CREEP",
      "CTYPE": "CC",
      "SCALE": 1.0,
      "DESC": "사용자 정의 크리프 함수",
      "vDAY": [
        {"DAY": 28,  "VALUE": 0.5},
        {"DAY": 90,  "VALUE": 1.0},
        {"DAY": 365, "VALUE": 1.5},
        {"DAY": 3650,"VALUE": 2.0}
      ]
    }
  }
}
```

### Python 範例

```python
tdmf_data = {
    "Assign": {
        "1": {
            "NAME": "Shrinkage_User",
            "FTYPE": "SHRINK",
            "SCALE": 1.0,
            "DESC": "건조수축 함수",
            "vDAY": [
                {"DAY": 28,   "VALUE": 0.0001},
                {"DAY": 90,   "VALUE": 0.0002},
                {"DAY": 365,  "VALUE": 0.0003},
                {"DAY": 3650, "VALUE": 0.0004}
            ]
        }
    }
}
midas_api("POST", "/db/TDMF", tdmf_data)
```

<!-- om-fields:35807665049369 -->
**OM 原文補充字段 — Time Dependent Material Properties - User Defined ([35807665049369](https://support.midasuser.com/hc/en-us/articles/35807665049369))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ELAST`

<!-- /om-fields -->


---

## 6. `/db/TDMT`<a id="db-tdmt"></a>

> **Time Dependent Material – Creep/Shrinkage** — 定義基于規範的潛變/乾縮材料特性。支持 CEB-FIP（2010/1990/1978）、ACI、KDS 等多種國際/國內規範。

- **URL**: `{base url}/db/TDMT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Time Dependent Material Properties - Creep/Shrinkage ↗](https://support.midasuser.com/hc/en-us/articles/35808006330009)

### JSON Schema

```json
{
  "TDMT": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":       { "description": "Material Name",       "type": "string" },
      "CODE":       { "description": "Code Name",           "type": "string" },
      "STR":        { "description": "Compression Strength","type": "number" },
      "HU":         { "description": "Relative Humidity",  "type": "number" },
      "MSIZE":      { "description": "Notional Size",       "type": "number" },
      "CTYPE":      { "description": "Cement Type",         "type": "string" },
      "AGE":        { "description": "Concrete Age",        "type": "number" },
      "VOL":        { "description": "Volume/Surface Ratio","type": "number" },
      "CMETHOD":    { "description": "Curing Method",       "type": "string" },
      "TYPEOFAFFR": { "description": "Type of Aggregate",   "type": "integer" }
    }
  }
}
```

### Specifications（通用 Key + CEB-FIP）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 時間依存材料名稱 | `"NAME"` | String | - | **Required** |
| 2 | 規範名稱 ¹⁾ | `"CODE"` | String | - | **Required** |
| 3 | 抗壓強度 | `"STR"` | Number | - | **Required** |
| 4 | 相對溼度（CEB-FIP 2010/1990: 40~99%; 1978: 40~100%） | `"HU"` | Number | - | **Required** |
| 5 (CEB-FIP) | 構件名義尺寸 | `"MSIZE"` | Number | - | **Required** |
| 6 | 水泥類型 ²⁾ | `"CTYPE"` | String | `"RS"` | Optional |
| 7 | 混凝土齡期 | `"AGE"` | Number | - | **Required** |
| 8 (CEB-FIP 2010) | [CEB-FIP 2010, 1990, 1978] 骨料類型 <strong> · </strong>僅適用于 CEB-FIP 2010 / 玄武岩、緻密石灰岩骨料: 0 / 石英岩骨料: 1 / 石灰岩骨料: 2 / 砂岩骨料: 3 | `"TYPEOFAFFR"` | Integer | 0 | Optional |
| 5 (ACI) | 體積/表面積比 | `"VOL"` | Number | - | **Required** |
| 7 (ACI) | [ACI] 養護方式 · 溼養護: "MOIST" · 蒸汽養護: "STEAM" | `"CMETHOD"` | String | `"MOIST"` | Optional |

#### ¹⁾ Code Name 代碼表 (`TDMT.CODE`)

| 顯示名稱 | `"CODE"` |
| --- | --- |
| CEB-FIP (2010) | `"CEB_FIP_2010"` |
| CEB-FIP (1990) | `"CEB"` |
| CEB-FIP (1978) | `"CEB_FIP_1978"` |
| ACI | `"ACI"` |
| PCA | `"PCA"` |
| Combined (ACI & PCA) | `"COMBINED"` |
| AASHTO | `"AASHTO"` |
| JAPAN (JSCE2012) | `"JSCE_12"` |
| JAPAN (JSCE2007) | `"JSCE_07"` |
| Japanese Standard | `"JAPAN"` |
| JAPAN (JSCE) | `"JSCE"` |
| INDIA (IRC:112-2020) | `"INDIA_IRC_112_2020"` |
| INDIA (IRC:18-2000) | `"INDIA_IRC_18_2000"` |
| INDIA (IRC:112-2011) | `"INDIA_IRC_112_2011"` |
| 歐洲 | `"EUROPEAN"` |
| AS 5100.5-2017 Amd 2:2024 | `"AS_2017_AMD_2024"` |
| AS 5100.5-2017 | `"AS_5100_5_2017"` |
| AS 5100.5-2016 | `"AS_5100_5_2016"` |
| AS/RTA 5100.5-2011 | `"AS_RTA_5100_5_2011"` |
| AS 3600-2018 Amd 2:2021 | `"AS_2018_AMD_2021"` |
| AS 3600-2009 | `"AS_3600_2009"` |
| NZ Bridge (SP/M/022 Amd 4:2022) | `"NEWZEALAND_2022"` |
| NZ Bridge (SP/M/022) | `"NEWZEALAND"` |
| Russian | `"RUSSIAN"` |
| Chinese Standard | `"CHINESE"` |
| China (JTG D62-2004) | `"JTG"` |
| China (JTG3362-2018) | `"CHINA_JTG3362_2018"` |
| China (JTG/T D65-06-2015) | `"CHJTG_T_D65_2015"` |
| **KDS-2016** | **`"KDS_2016"`** |
| KCI-USD12 | `"KSI_USD12"` |
| KSCE 2010 | `"KSCE_2010"` |
| Korea Standard | `"KS"` |
| 使用者自訂 | `"USER_DEFINED"` |

> ⚠️ **2026-08-25 複核補充：** 對照原文（文章 id `35808006330009`）補充了代碼表中遺漏的 5 項（`INDIA_IRC_112_2020`, `AS_2017_AMD_2024`, `AS_2018_AMD_2021`, `NEWZEALAND_2022`, `CHJTG_T_D65_2015`）。
>
> ⚠️ **2026-07-25 更正：** `CODE` 值不是 `"KDS2016"`（無分隔符），而是 **`"KDS_2016"`**（下劃線）。此前版本文檔和下方範例的寫法有誤。已通過官方文章 Request Examples（`"KDS-2016, KCI-USD12, KSCE 2010, Korea Standard"` 範例）中的實際 payload 確認。`/db/TDME`（§7）中同類字段 `CODENAME` 則不同，使用 `"KDS-2016"`（連字符），請勿混淆 — 兩個端點對同一韓國規範使用不同的字面值。

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "KDS-2016",
      "CODE": "KDS_2016",
      "STR": 24000,
      "HU": 70,
      "MSIZE": 0.2,
      "CTYPE": "RS",
      "AGE": 28
    }
  }
}
```

### Python 範例

```python
# KDS 2016 코드 기반 크리프/수축 정의
tdmt_data = {
    "Assign": {
        "1": {
            "NAME": "Creep_C24_KDS",
            "CODE": "KDS_2016",  # 주의: 언더스코어 표기 (TDME의 CODENAME은 하이픈 "KDS-2016")
            "STR": 24000,        # 압축강도 (kPa)
            "HU": 70,            # 상대습도 (%)
            "MSIZE": 0.2,        # 부재 공칭 크기 (m)
            "CTYPE": "RS",       # 시멘트 종류: 보통
            "AGE": 28            # 타설 재령일 (days)
        }
    }
}
midas_api("POST", "/db/TDMT", tdmt_data)
```

<!-- om-fields:35808006330009 -->
**OM 原文補充字段 — Time Dependent Material Properties - Creep/Shrinkage ([35808006330009](https://support.midasuser.com/hc/en-us/articles/35808006330009))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 8 | [ACI] Concrete Compressive Strength Factor a · Range: 0.05 ~ 9.25 | `"CFACTA"` | Number | - | **Required** |
| 9 | Concrete Compressive Strength Factor b · Range: 0.67 ~ 0.98 | `"CFACTB"` | Number | - | **Required** |
| 10 | Material Factored Ultimate Value Type · ACI Code: "CODE" · User: "USER" | `"TYPE"` | String | "CODE" | Optional |
| 11 | [- When the Ultimate Value Type is CODE] Slump | `"SLUMP"` | Number | - | **Required** |
| 12 | Fine Aggregate Percentage | `"FAPERCENT"` | Number | - | **Required** |
| 13 | Air Content | `"AIRCONTENT"` | Number | - | **Required** |
| 14 | Cement Content | `"CEMCONTENT"` | Number | - | **Required** |
| 11 | [- When the Ultimate Value Type is USER] Creep Coefficient · Range: 1.3 ~ 4.15 | `"CREEPCOEFF"` | Number | - | **Required** |
| 12 | Shrinkage Strain · Range: 415 ~ 1070 (E-6) | `"SHRINKSTRAIN"` | Number | - | **Required** |
| 4 | [PCA] Ultimate Shrinkage Strain · Range: 500 ~ 800 (E-6) | `"USS"` | Number | - | **Required** |
| 5 | Ultimate Creep Strain · Range: 3 ~ 5 (1/fc*E-3) | `"UCS"` | Number | - | **Required** |
| 8 | Reinforcement Ratio of Cross Section of Column Segment | `"RR"` | Number | - | **Required** |
| 9 | Modulus of Elasticity of Steel | `"MOD"` | Number | - | **Required** |
| 6 | [Combined (ACI & PCA)] Material Factored Ultimate Creep Strain (E-6) | `"UCS"` | Number | - | **Required** |
| 7 | Volume-Surface Ratio for Creep Strain · ACI Code: "ACI" · PCA: "PCA" | `"VSR1"` | String | "ACI" | Optional |
| 8 | Loading Aged Factor · moist cured ACI Code: "MOIST" · steam cured ACI Code: "STEAM" · PCA: "PCA" | `"LAF"` | String | "MOIST" | Optional |
| 9 | Material Factored Ultimate Shrinkage Strain (E-6) | `"USS"` | Number | - | **Required** |
| 10 | Volume-Surface Ratio for Shrinkage Strain · ACI Code: "ACI" · PCA: "PCA" | `"VSR"` | String | "ACI" | Optional |
| 11 | Progress of Shrinkage with Time · moist cured ACI Code: "MOIST" · steam cured ACI Code: "STEAM" · PCA: "PCA" | `"PST"` | String | "MOIST" | Optional |
| 12 | Reinforced Concrete Effect by PCA | `"bRCE"` | Boolean | false | Optional |
| 13 | Reinforcement Ratio of Cross Section of Column Segment · When the "bRCE" is true | `"RR"` | Number | - | **Required** |
| 14 | Modulus of Elasticity of Steel · When the "bRCE" is true | `"MOD"` | Number | - | **Required** |
| 7 | [AASHTO] Expose to Drying before 5 Days of Curing | `"bEXPOSE"` | Boolean | False | Optional |
| 5 | [JAPAN (JSCE 2012, JSCE 2007, JSCE)] Cement Content · Range: 260 kg/m3 ~ 500 kg/m3 | `"CEMCONTENT"` | Number | - | **Required** |
| 6 | Water Content · Range: 130 kg/m3 ~ 230 kg/m3 | `"WATERCONTENT"` | Number | - | **Required** |
| 9 | [- Only for JAPAN (JSCE 2012)] Impact Factor by Cement Type and Mixture | `"IPFACT"` | Number | - | **Required** |
| 10 | Age of Concrete at the Beginning of Solidification | `"AGESOL"` | Number | - | **Required** |
| 9 | [- Only for JAPAN (JSCE 2007)] Alpha-Factor according to Cement Type · 11 or 15 | `"ALPHAFACT"` | Number | - | **Required** |
| 10 | Autogenous Shrinkage Option | `"bAUTO"` | Boolean | - | **Required** |
| 11 | Gamma-Factor · When the "bAUTO" is true | `"GAMMAFACT"` | Number | - | **Required** |
| 12 | a-Factor · When the "bAUTO" is true | `"AFACT"` | Number | - | **Required** |
| 13 | b-Factor · When the "bAUTO" is true | `"BFACT"` | Number | - | **Required** |
| 14 | General Shrinkage Option | `"bGEN"` | Boolean | - | **Required** |
| 4 | [Japanese Standard] Calculation Method For E · JSCE: "JSCE" · AIJ: "AIJ" | `"CM"` | String | - | **Required** |
| 5 | Relative Humidity Type · Curing Underwater: "CU" · Relative Humidity: "RH" | `"HTYPE"` | String | - | **Required** |
| 7 | Environmental Coefficient | `"LAMBDA"` | Number | - | **Required** |
| 7 | [European] Type of Code · EN 1992-1 (General Structure): 0 · EN 1992-2 (Concrete Bridge): 1 | `"TCODE"` | Integer | 0 | Optional |
| 8 | Silica Fume · When the "TCODE" is 1 | `"bSILICA"` | Boolean | false | Optional |
| 5 | [AS 5100.5-2017, AS 5100.5-2016, AS/RTA 5100.5-2011, AS 3600-2009, NZ Bridge(SP/M/022)] Type of Drying Basic Shrinkage Strain ³⁾ | `"iEPS_DRY"` | Integer | 0 | Optional |
| 6 | Drying Basic Shrinkage Strain ³⁾ | `"EPS_DRY"` | Number | - | **Required** |
| 8 | Relative Humidity Thickness · Only for NZ Bridge (SP/M/022) · Range: 0.20 ~ 0.72 | `"FS"` | Number | - | **Required** |
| 7 | [Russian] Curing Method · Natural cure: 0 · Steam cure: 1 | `"CMETH"` | Integer | 0 | Optional |
| 8 | Fast-Accumulating Creep | `"CREEP"` | Boolean | False | Optional |
| 9 | Concrete Type · Heavy concrete: 0 · Fine-grained concrete: 1 | `"CONCT"` | Integer | 0 | Optional |
| 10 | Water Content | `"W"` | Number | - | **Required** |
| 11 | Maximum Aggregate Size | `"MAXS"` | Number | - | **Required** |
| 12 | Air Content | `"A"` | Number | - | **Required** |
| 13 | Specific Content of the Cement Paste | `"PZ"` | Number | - | **Required** |
| 7 | [- Chinese Standard] Type of Relative Humidity · Curing Underwater: "CU" · Relative Humidity: "RH" | `"HTYPE"` | String | "CU" | Optional |
| 7 | [- China (JTG D62-2004)] Cement Type Coefficient | `"BSC"` | Number | - | **Required** |
| 8 | Amount of Added Fly Ash Alpha · Range : 0 ~ 30 | `"FLYASH"` | Number | - | **Required** |
| 8 | [KDS-2016, KCI-USD12, KSCE 2010, Korea Standard] Weight Density · Only for KDS-2016 | `"DENSITY"` | Number | - | **Required** |
| 3 | [User Defined] Shrinkage Strain Function Name | `"SSFNAME"` | String | - | **Required** |
| 4 | Creep Function · Insert the data as an object | `"vCREEP_AGE"` | Array [Object] | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`EXPOSURE`, `US`, `iCTYPE`

<!-- /om-fields -->


---

## 7. `/db/TDME`<a id="db-tdme"></a>

> **Time Dependent Material – Compressive Strength** — 定義混凝土抗壓強度的時間依存性。

- **URL**: `{base url}/db/TDME`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Time Dependent Material Properties - Compressive Strength ↗](https://support.midasuser.com/hc/en-us/articles/35808102389401)

### JSON Schema

```json
{
  "TDME": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":     { "description": "Material Name",       "type": "string" },
      "TYPE":     { "description": "Code or User Type",   "type": "string" },
      "CODENAME": { "description": "Code Name",           "type": "string" },
      "STRENGTH": { "description": "Compression Strength","type": "number" },
      "A":        { "description": "Factor A",            "type": "number" },
      "B":        { "description": "Factor B",            "type": "number" },
      "iCTYPE":   { "description": "Cement Type",         "type": "integer" },
      "nAGGRE":   { "description": "Aggregate Type",      "type": "integer" }
    }
  }
}
```

### Specifications

> ⚠️ **2026-08-25 複核全面更正。** 此前版本把 `A`/`B`（Factor a, b）組歸為 "ACI/KDS"，**錯誤地寫成 `KDS-2016` 也使用 A/B 係數**。對照原文（文章 id `35808102389401`）確認，A/B 係陣列為 **`ACI`·`Korean Standard`**（CODENAME `"Korean Standard"`，第 20 項 — 與 `KDS-2016` 是不同的獨立規範），**`KDS-2016` 實際屬于 `iCTYPE`（Cement Type）+ `DENSITY`（Weight Density）組**（與 `GILBERT AND RANZI` 結構相同）。由于韓國使用者最常用的規範其必填字段有誤，已按規範分組重寫整個表。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 材料名稱 | `"NAME"` | String | - | **Required** |
| 2 | 材料類型 · 規範: `"CODE"` / 使用者: `"USER"` | `"TYPE"` | String | - | **Required** |
| 3 (TYPE=CODE) | 規範名稱 ¹⁾ | `"CODENAME"` | String | - | **Required** |
| 4 (TYPE=CODE) | 抗壓強度 | `"STRENGTH"` | Number | - | **Required** |

僅需通用 4 個字段的規範：`INDIA(IRC:18-2000)` · `CEB-FIP(1978)` · `AS 5100.5-2017` · `AS 5100.5-2016` · `AS/RTA 5100.5-2011` · `AS 3600-2009`。

#### `ACI`、`Korean Standard` 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 係數 a | `"A"` | Number | - | **Required** |
| 6 | 係數 b | `"B"` | Number | - | **Required** |

#### `CEB-FIP(1990)` · `Ohzagi` · `European` · `INDIA(IRC:112-2011)` · `KCI-USD12` 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥類型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |

#### `CEB-FIP(2010)` · `INDIA(IRC:112-2020)` 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥類型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |
| 6 | [CEB-FIP (2010), INDIA (IRC:112-2020)] 骨料類型 · 玄武岩、緻密石灰岩骨料 (1.2): 0 · 石英岩骨料: 1 · 石灰岩骨料: 2 · 砂岩骨料: 3 | `"nAGGRE"` | Integer | - | **Required** |

#### `Russian` 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥類型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |
| 6 | [Russian] 養護方式 · 自然養護: 0 · 蒸汽養護: 1 | `"CMETH"` | Integer | - | **Required** |
| 7 | 混凝土類型 · 重混凝土: `0` / 細粒混凝土: `1` | `"CTYPE"` | Integer | - | **Required** |
| 8 | 最大骨料粒徑 | `"MAXS"` | Number | - | **Required** |
| 9 | 水泥漿比含量 | `"PZ"` | Number | - | **Required** |

> ⚠️ 該組的 `"CTYPE"`（Concrete Type，Integer）與頂層 `"TYPE"`（Code/User 區分，String）名稱相近，但是不同的字段。已按原文照錄。

#### `GILBERT AND RANZI`、**`KDS-2016`** 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥類型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |
| 6 | 重度 | `"DENSITY"` | Number | - | **Required** |

#### `Japan (Hydration)` 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 抗拉強度係數 | `"TENS_STRN_FACTOR"` | Number | - | **Required** |
| 6 | 使用混凝土資料選項 | `"bUSE"` | Boolean | `false` | Optional |
| 7 (bUSE=false) | 係數 a | `"A"` | Number | - | **Required** |
| 8 (bUSE=false) | 係數 b | `"B"` | Number | - | **Required** |
| 9 (bUSE=false) | 係數 d | `"D"` | Number | - | **Required** |
| 7 (bUSE=true) | 水泥類型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |

#### `Japan (Elastic)` 專用附加字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | [Japan (Elastic)] 彈性水泥類型 · 普通型: 0 · 早強型: 1 | `"iECTYPE"` | Integer | - | **Required** |

#### `TYPE = "USER"`（User Defined）專用字段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 比例係數 | `"SCALE"` | Number | - | **Required** |
| 6 | 函數資料（`{TIME, COMP, TENS, ELAST}` 的陣列） | `"SCALE"` | Array [Object] | - | **Required** |
| (1) | 時間（天） | `"TIME"` | Number | - | **Required** |
| (2) | 抗壓強度 | `"COMP"` | Number | - | **Required** |
| (3) | 抗拉強度 | `"TENS"` | Number | - | **Required** |
| (4) | 彈性模量 | `"ELAST"` | Number | - | **Required** |

> ⚠️ 原文 Specifications 表在 "Scale Factor"（Number）和 "Function Data"（Array[Object]）兩個字段上都重複標註了 Key `"SCALE"`。看起來是筆誤，但沒有範例可確認實際 Key 名，因此按原文照錄並以此註釋說明。

#### ¹⁾ Code Name 代碼表 (`TDME.CODENAME`)

| No. | 顯示名稱 | `"CODENAME"` |
| --- | --- | --- |
| 1 | ACI | `"ACI"` |
| 2 | CEB-FIP (2010) | `"CEB-FIP(2010)"` |
| 3 | CEB-FIP (1990) | `"CEB-FIP(1990)"` |
| 4 | Ohzagi | `"Ohzagi"` |
| 5 | 歐洲 | `"European"` |
| 6 | INDIA (IRC:18-2000) | `"INDIA(IRC:18-2000)"` |
| 7 | CEB-FIP (1978) | `"CEB-FIP(1978)"` |
| 8 | AS 5100.5-2017 | `"AS 5100.5-2017"` |
| 9 | AS 5100.5-2016 | `"AS 5100.5-2016"` |
| 10 | AS/RTA 5100.5-2011 | `"AS/RTA 5100.5-2011"` |
| 11 | AS 3600-2009 | `"AS 3600-2009"` |
| 12 | INDIA (IRC:112-2011) | `"INDIA(IRC:112-2011)"` |
| 13 | INDIA (IRC:112-2020) | `"INDIA(IRC:112-2020)"` |
| 14 | Russian | `"Russian"` |
| 15 | GILBERT AND RANZI | `"GILBERT AND RANZI"` |
| 16 | Japan (Hydration) | `"Japan(hydration)"` |
| 17 | Japan (Elastic) | `"Japan(elastic)"` |
| 18 | **KDS-2016** | **`"KDS-2016"`** |
| 19 | KCI-USD12 | `"KCI-USD12"` |
| 20 | Korean Standard | `"Korean Standard"` |

> ⚠️ **2026-07-25 更正：** `CODENAME` 值不是 `"KDS2016"`（無分隔符），而是 **`"KDS-2016"`**（連字符）。此前版本文檔和下方範例的寫法有誤。`/db/TDMT`（§6）的 `CODE` 字段對同一韓國規範使用下劃線寫法 `"KDS_2016"`，因此兩個端點的寫法不同 — 請逐個端點確認准確的字面值。

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "TDME_KDS2016",
      "TYPE": "CODE",
      "CODENAME": "KDS-2016",
      "STRENGTH": 30000,
      "iCTYPE": 1,
      "DENSITY": 230
    }
  }
}
```

> ⚠️ `KDS-2016` 僅靠 `STRENGTH` 無法完成 — `iCTYPE`（Cement Type）和 `DENSITY`（Weight Density）也是 **Required**。上方範例原樣照錄了原文 Request Example（文章 id `35808102389401`）的實際 payload。

### Python 範例

```python
tdme_data = {
    "Assign": {
        "1": {
            "NAME": "CompStr_C24_KDS",
            "TYPE": "CODE",
            "CODENAME": "KDS-2016",  # 주의: 하이픈 표기 (TDMT의 CODE는 언더스코어 "KDS_2016")
            "iCTYPE": 1,   # Cement Type (KDS-2016은 STRENGTH만으로 부족 — iCTYPE/DENSITY 필수)
            "DENSITY": 230,  # Weight Density
            "STRENGTH": 24000
        }
    }
}
midas_api("POST", "/db/TDME", tdme_data)
```

<!-- om-fields:35808102389401 -->
**OM 原文補充字段 — Time Dependent Material Properties - Compressive Strength ([35808102389401](https://support.midasuser.com/hc/en-us/articles/35808102389401))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`aDATA`

<!-- /om-fields -->


---

## 8. `/db/EDMP`<a id="db-edmp"></a>

> **Change Property** — 按單元變更時間依存材料特性（名義尺寸或體積/表面積比）。

- **URL**: `{base url}/db/EDMP`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Change Property ↗](https://support.midasuser.com/hc/en-us/articles/35808245801881)

### JSON Schema

```json
{
  "EDMP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "TYPE": { "description": "TYPE",   "type": "string" },
      "H_VS": { "description": "H (VS)", "type": "number" }
    }
  }
}
```

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 變更特性方式 · 構件名義尺寸: "NSM" · 體積表面積比: "VSR" | `"TYPE"` | String | - | **Required** |
| 2 | 變更特性值 · 構件名義尺寸: h · 體積表面積比: v/s | `"H_VS"` | Number | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "10": { "TYPE": "NSM", "H_VS": 0.10 },
    "20": { "TYPE": "VSR", "H_VS": 0.15 }
  }
}
```

### Python 範例

```python
# 특정 요소들의 공칭 크기 변경
edmp_data = {
    "Assign": {
        "101": {"TYPE": "NSM", "H_VS": 0.20},
        "102": {"TYPE": "NSM", "H_VS": 0.20},
        "103": {"TYPE": "NSM", "H_VS": 0.30}
    }
}
midas_api("POST", "/db/EDMP", edmp_data)
```

---

## 9. `/db/TMAT`<a id="db-tmat"></a>

> **Time Dependent Material Link** — 將時間依存特性（潛變/乾縮 + 抗壓強度）鏈接到材料。

- **URL**: `{base url}/db/TMAT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Time Dependent Material Link ↗](https://support.midasuser.com/hc/en-us/articles/35808280891033)

### JSON Schema

```json
{
  "TMAT": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "TDMT_NAME": { "description": "TDM-TYPE1 (CREEP/SHRINKAGE)", "type": "string" },
      "TDME_NAME": { "description": "TDM-TYPE2 (ELASTICITY)",      "type": "string" }
    }
  }
}
```

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 潛變/乾縮名稱 | `"TDMT_NAME"` | String | - | **Required** |
| 2 | 抗壓強度名稱 | `"TDME_NAME"` | String | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "2": {
      "TDMT_NAME": "KDS2016",
      "TDME_NAME": "KDS2016"
    }
  }
}
```

### Python 範例

```python
# 재료 2번에 시간 의존 특성 링크
tmat_data = {
    "Assign": {
        "2": {
            "TDMT_NAME": "Creep_C24_KDS",   # /db/TDMT에서 정의한 이름
            "TDME_NAME": "CompStr_C24_KDS"  # /db/TDME에서 정의한 이름
        }
    }
}
midas_api("POST", "/db/TMAT", tmat_data)
```

---

## 10. `/db/EPMT`<a id="db-epmt"></a>

> **Plastic Material** — 定義塑性材料模型。支持 Tresca、Von-Mises、Mohr-Coulomb、Drucker-Prager、Masonry、Concrete Damage 等 6 種模型。

- **URL**: `{base url}/db/EPMT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Plastic Material ↗](https://support.midasuser.com/hc/en-us/articles/35808376517913)

### JSON Schema

```json
{
  "EPMT": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":       { "description": "Name",       "type": "string" },
      "MODEL_TYPE": { "description": "Model Type", "type": "string" },
      "TRESCA":     { "description": "Tresca",     "type": "object" },
      "VMISES":     { "description": "Von Mises",  "type": "object" },
      "MOHRCL":     { "description": "Mohr-Coulomb","type": "object" },
      "DRUCKER":    { "description": "Drucker-Prager","type": "object" },
      "MASONRY":    { "description": "Masonry",    "type": "object" },
      "CONCDMG":    { "description": "Concrete Damage","type": "object" }
    }
  }
}
```

> ⚠️ **2026-08-25 複核補充。** 此前版本完全缺少 `MODEL_TYPE` 為 `"DP"`（Drucker-Prager）·`"MA"`（Masonry）·`"DM"`（Concrete Damage）時所需的 `DRUCKER`/`MASONRY`/`CONCDMG` 物件結構。此外 Tresca/Von-Mises/Mohr-Coulomb 通用參數中的 `HARDENING_COEF` 實際為 **Required**（以原文為准，當 `OPT_HARDENING` 為預設值 `0`=Activated 時），而此前版本誤寫為 Optional。已對照原文（文章 id `35808376517913`）全面補充。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 塑性材料名稱 | `"NAME"` | String | - | **Required** |
| 2 | 模型類型 · `"TR"`(Tresca) / `"VM"`(Von-Mises) / `"MC"`(Mohr-Coulomb) / `"DP"`(Drucker-Prager) / `"MA"`(Masonry) / `"DM"`(Concrete Damage) | `"MODEL_TYPE"` | String | - | **Required** |

#### Tresca / Von-Mises 通用參數（`"TRESCA"` or `"VMISES"` 物件）

| Key | 說明 | 預設值 | 必填 |
| --- | --- | --- | --- |
| `"INIT_YIELD_STRESS"` | 初始單軸降伏應力 | - | **Required** |
| `"OPT_HARDENING"` | 硬化選項 · 啟用: `0` / 未啟用: `1` | `0` | Optional |
| `"HARDENING_TYPE"` | （僅當 `OPT_HARDENING`=0 時）`"ISO"` / `"KIN"` / `"MIX"` | `"ISO"` | Optional |
| `"HARDENING_COEF"` | （當 `OPT_HARDENING`=0 時）硬化係數 | - | **Required** |
| `"BACK_STRESS_COEF"` | （當 `HARDENING_TYPE`=`"MIX"` 時）背應力係數 | - | **Required** |

#### Mohr-Coulomb / Drucker-Prager 通用參數（`"MOHRCL"` or `"DRUCKER"` 物件）

| Key | 說明 | 預設值 | 必填 |
| --- | --- | --- | --- |
| `"INIT_COHESION"` | 初始黏聚力 | - | **Required** |
| `"INIT_FRIC_ANGLE"` | 初始摩擦角 (deg) | - | **Required** |
| `"OPT_HARDENING"` | 硬化選項 · 啟用: `0` / 未啟用: `1` | `0` | Optional |
| `"HARDENING_TYPE"` | （僅當 `OPT_HARDENING`=0 時）`"ISO"` / `"KIN"` / `"MIX"` | `"ISO"` | Optional |
| `"HARDENING_COEF"` | （當 `OPT_HARDENING`=0 時）硬化係數 | - | **Required** |
| `"BACK_STRESS_COEF"` | （當 `HARDENING_TYPE`=`"MIX"` 時）背應力係數 | - | **Required** |

#### Masonry 參數（`"MASONRY"` 物件）

Brick(`"BM"`)·Bed Joint(`"BED_JOINT"`)·Head Joint(`"HEAD_JOINT"`) 3 個材料物件各自具有與下述相同的子結構（均為 **Required**）：

| Key | 說明 |
| --- | --- |
| `"YOUNG_S_MODULUS"` | 楊氏模量 |
| `"POSSIONS_S_RATIO"` | 泊松比 |
| `"TENSION_STRENGTH"` | 抗拉強度 |
| `"SOFTENING_PARAMETER"`(BM) / `"HARDENING_PARAM"`(BED_JOINT·HEAD_JOINT) | 勁度折減係數 |

此外還需要形狀資訊物件 `"GEOM"`（**Required**）：

| Key | 說明 | 必填 |
| --- | --- | --- |
| `"BRICK_LENGTH"` | 磚長 | **Required** |
| `"BRICK_HEIGHT"` | 磚高 | **Required** |
| `"THICKNESS_BED"` | 水平灰縫厚度 | **Required** |
| `"THICKNESS_HEAD"` | 豎向灰縫厚度 | **Required** |
| `"COORD_TYPE"` | 材料座標系（垂直/水平）· Global-Y/Global-X: `0` / Local-y/Local-z: `-1` / Global-Z/Angle: `-4` | **Required** |
| `"COORD_ANGLE"` | （當 `COORD_TYPE`=`-4` 時）相對于整體 X 軸的角度 | **Required** |

#### Concrete Damage 參數（`"CONCDMG"` 物件）

| Key | 說明 | 必填 |
| --- | --- | --- |
| `"DILIATION_ANGLE"` | 膨脹角 | **Required** |
| `"ECCEN"` | 偏心 | **Required** |
| `"FBO_FCO"` | fbo/fco | **Required** |
| `"K"` | K | **Required** |
| `"VISCOSITY_PARAM"` | 黏性參數 | **Required** |
| `"COMP_ITEMS"` | 受壓行為 — `{INELASTIC_STRAIN, YIELD_STRESS, DAMAGE}` 的陣列 | **Required** |
| `"TENSILE_ITEMS"` | 受拉行為 — `{INELASTIC_STRAIN, YIELD_STRESS, DAMAGE}` 的陣列 | **Required** |

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "Steel_VonMises",
      "MODEL_TYPE": "VM",
      "VMISES": {
        "INIT_YIELD_STRESS": 235000,
        "OPT_HARDENING": 0,
        "HARDENING_TYPE": "ISO",
        "HARDENING_COEF": 21000
      }
    }
  }
}
```

### Python 範例

```python
epmt_data = {
    "Assign": {
        "1": {
            "NAME": "Steel_VM",
            "MODEL_TYPE": "VM",
            "VMISES": {
                "INIT_YIELD_STRESS": 235000,
                "OPT_HARDENING": 0,
                "HARDENING_TYPE": "ISO",
                "HARDENING_COEF": 21000
            }
        }
    }
}
midas_api("POST", "/db/EPMT", epmt_data)
```

<!-- om-fields:35808376517913 -->
**OM 原文補充字段 — Plastic Material ([35808376517913](https://support.midasuser.com/hc/en-us/articles/35808376517913))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`BOND_WRENCH_STRENGTH`, `COMP_STRENGTH`, `FRICTION_ANGLE`, `MICROPL`, `MU`, `PARAM_C`, `PARAM_K`, `V1`, `V2`, `V3`, `V4`, `V5`, `V6`, `V7`

<!-- /om-fields -->


---

## 11. `/db/EPMT-M1`<a id="db-epmt-m1"></a>

> **Plastic Material (Hyper-S)** — Hyper-S 專用塑性材料模型。

- **URL**: `{base url}/db/EPMT-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Plastic Material (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56511025581337)

```python
result = midas_api("GET", "/db/EPMT-M1")
```

<!-- om-fields:56511025581337 -->
**OM 原文補充字段 — Plastic Material ([56511025581337](https://support.midasuser.com/hc/en-us/articles/56511025581337))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 2 | Model · Tresca: 0 · Von Mises: 1 · Mohr-Coulomb: 2 · Drucker-Prager: 3 · Masonry: 4 · Concrete-Damage: 5 | `"MODEL_TYPE"` | integer (enum) | - | **Required** |
| 3 | [When MODEL_TYPE = 0] Tresca parameters | `"TRESCA"` | object | - | **Required** |
| (1) | Initial Uniaxial Yield Stress | `"INIT_YIELD_STRESS"` | number | - | **Required** |
| (2) | Hardening | `"OPT_HARDENING"` | boolean | false | Optional |
| (3) | [When OPT_HARDENING = true] Isotropic / Kinematic / Mixed · Isotropic: 0 · Kinematic: 1 · Mixed: 2 | `"HARDENING_TYPE"` | integer (enum) | - | **Required** |
| (4) | Hardening Coefficient | `"HARDENING_COEF"` | number | - | **Required** |
| (5) | Back Stress Coefficient When HARDENING_TYPE = 2 | `"BACK_STRESS_COEF"` | number | - | **Required** |
| 4 | [When MODEL_TYPE = 1] Von Mises parameters | `"VMISES"` | object | - | **Required** |
| 5 | [When MODEL_TYPE = 2] Mohr-Coulomb parameters | `"MOHRCL"` | object | - | **Required** |
| (1) | Initial Cohesion | `"INIT_COHESION"` | number | - | **Required** |
| (2) | Initial Friction Angle | `"INIT_FRIC_ANGLE"` | number | - | **Required** |
| (3) | Hardening | `"OPT_HARDENING"` | boolean | false | Optional |
| (4) | Back Stress Coefficient When OPT_HARDENING = true, HARDENING_TYPE = 2 | `"BACK_STRESS_COEF"` | number | - | Optional |
| (5) | [When OPT_HARDENING = true] Isotropic / Kinematic / Mixed · Isotropic: 0 | `"HARDENING_TYPE"` | integer (enum) | - | **Required** |
| (6) | Hardening Coefficient | `"HARDENING_COEF"` | number | - | **Required** |
| 6 | [When MODEL_TYPE = 3] Drucker-Prager parameters | `"DRUCKER"` | object | - | **Required** |
| 7 | [When MODEL_TYPE = 4] Masonry parameters | `"MASONRY"` | object | - | **Required** |
| (1) | Brick Material / Properties | `"BM"` | object | - | **Required** |
| (2) | Bed Joint / Properties | `"BED_JOINT"` | object | - | **Required** |
| (3) | Head Joint / Properties | `"HEAD_JOINT"` | object | - | **Required** |
| (4) | Geometry / Properties | `"GEOM"` | object | - | **Required** |
| (5) | Material Coordinate System | `"MAT_COORD"` | object | - | **Required** |
| a | Material Coordinate System / Vertical : Horizontal · Global: 0 · Element Local: 1 · Global-Z : Angle: 2 | `"COORD_TYPE"` | integer (enum) | - | **Required** |
| b | Angle from Global X When COORD_TYPE = 2 | `"COORD_ANGLE"` | number | - | **Required** |
| 8 | [When MODEL_TYPE = 5] Concrete Damage parameters | `"CONCDMG"` | object | - | **Required** |
| (1) | Diliation Angle | `"DILIATION_ANGLE"` | number | - | **Required** |
| (2) | Eccentricity | `"ECCEN"` | number | - | **Required** |
| (3) | fbo/fco | `"FBO_FCO"` | number | - | **Required** |
| (4) | K | `"K"` | number | - | **Required** |
| (5) | Viscosity Parameter | `"VISCOSITY_PARAM"` | number | - | **Required** |
| (6) | Compressive Behavior / Strain-Yield Stress... | `"COMP_ITEMS"` | array [object] | - | **Required** |
| a | Inelastic Strain | `"INELASTIC_STRAIN"` | number | - | **Required** |
| b | Yield Stress | `"YIELD_STRESS"` | number | - | **Required** |
| c | Damage | `"DAMAGE"` | number | - | **Required** |
| (7) | Tensile Behavior / Strain-Yield Stress... | `"TENSILE_ITEMS"` | array [object] | - | **Required** |
| (1) | Brick Material / Properties... | `"BM"` | object | - | **Required** |
| a | Young's Modulus | `"YOUNG_S_MODULUS"` | number | - | **Required** |
| b | Poisson's Ratio | `"POSSIONS_S_RATIO"` | number | - | **Required** |
| c | Stiffness Reduction Factor | `"TENSION_STRENGTH"` | number | - | **Required** |
| d | Comp. Strength, fc | `"STIFF_REDUCTION"` | number | - | **Required** |
| (2) | Bed Joint / Properties... | `"BED_JOINT"` | object | - | **Required** |
| c | Tensile Strength, ft | `"TENSION_STRENGTH"` | number | - | **Required** |
| d | Stiffness Reduction Factor | `"STIFF_REDUCTION"` | number | - | **Required** |
| (3) | Head Joint / Properties... | `"HEAD_JOINT"` | object | - | **Required** |
| (4) | Geometry / Properties... | `"GEOM"` | object | - | **Required** |
| a | Brick Length | `"BRICK_LENGTH"` | number | - | **Required** |
| b | Brick Height | `"BRICK_HEIGHT"` | number | - | **Required** |
| c | Thickness of Bed Joint | `"THICKNESS_BED"` | number | - | **Required** |
| d | Thickness of Head Joint | `"THICKNESS_HEAD"` | number | - | **Required** |

<!-- /om-fields -->


---

## 12. `/db/SECT`<a id="db-sect"></a>

> **Section Properties** — 定義斷面特性。根據 `SECTTYPE` 值支持 DB/User、Value、SRC、Combined、PSC、Tapered、Composite、Steel Girder 等多種子類型。

- **URL**: `{base url}/db/SECT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Properties - Common ↗](https://support.midasuser.com/hc/en-us/articles/35808653964185)

### SECTTYPE 代碼表

| SECTTYPE | 說明 |
|----------|------|
| `"DBUSER"` | DB / User 定義斷面 |
| `"VALUE"` | 直接輸入數值的斷面 |
| `"SRC"` | SRC（Steel-Reinforced Concrete）組合斷面 |
| `"COMBINED"` | 聯合斷面 |
| `"PSC"` | PSC（Prestressed Concrete）斷面 |
| `"TAPERED"` | 變斷面（漸變） |
| `"COMPOSITE"` | 鋼-混凝土組合斷面（PSC 或 Steel） |
| `"SOD"` | 鋼主梁（Steel Girder） |
| `"CASTELLATED"` | 蜂窩梁 / 圓孔梁（Castellated/Cellular）斷面 |

### JSON Schema（通用）

```json
{
  "SECT": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "SECTTYPE":   { "description": "Type",        "type": "string" },
      "SECT_NAME":  { "description": "Sect Name",   "type": "string" },
      "SECT_BEFORE":{ "description": "Sect Before", "type": "object",
        "properties": {
          "SHAPE":              { "type": "string" },
          "OFFSET_PT":          { "type": "string" },
          "OFFSET_CENTER":      { "type": "integer" },
          "HORZ_OFFSET_OPT":    { "type": "integer" },
          "VERT_OFFSET_OPT":    { "type": "integer" },
          "USERDEF_OFFSET_YI":  { "type": "number" },
          "USERDEF_OFFSET_ZI":  { "type": "number" },
          "USE_SHEAR_DEFORM":   { "type": "boolean" },
          "USE_WARPING_EFFECT": { "type": "boolean" }
        }
      }
    }
  }
}
```

### 通用 Specifications（所有 SECTTYPE 通用）<a id="specifications-section"></a>

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 斷面資料類型 ¹⁾ | `"SECTTYPE"` | String | - | **Required** |
| 2 | 斷面名稱 | `"SECT_NAME"` | String | - | **Required** |
| 3 | 斷面資料（Before Stage） | `"SECT_BEFORE"` | Object | - | **Required** |
| (1) | 斷面形狀 ²⁾ | `"SHAPE"` | String | - | **Required** |
| (2) | 偏移方向 | `"OFFSET_PT"` | String | `"CC"` | Optional |
| (3) | [偏移設置 ³⁾] 中心位置 · 形心: 0 · 斷面中心: 1 | `"OFFSET_CENTER"` | Integer | 0 | Optional |
| (4) | [偏移設置 ³⁾] 水平偏移選項 · 至最外纖維: 0 · 使用者: 1 | `"HORZ_OFFSET_OPT"` | Integer | 0 | Optional |
| (5) | [偏移設置 ³⁾] I 端水平偏移值 · 用于 User 類型 | `"USERDEF_OFFSET_YI"` | Number | 0 | Optional |
| (6) | [偏移設置 ³⁾] J 端水平偏移值 · 用于 User 類型和變斷面 | `"USERDEF_OFFSET_YJ"` | Number | 0 | Optional |
| (7) | [偏移設置 ³⁾] 垂直偏移選項 · 至最外纖維: 0 · 使用者: 1 | `"VERT_OFFSET_OPT"` | Integer | 0 | Optional |
| (8) | [偏移設置 ³⁾] I 端垂直偏移值 · 用于 User 類型 | `"USERDEF_OFFSET_ZI"` | Number | 0 | Optional |
| (9) | [偏移設置 ³⁾] J 端垂直偏移值 · 用于 User 類型和變斷面 | `"USERDEF_OFFSET_ZJ"` | Number | 0 | Optional |
| (10) | [偏移設置 ³⁾] User 類型偏移參考位置 · 形心: 0 · 最外纖維: 1 | `"USER_OFFSET_REF"` | Integer | 0 | Optional |
| (11) | 考慮剪切變形 | `"USE_SHEAR_DEFORM"` | Boolean | false | Optional |
| (12) | 考慮翹曲效應 | `"USE_WARPING_EFFECT"` | Boolean | false | Optional |

#### 偏移方向代碼表

| 代碼 | 位置 |
|------|----------|
| `"LT"` | 左上 |
| `"CT"` | 中上 |
| `"RT"` | 右上 |
| `"LC"` | 左中 |
| `"CC"` | 中心 |
| `"RC"` | 右中 |
| `"LB"` | 左下 |
| `"CB"` | 中下 |
| `"RB"` | 右下 |

---

### 12-A. SECT — DB/User (`"SECTTYPE": "DBUSER"`)<a id="sect-db-user-secttype-dbuser"></a>

- **Source**: [Section Properties - DB/User ↗](https://support.midasuser.com/hc/en-us/articles/35809067039513)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| (1) | 資料類型 • DB: 1 • User: 2 | `"DATATYPE"` | Integer | - | **Required** |
| (2) | 斷面 Specifications | `"SECT_I"` | Object | - | **Required** |
| DB | DB 名稱 | `"DB_NAME"` | String | - | **Required** |
| DB | DB 斷面名稱 | `"SECT_NAME"` | String | - | **Required** |
| User | [使用者斷面] 斷面尺寸 ¹⁾ | `"vSIZE"` | Array[Number] | - | **Required** |

```json
{
  "Assign": {
    "1": {
      "SECTTYPE": "DBUSER",
      "SECT_NAME": "H300x150",
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
        "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
        "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": true,
        "SHAPE": "H",
        "DATATYPE": 1,
        "SECT_I": { "DB_NAME": "KS21", "SECT_NAME": "H300x150x6.5/9" }
      }
    }
  }
}
```

---

### 12-B. SECT — Value (`"SECTTYPE": "VALUE"`)<a id="sect-value-secttype-value"></a>

- **Source**: [Section Properties - Value ↗](https://support.midasuser.com/hc/en-us/articles/35839753881497)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 計算選項 ¹⁾ | `"CALC_OPT"` | Boolean | true | Create Only |
| (1) | 斷面尺寸 ³⁾ | `"vSIZE"` | Array[Number] | - | **Required** |

```json
{
  "Assign": {
    "101": {
      "SECTTYPE": "VALUE",
      "SECT_NAME": "H_User",
      "CALC_OPT": true,
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
        "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
        "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": true,
        "SHAPE": "H",
        "SECT_I": {
          "vSIZE": [0.30, 0.15, 0.0065, 0.009, 0, 0, 0, 0]
        }
      }
    }
  }
}
```

---

### 12-C. SECT — SRC (`"SECTTYPE": "SRC"`)<a id="sect-src-secttype-src"></a>

- **Source**: [Section Properties - SRC ↗](https://support.midasuser.com/hc/en-us/articles/35845378225689)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| (1) | SRC 類型 • DB: 1 • User: 2 | `"SRC_TYPE"` | Integer | - | **Required** |
| (3) | 鋼材相對于混凝土的彈性模量比 | `"MATL_ELAST"` | Number | - | **Required** |
| (4) | 鋼材相對于混凝土的重度比 | `"MATL_DENS"` | Number | - | **Required** |
| (5) | 鋼材泊松比 | `"MATL_POIS_S"` | Number | - | **Required** |
| (6) | 混凝土泊松比 | `"MATL_POIS_C"` | Number | - | **Required** |
| (7) | 混凝土勁度折減係數 | `"MATL_STIF_FACTOR"` | Number | - | **Required** |
| (9) DB | 鋼斷面（DB/User） | `"SECT_I"` | Object | - | **Required** |
| (10) | 混凝土尺寸 | `"SECT_J"` | Object | - | **Required** |

```json
{
  "Assign": {
    "201": {
      "SECTTYPE": "SRC",
      "SECT_NAME": "SRC_H300",
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
        "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
        "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false,
        "SHAPE": "RBO",
        "SRC_TYPE": 1,
        "MATL_ELAST": 7.69, "MATL_DENS": 2.94,
        "MATL_POIS_S": 0.3, "MATL_POIS_C": 0.18,
        "MATL_STIF_FACTOR": 1.0,
        "SECT_I": { "DB_NAME": "KS21", "SECT_NAME": "B400x400x12" },
        "SECT_J": { "vSIZE": [0.06, 0.065] }
      }
    }
  }
}
```

---

### 12-D. SECT — PSC (`"SECTTYPE": "PSC"`)<a id="sect-psc-secttype-psc"></a>

- **Source**: [Section Properties - PSC ↗](https://support.midasuser.com/hc/en-us/articles/35851688190105)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| i | 外高 ¹⁾ | `"vSIZE_PSC_A"` | Array[Number] | - | **Required** |
| ii | 外寬 ¹⁾ | `"vSIZE_PSC_B"` | Array[Number] | - | **Required** |
| iii | 內高 ¹⁾ | `"vSIZE_PSC_C"` | Array[Number] | - | **Required** |
| iv | 內寬 ¹⁾ | `"vSIZE_PSC_D"` | Array[Number] | - | **Required** |
| (6) | I、J 端腹板厚度扭轉檢核 · [i, j] | `"USE_WEB_THICK"` | Array[Boolean] | false | **Required** |

```json
{
  "Assign": {
    "401": {
      "SECTTYPE": "PSC",
      "SECT_NAME": "PSC_I-Girder",
      "SECT_BEFORE": {
        "OFFSET_PT": "CB",
        "HORZ_OFFSET_OPT": 0, "VERT_OFFSET_OPT": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false,
        "SHAPE": "PSC1",
        "SECT_I": {
          "vSIZE_PSC_A": [0.20, 0.05, 0.10, 0.05, 0.05, 0.20],
          "vSIZE_PSC_B": [0.60, 0.40, 0.20, 0.18, 0.40, 0.60],
          "vSIZE_PSC_C": [0.0],
          "vSIZE_PSC_D": [0.0]
        },
        "USE_WEB_THICK": [false, false]
      }
    }
  }
}
```

---

### 12-E. SECT — Tapered (`"SECTTYPE": "TAPERED"`)<a id="sect-tapered-secttype-tapered"></a>

- **Source**: [Section Properties - Tapered - DB/User ↗](https://support.midasuser.com/hc/en-us/articles/35852806893593)

Tapered 斷面除 `"SECT_BEFORE"`（I 端）外，還需額外定義 `"SECT_AFTER"`（J 端）。

```json
{
  "Assign": {
    "501": {
      "SECTTYPE": "TAPERED",
      "SECT_NAME": "Tapered_H",
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "USERDEF_OFFSET_YJ": 0,
        "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USERDEF_OFFSET_ZJ": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false,
        "SHAPE": "H",
        "DATATYPE": 1,
        "SECT_I": { "DB_NAME": "KS21", "SECT_NAME": "H400x200x8/13" },
        "SECT_J": { "DB_NAME": "KS21", "SECT_NAME": "H300x150x6.5/9" }
      }
    }
  }
}
```

---

### 12-F. SECT — Composite / Steel Girder<a id="sect-composite-steel-girder"></a>

- **Source**: [Section Properties - Composite - Steel ↗](https://support.midasuser.com/hc/en-us/articles/35939122737689) | [Steel Girder ↗](https://support.midasuser.com/hc/en-us/articles/35939506348697)

```json
{
  "Assign": {
    "701": {
      "SECTTYPE": "COMPOSITE",
      "SECT_NAME": "SteelBox_Comp",
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "HORZ_OFFSET_OPT": 0, "VERT_OFFSET_OPT": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false,
        "SHAPE": "SOD_BOX"
      }
    }
  }
}
```

---

### 12-G. SECT — Castellated / Cellular (`"SECTTYPE": "CASTELLATED"`)<a id="sect-castellated-cellular-secttype-castellated"></a>

- **Source**: [Section Properties - Castellated ↗](https://support.midasuser.com/hc/en-us/articles/64860337835417)

帶有 Castellated（蜂窩）·Cellular（圓孔）開孔的 H 型鋼梁斷面。在 `SECT_BEFORE` 中指定原斷面，在 `CASTELLATED` 中指定開孔形狀。條件行（**When …**）照錄官方表中的寫法。（2026-11-30 官方新增）

#### Specifications — Castellated

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵控物件（字典）。每個屬性名為一個斷面 ID（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 斷面類型 · Castellated/Cellular: "CASTELLATED" | `"SECTTYPE"` | string (enum) | - | **Required** |
| 2 | 名稱 | `"SECT_NAME"` | string | - | **Required** |
| 3 | 斷面資料 | `"SECT_BEFORE"` | object | - | **Required** |
| (1) | └ 斷面形狀 · H 型斷面: "H" | `"SHAPE"` | string (enum) | "H" | Optional |
| (2) | └ User / DB · User: 2 · DB: 1 | `"DATATYPE"` | integer (enum) | - | **Required** |
| (3) | └ 上部 | `"SECT_I"` | object | - | **Required** |
|  | **當 DATATYPE = 1 時** |  |  |  |  |
| a | 　└ DB | `"DB_NAME"` | string | - | Conditional |
| b | 　└ 斷面名稱 | `"SECT_NAME"` | string | - | Conditional |
| c | 　└ H, B, tw, tf, r1 WHEN DATATYPE = 2 | `"vSIZE"` | array [number] | - | Conditional |
|  | **當 CASTELLATED.SAME_TOP_BOT = false 時** |  |  |  |  |
| (4) | └ 下部 | `"SECT_J"` | object | - | Conditional |
| a | 　└ 斷面名稱 WHEN DATATYPE = 1 | `"SECT_NAME"` | string | - | Conditional |
| b | 　└ H', B', tw', tf', r1' WHEN DATATYPE = 2 | `"vSIZE"` | array [number] | - | Conditional |
| (5) | └ 偏移 · 左上: "LT" · 中上: "CT" · 右上: "RT" · 左中: "LC" · 中心: "CC" · 右中: "RC" · 左下: "LB" · 中下: "CB" · 右下: "RB" | `"OFFSET_PT"` | string (enum) | "CC" | Optional |
| (6) | └ 中心位置 · 形心: 0 · 斷面中心: 1 | `"OFFSET_CENTER"` | integer (enum) | 0 | Optional |
| (7) | └ 使用者偏移參考 · 形心: 0 · 最外纖維: 1 | `"USER_OFFSET_REF"` | integer (enum) | 0 | Optional |
| (8) | └ 水平偏移 · 至最外纖維: 0 · 使用者: 1 | `"HORZ_OFFSET_OPT"` | integer (enum) | 0 | Optional |
| (9) | └ 水平偏移值 WHEN HORZ_OFFSET_OPT = 1 | `"USERDEF_OFFSET_YI"` | number | 0 | Optional |
| (10) | └ 垂直偏移 · 至最外纖維: 0 · 使用者: 1 | `"VERT_OFFSET_OPT"` | integer (enum) | 0 | Optional |
| (11) | └ 垂直偏移值 WHEN VERT_OFFSET_OPT = 1 | `"USERDEF_OFFSET_ZI"` | number | 0 | Optional |
| (12) | └ 考慮剪切變形。 | `"USE_SHEAR_DEFORM"` | boolean | false | Optional |
| 4 | Castellated/Cellular | `"CASTELLATED"` | object | - | **Required** |
| (1) | └ 開孔類型 · Castellated: "CASTELLATED" · Cellular: "CELLULAR" | `"OPENING_TYPE"` | string (enum) | "CASTELLATED" | Optional |
| (2) | └ 上下斷面相同 | `"SAME_TOP_BOT"` | boolean | true | Optional |
| (3) | └ 間距 (S) 範圍: \>= 1.1 × 開孔寬度 (w or D) 範圍: \< 2 × w（Castellated），\<= 2 × D（Cellular） | `"SPACING"` | number | - | **Required** |
|  | **當 OPENING_TYPE = "CASTELLATED" 時** |  |  |  |  |
| (4) | └ 寬度 (w) | `"WIDTH"` | number | - | Conditional |
| (5) | └ 高度 (h) | `"HEIGHT"` | number | - | Conditional |
| (6) | └ 直徑 (D) WHEN OPENING_TYPE = "CELLULAR" | `"DIAMETER"` | number | - | Conditional |
| (7) | └ 首個偏移 (e1) WHEN USE_DEFAULT_OFFSET = false | `"FIRST_OFFSET"` | number | - | Conditional |
| (8) | └ 使用預設值 (=e) | `"USE_DEFAULT_OFFSET"` | boolean | true | Optional |

#### Request Examples — Castellated

**Castellated - 使用者斷面**

```json
{
  "Assign": {
    "10": {
      "SECTTYPE": "CASTELLATED",
      "SECT_NAME": "CB-U400",
      "SECT_BEFORE": {
        "SHAPE": "H",
        "DATATYPE": 2,
        "SECT_I": {
          "vSIZE": [0.4, 0.2, 0.008, 0.013, 0.016]
        },
        "OFFSET_PT": "CC"
      },
      "CASTELLATED": {
        "OPENING_TYPE": "CASTELLATED",
        "SAME_TOP_BOT": true,
        "SPACING": 0.4485,
        "WIDTH": 0.3315,
        "HEIGHT": 0.39,
        "USE_DEFAULT_OFFSET": true
      }
    }
  }
}
```

**Cellular - DB 斷面及首個偏移**

```json
{
  "Assign": {
    "11": {
      "SECTTYPE": "CASTELLATED",
      "SECT_NAME": "CL-H300",
      "SECT_BEFORE": {
        "SHAPE": "H",
        "DATATYPE": 1,
        "SECT_I": {
          "DB_NAME": "KS21",
          "SECT_NAME": "H 300x150x6.5/9"
        },
        "OFFSET_PT": "CC"
      },
      "CASTELLATED": {
        "OPENING_TYPE": "CELLULAR",
        "SAME_TOP_BOT": true,
        "SPACING": 0.39,
        "DIAMETER": 0.3,
        "FIRST_OFFSET": 0.1,
        "USE_DEFAULT_OFFSET": false
      }
    }
  }
}
```

**Castellated - 上下斷面不同**

```json
{
  "Assign": {
    "12": {
      "SECTTYPE": "CASTELLATED",
      "SECT_NAME": "CB-ASYM",
      "SECT_BEFORE": {
        "SHAPE": "H",
        "DATATYPE": 2,
        "SECT_I": {
          "vSIZE": [0.4, 0.2, 0.008, 0.013, 0.016]
        },
        "SECT_J": {
          "vSIZE": [0.4, 0.25, 0.009, 0.016, 0.016]
        },
        "OFFSET_PT": "CC"
      },
      "CASTELLATED": {
        "OPENING_TYPE": "CASTELLATED",
        "SAME_TOP_BOT": false,
        "SPACING": 0.4485,
        "WIDTH": 0.3315,
        "HEIGHT": 0.39
      }
    }
  }
}
```

#### Response Examples — Castellated

**Castellated - 使用者斷面**

```json
{
  "SECT": {
    "10": {
      "SECTTYPE": "CASTELLATED",
      "SECT_NAME": "CB-U400",
      "SECT_BEFORE": {
        "SHAPE": "H",
        "DATATYPE": 2,
        "SECT_I": {
          "vSIZE": [0.4, 0.2, 0.008, 0.013, 0.016]
        },
        "OFFSET_PT": "CC"
      },
      "CASTELLATED": {
        "OPENING_TYPE": "CASTELLATED",
        "SAME_TOP_BOT": true,
        "SPACING": 0.4485,
        "WIDTH": 0.3315,
        "HEIGHT": 0.39,
        "USE_DEFAULT_OFFSET": true
      }
    }
  }
}
```

**Cellular - DB 斷面及首個偏移**

```json
{
  "SECT": {
    "11": {
      "SECTTYPE": "CASTELLATED",
      "SECT_NAME": "CL-H300",
      "SECT_BEFORE": {
        "SHAPE": "H",
        "DATATYPE": 1,
        "SECT_I": {
          "DB_NAME": "KS21",
          "SECT_NAME": "H 300x150x6.5/9"
        },
        "OFFSET_PT": "CC"
      },
      "CASTELLATED": {
        "OPENING_TYPE": "CELLULAR",
        "SAME_TOP_BOT": true,
        "SPACING": 0.39,
        "DIAMETER": 0.3,
        "FIRST_OFFSET": 0.1,
        "USE_DEFAULT_OFFSET": false
      }
    }
  }
}
```

**Castellated - 上下斷面不同**

```json
{
  "SECT": {
    "12": {
      "SECTTYPE": "CASTELLATED",
      "SECT_NAME": "CB-ASYM",
      "SECT_BEFORE": {
        "SHAPE": "H",
        "DATATYPE": 2,
        "SECT_I": {
          "vSIZE": [0.4, 0.2, 0.008, 0.013, 0.016]
        },
        "SECT_J": {
          "vSIZE": [0.4, 0.25, 0.009, 0.016, 0.016]
        },
        "OFFSET_PT": "CC"
      },
      "CASTELLATED": {
        "OPENING_TYPE": "CASTELLATED",
        "SAME_TOP_BOT": false,
        "SPACING": 0.4485,
        "WIDTH": 0.3315,
        "HEIGHT": 0.39
      }
    }
  }
}
```

---

### 12-H. SECT — Combined (`"SECTTYPE": "COMBINED"`)<a id="sect-combined-secttype-combined"></a>

- **Source**: [Section Properties - Combined ↗](https://support.midasuser.com/hc/en-us/articles/35851350827801)

由兩個斷面組合而成的斷面。在 `SECT_I`（Section Data 1）和 `SECT_J`（Section Data 2）中分别指定各斷面，並通過 `DATATYPE` 區分 DB 斷面（1）和使用者尺寸（2）。通用 Key（`SECTTYPE`·`SECT_NAME`·Offset 等）遵循 [通用 Specifications](#specifications-section)。

#### Specifications — Combined

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 通用 · 參見通用頁面 | - | - | - | - |
| 2 | 斷面資料 | `"SECT_BEFORE"` | Object | - | **Required** |
| (1) | └ 資料類型 · DB: 1 · User: 2 | `"DATATYPE"` | Integer | - | **Required** |
|  | **DB 斷面 ²⁾** |  |  |  |  |
| (2) | └ 斷面資料 1 | `"SECT_I"` | Object | - | **Required** |
| i. | 　└ DB 名稱 | `"DB_NAME"` | String | - | **Required** |
| ii. | 　└ DB 斷面名稱 | `"SECT_NAME"` | String | - | **Required** |
| iii. | 　└ 斷面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |
| (3) | └ 斷面資料 2 | `"SECT_J"` | Object | - | **Required** |
| i. | 　└ DB 斷面名稱 | `"SECT_NAME"` | String | - | **Required** |
| ii. | 　└ 斷面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |
|  | **使用者斷面** |  |  |  |  |
| (2) | └ 斷面資料 1 | `"SECT_I"` | Object | - | **Required** |
| i. | 　└ 斷面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |
| (3) | └ 斷面資料 2 | `"SECT_J"` | Object | - | **Required** |
| i. | 　└ 斷面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |

#### ¹⁾ 聯合斷面尺寸表

| 索引 / 形狀 | Data 1 [0] | Data 1 [1] | Data 1 [2] | Data 1 [3] | Data 1 [4] | Data 2 [0] | Data 2 [1] | Data 2 [2] | Data 2 [3] |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `2H` | H' | B' | tw' | tf' | - | H | B | tw | tf |
| `HC1` | H' | B' | tw' | tf' | - | H | B | tw | tf |
| `HC2` | H' | B' | tw' | tf' | - | H | B | tw | tf |
| `HT` | H' | B' | tw' | tf' | - | H | B | tw | tf |
| `2T1` | H' | B' | tw' | tf' | C | H | B | tw | tf |
| `2T2` | H' | B' | tw' | tf' | C | H | B | tw | tf |
| `H2T` | H' | B' | tw' | tf' | - | H | B | tw | tf |
| `WOH` | H' | B' | tw' | tf' | C | H | B | tw | tf |
| `2CW1` | H | B | tw | tf | - | BS | ts | - | - |
| `2CW2` | H | B | tw | tf | - | BS | ts | - | - |
| `1CW1` | H | B | tw | tf | - | BS | ts | - | - |
| `1CW2` | H | B | tw | tf | - | BS | ts | - | - |
| `4L` | H | B | tw | tf | - | C | - | - | - |
| `HP` | H | B | tw1 | tf | - | C | tw2 | - | - |

#### ²⁾ 按 DB 斷面形狀可用的資料

| 索引 / 形狀 | Data 1 `"DB_NAME"` | Data 1 `"SECT_NAME"` | Data 1 `"vSIZE"` | Data 2 `"SECT_NAME"` | Data 2 `"vSIZE"` |
| --- | --- | --- | --- | --- | --- |
| `2H` | O | O | - | O | - |
| `HC1` | O | O | - | O | - |
| `HC2` | O | O | - | O | - |
| `HT` | O | O | - | O | - |
| `2T1` | O | O | O | O | - |
| `2T2` | O | O | O | O | - |
| `H2T` | O | O | - | O | - |
| `WOH` | O | O | O | O | - |
| `2CW1` | O | O | - | - | O |
| `2CW2` | O | O | - | - | O |
| `1CW1` | O | O | - | - | O |
| `1CW2` | O | O | - | - | O |
| `4L` | O | O | - | - | O |
| `HP` | O | O | - | - | O |

#### Request Examples — Combined

官方範例 28 個（形狀 14 種 × DB/User）照錄。

**2H Combined Shape_DB**

```json
{"Assign": {"301": {"SECTTYPE": "COMBINED", "SECT_NAME": "2HCombinedShape_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2H", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H100x50x5/7"}, "SECT_J": {"SECT_NAME": "H100x50x5/7"}}}}}
```

**2H Combined Shape_User**

```json
{"Assign": {"302": {"SECTTYPE": "COMBINED", "SECT_NAME": "2HCombinedShape_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2H", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.1, 0.05, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.1, 0.05, 0.005, 0.007]}}}}}
```

**H-C Combined Shape_DB**

```json
{"Assign": {"303": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-CCombinedShape_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HC1", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H100x50x5/7"}, "SECT_J": {"SECT_NAME": "C75x40x5/7"}}}}}
```

**H-C Combined Shape_User**

```json
{"Assign": {"304": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-CCombinedShape_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HC1", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.1, 0.05, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.075, 0.04, 0.005, 0.007]}}}}}
```

**H-C Combined Shape2_DB**

```json
{"Assign": {"305": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-CCombinedShape2_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HC2", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H100x50x5/7"}, "SECT_J": {"SECT_NAME": "C100x50x5/7.5"}}}}}
```

**H-C Combined Shape2_User**

```json
{"Assign": {"306": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-CCombinedShape2_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HC2", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.1, 0.05, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.1, 0.05, 0.005, 0.0075]}}}}}
```

**H-T Combined Shape_DB**

```json
{"Assign": {"307": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-TCombinedShape_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HT", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "T50x100x6/8"}, "SECT_J": {"SECT_NAME": "H100x50x5/7"}}}}}
```

**H-T Combined Shape_User**

```json
{"Assign": {"308": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-TCombinedShape_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HT", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.05, 0.1, 0.006, 0.008, 0]}, "SECT_J": {"vSIZE": [0.1, 0.05, 0.005, 0.007]}}}}}
```

**2T(Web Opened H)_DB**

```json
{"Assign": {"309": {"SECTTYPE": "COMBINED", "SECT_NAME": "2T(WebOpenedH)_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2T1", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "T50x100x6/8", "vSIZE": [0, 0, 0, 0, 0.08]}, "SECT_J": {"SECT_NAME": "T62.5x125x6.5/9"}}}}}
```

**2T(Web Opened H)_User**

```json
{"Assign": {"310": {"SECTTYPE": "COMBINED", "SECT_NAME": "2T(WebOpenedH)_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2T1", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.05, 0.1, 0.006, 0.008, 0.1]}, "SECT_J": {"vSIZE": [0.0625, 0.125, 0.0065, 0.009]}}}}}
```

**2T(Web Opened H)2_DB**

```json
{"Assign": {"311": {"SECTTYPE": "COMBINED", "SECT_NAME": "2T(WebOpenedH)2_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2T2", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "T50x100x6/8", "vSIZE": [0, 0, 0, 0, 0.05]}, "SECT_J": {"SECT_NAME": "T62.5x60x6/8"}}}}}
```

**2T(Web Opened H)2_User**

```json
{"Assign": {"312": {"SECTTYPE": "COMBINED", "SECT_NAME": "2T(WebOpenedH)2_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2T2", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.05, 0.1, 0.006, 0.008, 0.05]}, "SECT_J": {"vSIZE": [0.0625, 0.06, 0.006, 0.008]}}}}}
```

**H-Shape with 2T or Web_DB**

```json
{"Assign": {"313": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-Shapewith2TorWeb_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "H2T", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H125x60x6/8"}, "SECT_J": {"SECT_NAME": "T62.5x60x6/8"}}}}}
```

**H-Shape with 2T or Web_User**

```json
{"Assign": {"314": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-Shapewith2TorWeb_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "H2T", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.125, 0.06, 0.006, 0.008, 0]}, "SECT_J": {"vSIZE": [0.0625, 0.06, 0.006, 0.008]}}}}}
```

**Web Opend H with Stiff_DB**

```json
{"Assign": {"315": {"SECTTYPE": "COMBINED", "SECT_NAME": "WebOpendHwithStiff_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "WOH", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H125x60x6/8", "vSIZE": [0, 0, 0, 0, 0.05]}, "SECT_J": {"SECT_NAME": "H150x75x5/7"}}}}}
```

**Web Opend H with Stiff_User**

```json
{"Assign": {"316": {"SECTTYPE": "COMBINED", "SECT_NAME": "WebOpendHwithStiff_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "WOH", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.125, 0.06, 0.006, 0.008, 0.05]}, "SECT_J": {"vSIZE": [0.15, 0.075, 0.005, 0.007]}}}}}
```

**2C with Web Plate1_DB**

```json
{"Assign": {"317": {"SECTTYPE": "COMBINED", "SECT_NAME": "2CwithWebPlate1_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2CW1", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "C75x40x5/7"}, "SECT_J": {"SECT_NAME": "", "vSIZE": [0.02, 0.002]}}}}}
```

**2C with Web Plate1_User**

```json
{"Assign": {"318": {"SECTTYPE": "COMBINED", "SECT_NAME": "2CwithWebPlate1_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2CW1", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.075, 0.04, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.02, 0.005, 0, 0]}}}}}
```

**2C with Web Plate2_DB**

```json
{"Assign": {"319": {"SECTTYPE": "COMBINED", "SECT_NAME": "2CwithWebPlate2_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2CW2", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "C75x40x5/7"}, "SECT_J": {"SECT_NAME": "", "vSIZE": [0.09, 0.009]}}}}}
```

**2C with Web Plate2_User**

```json
{"Assign": {"320": {"SECTTYPE": "COMBINED", "SECT_NAME": "2CwithWebPlate2_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "2CW2", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.075, 0.04, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.09, 0.005, 0, 0]}}}}}
```

**C with Web Plate1_DB**

```json
{"Assign": {"321": {"SECTTYPE": "COMBINED", "SECT_NAME": "CwithWebPlate1_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "1CW1", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "C75x40x5/7"}, "SECT_J": {"SECT_NAME": "", "vSIZE": [0.1, 0.01]}}}}}
```

**C with Web Plate1_User**

```json
{"Assign": {"322": {"SECTTYPE": "COMBINED", "SECT_NAME": "CwithWebPlate1_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "1CW1", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.075, 0.04, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.1, 0.02, 0, 0]}}}}}
```

**C with Web Plate2_DB**

```json
{"Assign": {"323": {"SECTTYPE": "COMBINED", "SECT_NAME": "CwithWebPlate2_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "1CW2", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "C75x40x5/7"}, "SECT_J": {"SECT_NAME": "", "vSIZE": [0.08, 0.008]}}}}}
```

**C with Web Plate2_User**

> ⚠️ 官方範例原文的頂層鍵寫作 `"SECT"` 而不是 `"Assign"`（其餘 27 個範例均為 `"Assign"`）。按原文照錄，實際請求時看起來應像其他範例一樣使用 `"Assign"`。

```json
{"SECT": {"324": {"SECTTYPE": "COMBINED", "SECT_NAME": "CwithWebPlate2_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "1CW2", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.075, 0.04, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.08, 0.008, 0, 0]}}}}}
```

**4-Angle_DB**

```json
{"Assign": {"325": {"SECTTYPE": "COMBINED", "SECT_NAME": "4-Angle_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "4L", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "L25x3"}, "SECT_J": {"SECT_NAME": "", "vSIZE": [0.01]}}}}}
```

**4-Angle_User**

```json
{"Assign": {"326": {"SECTTYPE": "COMBINED", "SECT_NAME": "4-Angle_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "4L", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.025, 0.026, 0.003, 0.003, 0]}, "SECT_J": {"vSIZE": [0.01, 0, 0, 0]}}}}}
```

**H-shape with Plate_DB**

```json
{"Assign": {"327": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-shapewithPlate_DB", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HP", "DATATYPE": 1, "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H100x50x5/7"}, "SECT_J": {"SECT_NAME": "", "vSIZE": [0.03, 0.002]}}}}}
```

**H-shape with Plate_User**

```json
{"Assign": {"328": {"SECTTYPE": "COMBINED", "SECT_NAME": "H-shapewithPlate_User", "SECT_BEFORE": {"OFFSET_PT": "CC", "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0, "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0, "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0, "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "SHAPE": "HP", "DATATYPE": 2, "SECT_I": {"vSIZE": [0.1, 0.05, 0.005, 0.007, 0]}, "SECT_J": {"vSIZE": [0.03, 0.002, 0, 0]}}}}}
```

### Python 範例（SECT 全部）

```python
# --- GET: 모든 단면 조회 ---
result = midas_api("GET", "/db/SECT")
sections = result.get("SECT", {})
print(f"정의된 단면 수: {len(sections)}")
for sid, s in sections.items():
    print(f"  {sid}: {s.get('SECT_NAME', '?')} ({s.get('SECTTYPE', '?')})")

# --- POST: H형강 DB 단면 생성 ---
sect_data = {
    "Assign": {
        "1": {
            "SECTTYPE": "DBUSER",
            "SECT_NAME": "H300x150",
            "SECT_BEFORE": {
                "OFFSET_PT": "CC",
                "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
                "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
                "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
                "USE_SHEAR_DEFORM": True, "USE_WARPING_EFFECT": True,
                "SHAPE": "H",
                "DATATYPE": 1,
                "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H300x150x6.5/9"}
            }
        },
        "2": {
            "SECTTYPE": "DBUSER",
            "SECT_NAME": "H400x200",
            "SECT_BEFORE": {
                "OFFSET_PT": "CC",
                "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
                "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
                "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
                "USE_SHEAR_DEFORM": True, "USE_WARPING_EFFECT": True,
                "SHAPE": "H",
                "DATATYPE": 1,
                "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H400x200x8/13"}
            }
        }
    }
}
midas_api("POST", "/db/SECT", sect_data)
```

<!-- om-fields:35808653964185 -->
**OM 原文補充字段 — Section Properties - Common ([35808653964185](https://support.midasuser.com/hc/en-us/articles/35808653964185))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`TYPE`, `Y_VAR`, `Z_VAR`

<!-- /om-fields -->

<!-- om-fields:35809067039513 -->
**OM 原文補充字段 — Section Properties - DB/User ([35809067039513](https://support.midasuser.com/hc/en-us/articles/35809067039513))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| iii. | [GEN Design Feature] Stiffness for Design ²⁾ | `"CF_STIFF_ULS"` | Object | - | Optional |
| (3) | Number of Stiffeners 1 · Box with Stiffener: N1 · Pipe with Stiffener: N | `"CELL_SHAPE"` | Integer | - | **Required** |
| (4) | Number of Stiffeners 2 · Box with Stiffener: N2 | `"CELL_TYPE"` | Integer | - | **Required** |
| 3 | Coating Thickness for Design ²⁾ | `"COAT_THIK"` | Number | 0 | Optional |
| 4 | Type of Forming for Design ²⁾ · Roll Forming: 0 · Other Methods of Forming: 1 | `"FORM_TYPE"` | Integer | 0 | Optional |
| 1 | Stiffness for Design | `"CF_STIFF_ULS"` | Object | - | Optional |
| (1) | Effective Area | `"A_EFF"` | Number | DB | Optional |
| (2) | Net Area | `"A_NET"` | Number | DB | Optional |
| (3) | Moment of Inertia; y-axis | `"LY_EFF"` | Number | DB | Optional |
| (4) | Moment of Inertia; z-axis | `"LZ_EFF"` | Number | DB | Optional |
| (5) | Section modulus; y-axis | `"WY_EFF"` | Number | DB | Optional |
| (6) | Section modulus; z-axis | `"WZ_EFF"` | Number | DB | Optional |
| (7) | Torsional Moment of Inertia | `"LT_EFF"` | Number | DB | Optional |
| (8) | Warping Moment of inertia | `"LW_EFF"` | Number | DB | Optional |
| (9) | Radius of Gyration; y-axis | `"RY_EFF"` | Number | DB | Optional |
| (10) | Radius of Gyration; z-axis | `"RZ_EFF"` | Number | DB | Optional |

<!-- /om-fields -->

<!-- om-fields:35839753881497 -->
**OM 原文補充字段 — Section Properties - Value ([35839753881497](https://support.midasuser.com/hc/en-us/articles/35839753881497))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| ii. | Built-Up Section Check · Not Build-Up: 0 · Build-Up: 1 | `"BUILT_FLAG"` | Integer | 1 | Optional |
| iii. | Inside perimeter length of a hollow section ¹⁾ | `"PERIIN"` | Number | 0 | Optional |
| iv. | Total perimeter of the section ¹⁾ | `"PERIOUT"` | Number | 0 | Optional |
| v. | Section Stiffness ¹⁾ ²⁾ | `"STIFF"` | Object | - | Optional |
| (2) | Number of Cell · Only for R-Octagon | `"CELL_SHAPE"` | Integer |  | **Required** |
| 1 | Section Stiffness | `"STIFF"` | Object | - | Optional |
| (1) | Cross section area | `"AREA"` | Number | 0 | Optional |
| (2) | Effective shear area for shear force in the element's local y-direction | `"ASY"` | Number | 0 | Optional |
| (3) | Effective shear area for shear force in the element's local z-direction | `"ASZ"` | Number | 0 | Optional |
| (4) | Torsional constant about the element's local x-axis | `"RXX"` | Number | 0 | Optional |
| (5) | Moment of Inertia about the element's local y-direction | `"RYY"` | Number | 0 | Optional |
| (6) | Moment of Inertia about the element's local z-direction | `"RZZ"` | Number | 0 | Optional |
| (7) | Distance from the section's neutral axis to the extreme fiber of the element in the local (+)y-direction | `"CYP"` | Number | 0 | Optional |
| (8) | Distance from the section's neutral axis to the extreme fiber of the element in the local (-)y-direction | `"CYM"` | Number | 0 | Optional |
| (9) | Distance from the section's neutral axis to the extreme fiber of the element in the local (+)z-direction | `"CZP"` | Number | 0 | Optional |
| (10) | Distance from the section's neutral axis to the extreme fiber of the element in the local (-)z-direction | `"CZM"` | Number | 0 | Optional |
| (11) | Shear coefficient for the shear force applied in the element's local z-direction | `"QYB"` | Number | 0 | Optional |
| (12) | Shear coefficient for the shear force applied in the element's local y-direction | `"QZB"` | Number | 0 | Optional |
| (13) | Distance from the section's neutral axis to the Location 1, 2, 3, 4 · [y1, y2, y3, y4] | `"Y"` | Array [Number] | 0 | Optional |
| (14) | Distance from the section's neutral axis to the Location 1, 2, 3, 4 · [z1, z2, z3, z4] | `"Z"` | Array [Number] | 0 | Optional |
| (15) | Warping Constant | `"Iw"` | Number | 0 | Optional |
| (16) | Warping function · [w1, w2, w3, w4] | `"W"` | Array [Number] | 0 | Optional |
| (17) | Coefficients to be used to calculate twisting and warping moment · [Cxy1, Cxy2, Cxy3, Cxy4] | `"CXY"` | Array [Number] | 0 | Optional |
| (18) | Coefficients to be used to calculate twisting and warping moment · [Cxz1, Cxz2, Cxz3, Cxz4] | `"CXZ"` | Array [Number] | 0 | Optional |
| (19) | Distance between centroid and shear center in the local y directions | `"YS_YC"` | Number | 0 | Optional |
| (20) | Distance between centroid and shear center in the local z directions | `"ZS_ZC"` | Number | 0 | Optional |
| (21) | Polar moment of inertia | `"IP"` | Number | 0 | Optional |
| (1) | Centroidal distance in ECS y-axis | `"YBAR"` | Number | 0 | Optional |
| (2) | Centroidal distance in ECS z-axis | `"ZBAR"` | Number | 0 | Optional |
| (3) | Plastic section modulus about the element local y-direction | `"ZYY"` | Number | 0 | Optional |
| (4) | Plastic section modulus about the element local z-direction | `"ZZZ"` | Number | 0 | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`IW`

<!-- /om-fields -->

<!-- om-fields:35845378225689 -->
**OM 原文補充字段 — Section Properties - SRC ([35845378225689](https://support.midasuser.com/hc/en-us/articles/35845378225689))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (8) | Assign Steel to be the Reference When Calculating Stiffness of a Composite Section | `"MATL_THERMAL"` | Integer | - | Read Only |
| iii. | [DB Section] Section Name of DB · Only for Rect-Cross H and Rec-Combined T | `"SECT_NAME2"` | String | - | **Required** |
| (11) | [User Section] Number of Stiffeners 1 · SRC-Box/Pipe-Stiffener (N1) | `"CELL_SHAPE"` | Integer | - | **Required** |
| (12) | Number of Stiffeners 2 · SRC-Box-Stiffener (N2) | `"CELL_TYPE"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35851688190105 -->
**OM 原文補充字段 — Section Properties - PSC ([35851688190105](https://support.midasuser.com/hc/en-us/articles/35851688190105))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| v. | PSC-nCELL2 · Slab Width v. Others · Index 0 of "vSIZE_PSC_A" | `"SWIDTH"` | Number | - | Optional |
| (2) | Warping Check for I · Auto: true · User: false | `"WARPING_CHK_AUTO_I"` | Boolean | true | Optional |
| (3) | Warping Check for J · Auto: true · User: false | `"WARPING_CHK_AUTO_J"` | Boolean | true | Optional |
| (4) | Warping Check Position for I · [[ y1, y2, y3, y4, y5, y6 ],[ z1, z2, z3, z4, z5, z6 ]] | `"WARPING_CHK_POS_I"` | Array [Array [Number]] | 0 | Optional |
| (5) | Warping Check Position for J · [[ y1, y2, y3, y4, y5, y6 ],[ z1, z2, z3, z4, z5, z6 ]] | `"WARPING_CHK_POS_J"` | Array [Array [Number]] | 0 | Optional |
| (7) | Web Thickness Value for Torsion of I, J · [i, j] | `"WEB_THICK"` | Array [Number] | 0 | Optional |
| (8) | Web Thickness Check for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"USE_WEB_THICK_SHEAR"` | Array [Array [Boolean] | false | **Required** |
| (9) | Web Thickness Value for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"WEB_THICK_SHEAR"` | Array [Array [Number]] | 0 | Optional |
| (10) | Symmetry Option | `"USE_SYMMETRIC"` | Boolean | false | Optional |
| (11) | Side Hole Option · Only nCELL2 | `"USE_SMALL_HOLE"` | Boolean | false | Optional |
| (12) | Mesh Size Calculation Option | `"USE_USER_DEF_MESHSIZE"` | Boolean | false | Optional |
| (14) | Stiffness Calculation Option | `"USE_USER_INTPUT_STIFF"` | Boolean | - | Optional |
| (15) | Shape Option 1 ²⁾ | `"PSC_OPT1"` | String | - | **Required** |
| (16) | Shape Option 2 ²⁾ | `"PSC_OPT2"` | Integer | - | **Required** |
| (17) | Joint On/Off ³⁾ | `"JOINT"` | Array [Boolean] | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AUTO_SHEAR_CHK_POS`, `SHEAR_CHK`, `USE_AUTO_SHEAR_CHK_POS`

<!-- /om-fields -->

<!-- om-fields:35852806893593 -->
**OM 原文補充字段 — Section Properties - Tapered - DB/User ([35852806893593](https://support.midasuser.com/hc/en-us/articles/35852806893593))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · DB: 1 · User: 2 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35938685208089 -->
**OM 原文補充字段 — Section Properties - Tapered - Value ([35938685208089](https://support.midasuser.com/hc/en-us/articles/35938685208089))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · Value: 3 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| ii. | Inside perimeter length of a hollow section ¹⁾ | `"PERIIN"` | Number | 0 | Optional |
| iii. | Total perimeter of the section ¹⁾ | `"PERIOUT"` | Number | 0 | Optional |
| iv. | Section Stiffness ¹⁾ | `"STIFF"` | Object | - | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AREA`, `ASY`, `ASZ`, `CYM`, `CYP`, `CZM`, `CZP`, `QYB`, `QZB`, `RXX`, `RYY`, `RZZ`, `Y`, `YBAR`, `Z`, `ZBAR`, `ZYY`, `ZZZ`

<!-- /om-fields -->

<!-- om-fields:35938998724377 -->
**OM 原文補充字段 — Section Properties - Composite - PSC ([35938998724377](https://support.midasuser.com/hc/en-us/articles/35938998724377))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (6) | Ratio of Thermal Expansion Coefficient of Steel and Concrete | `"MATL_THERMAL"` | Number | - | **Required** |
| (7) | Multiple Modulus of Elasticity Options | `"USE_MULTI_ELAST"` | Boolean | false | Optional |
| (8) | Long-term Es/Ec | `"LONGTERM_ESEC"` | Number | 0 | Optional |
| (9) | Shrinkage Es/Ec | `"SHRINK_ESEC"` | Number | 0 | Optional |
| (10) | Shape Option 1 ¹⁾ | `"PSC_OPT1"` | String | - | **Required** |
| (11) | Shape Option 2 ¹⁾ | `"PSC_OPT2"` | Integer | - | **Required** |
| (12) | Joint On/Off ¹⁾ | `"JOINT"` | Array [Boolean] | - | **Required** |
| (1) | Slab Dimensions · [Bc, tc, Hh] | `"SLAB"` | Array [Number] | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35939122737689 -->
**OM 原文補充字段 — Section Properties - Composite - Steel ([35939122737689](https://support.midasuser.com/hc/en-us/articles/35939122737689))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Ratio of Thermal Expansion Coefficient of Steel and Concrete | `"MATL_THERMAL"` | Number | - | **Required** |
| (6) | Multiple Modulus of Elasticity Options | `"USE_MULTI_ELAST"` | Boolean | false | Optional |
| (7) | Long-term Es/Ec | `"LONGTERM_ESEC"` | Number | 0 | Optional |
| (8) | Shrinkage Es/Ec | `"SHRINK_ESEC"` | Number | 0 | Optional |
| ii. | [Type 1 (Symmetric Section)] Stiffener ²⁾ | `"STIFFENER"` | Object | - | Optional |
| ii. | [Type 2 (Asymmetric Section)] Symmetric Section Auto Calculation | `"USE_SYM_CALC"` | Boolean | false | Optional |
| iii. | Stiffener ³⁾ | `"SODSTIFF"` | Object | - | Optional |
| (1) | [Type 1 (Symmetric Section)] Slab Dimensions · [Bc, tc, Hh] | `"SLAB"` | Array [Number] | - | **Required** |
| 1 | Stiffener | `"STIFFENER"` | Object | - | Optional |
| (1) | Position of Stiffener · Both: 0 · Left: 1 · Right: 2 | `"POSITION"` | Integer | - | - |
| (2) | Reference of d · Top: 0 · Bottom: 1 | `"REFERENCE_OF_D"` | Integer | - | - |
| (3) | Stiffener Array Count · [N Left, N Right, N Bottom, N Top] | `"STIFF_CNT"` | Array [Integer] | - | - |
| (4) | Stiffener Shape · Insert the data as an object | `"STIFF_SHAPE"` | Array [Object] | - | - |
| ii. | Stiffener Shape Type · Flat: 0 · Tee: 1 · U-Rib: 2 | `"SHAPE_TYPE"` | Integer | - | - |
| iii. | Stiffener Size · Flat: [H, B] · Tee: [H, B, tw, tf] · U-Rib: [H, B1, B2, t, R] | `"SIZE"` | Array [Number] | - | - |
| (5) | Stiffener Top/Bottom/Left/Right · Insert the data as an object | `"STIFF_TOP"` / `"STIFF_BOT"` / `"STIFF_LEFT"` / `"STIFF_RIGHT"` | Array [Object] | - | - |
| iii. | Considering for the Section Property Calculations | `"USE_CALC"` | Boolean | - | - |
| 1 | Stiffener | `"SODSTIFF"` | Object | - | Optional |
| (1) | Number of defined Stiffeners Shape | `"TOSTIFNOS"` | Integer | - | - |
| (2) | Number of defined Stiffeners Positions | `"DECKSTIFFNO"` | Integer | - | - |
| (4) | Stiffener Positions · Insert the data as an object | `"SUB"` | Array [Object] | - | - |
| i. | Deck Positions <strong> · </strong>Steel-Box / Top flange: 0 / Left web: 1 / Right web: 2 / Bottom flange: 3 | `"DECK_POS"` | Integer | - | - |
| ii. | Deck Part · Deck1, Web: 0 · Deck2: 1 · Deck3: 2 | `"DECK_PART"` | Integer | - | - |
| iii. | Reference Positions · Left, Top: 0 · Right, Bottom: 1 | `"REF_POS"` | Integer | - | - |
| iv. | Number of Stiffeners | `"NUM"` | Integer | - | - |
| v. | Deck Name · DECK_POS/DECK_PART: "Deck Name" · Steel Box · Steel-I · Steel-Tub | `"DECK_NAME"` | String | - | - |
| vi. | Number of Stiffeners in a Deck Positions | `"EACHSTIFFNOS"` | Integer | - | - |
| vii. | Stiffeners Data at Positions · Insert the data as an object | `"DATA"` | Array [Object] | - | - |
| - | vii-1. Considering for the section property calculations | `"USE_CALC"` | Boolean | - | - |
| - | vii-3. Stiffener Positions · Top flange/Bottom: 1 · Web/Left: 0 · Web/Right: 1 · Web/Both: 2 · Bottom flange/Top: 0 | `"STIF_POS"` | Number | - | - |
| - | vii-4. Stiffener Shape Name | `"SHAPE_NAME"` | String | - | - |
| - | vii-5. Stiffener Name | `"STIF_NAME"` | String | - | - |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`STIFF`

<!-- /om-fields -->

<!-- om-fields:35939506348697 -->
**OM 原文補充字段 — Section Properties - Steel Girder ([35939506348697](https://support.midasuser.com/hc/en-us/articles/35939506348697))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| - | Symmetric Section Auto Calculation | `"USE_SYM_CALC"` | Boolean | false | Optional |
| - | Stiffener ²⁾ | `"SODSTIFF"` | Object | - | Optional |
| 1 | Stiffener | `"SODSTIFF"` | Object | - | Optional |
| (1) | Number of defined Stiffeners Shape | `"TOSTIFNOS"` | Integer | - | - |
| (2) | Number of defined Stiffeners Positions | `"DECKSTIFFNO"` | Integer | - | - |
| ii. | Stiffener Shape Type · Flat: 0 · Tee: 1 · U-Rib: 2 | `"SHAPE_TYPE"` | Integer | - | - |
| iii. | Stiffener Size · Flat: [H, B] · Tee: [H, B, tw, tf] · U-Rib: [H, B1, B2, t, R] | `"SIZE"` | Array [Number] | - | - |
| (4) | Stiffener Positions · Insert the data as an object | `"SUB"` | Array [Object] | - | - |
| i. | Deck Positions <strong> · </strong>Steel-Box / Top flange: 0 / Left web: 1 / Right web: 2 / Bottom flange: 3 | `"DECK_POS"` | Integer | - | - |
| ii. | Deck Part · Deck1, Web: 0 · Deck2: 1 · Deck3: 2 | `"DECK_PART"` | Integer | - | - |
| iii. | Reference Positions · Left, Top: 0 · Right, Bottom: 1 | `"REF_POS"` | Integer | - | - |
| iv. | Number of Stiffeners | `"NUM"` | Integer | - | - |
| v. | Deck Name · DECK_POS/DECK_PART: "Deck Name" · Steel Box · Steel-I · Steel-Tub | `"DECK_NAME"` | String | - | - |
| vi. | Number of Stiffeners in a Deck Positions | `"EACHSTIFFNOS"` | Integer | - | - |
| vii. | Stiffeners Data at Positions · Insert the data as an object | `"DATA"` | Array [Object] | - | - |
| - | vii-1. Considering for the section property calculations | `"USE_CALC"` | Boolean | - | - |
| - | vii-3. Stiffener Positions · Top flange/Bottom: 1 · Web/Left: 0 · Web/Right: 1 · Web/Both: 2 · Bottom flange/Top: 0 | `"STIF_POS"` | Number | - | - |
| - | vii-4. Stiffener Shape Name | `"SHAPE_NAME"` | String | - | - |
| - | vii-5. Stiffener Name | `"STIF_NAME"` | String | - | - |

<!-- /om-fields -->

<!-- om-fields:35941360898713 -->
**OM 原文補充字段 — Section Properties - Tapered - PSC ([35941360898713](https://support.midasuser.com/hc/en-us/articles/35941360898713))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · PSC: 11 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| v. | PSC-nCELL2 · Slab Width v. Others · Index 0 of "vSIZE_PSC_A" | `"SWIDTH"` | Number | - | Optional |
| (6) | Warping Check for I · Auto: true · User: false | `"WARPING_CHK_AUTO_I"` | Boolean | true | Optional |
| (7) | Warping Check for J · Auto: true · User: false | `"WARPING_CHK_AUTO_J"` | Boolean | true | Optional |
| (8) | Warping Check Position for I · [[ y1, y2, y3, y4, y5, y6 ],[ z1, z2, z3, z4, z5, z6 ]] | `"WARPING_CHK_POS_I"` | Array [Array [Number]] | 0 | Optional |
| (9) | Warping Check Position for J · [[ y1, y2, y3, y4, y5, y6 ],[ z1, z2, z3, z4, z5, z6 ]] | `"WARPING_CHK_POS_J"` | Array [Array [Number]] | 0 | Optional |
| (11) | Web Thickness Value for Torsion of I, J · [i, j] | `"WEB_THICK"` | Array [Number] | 0 | Optional |
| (12) | Web Thickness Check for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"USE_WEB_THICK_SHEAR"` | Array [Array [Boolean]] | false | **Required** |
| (13) | Web Thickness Value for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"WEB_THICK_SHEAR"` | Array [Array [Number]] | 0 | Optional |
| (14) | Symmetry Option | `"USE_SYMMETRIC"` | Boolean | false | Optional |
| (15) | Side Hole Option · Only nCELL2 | `"USE_SMALL_HOLE"` | Boolean | false | Optional |
| (16) | Mesh Size Calculation Option | `"USE_USER_DEF_MESHSIZE"` | Boolean | false | Optional |
| (18) | Stiffness Calculation Option | `"USE_USER_INTPUT_STIFF"` | Boolean | - | Optional |
| (19) | Shape Option 1 ¹⁾ | `"PSC_OPT1"` | String | - | **Required** |
| (20) | Shape Option 2 ¹⁾ | `"PSC_OPT2"` | Integer | - | **Required** |
| (21) | Joint On/Off ¹⁾ | `"JOINT"` | Array [Boolean] | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AUTO_SHEAR_CHK_POS`, `MESHSIZE`, `SHEAR_CHK`, `USE_AUTO_SHEAR_CHK_POS`

<!-- /om-fields -->

<!-- om-fields:35941514067225 -->
**OM 原文補充字段 — Section Properties - Tapered - Composite PSC ([35941514067225](https://support.midasuser.com/hc/en-us/articles/35941514067225))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · PSC-I: 12 · PSC-T: 13 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| (9) | Ratio of Thermal Expansion Coefficient of Steel and Concrete | `"MATL_THERMAL"` | Number | - | **Required** |
| (10) | Multiple Modulus of Elasticity Options | `"USE_MULTI_ELAST"` | Boolean | false | Optional |
| (11) | Long-term Es/Ec | `"LONGTERM_ESEC"` | Number | 0 | Optional |
| (12) | Shrinkage Es/Ec | `"SHRINK_ESEC"` | Number | 0 | Optional |
| (13) | Shape Option 1 ¹⁾ | `"PSC_OPT1"` | String | - | **Required** |
| (14) | Shape Option 2 ¹⁾ | `"PSC_OPT2"` | Integer | - | **Required** |
| (15) | Joint On/Off ¹⁾ | `"JOINT"` | Array [Boolean] | - | **Required** |
| (1) | Slab Dimensions · [Bc, tc, Hh] | `"SLAB"` | Array [Number] | - | **Required** |
| i. | Built-Up Section · 1 | `"BUILT_FLAG"` | Integer | - | **Required** |
| 4 | Section Specifications - J | `"COMPOSITE_J"` | Object | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`USE_SYMMETRIC`

<!-- /om-fields -->

<!-- om-fields:35941644806553 -->
**OM 原文補充字段 — Section Properties - Tapered - Composite Steel ([35941644806553](https://support.midasuser.com/hc/en-us/articles/35941644806553))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · Steel-Box: 9 · Steel-I: 10 · Steel-Tub: 16 · Steel-Box: 19 · Steel-I: 20 · Steel-Tub: 21 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| (8) | Ratio of Thermal Expansion Coefficient of Steel and Concrete | `"MATL_THERMAL"` | Number | - | **Required** |
| (9) | Multiple Modulus of Elasticity Options | `"USE_MULTI_ELAST"` | Boolean | false | Optional |
| (10) | Long-term Es/Ec | `"LONGTERM_ESEC"` | Number | 0 | Optional |
| (11) | Shrinkage Es/Ec | `"SHRINK_ESEC"` | Number | 0 | Optional |
| ii. | [Type 1 (Symmetric Section)] Stiffener ¹⁾ | `"STIFFENER"` | Object | - | Optional |
| ii. | [Type 2 (Asymmetric Section)] Symmetric Section Auto Calculation | `"USE_SYM_CALC"` | Boolean | false | Optional |
| iii. | Stiffener ¹⁾ | `"SODSTIFF"` | Object | - | Optional |
| (1) | [Type 1 (Symmetric Section)] Slab Dimensions · [Bc, tc, Hh] | `"SLAB"` | Array [Number] | - | **Required** |
| i. | Built-Up Section · 1 | `"BUILT_FLAG"` | Integer | - | **Required** |
| ii. | Built-Up Section · 1 | `"BUILT_FLAG"` | Integer | - | **Required** |
| 4 | Section Specifications - J | `"COMPOSITE_J"` | Object | - | **Required** |
| (2) | Symmetric Section Auto Calculation | `"USE_SYM_CALC"` | Boolean | false | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`DATA`, `DECKSTIFFNO`, `DECK_NAME`, `DECK_PART`, `DECK_POS`, `EACHSTIFFNOS`, `NUM`, `POSITION`, `REFERENCE_OF_D`, `REF_POS`, `SHAPE_NAME`, `SHAPE_TYPE`, `SIZE`, `STIFF`, `STIFF_BOT`, `STIFF_CNT`, `STIFF_LEFT`, `STIFF_RIGHT`, `STIFF_SHAPE`, `STIFF_TOP`, `STIF_NAME`, `STIF_POS`, `SUB`, `TOSTIFNOS`, `USE_CALC`

<!-- /om-fields -->

<!-- om-fields:35941809011225 -->
**OM 原文補充字段 — Section Properties - Tapered - Steel Girder ([35941809011225](https://support.midasuser.com/hc/en-us/articles/35941809011225))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · Steel Box: 17 · Steel I: 18 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| - | Symmetric Section Auto Calculation | `"USE_SYM_CALC"` | Boolean | false | Optional |
| - | Stiffener ¹⁾ | `"SODSTIFF"` | Object | - | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`DATA`, `DECKSTIFFNO`, `DECK_NAME`, `DECK_PART`, `DECK_POS`, `EACHSTIFFNOS`, `NUM`, `REF_POS`, `SHAPE_NAME`, `SHAPE_TYPE`, `SIZE`, `STIF_NAME`, `STIF_POS`, `SUB`, `TOSTIFNOS`, `USE_CALC`

<!-- /om-fields -->

<!-- om-fields:39233604772633 -->
**OM 原文補充字段 — Section Properties - PSC Value ([39233604772633](https://support.midasuser.com/hc/en-us/articles/39233604772633))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| ii. | Inside perimeter length of a hollow section ¹⁾ | `"PERIIN"` | Number | 0 | Optional |
| iii. | Total perimeter of the section ¹⁾ | `"PERIOUT"` | Number | 0 | Optional |
| iv. | Section Stiffness ¹⁾ | `"STIFF"` | Object | - | Optional |
| vi. | Outer Polygon ²⁾ | `"OUTER_POLYGON"` | Array [Object] | - | **Required** |
| vii. | Inner Polygon ²⁾ · for inner hole | `"INNER_POLYGON"` | Array [Object] | - | Optional |
| (2) | Shear Check | `"SHEAR_CHK"` | Boolean | false | Optional |
| (3) | Position Value for Shear check of I, J · [[Zi1, Zi2, Zi3], [Zj1, Zj2, Zj3]] | `"SHEAR_CHK_POS"` | Array [Array [Number]] | 0 | Optional |
| (4) | Qy Check for Shear of I, J · [[Qi1, Qi2, Qi3], [Qj1, Qj2, Qj3]] | `"USE_AUTO_QY"` | Array [Array [Boolean]] | false | Optional |
| (5) | Qy Value for Shear of I, J · [[Qi1, Qi2, Qi3], [Qj1, Qj2, Qj3]] | `"AUTO_QY"` | Array [Array [Number]] | 0 | Optional |
| (6) | Web Thickness Value for Torsion of I, J · [i, j] | `"WEB_THICK"` | Array [number] | 0 | Optional |
| (7) | Web Thickness Check for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"USE_WEB_THICK_SHEAR"` | Array [Array [Boolean]] | false | Optional |
| (8) | Web Thickness Value for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"WEB_THICK_SHEAR"` | Array [Array [Number]] | 0 | Optional |
| 1 | Outer Polygon | `"OUTER_POLYGON"` | Array [Object] | - | **Required** |
| (1) | Vertex Data | `"Vertex"` | Array [Object] | - | **Required** |
| i. | X-Coordinate | `"X"` | Number | - | **Required** |
| ii. | Y-Coordinate | `"Y"` | Number | - | **Required** |
| 2 | Inner Polygon | `"INNER_POLYGON"` | Array [Object] | - | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AREA`, `ASY`, `ASZ`, `BUILT_FLAG`, `CXY`, `CXZ`, `CYM`, `CYP`, `CZM`, `CZP`, `IP`, `IW`, `QYB`, `QZB`, `RXX`, `RYY`, `RZZ`, `VERTEX`, `W`, `YBAR`, `YS_YC`, `Z`, `ZBAR`, `ZS_ZC`, `ZYY`, `ZZZ`

<!-- /om-fields -->

<!-- om-fields:39233752695321 -->
**OM 原文補充字段 — Section Properties - Tapered - PSC Value ([39233752695321](https://support.midasuser.com/hc/en-us/articles/39233752695321))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (2) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| ii. | Inside perimeter length of a hollow section ¹⁾ | `"PERIIN"` | Number | 0 | Optional |
| iii. | Total perimeter of the section ¹⁾ | `"PERIOUT"` | Number | 0 | Optional |
| iv. | Section Stiffness ¹⁾ | `"STIFF"` | Object | - | Optional |
| vi. | Outer Polygon ²⁾ | `"OUTER_POLYGON"` | Array [Object] | - | **Required** |
| vii. | Inner Polygon ²⁾ · for inner hole | `"INNER_POLYGON"` | Array [Object] | - | Optional |
| (5) | Shear Check | `"SHEAR_CHK"` | Boolean | false | Optional |
| (6) | Position Value for Shear check of I, J · [[Zi1, Zi2, Zi3], [Zj1, Zj2, Zj3]] | `"SHEAR_CHK_POS"` | Array [Array [Number]] | 0 | Optional |
| (7) | Qy Check for Shear of I, J · [[Qi1, Qi2, Qi3], [Qj1, Qj2, Qj3]] | `"USE_AUTO_QY"` | Array [Array [Boolean]] | false | Optional |
| (8) | Qy Value for Shear of I, J · [[Qi1, Qi2, Qi3], [Qj1, Qj2, Qj3]] | `"AUTO_QY"` | Array [Array [Number]] | 0 | Optional |
| (9) | Web Thickness Value for Torsion of I, J · [i, j] | `"WEB_THICK"` | Array [number] | 0 | Optional |
| (10) | Web Thickness Check for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"USE_WEB_THICK_SHEAR"` | Array [Array [Boolean]] | false | Optional |
| (11) | Web Thickness Value for Shear of I, J · [[ti1, ti2, ti3], [tj1, tj2, tj3]] | `"WEB_THICK_SHEAR"` | Array [Array [Number]] | 0 | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AREA`, `ASY`, `ASZ`, `BUILT_FLAG`, `CXY`, `CXZ`, `CYM`, `CYP`, `CZM`, `CZP`, `Calc_OPT`, `IP`, `IW`, `QYB`, `QZB`, `RXX`, `RYY`, `RZZ`, `VERTEX`, `W`, `X`, `Y`, `YBAR`, `YS_YC`, `Z`, `ZBAR`, `ZS_ZC`, `ZYY`, `ZZZ`

<!-- /om-fields -->


---

## 13. `/db/THIK`<a id="db-thik"></a>

> **Thickness** — 定義板（Plate/Wall）單元的厚度。支持 Value 和 Stiffened（加勁板）共 4 種子類型。

- **URL**: `{base url}/db/THIK`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Thickness - Value ↗](https://support.midasuser.com/hc/en-us/articles/35942236652697)

### JSON Schema

```json
{
  "THIK": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":   { "description": "Name",       "type": "string" },
      "TYPE":   { "description": "Type",       "type": "string" },
      "STYPE":  { "description": "Sub Type",   "type": "string" },
      "bINOUT": { "description": "Thick Type", "type": "boolean" },
      "T_IN":   { "description": "Thick In",   "type": "number" },
      "T_OUT":  { "description": "Thick Out",  "type": "number" },
      "OFFSET": { "description": "Offset",     "type": "integer" },
      "O_VALUE":{ "description": "Offset Value","type": "number" }
    }
  }
}
```

### Specifications — Value (`"TYPE": "VALUE"`)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 厚度名稱 | `"NAME"` | String | - | **Required** |
| 2 | 厚度類型 • 數值: `"VALUE"` • 加勁: `"STIFFENED"` | `"TYPE"` | String | - | **Required** |
| 3 | 平面 · 面內與面外: false · 面內 / 面外: true | `"bINOUT"` | Boolean | false | Optional |
| 4 | 面內厚度 | `"T_IN"` | Number | - | **Required** |
| 5 | 面外厚度（當 `"bINOUT"` 為 true 時） | `"T_OUT"` | Number | - | Required |
| 6 | 板偏移選項 • 無: 0 • 厚度比: 1 • 數值: 2 | `"OFFSET"` | Integer | 0 | Optional |
| 7 | 局部 z 方向偏移值 · 當 "OFFSET" 為 1 或 2 時 | `"O_VALUE"` | Number | 0 | Optional |

### Specifications — Stiffened DB (`"STYPE": "DB"`)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 厚度類型 · 數值: "VALUE" · 加勁: "STIFFENED" | `"TYPE"` | String | - | **Required** |
| 2 | 加勁厚度子類型 • 數值: `"VALUE"` • 使用者: `"USER"` • DB: `"DB"` | `"STYPE"` | String | - | **Required** |
| 3 | 肋位置 • `"LOWER"` • `"UPPER"` | `"RIB_POS"` | String | - | **Required** |
| 4 | 已定義加勁肋 | `"SECTION"` | Object | - | **Required** |
| (1) | 厚度 | `"THIKNESS"` | Number | - | **Required** |
| (2) | DB 名稱 ²⁾ | `"DBNAME"` | String | - | **Required** |
| (3) | XZ 斷面 | `"XZ"` | Object | - | **Required** |
| i | 使用附著肋 | `"bRIB"` | Boolean | false | Optional |
| ii | 形狀 | `"SHAPE"` | String | - | **Required** |
| iii | 斷面名稱 | `"NAME"` | String | - | **Required** |
| iv | 肋間距 | `"DIST"` | Number | - | **Required** |

### Request Body 範例

#### Value 厚度

```json
{
  "Assign": {
    "1": {
      "NAME": "T200",
      "TYPE": "VALUE",
      "bINOUT": false,
      "T_IN": 0.20,
      "T_OUT": 0,
      "O_VALUE": 0
    }
  }
}
```

#### Stiffened DB 厚度

```json
{
  "Assign": {
    "101": {
      "NAME": "Stiff_DB",
      "TYPE": "STIFFENED",
      "STYPE": "DB",
      "RIB_POS": "LOWER",
      "SECTION": {
        "THIKNESS": 0.012,
        "DBNAME": "KS21",
        "XZ": { "bRIB": true, "SHAPE": "C", "NAME": "C75x40x5/7", "DIST": 0.4 }
      }
    }
  }
}
```

### Python 範例

```python
# --- GET: 두께 전체 조회 ---
result = midas_api("GET", "/db/THIK")
thiks = result.get("THIK", {})
print(f"정의된 두께 수: {len(thiks)}")

# --- POST: Value 두께 생성 ---
thik_data = {
    "Assign": {
        "1": {"NAME": "T150", "TYPE": "VALUE", "bINOUT": False, "T_IN": 0.15, "T_OUT": 0, "O_VALUE": 0},
        "2": {"NAME": "T200", "TYPE": "VALUE", "bINOUT": False, "T_IN": 0.20, "T_OUT": 0, "O_VALUE": 0},
        "3": {"NAME": "T250", "TYPE": "VALUE", "bINOUT": False, "T_IN": 0.25, "T_OUT": 0, "O_VALUE": 0},
    }
}
midas_api("POST", "/db/THIK", thik_data)
```

<!-- om-fields:35942342783769 -->
**OM 原文補充字段 — Thickness - Stiffened DB ([35942342783769](https://support.midasuser.com/hc/en-us/articles/35942342783769))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | YZ Section | `"YZ"` | Object | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35942603029401 -->
**OM 原文補充字段 — Thickness - Stiffened User ([35942603029401](https://support.midasuser.com/hc/en-us/articles/35942603029401))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| - | iv) Size | `"SIZE"` | Array [Number] | - | **Required** |
| (3) | YZ Section | `"YZ"` | Object | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35942739673369 -->
**OM 原文補充字段 — Thickness - Stiffened Value ([35942739673369](https://support.midasuser.com/hc/en-us/articles/35942739673369))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Thickness weight data of plate element | `"WEIGHT"` | Number | - | **Required** |
| v. | Distance from the neutral axis to the extreme fiber of the rib | `"HL"` | Number | - | Optional |
| (3) | YZ SECT | `"YZ"` | Object | - | Optional |
| - | v) Hl: Distance from the neutral axis to the extreme fiber of the rib | `"HL"` | Number | - | Optional |

<!-- /om-fields -->


---

## 14. `/db/TSGR`<a id="db-tsgr"></a>

> **Tapered Group** — 定義變斷面組。設置線性（Linear）或多項式（Polynomial）斷面變化。

- **URL**: `{base url}/db/TSGR`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Tapered Group ↗](https://support.midasuser.com/hc/en-us/articles/35942955627673)

### JSON Schema

```json
{
  "TSGR": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":     { "description": "Group Name",                     "type": "string" },
      "ELEMLIST": { "description": "Element Key List",               "type": "array", "items": {"type": "integer"} },
      "ZVAR":     { "description": "Section shape z-axis variation", "type": "string" },
      "YVAR":     { "description": "Section shape y-axis variation", "type": "string" },
      "ZEXP":     { "description": "Z axis Exponent",                "type": "number" },
      "ZFROM":    { "description": "Z axis Symmetric Plane",         "type": "string" },
      "ZDIST":    { "description": "Z axis Symmetric Distance",      "type": "number" },
      "YEXP":     { "description": "Y axis Exponent",                "type": "number" },
      "YFROM":    { "description": "Y axis Symmetric Plane",         "type": "string" },
      "YDIST":    { "description": "Y axis Symmetric Distance",      "type": "number" }
    }
  }
}
```

### Specifications

> ⚠️ **2026-08-25 複核補充：** 缺少 Y 軸多項式系列字段（`YEXP`/`YFROM`/`YDIST`），已與 Z 軸對稱補充（文章 id `35942955627673`）。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 變斷面組名稱 | `"NAME"` | String | - | **Required** |
| 2 | 單元號 | `"ELEMLIST"` | Array[Integer] | - | **Required** |
| 3 | 斷面形狀變化 · 線性: "LINEAR" · 多項式: "POLY" | `"ZVAR"` | String | - | **Required** |
| 4 | 斷面形狀變化 · 線性: "LINEAR" · 多項式: "POLY" | `"YVAR"` | String | - | **Required** |
| 5 (ZVAR=POLY) | [當斷面形狀變化 "YVAR"、"ZVAR" 為 "POLY"（多項式）時] Z 軸 - 指數 | `"ZEXP"` | Number | - | **Required** |
| 6 (ZVAR=POLY) | [當斷面形狀變化 "YVAR"、"ZVAR" 為 "POLY"（多項式）時] Z 軸 - 距 i 端或 j 端的對稱面 · "i" or "j" | `"ZFROM"` | String | `"i"` | Optional |
| 7 (ZVAR=POLY) | [當斷面形狀變化 "YVAR"、"ZVAR" 為 "POLY"（多項式）時] Z 軸 - 對稱面距離 (m) | `"ZDIST"` | Number | 0 | Optional |
| 8 (YVAR=POLY) | Y 軸指數 | `"YEXP"` | Number | - | **Required** |
| 9 (YVAR=POLY) | Y 軸距 i 端或 j 端的對稱面 | `"YFROM"` | String | `"i"` | Optional |
| 10 (YVAR=POLY) | Y 軸對稱面距離 (m) | `"YDIST"` | Number | 0 | Optional |

### Request Body

```json
{
  "Assign": {
    "1": { "NAME": "LinearGroup", "ELEMLIST": [1, 2, 3], "ZVAR": "LINEAR", "YVAR": "LINEAR" },
    "2": { "NAME": "PolyGroup",   "ELEMLIST": [4, 5, 6], "ZVAR": "POLY",   "YVAR": "LINEAR", "ZEXP": 2.0, "ZFROM": "i", "ZDIST": 0 }
  }
}
```

### Python 範例

```python
tsgr_data = {
    "Assign": {
        "1": {
            "NAME": "Haunch_Linear",
            "ELEMLIST": [10, 11, 12, 13],
            "ZVAR": "LINEAR",
            "YVAR": "LINEAR"
        }
    }
}
midas_api("POST", "/db/TSGR", tsgr_data)
```

---

## 15. `/db/SECF`<a id="db-secf"></a>

> **Section Manager – Stiffness** — 分配斷面勁度修正係數。按施工階段、地震、設計等各組設置勁度比例。

- **URL**: `{base url}/db/SECF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Stiffness ↗](https://support.midasuser.com/hc/en-us/articles/35943174833177)

### Specifications

> ⚠️ **2026-08-25 複核補充：** 變斷面（Tapered）J 端係數 11 個字段（`W_SF`·`IPART`·`bDiffIJ`· `J1`~`J8`）完全缺失（文章 id `35943174833177`）。J 端字段的命名規則與 I 端不同，不是 `AREA_SF_J`，而是 **`J1`~`J8`**（依次為 Area/Asy/Asz/Ixx/Iyy/Izz/Weight/Warping），因此按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 勁度 · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 面積 - I 部分 | `"AREA_SF"` | Number | 1 | Optional |
| (4) | Asy - I 部分 | `"ASY_SF"` | Number | 1 | Optional |
| (5) | Asz - I 部分 | `"ASZ_SF"` | Number | 1 | Optional |
| (6) | Ixx - I 部分 | `"IXX_SF"` | Number | 1 | Optional |
| (7) | Iyy - I 部分 | `"IYY_SF"` | Number | 1 | Optional |
| (8) | Izz - I 部分 | `"IZZ_SF"` | Number | 1 | Optional |
| (9) | 重量 - I 部分 | `"WGT_SF"` | Number | 1 | Optional |
| (10) | 翹曲比例係數 (I) | `"W_SF"` | Number | 1 | Optional |
| (11) | 用于組合斷面 · Before 開, After 關: 1 · Before 關, After 開: 2 · Before 開, After 開: 3 | `"IPART"` | Integer | 1 | Optional |
| (12) | [用于變斷面] J 部分啟用選項 | `"bDiffIJ"` | Boolean | `true` | Optional |
| (13) | 面積比例係數（J，變斷面） | `"J1"` | Number | 1 | Optional |
| (14) | [用于變斷面] Asy - J 部分 | `"J2"` | Number | 1 | Optional |
| (15) | [用于變斷面] Asz - J 部分 | `"J3"` | Number | 1 | Optional |
| (16) | [用于變斷面] Ixx - J 部分 | `"J4"` | Number | 1 | Optional |
| (17) | [用于變斷面] Iyy - J 部分 | `"J5"` | Number | 1 | Optional |
| (18) | [用于變斷面] Izz - J 部分 | `"J6"` | Number | 1 | Optional |
| (19) | [用于變斷面] 重量 - J 部分 | `"J7"` | Number | 1 | Optional |
| (20) | 翹曲比例係數 (J) | `"J8"` | Number | 1 | Optional |

### Request Body

```json
{
  "Assign": {
    "9001": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Creep716",
        "AREA_SF": 2.61, "ASY_SF": 3.25, "ASZ_SF": 1.09,
        "IXX_SF": 1.39, "IYY_SF": 1.52, "IZZ_SF": 1.0,
        "WGT_SF": 1.0
      }]
    }
  }
}
```

### Python 範例

```python
# 균열 단면 강성 저감 (콘크리트 보: Izz = 0.35)
secf_data = {
    "Assign": {
        "5": {
            "ITEMS": [{
                "ID": 1,
                "GROUP_NAME": "Seismic",
                "AREA_SF": 1.0, "ASY_SF": 1.0, "ASZ_SF": 1.0,
                "IXX_SF": 1.0, "IYY_SF": 0.70, "IZZ_SF": 0.35,
                "WGT_SF": 1.0
            }]
        }
    }
}
midas_api("POST", "/db/SECF", secf_data)
```

---

## 16. `/db/RPSC`<a id="db-rpsc"></a>

> **Section Manager – Reinforcements** — 設置 PSC/RC 斷面的鋼筋配筋資料。鍵為斷面 ID。

- **URL**: `{base url}/db/RPSC`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Reinforcements ↗](https://support.midasuser.com/hc/en-us/articles/35943227821465)

### ADDITIONAL — 縱向鋼筋結構修訂（2026-11-25 官方更新）

> - 縱向鋼筋不再位于頂層 `"MBAR_ITEMS"`，而是 **`"MBARS"[].MBAR_ITEMS`** 結構。
> - `"OPT_CRACKED"` 由 Required 改為 Optional，並新增 `"CONTRIBUTION_FACTOR"`。
> - `"LBAR_INC_FC"` 類型由 Integer(`0`/`1`) 改為 Boolean。
> - 在 PUT 中發送 `"MBARS": []`，或不含 `MBAR_ITEMS` 的物件（`{}`，GET 回應形式）時，該斷面現有的縱向鋼筋將被保留。要刪除請發送 `{"MBAR_ITEMS": []}`。僅修改抗剪鋼筋時，發送上述三種形式中的任意一種即可。
>
> 以官方文檔為准。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | I/J 端縱向鋼筋相同 | `"OPT_MBAR_J"` | Boolean | - | **Required** |
| 2 | I/J 端抗剪鋼筋相同 | `"OPT_SBAR_J"` | Boolean | - | **Required** |
| 3 | 開裂斷面 僅對組合斷面顯示。省略時保留已存儲的值（新記錄為 false）。 | `"OPT_CRACKED"` | Boolean | - | Optional |
| 4 | 混凝土貢獻係數 僅適用于鋼組合 Type 2 斷面。當 OPT_CRACKED 為 true 時應用（否則重置為 1）。 | `"CONTRIBUTION_FACTOR"` | Number | `1` | Optional |
| 5 | 抗剪鋼筋項 約束: · 項數: 1 ~ 2 Index 0: i 斷面, Index 1: j 斷面（當 OPT_SBAR_J 為 false 時） | `"SBAR_ITEMS"` | Array[Object] | - | **Required** |
| 6 | 縱向鋼筋 約束: · 項數: 0 ~ 2 Index 0: i 斷面, Index 1: j 斷面（當 OPT_MBAR_J 為 false 時）。PUT 時，[] 或不含 MBAR_ITEMS 的物件（{}，如 GET 返回）將保留該斷面現有的縱向鋼筋。 | `"MBARS"` | Array[Object] | - | **Required** |
| 6.1 | └ 縱向鋼筋項 約束: · 項數: 最少 0 省略時保留該斷面現有鋼筋 (PUT)。[] 則刪除。 | `"MBAR_ITEMS"` | Array[Object] | - | Optional |

#### `SBAR_ITEMS[]` — 抗剪鋼筋

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | 斜向鋼筋 | `"OPT_DR"` | Boolean | `false` | Optional |
| (2) | [當 "OPT_DR" 為 true 時] [DR] 間距 | `"DR_PITCH"` | Number | - | **Required** |
| (3) | [當 "OPT_DR" 為 true 時] [DR] 角度 | `"DR_THETA"` | Number | `0` | Optional |
| (4) | [當 "OPT_DR" 為 true 時] [DR] 面積 | `"DR_AW"` | Number | - | **Required** |
| (5) | 腹板用鋼筋 | `"OPT_SBW"` | Boolean | `false` | Optional |
| (6) | [當 "OPT_SBW" 為 true 時] [SBW] 間距 | `"SBW_PITCH"` | Number | - | **Required** |
| (7) | [當 "OPT_SBW" 為 true 時] [SBW] 角度 | `"SBW_ANGLE"` | Number | `90` | Optional |
| (8) | [當 "OPT_SBW" 為 true 時] [SBW] 面積 | `"SBW_AP"` | Number | - | **Required** |
| (9) | [當 "OPT_SBW" 為 true 時] [SBW] 預加力 | `"SBW_PS"` | Number | - | **Required** |
| (10) | [當 "OPT_SBW" 為 true 時] [SBW] 抗剪折減係數 | `"SBW_FACTOR"` | Number | `1` | Optional |
| (11) | 抗扭鋼筋 | `"OPT_TR"` | Boolean | `false` | Optional |
| (12) | [當 "OPT_TR" 為 true 時] [TR] 間距 | `"TR_PITCH"` | Number | - | **Required** |
| (13) | [當 "OPT_TR" 為 true 時] [TR] 面積（腹板） | `"TR_AWT"` | Number | - | **Required** |
| (14) | [當 "OPT_TR" 為 true 時] [TR] 面積（縱向） | `"TR_ALT"` | Number | - | **Required** |
| (15) | 箍筋 | `"OPT_SR"` | Boolean | `false` | Optional |
| (16) | [當 "OPT_SR" 為 true 時] [SR] 間距 | `"SR_PITCH"` | Number | - | **Required** |
| (17) | [當 "OPT_SR" 為 true 時] [SR] 面積 | `"SR_AW"` | Number | - | **Required** |
| (18) | 封閉箍筋 | `"OPT_LBAR_FLG"` | Boolean | `false` | Optional |
| (19) | [當 "OPT_LBAR_FLG" 為 true 時] 保護層厚度 | `"LBAR_THICK"` | Number | - | **Required** |
| (20) | 包含翼緣/懸臂 | `"LBAR_INC_FC"` | Boolean | `false` | Optional |

> 官方 JSON Schema 約束：`DR_PITCH`·`DR_AW`·`SBW_PITCH`·`SBW_AP`·`SBW_PS`·`SBW_FACTOR`·`TR_PITCH`·`TR_AWT`·`TR_ALT`·`SR_PITCH`·`SR_AW`·`LBAR_THICK` 在 Schema 的條件（`if`/`then`）塊中為 `"exclusiveMinimum": 0`（必須大于 0）。

#### `MBARS[].MBAR_ITEMS[]` — 縱向鋼筋

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | [General] 斷面位置 - I / J · I: "I" · J: "J" | `"IJ"` | String | - | **Required** |
| (2) | [General] 鋼筋名稱 約束: · 長度: 最小 1 必須是模型混凝土鋼筋規範中的鋼筋名稱（例如 D16, #5）。否則請求將被拒絕。 | `"NAME"` | String | - | **Required** |
| (3) | [General] 參考 Y · 形心: "0" · 左: "1" | `"REF_Y"` | Integer | - | **Required** |
| (4) | [General] 距 Y 方向參考點的距離 | `"Y"` | Number | `0` | Optional |
| (5) | [General] 參考 Z · 頂: "0" · 底: "1" | `"REF_Z"` | Integer | - | **Required** |
| (6) | [General] 距 Z 方向參考點的距離 | `"Z"` | Number | `0` | Optional |
| (7) | [General] 鋼筋根數 約束: · 取值範圍: >= 0 | `"NUM"` | Integer | - | **Required** |
| (8) | [General] 間距 約束: · 取值範圍: >= 0 | `"SPACING"` | Number | `0` | Optional |
| (9) | [General] Part · 0: "0" · 1: "1" · 2: "2" | `"PART"` | Integer | - | **Required** |

> 官方 JSON Schema 中 `PART` 的說明："Part. Allowed values depend on the section: non-composite 0, 1 or 2; concrete composite 1 or 2; steel composite 2."

### Request / Response JSON

**縱向鋼筋** — 官方範例 I、J 端各 14 根，下面僅摘錄各端的前 2 根。

```json
{
  "Assign": {
    "401": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": false,
          "OPT_SBW": false,
          "OPT_TR": false,
          "OPT_SR": false,
          "OPT_LBAR_FLG": false
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#18",
              "REF_Y": 1,
              "Y": 3.63,
              "REF_Z": 1,
              "Z": 2.148120340131863,
              "NUM": 1,
              "SPACING": 0,
              "PART": 0
            },
            {
              "IJ": "I",
              "NAME": "#18",
              "REF_Y": 0,
              "Y": 0,
              "REF_Z": 0,
              "Z": 0.1,
              "NUM": 2,
              "SPACING": 0.1,
              "PART": 0
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#18",
              "REF_Y": 1,
              "Y": 3.63,
              "REF_Z": 1,
              "Z": 2.148120340131863,
              "NUM": 1,
              "SPACING": 0,
              "PART": 0
            },
            {
              "IJ": "J",
              "NAME": "#18",
              "REF_Y": 0,
              "Y": 0,
              "REF_Z": 0,
              "Z": 0.1,
              "NUM": 2,
              "SPACING": 0.1,
              "PART": 0
            }
          ]
        }
      ]
    }
  }
}
```

**抗剪鋼筋**

```json
{
  "Assign": {
    "1": {
      "OPT_MBAR_J": true,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": false,
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "D16",
              "REF_Y": 1,
              "Y": 610,
              "REF_Z": 0,
              "Z": 250,
              "NUM": 1,
              "SPACING": 0,
              "PART": 1
            }
          ]
        }
      ],
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 100,
          "DR_THETA": 90,
          "DR_AW": 402.2,
          "OPT_SBW": false,
          "OPT_TR": true,
          "TR_PITCH": 150,
          "TR_AWT": 402.2,
          "TR_ALT": 4022,
          "OPT_SR": false,
          "OPT_LBAR_FLG": false
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 100,
          "DR_THETA": 90,
          "DR_AW": 402.2,
          "OPT_SBW": false,
          "OPT_TR": true,
          "TR_PITCH": 150,
          "TR_AWT": 402.2,
          "TR_ALT": 4022,
          "OPT_SR": false,
          "OPT_LBAR_FLG": false
        }
      ]
    }
  }
}
```

### Python 範例

```python
# 전단철근만 변경: "MBARS": [] 는 기존 종방향철근을 유지합니다 (PUT)
rpsc_data = {
    "Assign": {
        "1": {
            "OPT_MBAR_J": True, "OPT_SBAR_J": True,
            "MBARS": [],
            "SBAR_ITEMS": [
                {"OPT_DR": True, "DR_PITCH": 100, "DR_THETA": 90, "DR_AW": 402.2}
            ]
        }
    }
}
midas_api("PUT", "/db/RPSC", rpsc_data)
```

---

## 17. `/db/STRPSSM`<a id="db-strpssm"></a>

> **Section Manager – Stress Points** — 定義斷面附加應力計算點。

- **URL**: `{base url}/db/STRPSSM`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Stress Points ↗](https://support.midasuser.com/hc/en-us/articles/35943448721177)

### ADDITIONAL — 座標 Key 修訂（2026-11-25 官方更新）

> 座標物件的 Key 由 `"PY"`/`"PZ"` 改為 **`"Y"`/`"Z"`**，JSON Schema 不允許其他 Key（`additionalProperties: false`）。以官方文檔為准。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | i 端和 j 端使用相同的附加應力點資料 當為 true 時，POINT1 也應用于 j 端，POINT2 被忽略。PUT 時省略則保留已存儲的值。 | `"OPT_SAME_J"` | Boolean | `true` | Optional |
| 2 | I 端應力點數量 作為 POINT1 中的項數存儲；不同的值將被忽略。 | `"POINT_SIZE_1"` | Integer | - | **Required** |
| 3 | J 端應力點數量 作為 POINT2 中的項數存儲；不同的值將被忽略。 | `"POINT_SIZE_2"` | Integer | - | **Required** |
| 4 | I 端應力點座標 · 以物件形式輸入資料 | `"POINT1"` | Array[Object] | - | **Required** |
| (1) | └ 點 Y | `"Y"` | Number | - | **Required** |
| (2) | └ 點 Z | `"Z"` | Number | - | **Required** |
| 5 | J 端應力點座標 · 以物件形式輸入資料 僅在 OPT_SAME_J 為 false 時使用。 | `"POINT2"` | Array[Object] | - | **Required** |
| (1) | └ 點 Y | `"Y"` | Number | - | **Required** |
| (2) | └ 點 Z | `"Z"` | Number | - | **Required** |

### Request / Response JSON

```json
{
  "Assign": {
    "9003": {
      "OPT_SAME_J": false,
      "POINT_SIZE_1": 2,
      "POINT_SIZE_2": 2,
      "POINT1": [{"Y": 0.00583, "Z": 0.00476}, {"Y": -0.00506, "Z": 0.00097}],
      "POINT2": [
        {"Y": 0.007067356048348719, "Z": 0.005572125828318985},
        {"Y": -0.0059233102292634635, "Z": 0.0011354962297204655}
      ]
    }
  }
}
```

### Python 範例

```python
strpssm_data = {
    "Assign": {
        "9003": {
            "OPT_SAME_J": True,
            "POINT_SIZE_1": 2, "POINT_SIZE_2": 2,
            "POINT1": [{"Y": 0.00583, "Z": 0.00476}, {"Y": -0.00506, "Z": 0.00097}],
            "POINT2": [{"Y": 0.00583, "Z": 0.00476}, {"Y": -0.00506, "Z": 0.00097}]
        }
    }
}
midas_api("POST", "/db/STRPSSM", strpssm_data)
```

---

## 18. `/db/PSSF`<a id="db-pssf"></a>

> **Section Manager – Plate Stiffness Scale Factor** — 設置板單元勁度修正係數。

- **URL**: `{base url}/db/PSSF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Plate Stiffness Scale Factor ↗](https://support.midasuser.com/hc/en-us/articles/35943557337753)

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 板勁度比例係數 · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 軸向 (Fxx) | `"AXIAL_X"` | Number | 1 | Optional |
| (4) | 軸向 (Fyy) | `"AXIAL_Y"` | Number | 1 | Optional |
| (5) | 剪切 (Fxy) | `"SHEAR"` | Number | 1 | Optional |
| (6) | 彎曲 (Mxx) | `"OUT_BENDING_X"` | Number | 1 | Optional |
| (7) | 彎曲 (Myy) | `"OUT_BENDING_Y"` | Number | 1 | Optional |
| (8) | 彎曲 (Mxy) | `"OUT_TORSION"` | Number | 1 | Optional |
| (9) | 剪切 (Vxx) | `"OUT_SHEAR_X"` | Number | 1 | Optional |
| (10) | 剪切 (Vyy) | `"OUT_SHEAR_Y"` | Number | 1 | Optional |

### Request Body

```json
{
  "Assign": {
    "12": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service",
        "AXIAL_X": 0.6, "AXIAL_Y": 0.7, "SHEAR": 0.8,
        "OUT_BENDING_X": 0.9, "OUT_BENDING_Y": 1.0,
        "OUT_TORSION": 1.1, "OUT_SHEAR_X": 1.0, "OUT_SHEAR_Y": 1.0
      }]
    }
  }
}
```

---

## 19. `/db/VBEM`<a id="db-vbem"></a>

> **Virtual Beam** — 定義用于內力計算的虛擬梁斷面。由 2 個虛擬斷面組成。

- **URL**: `{base url}/db/VBEM`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Virtual Beam ↗](https://support.midasuser.com/hc/en-us/articles/35943802727065)

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 虛擬斷面 1 | `"VSEC1"` | Integer | - | **Required** |
| 2 | 虛擬斷面 2 | `"VSEC2"` | Integer | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "1": { "VSEC1": 1, "VSEC2": 2 }
  }
}
```

---

## 20. `/db/VSEC`<a id="db-vsec"></a>

> **Virtual Section** — 定義用于內力計算的虛擬斷面。使用節點列表和法向量。

- **URL**: `{base url}/db/VSEC`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Virtual Section ↗](https://support.midasuser.com/hc/en-us/articles/35943859944729)

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 名稱 | `"NAME"` | String | - | **Required** |
| 2 | 形心計算類型 · 0 | `"CENT_CALC_TYPE"` | Integer | - | **Required** |
| 3 | 形心 X (整體) | `"CEN_PT_X"` | Number | - | **Required** |
| 4 | 形心 Y (整體) | `"CEN_PT_Y"` | Number | - | **Required** |
| 5 | 形心 Z (整體) | `"CEN_PT_Z"` | Number | - | **Required** |
| 6 | 方向法向量 (X) | `"NORMAL_X"` | Number | - | **Required** |
| 7 | 方向法向量 (Y) | `"NORMAL_Y"` | Number | - | **Required** |
| 8 | 方向法向量 (Z) | `"NORMAL_Z"` | Number | - | **Required** |
| 9 | 節點列表 | `"NODE_LIST"` | Integer | - | **Required** |
| 10 | 單元列表 | `"ELEM_LIST"` | Integer | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "Girder_I_Section",
      "CENT_CALC_TYPE": 0,
      "CEN_PT_X": 0, "CEN_PT_Y": 18.0, "CEN_PT_Z": 0.934,
      "NORMAL_X": 1, "NORMAL_Y": 0, "NORMAL_Z": 0,
      "NODE_LIST": [20, 29, 26, 23],
      "ELEM_LIST": [10, 11, 12]
    }
  }
}
```

<!-- om-fields:35943859944729 -->
**OM 原文補充字段 — Section Manager - Section for Resultant Forces - Virtual Section ([35943859944729](https://support.midasuser.com/hc/en-us/articles/35943859944729))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`__DESC__`, `__TYPE__`

<!-- /om-fields -->


---

## 21. `/db/EWSF`<a id="db-ewsf"></a>

> **Effective Width Scale Factor** — 向斷面分配有效寬度折減係數。

- **URL**: `{base url}/db/EWSF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Effective Width Scale Factor ↗](https://support.midasuser.com/hc/en-us/articles/35943954272281)

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 有效寬度比例係數 · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Sbz 的 ly 比例係數 (I 端) | `"LYSCALE"` | Real | 1 | **Required** |
| (4) | z_top 比例係數 (I 端) | `"ZTSCALE"` | Real | 1 | **Required** |
| (5) | z_bot 比例係數 (I 端) | `"ZBSCALE"` | Real | 1 | **Required** |
| (6) | J 端選項 | `"bJ"` | Boolean | false | **Required** |
| (7) | [當 J 端選項 "bJ" 為 True 時] Sbz 的 ly 比例係數 (J 端) | `"LYSCALE_J"` | Real | 1 | Optional |
| (8) | z_top 比例係數 (J 端) | `"ZTSCALE_J"` | Real | 1 | Optional |
| (9) | z_bot 比例係數 (J 端) | `"ZBSCALE_J"` | Real | 1 | Optional |

### Request Body

```json
{
  "Assign": {
    "10": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service",
        "LYSCALE": 0.5, "ZTSCALE": 0.6, "ZBSCALE": 0.7,
        "bJ": true,
        "LYSCALE_J": 0.8, "ZTSCALE_J": 0.9, "ZBSCALE_J": 1.0
      }]
    }
  }
}
```

---

## 22. `/db/IEHC`<a id="db-iehc"></a>

> **Inelastic Hinge Control Data** — 設置非彈性鉸控制資料（纖維劃分數等）。

- **URL**: `{base url}/db/IEHC`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Inelastic Hinge Control Data ↗](https://support.midasuser.com/hc/en-us/articles/35944093809689)

### Specifications

> ⚠️ **2026-08-25 複核全面補充。** 完全缺少與 Cover（保護層）相關的 Beam 字段 2 個，以及 GEN 專用 Wall 相關字段 9 個（文章 id `35944093809689`）。原有 Request Body 範例也使用了原文中不存在的 Key，如 `CoverDivNumNy`/`CoverDivNumNz`，實際 Key 為 `BeamDivNumNyCover`/`BeamDivNumNzCover` — 已按原文 Examples 原樣替換。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 分佈鉸參考位置 · I 端: 0 · 中心: 1 · J 端: 2 | `"BEAM_LOC"` | Integer | - | **Required** |
| 2 | 考慮鋼筋面積 | `"OPT_ConsiderRebarArea1D"` | Boolean | - | **Required** |
| 3 | 纖維梁面積 核心 · 自動尺寸: 0 · 等尺寸: 1 | `"FAreaSizeCore"` | Integer | - | **Required** |
| 4 | 劃分數（梁柱）· Ny (y 向) | `"BeamDivNumNy"` | Integer | - | **Required** |
| 5 | 劃分數（梁柱）· Nz (z 向) | `"BeamDivNumNz"` | Integer | - | **Required** |
| 6 | 纖維梁面積 保護層 · 自動尺寸: 0 · 等尺寸: 1 | `"FAreaSizeCover"` | Integer | - | **Required** |
| 7 | 劃分數（梁柱，保護層）— Ny | `"BeamDivNumNyCover"` | Integer | - | **Required** |
| 8 | 劃分數（梁柱，保護層）— Nz | `"BeamDivNumNzCover"` | Integer | - | **Required** |

#### GEN 專用字段（Wall/牆體）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | 考慮板類型的面外非線性 | `"WallConsOut"` | Boolean | - | **Required** |
| 10 | 纖維牆面積 核心 | `"WAreaSize"` | Integer | - | **Required** |
| 11 | [GEN Only] 劃分數 - z，核心 | `"WallDivNumZ"` | Integer | - | **Required** |
| 12 | [GEN Only] 劃分數 - y，核心 | `"WallDivNumY"` | Integer | - | **Required** |
| 13 | 纖維牆面積 保護層 | `"WAreaSizeCover"` | Integer | - | **Required** |
| 14 | [GEN Only] 劃分數 - z，保護層 | `"WallDivNumZCover"` | Integer | - | **Required** |
| 15 | [GEN Only] 劃分數 - y，保護層 | `"WallDivNumYCover"` | Integer | - | **Required** |
| 16 | 牆，考慮鋼筋面積 | `"OPT_ConsiderRebarAreaWall"` | Boolean | - | **Required** |
| 17 | 剪切彈簧位置 | `"dR"` | Real | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "1": {
      "BEAM_LOC": 1,
      "BeamDivNumNy": 15,
      "BeamDivNumNz": 20,
      "WallConsOut": false,
      "WallDivNumZ": 8,
      "WallDivNumY": 1,
      "dR": 0.4,
      "WAreaSize": "AUTO",
      "OPT_ConsiderRebarArea1D": false,
      "OPT_ConsiderRebarAreaWall": false,
      "FAreaSizeCore": 1,
      "FAreaSizeCover": 1,
      "WAreaSizeCover": 1,
      "BeamDivNumNyCover": 20,
      "BeamDivNumNzCover": 15,
      "WallDivNumZCover": 8,
      "WallDivNumYCover": 1
    }
  }
}
```

> ⚠️ 原文 Specifications 表將 `"WAreaSize"` 標為 Integer，但原文 Request Example 直接發送字符串 `"AUTO"`。按本倉庫慣例範例優先于表，因此照錄範例值 — 實際發送時請注意寫法（Integer vs `"AUTO"`）。

---

## 23. `/db/IEHG`<a id="db-iehg"></a>

> **Assign Inelastic Hinge Properties** — 向單元分配非彈性鉸特性（Inelastic Hinge Property + Fiber Division）。

- **URL**: `{base url}/db/IEHG`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinge Properties ↗](https://support.midasuser.com/hc/en-us/articles/35944228031001)

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 非彈性鉸特性名稱 | `"PROP_NAME"` | String | - | **Required** |
| 2 | 纖維劃分名稱 | `"FIBER_NAME"` | String | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "2101": {
      "PROP_NAME": "Fiber_Auto",
      "FIBER_NAME": "B2102_Column12"
    }
  }
}
```

---

## 24. `/db/IEHG-BEAM-M1`<a id="db-iehg-beam-m1"></a>

> **Assign Inelastic Hinges – Beam (Hyper-S)** — Hyper-S 專用梁單元非彈性鉸分配。

- **URL**: `{base url}/db/IEHG-BEAM-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - Beam ↗](https://support.midasuser.com/hc/ko/articles/57668691043865)

```python
result = midas_api("GET", "/db/IEHG-BEAM-M1")
```

<!-- om-fields:57656773423385 -->
**OM 原文補充字段 — Assign Inelastic Hinges - Beam ([57656773423385](https://support.midasuser.com/hc/en-us/articles/57656773423385))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 25. `/db/IEHG-TRUSS-M1`<a id="db-iehg-truss-m1"></a>

> **Assign Inelastic Hinges – Truss (Hyper-S)** — Hyper-S 專用桁架單元非彈性鉸分配。

- **URL**: `{base url}/db/IEHG-TRUSS-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - Truss ↗](https://support.midasuser.com/hc/ko/articles/57668724267545)

```python
result = midas_api("GET", "/db/IEHG-TRUSS-M1")
```

<!-- om-fields:57656796689177 -->
**OM 原文補充字段 — Assign Inelastic Hinges - Truss ([57656796689177](https://support.midasuser.com/hc/en-us/articles/57656796689177))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 26. `/db/IEHG-GL-M1`<a id="db-iehg-gl-m1"></a>

> **Assign Inelastic Hinges – General Link (Hyper-S)** — Hyper-S 專用一般連接非彈性鉸分配。

- **URL**: `{base url}/db/IEHG-GL-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - General Link ↗](https://support.midasuser.com/hc/ko/articles/57668691115801)

```python
result = midas_api("GET", "/db/IEHG-GL-M1")
```

<!-- om-fields:57656799110937 -->
**OM 原文補充字段 — Assign Inelastic Hinges - General Link ([57656799110937](https://support.midasuser.com/hc/en-us/articles/57656799110937))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 27. `/db/IEHG-PSS-M1`<a id="db-iehg-pss-m1"></a>

> **Assign Inelastic Hinges – Point Spring Support (Hyper-S)** — Hyper-S 專用點彈性支承非彈性鉸分配。

- **URL**: `{base url}/db/IEHG-PSS-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - Point Spring Support ↗](https://support.midasuser.com/hc/ko/articles/57668755432473)

```python
result = midas_api("GET", "/db/IEHG-PSS-M1")
```

<!-- om-fields:57656826629657 -->
**OM 原文補充字段 — Assign Inelastic Hinges - Point Spring Support ([57656826629657](https://support.midasuser.com/hc/en-us/articles/57656826629657))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 28. `/db/FIMP`<a id="db-fimp"></a>

> **Inelastic Material Properties** — 定義纖維模型非彈性材料。支持混凝土（Kent&Park、Mander 等）和鋼材（Bilinear、Menegotto-Pinto 等）多種滯回模型。

- **URL**: `{base url}/db/FIMP`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Inelastic Material Properties ↗](https://support.midasuser.com/hc/en-us/articles/35944335180569)

### JSON Schema

```json
{
  "FIMP": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME":      { "description": "Name",            "type": "string" },
      "MATL_TYPE": { "description": "Material Type",   "type": "string" },
      "HYS_MODEL": { "description": "Hysteresis Model","type": "string" },
      "CONC":      { "description": "Concrete Model",  "type": "object" },
      "STEEL":     { "description": "Steel Model",     "type": "object" }
    }
  }
}
```

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 材料名稱 | `"NAME"` | String | - | **Required** |
| 2 | 材料類型 • 混凝土: `"CONC"` • 鋼材: `"STEEL"` | `"MATL_TYPE"` | String | - | **Required** |
| 3 | 滯回模型 ¹⁾ | `"HYS_MODEL"` | String | - | **Required** |

> ⚠️ FIMP 原文（文章 id `35944335180569`）是一份篇幅龐大（5900 多行）的文檔，涵蓋混凝土（Kent&Park·Japanese Standard·Mander 等）和鋼材（Bilinear·Menegotto-Pinto 等）的大量滯回模型。本倉庫僅**以最常用的 Kent & Park 模型為代表詳細記錄**，其餘模型只說明它們通過 `MATL_TYPE`/`HYS_MODEL` 組合存在，不逐一列出。

#### 混凝土 — Kent & Park (`"HYS_MODEL": "KPM"`)

| Key | 說明 | 必填 |
| --- | --- | --- |
| `"KENPAR"."FC"` | 混凝土強度 (fc') | **Required** |
| `"KENPAR"."PARTIAL_FACT"` | 分項安全係數 | **Required** |
| `"KENPAR"."K"` | 強度/應變係數 | **Required** |
| `"KENPAR"."EC0"` | 峰值應變 (εc0) | **Required** |
| `"KENPAR"."EC1_METHOD"` | 硬化應變方法 · 手動: `0` / 計算: `1` | **Required** |
| `"KENPAR"."EC1"` | 硬化應變 手動 (εc1) | **Required** |
| `"KENPAR"."Z"` | 硬化應變 計算 (Z) | **Required** |
| `"KENPAR"."ECU"` | 極限應變 (εcu) | **Required** |
| `"KENPAR"."STRENGTH_AFTER"` | 臨界應變後強度 · 零: `0` / 保持: `1` | **Required** |

### Request Body

```json
{
  "Assign": {
    "3": {
      "NAME": "Conc_Kent&Park",
      "MATL_TYPE": "CONC",
      "HYS_MODEL": "KPM",
      "CONC": {
        "KENPAR": {
          "FC": 30000,
          "PARTIAL_FACT": 1.0,
          "K": 1.0,
          "EC0": 0.002,
          "EC1_METHOD": 1,
          "EC1": 0.0035,
          "Z": 100,
          "ECU": 0.003,
          "STRENGTH_AFTER": 0
        }
      }
    }
  }
}
```

### Python 範例

```python
fimp_data = {
    "Assign": {
        "1": {
            "NAME": "Concrete_KP",
            "MATL_TYPE": "CONC",
            "HYS_MODEL": "KPM",
            "CONC": {
                "KENPAR": {
                    "FC": 24000,          # 압축강도 (kPa)
                    "PARTIAL_FACT": 1.0,
                    "K": 1.0,
                    "EC0": 0.002,         # 최대 변형률
                    "EC1_METHOD": 1,      # 0=수동 입력, 1=계산
                    "EC1": 0.0035,
                    "Z": 100,
                    "ECU": 0.003,
                    "STRENGTH_AFTER": 0   # 0=극한변형률 이후 강도 0, 1=강도 유지
                }
            }
        }
    }
}
midas_api("POST", "/db/FIMP", fimp_data)
```

<!-- om-fields:35944335180569 -->
**OM 原文補充字段 — Inelastic Material Properties ([35944335180569](https://support.midasuser.com/hc/en-us/articles/35944335180569))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Japanese Concrete Standard Specification Model | `"JPSTND"` | Object | - | **Required** |
| iii. | Peak Strain (e’peak) | `"EPEAK"` | Number | - | **Required** |
| (1) | Japan Roadway Specification (H.24) Model | `"JP_H24"` | Object | - | **Required** |
| i. | Concrete Elastic Modulus (Ec) | `"EC"` | Number | - | **Required** |
| ii. | Concrete Strength (σck) | `"SIGMA_CK"` | Number | - | **Required** |
| iii. | Rebar Strength (σsy) | `"SIGMA_SY"` | Number | - | **Required** |
| iv. | Strength Factor (α) | `"ALPHA"` | Number | - | **Required** |
| v. | Tensile Strength (σbt) | `"SIGMA_BT"` | Number | - | **Required** |
| vi. | Horizontal Rebar Area (Ah) | `"AH"` | Number | - | **Required** |
| vii. | Spacing (s) | `"S"` | Number | - | **Required** |
| viii. | Depth (d) | `"D"` | Number | - | **Required** |
| ix. | Strain Factor (β) | `"BETA"` | Number | - | **Required** |
| x. | Stiffness After Critical Strain Property · Keep the Stiffness Down: 0 · Assume Stiffness as Zero: 1 | `"STRENGTH_LIMIT"` | Integer | - | **Required** |
| (1) | Japan Roadway Specification (H.14) Model | `"JP_H14"` | Object | - | **Required** |
| i. | Earthquake Type · Type I: 0 · Type II: 1 | `"EARTHQUAKE_TYPE"` | Integer | - | **Required** |
| ii. | Concrete Elastic Modulus (Ec) | `"EC"` | Number | - | **Required** |
| iii. | Concrete Strength (σck) | `"SIGMA_CK"` | Number | - | **Required** |
| iv. | Rebar Strength (σsy) | `"SIGMA_SY"` | Number | - | **Required** |
| v. | Strength Factor (α) | `"ALPHA"` | Number | - | **Required** |
| vi. | Tensile Strength (σbt) | `"SIGMA_BT"` | Number | - | **Required** |
| vii. | Horizontal Rebar Area (Ah) | `"AH"` | Number | - | **Required** |
| viii. | Spacing (s) | `"S"` | Number | - | **Required** |
| ix. | Depth (d) | `"D"` | Number | - | **Required** |
| x. | Strain Factor (β) | `"BETA"` | Number | - | **Required** |
| xi. | Stiffness After Critical Strain Property · Keep the Stiffness Down: 0 · Assume Stiffness as Zero: 1 | `"STRENGTH_LIMIT"` | Integer | - | **Required** |
| (1) | Nagoya Highway Corporation Model | `"NAGOYA"` | Object | - | **Required** |
| i. | Concrete Strength (σck) | `"SIGMA_CK"` | Number | - | **Required** |
| ii. | Peak Compressive Strain (εcc) | `"EPSILON_CC"` | Number | - | **Required** |
| iv. | Ultimate Compressive Strain (εcu) | `"EPSILON_CU"` | Number | - | **Required** |
| v. | Peak Tensile Strain (εt0) | `"EPSILON_T0"` | Number | - | **Required** |
| vi. | Ultimate Tensile Strain (εtu) | `"EPSILON_TU"` | Number | - | **Required** |
| vii. | Zero Tensile Strength Strain (εt1) | `"EPSILON_T1"` | Number | - | **Required** |
| (1) | Trilinear Concrete Model | `"TRILIN"` | Object | - | **Required** |
| i. | Input Method · σ-ε Method: 0 · σ-α Method: 1 | `"INPUT_METHOD"` | Integer | - | **Required** |
| ii. | Concrete Strength · Index 0: σc1 · Index 1: σc2 · Index 2: σc3 | `"SIGMA_Y_ITEMS"` | Array [Number,3] | - | **Required** |
| iii. | Concrete Compressive Strain for σ-ε Method · Index 0: εc1 · Index 1: εc2 · Index 2: εc3 | `"EPSILON_Y_ITEMS"` | Array [Number,3] | - | **Required** |
| iii. | Concrete Compressive Strain for σ-α Method · Index 0: K1 · Index 1: K2/K1 · Index 2: K3/K1 | `"K_ITEMS"` | Array [Number,3] | - | **Required** |
| iv. | Concrete Tensile Strain · Index 0: ε · Index 1: εt1 · Index 2: εtu | `"EPSILON_T_ITEMS"` | Array [Number,3] | - | **Required** |
| v. | Ultimate Compressive Strain | `"EPSILON_CU"` | Number | - | **Required** |
| (1) | China Concrete Code (GB50010-10) | `"CHGB10"` | Object | - | **Required** |
| i. | Peak Concrete Compressive Strength (fc,r) | `"FCR"` | Number | - | **Required** |
| ii. | Peak Concrete Tensile Strength (ft,r) | `"FTR"` | Number | - | **Required** |
| iii. | Peak Concrete Compressive Strain (εc,r) | `"ECR"` | Number | - | Read Only |
| iv. | Peak Concrete Tensile Strain (εt,r) | `"ETR"` | Number | - | Read Only |
| v. | Concrete Modulus | `"EC"` | Number | - | **Required** |
| (1) | China Concrete Code (GB50010-02) | `"CHGB02"` | Object | - | **Required** |
| i. | Peak Concrete Compressive Strength (fc*) | `"FCK"` | Number | - | **Required** |
| ii. | Peak Concrete Tensile Strength (ft*) | `"FTK"` | Number | - | **Required** |
| iii. | Peak Concrete Compressive Strain (εc) | `"EC"` | Number | - | Read Only |
| iv. | Peak Concrete Tensile Strain (εt) | `"ET"` | Number | - | Read Only |
| (1) | Mander Model | `"MANDER"` | Object | - | **Required** |
| i. | Concrete Type · Unconfined Concrete: 0 · Confined Concrete: 1 | `"CONC_TYPE"` | Integer | - | **Required** |
| ii. | Unconfined Concrete Data ²⁾ | `"UCD"` | Object | - | **Required** |
| iii. | Confinement Effectiveness Coefficient ²⁾ | `"KE"` | Object | - | **Required** |
| iv. | Confined Concrete Strength & Strain ²⁾ | `"CCS"` | Object | - | **Required** |
| v. | Section & Rebar Data Input ²⁾ | `"FIELD_2"` | Object | - | **Required** |
| (1) | Menegotto-Pinto Model | `"MENEGO"` | Object | - | **Required** |
| i. | Steel Strength (fy) | `"FY"` | Number | - | **Required** |
| ii. | Steel Elastic Modulus (E) | `"E"` | Number | - | **Required** |
| iii. | Factor (b) | `"B"` | Number | - | **Required** |
| (1) | Bilinear Model | `"BILINE"` | Object | - | **Required** |
| ii. | Steel Elastic Modulus (E1) | `"E1"` | Number | - | **Required** |
| iii. | Elastic Modulus Ratio (E2/E1) | `"E2E1"` | Number | - | **Required** |
| (1) | Asymmetrical Bilinear Steel Model | `"GENBIL"` | Object | - | **Required** |
| i. | Steel Tensile Strength (σy) | `"SIGMA_Y"` | Number | - | **Required** |
| ii. | Steel Compressive Strength (σcy) | `"SIGMA_CY"` | Number | - | **Required** |
| iii. | Compressive Strain | `"EPSILON_1"` | Number | - | **Required** |
| iv. | Tensile Strain | `"EPSILON_2"` | Number | - | **Required** |
| v. | Elastic Modulus · [E1, E2, E3, E4, E5] | `"E_ITEMS"` | Array [Number,5] | - | **Required** |
| (1) | [Trilinear Steel Model] Asymmetrical Bilinear Steel Model | `"TRILIN"` | Object | - | **Required** |
| ii. | Steel Strength · Index 0: σ1y · Index 1: σ2y · Index 2: σ3y · Index 3: σ'1y · Index 4: σ'2y · Index 5: σ'3y | `"SIGMA_Y_ITEMS"` | Array [Number, 6] | - | **Required** |
| iii. | Steel Strain for σ-ε Method · Index 0: ε1y · Index 1: ε2y · Index 2: ε3y | `"EPSILON_Y_ITEMS"` | Array [Number, 3] | - | **Required** |
| iv. | Steel Modulus for σ-α Method · Index 0: K1 · Index 1: K2/K1 · Index 2: K3/K1 | `"K_ITEMS"` | Array [Number, 3] | - | **Required** |
| (1) | Park Model | `"PARKMD"` | Object | - | **Required** |
| i. | Yield Stress of Steel (fy) | `"FY"` | Number | - | **Required** |
| ii. | Ultimate Stress of Steel (fu) | `"FU"` | Number | - | **Required** |
| iii. | Elastic Modulus of Steel (Es) | `"ES"` | Number | - | **Required** |
| iv. | Strain at the Onset of Strain Hardening (σsh) | `"EPSILON_SH"` | Number | - | **Required** |
| v. | Strain at the Steel Rupture (σsu) | `"EPSILON_SU"` | Number | - | **Required** |
| i. | [Japan Roadway Specification Model] Yield Stress of Steel (ρsy) | `"SIGMA_Y"` | Number | - | **Required** |
| ii. | Elastic Modulus of Steel (Es) | `"ES"` | Number | - | **Required** |
| iii. | Permissible Tensile Strain of Reinforcement (εst) | `"EPSILON_ST"` | Number | - | **Required** |
| 1 | Unconfined Concrete Data | `"UCD"` | Object | - | **Required** |
| (1) | Unconfined Concrete Strength - User Input Option | `"OPT_FCO"` | Boolean | false | Optional |
| (2) | Unconfined Concrete Strength (fco') | `"FCO"` | Number | - | **Required** |
| (3) | Unconfined Concrete Strain - User Input Option | `"OPT_EPSILON_CO"` | Boolean | false | Optional |
| (4) | Unconfined Concrete Strain (fco') | `"EPSILON_CO"` | Number | - | **Required** |
| (5) | Yield Strain for Unconfined Concrete - User Input Option | `"OPT_EPSILON_CY"` | Boolean | false | Optional |
| (6) | Yield Strain for Unconfined Concrete (εcy) | `"EPSILON_CY"` | Number | - | **Required** |
| (7) | Spalling Strain for Unconfined Concrete - User Input Option | `"OPT_EPSILON_SP"` | Boolean | false | Optional |
| (8) | Spalling Strain for Unconfined Concrete (εsp) | `"EPSILON_SP"` | Number | - | **Required** |
| (9) | Elastic Modulus of Concrete Type · Mander et al.: 0 · User Input: 1 | `"IDX_EC"` | Integer | - | **Required** |
| (10) | Elastic Modulus of Concrete (Ec) | `"EC"` | Number | - | **Required** |
| (11) | Tensile Strength of Concrete Type · Mander et al.: 0 · User Input: 1 · Neglect Tensile Strength: 2 | `"IDX_FT"` | Integer | - | **Required** |
| (12) | Tensile Strength of Concrete (ft’) | `"FT"` | Number | - | **Required** |
| (13) | Tensile Strain of Concrete (εt) | `"EPSILON_T"` | Number | - | Read Only |
| 2 | Confinement Effectiveness Coefficient | `"KE"` | Object | - | **Required** |
| (1) | Section & Confinement Rebar Type · Rectangular: 0 · Circular-Hoop Confinement Steel: 1 · User Defined: 2 · Circular-Spiral Confinement Steel: 3 | `"SC_REBAR_TYPE"` | Number | - | **Required** |
| (2) | Area of Effective Concrete Core - User Input Option | `"OPT_ACC"` | Boolean | false | Optional |
| (3) | Area of Effective Concrete Core (Acc) | `"ACC"` | Number | - | **Required** |
| (4) | Total Area of Effectively Confined Core Concrete - User Input Option | `"OPT_AE"` | Boolean | false | Optional |
| (5) | Total Area of Effectively Confined Core Concrete (Ae) | `"AE"` | Number | - | **Required** |
| (6) | Confinement Effectiveness Coefficient - User Input Option | `"OPT_KE"` | Boolean | false | Optional |
| (7) | Confinement Effectiveness Coefficient (ke) | `"KE"` | Number | - | **Required** |
| (8) | Effective Lateral Confining Stress on the Concrete - User Input Option | `"OPT_FL"` | Boolean | false | Optional |
| (9) | Effective Lateral Confining Stress on the Concrete (f’l) | `"FL"` | Number | - | **Required** |
| 3 | Confined Concrete Strength & Strain | `"CCS"` | Object | - | **Required** |
| (1) | Strength of Confined Concrete - User Input Option | `"OPT_FCC"` | Boolean | false | Optional |
| (2) | Strength of Confined Concrete (fcc) | `"FCC"` | Number | - | **Required** |
| (3) | Strain for Confined Concrete - User Input Option | `"OPT_EPSILON_CC"` | Boolean | false | Optional |
| (4) | Strain for Confined Concrete (εcc) | `"EPSILON_CC"` | Number | - | **Required** |
| (5) | Yield Strain for Confined Concrete - User Input Option | `"OPT_EPSILON_CY"` | Boolean | false | Optional |
| (6) | Yield Strain for Confined Concrete (εcy) | `"EPSILON_CY"` | Number | - | **Required** |
| (7) | Ultimate Strain for Confined Concrete - Activation Option | `"OPT_ENABLE_EPSILON_CU"` | Boolean | false | Optional |
| (8) | Ratio of the Volume of Transverse Confining - User Input Option | `"USE_RHO_S"` | Boolean | false | Optional |
| (9) | Ratio of the Volume of Transverse Confining (ρs) | `"RHO_S"` | Number | - | **Required** |
| (10) | Steel Material Type · Not Selected: 0 · Inelastic Steel: 2 | `"IDX_STEEL_MATERIAL"` | Integer | - | **Required** |
| (11) | Ultimate Strain for Confined Concretes - User Input Option | `"USE_EPSILON_CU"` | Boolean | false | Optional |
| (12) | Ultimate Strain for Confined Concretes (εcu) | `"EPSILON_CU"` | Number | - | **Required** |
| 4 | Confined Concrete Strength & Strain | `"FIELD_2"` | Object | - | **Required** |
| (1) | Rectangular Section Data - Input Type · User Input: 1 | `"nRectSectAutoorUser"` | Integer | - | **Required** |
| (2) | Concrete Core Dimension to Center Lines of Perimeter Hoop in y-dir (bc) | `"dXdirectionbc"` | Number | - | **Required** |
| (3) | i-th Clear Transverse Spacing Between Adjacent Longitudinal Rebars in y-dir (w’yi) | `"dXdirectionwxi"` | Number | - | **Required** |
| (4) | Number of Transverse Rebar in y-dir(n) | `"nXdirectionn"` | Integer | - | **Required** |
| (5) | Concrete Core Dimension to Center Lines of Perimeter Hoop in z-dir (dc) | `"dYdirectiondc"` | Number | - | **Required** |
| (6) | i-th Clear Transverse Spacing Between Adjacent Longitudinal Rebars in z-dir (w’zj) | `"dYdirectionwyj"` | Number | - | **Required** |
| (7) | Number of Transverse Rebar in z-dir (m) | `"nYdirectionm"` | Integer | - | **Required** |
| (8) | [Rebar Data] Longitudinal Rebar Type · Rebar Number: 0 · Total Area of Rebars: 1 | `"nLongiRebarType"` | Integer | - | **Required** |
| (9) | Number of Longitudinal Rebar | `"nLongiRebarNum"` | Integer | - | **Required** |
| (10) | Rebar Size of Longitudinal Rebar | `"strLongiRebarSize"` | String | - | **Required** |
| (11) | Total Area of Rebars | `"dLongiRebarArea"` | Number | - | **Required** |
| (12) | Longitudinal Reinforcement Ratio - User Input Option | `"bLongiRebarRatio"` | Boolean | false | Optional |
| (13) | Longitudinal Reinforcement Ratio (ρcc) | `"dLongiRebarRatio"` | Number | - | **Required** |
| (14) | General Confinement Rebar Type · Rebar Size: 0 · Rebar Area: 1 | `"nGeneralRebarType"` | Integer | - | **Required** |
| (15) | Rebar Size of Confinement Rebar | `"strGeneralRebarSize"` | String | - | **Required** |
| (16) | Confinement Rebar Area | `"dGeneralRebarArea"` | Number | - | **Required** |
| (17) | Hoops Space (s) | `"dHoopsSpaceS1"` | Number | - | **Required** |
| (18) | Clear Hoops Space (s') | `"dClearHoopsSpaceS2"` | Number | - | **Required** |
| (19) | Confinement Rebar Number y-dir (ny) | `"nGeneralRebarNumX"` | Integer | - | **Required** |
| (20) | Confinement Rebar Number z-dir (nz) | `"nGeneralRebarNumY"` | Integer | - | **Required** |
| (21) | [Rectangular Section - Effective Lateral Confining Stress] Confinement Rebar Yield Strength - User Input Option | `"bRectStrengthfyh"` | Boolean | false | Optional |
| (22) | Confinement Rebar Yield Strength | `"dRectStrengthfyh"` | Number | - | **Required** |
| (23) | Total Area of Confinement Rebars in y-dir - User Input Option | `"bGeneralAsx"` | Boolean | false | Optional |
| (24) | Total Area of Confinement Rebars in y-dir (Asy) | `"dGeneralAsx"` | Number | - | **Required** |
| (25) | Total Area of Confinement Rebars in z-dir - User Input Option | `"bGeneralAsy"` | Boolean | false | Optional |
| (26) | Total Area of Confinement Rebars in z-dir (Asz) | `"dGeneralAsy"` | Number | - | **Required** |
| (27) | Ratio of the Volume of Transverse Confining Steel to the Volume of Confined Concrete Core in y-dir - User Input Option | `"bRectRatiopx"` | Boolean | false | Optional |
| (28) | Ratio of the Volume of Transverse Confining Steel to the Volume of Confined Concrete Core in y-dir (ρy) | `"dRectRatiopx"` | Number | - | **Required** |
| (29) | Ratio of the Volume of Transverse Confining Steel to the Volume of Confined Concrete Core in z-dir - User Input Option | `"bRectRatiopy"` | Boolean | false | Optional |
| (30) | Ratio of the Volume of Transverse Confining Steel to the Volume of Confined Concrete Core in z-dir (ρz) | `"dRectRatiopy"` | Number | - | **Required** |
| (31) | Effective Lateral Confining Stress on the Concrete in the y-dir - User Input Option | `"bRectStressflx"` | Boolean | false | Optional |
| (32) | Effective Lateral Confining Stress on the Concrete in the y-dir (f’ly) | `"dRectStressflx"` | Number | - | **Required** |
| (33) | Effective Lateral Confining Stress on the Concrete in the z-dir - User Input Option | `"bRectStressfly"` | Boolean | false | Optional |
| (34) | Effective Lateral Confining Stress on the Concrete in the z-dir (f’lz) | `"dRectStressfly"` | Number | - | **Required** |
| (35) | Circular Section Data - Input Type · User Input: 1 | `"nCircSectAutoorUser"` | Integer | - | **Required** |
| (36) | Diameter of Spiral | `"dds"` | Number | - | **Required** |
| (35) | [Circular Section - Effective Lateral Confining Stress] Confinement Rebar Yield Strength - User Input Option | `"bCircularStrengthfyh"` | Boolean | false | Optional |
| (36) | Confinement Rebar Yield Strength (fyh) | `"dCircularStrengthfyh"` | Number | - | **Required** |
| (37) | Area of Confinement Rebar - User Input Option | `"bGeneralRebarArea"` | Boolean | false | Optional |
| (38) | Ratio of Volume of Transverse Confining Steel - User Input Option | `"bCircularRatiops"` | Boolean | false | Optional |
| (39) | Ratio of Volume of Transverse Confining Steel (ρs) | `"dCircularRatiops"` | Number | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ASSIGN_TYPE`, `A_B_M`, `A_B_P`, `C_M`, `C_P`, `D_M`, `D_P`, `ELASTIC_MODULUS`, `ENRGDS`, `EPSILON_C`, `EU`, `EUY`, `E_M`, `E_P`, `FMR_ITEMS`, `FSTR`, `FYR`, `INPUT_TYPE`, `ITEMS`, `JPROAD`, `OPT_CYCLIC_DEGRATION`, `OPT_STRENGTH_LOSS`, `OPT_SYMMETRIC`, `OPT_TOTAL_STR_LOSS_AT_E`, `OPT_UNLOADING_STIFF_FACTOR`, `OPT_USE_STRENGTH_LOSS`, `OPT_USE_TOTAL_STR_LOSS_AT_E`, `OPT_USE_YIELD_STRAIN`, `SHAPE_OF_CURVE`, `UNLOADING_STIFF_FACTOR`, `YIELD_STRAINS`, `YIELD_STRENGTHS`

<!-- /om-fields -->


---

## 29. `/db/FIBR`<a id="db-fibr"></a>

> **Fiber Division of Section** — 將斷面劃分為纖維（Fiber），並分配非彈性材料。

- **URL**: `{base url}/db/FIBR`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Fiber Division of Section ↗](https://support.midasuser.com/hc/en-us/articles/35944476555801)

### Specifications

> ⚠️ **2026-08-25 複核全面補充。** 完全缺少 `FIBR_BASE[]` 各纖維的實際屬性（REBAR_NAME/AREA/座標/材料鏈接等）8 個字段，以及頂層的監測纖維指定 2 個字段（文章 id `35944476555801`）。此外 `FIBR_BASE_KEY` 在表中寫為 Boolean，但原文 JSON Schema 和 Request Example 均按 **Integer**（纖維標識鍵值，例如 `752`）處理，已更正。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 纖維劃分名稱 | `"NAME"` | String | - | **Required** |
| 2 | 已分配的斷面 ID | `"SECT_KEY"` | Integer | - | **Required** |
| 3 | 分配類型 | `"ASSIGN_TYPE"` | Integer | - | **Required** |
| 4 | 非彈性材料特性名稱 | `"FIMP_NAME"` | Array[String, 6] | - | **Required** |
| 5 | 非彈性材料特性顏色 | `"FIMP_COLOR"` | Array[Object, 6] | - | Optional |
| (1) R/G/B | 顏色分量 | `"R"` `"G"` `"B"` | Integer | 0 | Optional |
| 6 | 纖維劃分基礎資料 | `"FIBR_BASE"` | Array[Object] | - | **Required** |
| (1) | 纖維基礎 Key | `"FIBR_BASE_KEY"` | Integer | - | **Required** |
| (2) | 鋼筋名稱 | `"REBAR_NAME"` | String | - | **Required** |
| (3) | 面積 | `"AREA"` | Number | - | **Required** |
| (4) | 中心 Y | `"CENTER_Y"` | Number | - | **Required** |
| (5) | 中心 Z | `"CENTER_Z"` | Number | - | **Required** |
| (6) | 纖維材料 ID | `"FIBER_MATL_ID"` | Number | - | **Required** |
| (7) | 面積（考慮鋼筋） | `"AREA_CONSIDER_REBAR"` | Number | - | **Required** |
| (8) | 鋼筋選項 | `"OPT_IS_REBAR"` | Boolean | - | **Required** |
| (9) | 點 Y | `"POINT_Y"` | Array[Number] | - | **Required** |
| (10) | 點 Z | `"POINT_Z"` | Array[Number] | - | **Required** |
| 7 | 監測纖維選項 | `"OPT_MONITORED_FIBER"` | Boolean | - | **Required** |
| 8 | 監測纖維 | `"MONITORED_FIBER"` | Array[Integer] | - | Require |

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "Column_Fiber",
      "SECT_KEY": 11001,
      "ASSIGN_TYPE": 0,
      "FIMP_NAME": [
        "Steel", "Cover Concrete", "Core Conc 1",
        "Core Conc 1", "Core Conc 1", "Core Conc 1"
      ],
      "FIMP_COLOR": [
        {"R": 255, "G": 0, "B": 0},
        {"R": 128, "G": 128, "B": 128},
        {"R": 0, "G": 128, "B": 0},
        {"R": 0, "G": 128, "B": 0},
        {"R": 0, "G": 128, "B": 0},
        {"R": 0, "G": 128, "B": 0}
      ],
      "FIBR_BASE": [
        {
          "FIBR_BASE_KEY": 752,
          "REBAR_NAME": "",
          "AREA": 0.00688072,
          "CENTER_Y": -1.05047e-16,
          "CENTER_Z": 1.06179,
          "FIBER_MATL_ID": 1,
          "AREA_CONSIDER_REBAR": 0,
          "OPT_IS_REBAR": false,
          "POINT_Y": [0.0527429, 0.0527429, -0.0527429, -0.0527429, 0],
          "POINT_Z": [1.08596, 1.029, 1.029, 1.08596, 1.1025]
        }
      ],
      "OPT_MONITORED_FIBER": true,
      "MONITORED_FIBER": [0, 0, 0, 0, 0, 0]
    }
  }
}
```

---

## 30. `/db/GRDP`<a id="db-grdp"></a>

> **Group Damping** — 按材料組、結構群組、邊界群組設置阻尼比。

- **URL**: `{base url}/db/GRDP`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Group Damping ↗](https://support.midasuser.com/hc/en-us/articles/35944577940633)

### Specifications

> ⚠️ **2026-08-25 複核全面補充。** 該端點同時涵蓋兩種阻尼比指定方式 — **Strain Energy Proportional**（應變能比例，按模態計算阻尼比）和 **Element Mass & Stiffness Proportional**（Rayleigh 阻尼係數直接/基于模態計算）— 但此前版本只有 Strain Energy 一側的部分（3 個字段），Element Mass & Stiffness Proportional 系列 18 個字段（包括用于分組覆蓋的 `GROUP_DAMPING_ITEMS[]` 的 13 個子字段）以及組優先級 4 個字段完全缺失（文章 id `35944577940633`）。

#### Strain Energy Proportional

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Strain Energy Proportional | `"bExistStrain"` | Boolean | - | **Required** |
| 2 | [Strain Energy Proportional] 指定單元和邊界的阻尼比 · 以物件形式輸入資料 | `"STRAIN_GROUP_ITEMS"` | Array[Object] | - | **Required** |
| (1) | 阻尼比類型 · 材料: `"MATERIAL"` / 結構群組: `"STRUCTURE"` / 邊界: `"BOUNDARY"` | `"GROUP_TYPE"` | String | - | **Required** |
| (2) | 阻尼比名稱 · 材料: ID · 結構群組: 名稱 · 邊界: 名稱 | `"GROUP_NAME"` | String | - | **Required** |
| (3) | 阻尼比 | `"DAMPING_RATIO"` | Number | - | **Required** |
| 3 | 僅在使用時計算 | `"OPT_CALC_WHEN_USED"` | Boolean | - | **Required** |
| 4 | 材料資料與結構群組之間的優先級 · 材料資料: 0 · 結構群組: 1 | `"STRAIN_GROUP_PRIORITY"` | Integer | - | **Required** |
| 5 | 結構群組之間的優先級 · 最小阻尼比: 0 · 最大阻尼比: 1 | `"STRAIN_VALUE_PRIORITY"` | Integer | - | **Required** |

#### Element Mass & Stiffness Proportional

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 6 | Element Mass & Stiffness Proportional | `"bExistElement"` | Boolean | - | **Required** |
| 7 | [Element Mass & Stiffness Proportional] 未指定的節點、單元和邊界 · 質量比例選項 | `"OPT_MASS_PROP_DEFAULT"` | Boolean | `false` | Optional |
| 8 | [Element Mass & Stiffness Proportional] 未指定的節點、單元和邊界 · 勁度比例 | `"OPT_STIFF_PROP_DEFAULT"` | Boolean | `false` | Optional |
| 9 | [Element Mass & Stiffness Proportional] 由模態阻尼計算 · 直接指定: 0 · 由模態阻尼計算: 1 | `"DIRECT_CALC_MODE_DEFAULT"` | Integer | - | **Required** |
| 10 | [Element Mass & Stiffness Proportional] 質量比例值 · 直接指定: 使用者輸入 · 由模態阻尼計算: 自動計算 | `"MASS_COEF_DEFAULT"` | Number | - | **Required** |
| 11 | [Element Mass & Stiffness Proportional] 勁度比例值 · 直接指定: 使用者輸入 · 由模態阻尼計算: 自動計算 | `"STIFF_COEF_DEFAULT"` | Number | - | **Required** |
| 12 | [Element Mass & Stiffness Proportional] 係數計算 · 頻率: 0 · 周期: 1 | `"FREQ_PERIOD_MODE_DEFAULT"` | Integer | - | **Required** |
| 13 | 頻率 模態 1 值 | `"FREQ_MODE_1_DEFAULT"` | Number | - | **Required** |
| 14 | 頻率 模態 2 值 | `"FREQ_MODE_2_DEFAULT"` | Number | - | **Required** |
| 15 | 周期 模態 1 值 | `"PERIOD_MODE_1_DEFAULT"` | Number | - | **Required** |
| 16 | 周期 模態 2 值 | `"PERIOD_MODE_2_DEFAULT"` | Number | - | **Required** |
| 17 | 阻尼比 模態 1 值 | `"DAMPING_MODE_1_DEFAULT"` | Number | - | **Required** |
| 18 | 阻尼比 模態 2 | `"DAMPING_MODE_2_DEFAULT"` | Number | - | **Required** |
| 19 | [Element Mass & Stiffness Proportional] 指定材料資料/組的阻尼係數 · 以物件形式輸入資料 | `"GROUP_DAMPING_ITEMS"` | Array[Object] | - | **Required** |
| 20 | [Element Mass & Stiffness Proportional] 材料資料與結構群組之間的優先級 · 材料資料: 0 · 結構群組: 1 | `"ELEM_GROUP_PRIORITY"` | Integer | - | **Required** |
| 21 | [Element Mass & Stiffness Proportional] 結構群組之間的優先級 · 最小阻尼比: 0 · 最大阻尼比: 1 | `"ELEM_VALUE_PRIORITY"` | Integer | - | **Required** |

> ⚠️ **第 18 項 `DAMPING_MODE_2_DEFAULT` 說明：** 官方 Specifications 表原文為 `Damping Ratio Mode 2 value6`，末尾多了數字 `6`。視為筆誤，保留倉庫的寫法。

`GROUP_DAMPING_ITEMS[]` 以組為單位覆蓋與上述第 7~18 項含義相同的字段，使用去掉 `"_DEFAULT"` 後綴的名稱：`GROUP_TYPE`/`GROUP_NAME`（與上方 `STRAIN_GROUP_ITEMS` 相同的 3 種規則）+ `STIFF_COEF`/`OPT_STIFF_PROP`/`MASS_COEF`/`OPT_MASS_PROP`/ `DIRECT_CALC_MODE`/`FREQ_PERIOD_MODE`/`FREQ_MODE_1`/`FREQ_MODE_2`/`PERIOD_MODE_1`/ `PERIOD_MODE_2`/`DAMPING_RATIO_MODE`/`DAMPING_RATIO_MODE_1`/`DAMPING_RATIO_MODE_2`。

### Request Body

```json
{
  "Assign": {
    "1": {
      "STIFF_COEF_DEFAULT": 0.0848826377636192,
      "MASS_COEF_DEFAULT": 0.04188790133333333,
      "OPT_CALC_WHEN_USED": true,
      "OPT_MASS_PROP_DEFAULT": true,
      "OPT_STIFF_PROP_DEFAULT": true,
      "DIRECT_CALC_MODE_DEFAULT": 1,
      "FREQ_PERIOD_MODE_DEFAULT": 0,
      "FREQ_MODE_1_DEFAULT": 0.1,
      "FREQ_MODE_2_DEFAULT": 0.2,
      "PERIOD_MODE_1_DEFAULT": 0,
      "PERIOD_MODE_2_DEFAULT": 0,
      "DAMPING_MODE_1_DEFAULT": 0.06,
      "DAMPING_MODE_2_DEFAULT": 0.07,
      "bExistElement": true,
      "bExistStrain": true,
      "GROUP_DAMPING_ITEMS": [
        {
          "GROUP_TYPE": "MATERIAL", "GROUP_NAME": "1",
          "STIFF_COEF": 0.005787452574792216, "OPT_STIFF_PROP": true,
          "MASS_COEF": 0.06854383854545451, "OPT_MASS_PROP": true,
          "DIRECT_CALC_MODE": 1, "FREQ_PERIOD_MODE": 0,
          "FREQ_MODE_1": 0.5, "FREQ_MODE_2": 0.6,
          "PERIOD_MODE_1": 0, "PERIOD_MODE_2": 0,
          "DAMPING_RATIO_MODE": 0,
          "DAMPING_RATIO_MODE_1": 0.02, "DAMPING_RATIO_MODE_2": 0.02
        }
      ],
      "STRAIN_GROUP_ITEMS": [
        { "GROUP_TYPE": "MATERIAL", "GROUP_NAME": "1", "DAMPING_RATIO": 0.02 }
      ],
      "ELEM_GROUP_PRIORITY": 0,
      "ELEM_VALUE_PRIORITY": 0,
      "STRAIN_GROUP_PRIORITY": 0,
      "STRAIN_VALUE_PRIORITY": 0
    }
  }
}
```

### Python 範例

```python
# 재료 1번 Strain Energy 감쇠비 2% + Rayleigh 계수(Frequency Mode 1/2 = 0.1/0.2Hz) 설정
grdp_data = {
    "Assign": {
        "1": {
            "bExistStrain": True,
            "bExistElement": True,
            "OPT_CALC_WHEN_USED": True,
            "OPT_MASS_PROP_DEFAULT": True,
            "OPT_STIFF_PROP_DEFAULT": True,
            "DIRECT_CALC_MODE_DEFAULT": 1,   # 1=모드 기반 산정
            "FREQ_PERIOD_MODE_DEFAULT": 0,   # 0=Frequency 기준
            "FREQ_MODE_1_DEFAULT": 0.1,
            "FREQ_MODE_2_DEFAULT": 0.2,
            "PERIOD_MODE_1_DEFAULT": 0,
            "PERIOD_MODE_2_DEFAULT": 0,
            "DAMPING_MODE_1_DEFAULT": 0.06,
            "DAMPING_MODE_2_DEFAULT": 0.07,
            "STIFF_COEF_DEFAULT": 0.0849,
            "MASS_COEF_DEFAULT": 0.0419,
            "STRAIN_GROUP_ITEMS": [
                {"GROUP_TYPE": "MATERIAL", "GROUP_NAME": "1", "DAMPING_RATIO": 0.05}
            ],
            "ELEM_GROUP_PRIORITY": 0,
            "ELEM_VALUE_PRIORITY": 0,
            "STRAIN_GROUP_PRIORITY": 0,
            "STRAIN_VALUE_PRIORITY": 0
        }
    }
}
midas_api("POST", "/db/GRDP", grdp_data)
```

---

## 31. `/db/ESSF`<a id="db-essf"></a>

> **Element Stiffness Scale Factor** — 直接分配各單元的斷面勁度修正係數。

- **URL**: `{base url}/db/ESSF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Element Stiffness Scale Factor ↗](https://support.midasuser.com/hc/en-us/articles/44613910309401)

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 項（物件陣列） | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | **Required** |
| (2) | Area · 斷面面積 | `"AREA_SF"` | Number | 1.0 | Optional |
| (3) | Asy · 抵抗單元局部 y 軸剪力的有效剪切面積 | `"ASY_SF"` | Number | 1.0 | Optional |
| (4) | Asz · 抵抗單元局部 z 軸剪力的有效剪切面積 | `"ASZ_SF"` | Number | 1.0 | Optional |
| (5) | Ixx · 繞單元局部 a 軸的抗扭慣性矩 | `"IXX_SF"` | Number | 1.0 | Optional |
| (6) | Iyy · 繞單元局部 y 軸的斷面慣性矩 | `"IYY_SF"` | Number | 1.0 | Optional |
| (7) | Izz · 繞單元局部 z 軸的斷面慣性矩 | `"IZZ_SF"` | Number | 1.0 | Optional |
| (8) | Weight · 用于計算自重的斷面面積 | `"WGT_SF"` | Number | 1.0 | Optional |
| (9) | 邊界群組 | `"GROUP_NAME"` | String | Blank | Optional |
| (10) | Part · 對于定義為組合類型的斷面，可以分别為 "Before"（組合作用前）、"After"（組合作用後）和 "All" 定義比例係數。 | `"iPart"` | String | `"Before"` | Optional |

### Request Body

```json
{
  "Assign": {
    "1": {
      "ITEMS": [{
        "ID": 1,
        "AREA_SF": 0.5,
        "ASY_SF": 0.6, "ASZ_SF": 0.7,
        "IXX_SF": 0.8, "IYY_SF": 0.8, "IZZ_SF": 0.9,
        "WGT_SF": 0.95,
        "GROUP_NAME": "",
        "iPart": "All"
      }]
    }
  }
}
```

> ⚠️ **2026-08-25 複核補充：** 缺少組合斷面專用字段 `iPart`（Before/After/All），已補充（文章 id `44613910309401`）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `ID` 類型（文檔 `Integer`，官方表 `Array [Object]`）— 官方文章 44613910309401 的請求範例「Element Stiffness Scale Factor - Single」中的 `Assign.1.ITEMS.ID` 使用 `1`（integer）。

### Python 範例

```python
# RC 기둥 균열 단면 강성 저감 (ACI 318 기준: Izz = 0.70, Iyy = 0.70)
essf_data = {
    "Assign": {
        "5": {
            "ITEMS": [{
                "ID": 1,
                "AREA_SF": 1.0,
                "ASY_SF": 1.0, "ASZ_SF": 1.0,
                "IXX_SF": 0.20,  # 비틀림 강성 저감
                "IYY_SF": 0.70,  # 균열 단면
                "IZZ_SF": 0.70,
                "WGT_SF": 1.0,
                "GROUP_NAME": ""
            }]
        }
    }
}
midas_api("POST", "/db/ESSF", essf_data)
```

---

## 32. `/db/MATD`<a id="db-matd"></a>

> **Modify Concrete Materials** — 查詢、修改現有混凝土材料（`TYPE:"CONC"`）的設計值（強度）和鋼筋等級。與 `/db/MATL` 不同，**僅支持 GET/PUT**。

- **URL**: `{base url}/db/MATD`
- **Methods**: `GET`, `PUT`
- **Source**: [Modify Concrete Materials ↗](https://support.midasuser.com/hc/en-us/articles/35993732216985-Modify-Concrete-Materials)

### Specifications

> ✅ **2026-09-06 確認已解決：** 原文 Specifications 表第 4 項 Key 為 `"RABAR_CODENAME"`（缺少 E 的筆誤），2026-09-01 原文更新後已更正為 `"REBAR_CODENAME"`（複核時 `REBAR_CODENAME` 出現 3 次，`RABAR_CODENAME` 0 次）。本文檔一開始就是正確寫法。

> ⚠️ **僅存在于 Schema 的字段（無說明依據）。** `DATA1.DESIGN` 下的 `bLAMBDA`/`dLAMBDA`/`bTRANSFER`/`dTRANSFERFCI` 4 個字段只存在于 JSON Schema，原文 Specifications 表和 Request Example 中都沒有說明或範例 — 推測與輕量混凝土 λ 係數、預力傳遞強度有關，但沒有必填與否、預設值的依據，僅供參考。此外，**2026-09-01 更新在頂層新增了 3 個字段**（見下表），它們同樣只存在于 Schema，表和範例中沒有。
>
> ✅ **原文 JSON Schema 語法錯誤 — 2026-10-04 確認已解決。** 2026-09-06 發現的 `"bSERVCHECK"` 前缺少逗號（`..."type": "number" } "bSERVCHECK": {...`）已在原文更新（2026-09-28）中更正。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `DATA1.DESIGN` 類型（文檔 `Object`，官方表 `String`）— 官方文章 35993732216985 的請求範例「Modify Concrete Materials」中的 `Assign.1.DATA1.DESIGN` 使用 `{"C_FC":16000,"C_FCI":11200}`（object）。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 材料類型 · 混凝土: "CONC" | `"TYPE"` | String | - | **Required** |
| 2 | 材料名稱 | `"NAME"` | String | - | **Required** |
| 3 | 混凝土材料資訊 | `"DATA1"` | Object | - | **Required** |
| 3-(1) | 材料規範名稱 | `"DATA1.CODENAME"` | String | - | **Required** |
| 3-(3) | 材料等級 | `"DATA1.CODEMATLNAME"` | String | - | **Required** |
| 3-(4) | 材料設計值 | `"DATA1.DESIGN"` | Object | - | **Required** |
| 3-(4)-i | 強度 | `"DATA1.DESIGN.C_FC"` | Number | - | GET only |
| 3-(4)-ii | （推測）是否應用 Lambda ⚠️表和範例中無依據 | `"DATA1.DESIGN.bLAMBDA"` | Boolean | - | 不明 |
| 3-(4)-iii | （推測）Lambda 值 ⚠️表和範例中無依據 | `"DATA1.DESIGN.dLAMBDA"` | Number | - | 不明 |
| 3-(4)-iv | 強度（初始） | `"DATA1.DESIGN.C_FCI"` | Number | - | GET only |
| 3-(4)-v | （推測）是否應用 Transfer ⚠️表和範例中無依據 | `"DATA1.DESIGN.bTRANSFER"` | Boolean | - | 不明 |
| 3-(4)-vi | （推測）Transfer 時的 fci 值 ⚠️表和範例中無依據 | `"DATA1.DESIGN.dTRANSFERFCI"` | Number | - | 不明 |
| 4 | 鋼筋規範名稱 | `"REBAR_CODENAME"` | String | - | **Required** |
| 5 | 主筋名稱 | `"MAINREBAR_REBARNAME"` | String | - | **Required** |
| 6 | 次要鋼筋名稱 | `"SUBREBAR_REBARNAME"` | String | Blank | Optional |
| 7 | 主筋 (fy) | `"MAINREBAR_B_FY"` | Number | 0 | GET only |
| 8 | 次要鋼筋 (fy) | `"SUBREBAR_B_FY"` | Number | 0 | GET only |
| 9 | 彈性模量比輸入選項 | `"bSERVCHECK"` | Boolean | `true` | Optional |
| 10 | 彈性模量短期比 | `"dSHORTTERM"` | Number | - | Optional |
| 11 | 彈性模量長期比 | `"dLONGTERM"` | Number | - | Optional |

> ⚠️ 官方 Specifications 表將 `MAINREBAR_B_FY`·`SUBREBAR_B_FY` 的必填欄寫為 `"GET"only`。視為寫法損壞，寫作 `GET only`。

> `C_FC`·`C_FCI`·`MAINREBAR_B_FY`·`SUBREBAR_B_FY` 是依賴 `CODENAME`/`CODEMATLNAME`/`REBAR_CODENAME` 的計算值，僅在 GET 回應中填充，PUT 請求時會被忽略。
>
> 第 9~11 項（`bSERVCHECK`/`dSHORTTERM`/`dLONGTERM`）在 2026-09-01 原文更新中被添加到 JSON Schema 頂層，**2026-09-28 原文更新後 Specifications 表中也新增了相應行**（上表為原文寫法原樣）。
>
> ✅ **2026-10-04 複核：** 原文 JSON Schema 中 `SUBREBAR_B_FY` 塊後缺少逗號（上述 2026-09-06 語法錯誤）現已修正為正常逗號，因此該塊是有效的 JSON。

### Request Body

```json
{
  "Assign": {
    "1": {
      "TYPE": "CONC",
      "NAME": "C16/20",
      "DATA1": {
        "CODENAME": "EN(RC)",
        "CODEMATLNAME": "C16/20",
        "DESIGN": { "C_FC": 16000, "C_FCI": 11200 }
      },
      "REBAR_CODENAME": "EN04(RC)",
      "MAINREBAR_REBARNAME": "ClassB",
      "SUBREBAR_REBARNAME": "ClassC",
      "MAINREBAR_B_FY": 500000,
      "SUBREBAR_B_FY": 600000
    }
  }
}
```

### Python 範例

```python
# 기존 콘크리트 재료(ID=1)의 철근 등급 수정
matd_data = {
    "Assign": {
        "1": {
            "TYPE": "CONC",
            "NAME": "C16/20",
            "DATA1": {
                "CODENAME": "EN(RC)",
                "CODEMATLNAME": "C16/20"
            },
            "REBAR_CODENAME": "EN04(RC)",
            "MAINREBAR_REBARNAME": "ClassB",
            "SUBREBAR_REBARNAME": "ClassC"
        }
    }
}
midas_api("PUT", "/db/MATD/1", matd_data)
```

---

## 33. `/db/SECV`<a id="db-secv"></a>

> **Virtual Section for Design** — 定義分配給設計用虛擬梁（Virtual Beam）的組合斷面。鍵必須與現有虛擬梁編號（`/db/VBEM`）一致。

- **URL**: `{base url}/db/SECV`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Properties - Virtual Section for Design ↗](https://support.midasuser.com/hc/en-us/articles/64608751935897-Section-Properties-Virtual-Section-for-Design)

> ⚠️ 官方文章 `SECTTYPE` 只允許 `"COMPOSITE"` 一種，`SHAPE` 有 `GI`/`CI`/`CT` 3 種。`SECT_AFTER.SLAB` 在官方 Specifications 表中標為 `Array [any]`，但 JSON Schema 定義為 `[Bc, tc, Hh[, Sg]]` 3~4 個 number，因此以 Schema 為准。字段構成與 `/db/SECT` 的 `COMPOSITE` 相似，但是獨立的端點。
>
> ⚠️ 2026-11-26 官方修訂：JSON Schema 中"`SECT_BEFORE.SHAPE` 為 `CI`/`CT` 時需要 `SECT_AFTER.SLAB`（3~4 個）"這一條件（`allOf` / `if`·`then`）已被刪除。`SLAB` 本身的 `minItems: 3`·`maxItems: 4` 保持不變，Specifications 表仍將 `SLAB` 標為 Required(CI/CT)，因此下表仍以表為准。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 斷面資料類型 | `"SECTTYPE"` | String | - | **Required** |
| 2 | 斷面名稱 約束: · 長度: 最小 1 | `"SECT_NAME"` | String | - | **Required** |
| 3 | 斷面資料 - Before | `"SECT_BEFORE"` | Object | - | Optional |
| 3.1 | └ 基准點 (Cardinal Point) | `"OFFSET_PT"` | String | - | Optional |
| 3.2 | └ 偏移中心 | `"OFFSET_CENTER"` | Integer | - | Optional |
| 3.3 | └ 使用者偏移參考 | `"USER_OFFSET_REF"` | Integer | - | Optional |
| 3.4 | └ 水平偏移選項 | `"HORZ_OFFSET_OPT"` | Integer | - | Optional |
| 3.5 | └ I 端使用者偏移 Y | `"USERDEF_OFFSET_YI"` | Number | - | Optional |
| 3.6 | └ J 端使用者偏移 Y | `"USERDEF_OFFSET_YJ"` | Number | - | Optional |
| 3.7 | └ 垂直偏移選項 | `"VERT_OFFSET_OPT"` | Integer | - | Optional |
| 3.8 | └ I 端使用者偏移 Z | `"USERDEF_OFFSET_ZI"` | Number | - | Optional |
| 3.9 | └ J 端使用者偏移 Z | `"USERDEF_OFFSET_ZJ"` | Number | - | Optional |
| 3.10 | └ 考慮剪切變形 | `"USE_SHEAR_DEFORM"` | Boolean | false | Optional |
| 3.11 | └ 考慮翹曲效應 | `"USE_WARPING_EFFECT"` | Boolean | false | Optional |
| 3.12 | └ Hambly 等效斷面 | `"USE_HAMBLY_EQ"` | Boolean | false | Optional |
| 3.13 | └ 主梁形狀 · 鋼組合 I: "GI" · PSC 組合 I: "CI" · PSC 組合 T: "CT" | `"SHAPE"` | String | - | **Required**（指定 `SECT_BEFORE` 時） |
| 3.14 | └ 斷面資料類型 | `"DATATYPE"` | Integer | - | Optional |
| 3.15 | └ 斷面類型 | `"TYPE"` | Integer | - | Optional |
| 3.16 | └ I 端主梁斷面 | `"SECT_I"` | Object | - | Optional |
| 3.16.1 | 　　└ [General] I 端斷面尺寸 | `"vSIZE"` | Array[Number] | - | Optional |
| 3.16.2 | 　　└ [General] PSC 尺寸 A | `"vSIZE_PSC_A"` | Array[Number] | - | Optional |
| 3.16.3 | 　　└ [General] PSC 尺寸 B | `"vSIZE_PSC_B"` | Array[Number] | - | Optional |
| 3.16.4 | 　　└ [General] PSC 尺寸 C | `"vSIZE_PSC_C"` | Array[Number] | - | Optional |
| 3.16.5 | 　　└ [General] PSC 尺寸 D | `"vSIZE_PSC_D"` | Array[Number] | - | Optional |
| 3.16.6 | 　　└ [General] 使用對稱計算 | `"USE_SYM_CALC"` | Boolean | - | Optional |
| 3.16.7 | 　　└ [General] 斷面勁度 | `"SODSTIFF"` | Object | - | Optional |
| 3.16.7.1 | 　　　　└ [General] 抗扭勁度編號 | `"TOSTIFNOS"` | Integer | - | Optional |
| 3.16.7.2 | 　　　　└ [General] 橋面板勁度編號 | `"DECKSTIFFNO"` | Integer | - | Optional |
| 3.17 | └ J 端主梁斷面 | `"SECT_J"` | Object | - | Optional |
| 3.17.1 | 　　└ [General] J 端斷面尺寸 | `"vSIZE"` | Array[Number] | - | Optional |
| 3.18 | └ Y 向變化 | `"Y_VAR"` | Integer | - | Optional |
| 3.19 | └ Z 向變化 | `"Z_VAR"` | Integer | - | Optional |
| 3.20 | └ 源斷面類型 | `"SRC_TYPE"` | Integer | - | Optional |
| 3.21 | └ 彈性模量比，鋼/混凝土 | `"MATL_ELAST"` | Number | - | Optional |
| 3.22 | └ 重度比，鋼/混凝土 | `"MATL_DENS"` | Number | - | Optional |
| 3.23 | └ 鋼材泊松比 | `"MATL_POIS_S"` | Number | - | Optional |
| 3.24 | └ 混凝土泊松比 | `"MATL_POIS_C"` | Number | - | Optional |
| 3.25 | └ 材料勁度係數 | `"MATL_STIF_FACTOR"` | Number | - | Optional |
| 3.26 | └ 熱膨脹比 | `"MATL_THERMAL"` | Number | - | Optional |
| 3.27 | └ 勁度計算選項 | `"CALC_STIFF_OPT"` | Integer | - | Optional |
| 3.28 | └ 多重彈性模量選項 | `"USE_MULTI_ELAST"` | Boolean | false | Optional |
| 3.29 | └ PSC 形狀選項 1 | `"PSC_OPT1"` | String | - | Optional |
| 3.30 | └ PSC 形狀選項 2 | `"PSC_OPT2"` | String | - | Optional |
| 3.31 | └ 連接選項 | `"JOINT"` | Array[Boolean] | - | Optional |
| 3.32 | └ 長期 Es/Ec | `"LONGTERM_ESEC"` | Number | - | Optional |
| 3.33 | └ 乾縮 Es/Ec | `"SHRINK_ESEC"` | Number | - | Optional |
| 4 | 斷面資料 - After | `"SECT_AFTER"` | Object | - | Optional |
| 4.1 | └ 組合後斷面 | `"SECT_I"` | Object | - | Optional |
| 4.1.1 | 　　└ [General] 組合後 I 端尺寸 | `"vSIZE"` | Array[Number] | - | Optional |
| 4.2 | └ 板尺寸 約束: · 項數: 3 ~ 4 [Bc, tc, Hh[, Sg]]；CI/CT 需要 3 或 4 個值。 | `"SLAB"` | Array[Number] | - | **Required** (`CI`/`CT`) |
| 5 | 組合 J 端 | `"COMPOSITE_J"` | Object | - | Optional |
| 5.1 | └ 基礎斷面名稱 | `"DB_NAME"` | String | - | Optional |
| 5.2 | └ J 端斷面名稱 | `"SECT_NAME"` | String | - | Optional |
| 5.3 | └ J 端組合尺寸 | `"vSIZE"` | Array[Number] | - | Optional |

> 官方 JSON Schema 中 `vSIZE` 的說明："Primary section dimensions. GI uses [B1, B2, B3, B4, H, t1, t2, tw]."

> 官方 JSON Schema 中 `vSIZE` 的說明："After-composite dimensions. GI uses [Sg, Top, Bot]."

### Request / Response JSON

```json
{
  "Assign": {
    "1": {
      "SECTTYPE": "COMPOSITE",
      "SECT_NAME": "VB_D1",
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
        "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
        "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
        "USE_SHEAR_DEFORM": true, "USE_WARPING_EFFECT": false, "USE_HAMBLY_EQ": false,
        "SHAPE": "CI",
        "SECT_I": {
          "vSIZE_PSC_A": [0, 0.1016, 0.127, 0.0508, 0, 1.1684, 0.2286, 0, 0, 0.2032],
          "vSIZE_PSC_B": [0.1016, 0.6096, 0.4318, 0, 0.3302, 0, 0],
          "vSIZE_PSC_C": [0.1016, 0.127, 0.0508, 0, 1.1684, 0.2286, 0, 0, 0.2032],
          "vSIZE_PSC_D": [0.1016, 0.6096, 0.4318, 0, 0.3302, 0, 0]
        },
        "MATL_ELAST": 1.173905142649464, "MATL_DENS": 1,
        "MATL_POIS_S": 0.167, "MATL_POIS_C": 0.167, "MATL_THERMAL": 1,
        "USE_MULTI_ELAST": false, "PSC_OPT1": "", "PSC_OPT2": "",
        "JOINT": [false, true, false, false, false, true, false, false, false]
      },
      "SECT_AFTER": { "SLAB": [2.5, 0.22, 0.0500003333333333, 0] }
    }
  }
}
```

> GET 回應的頂層鍵為 `"SECV"`，其下與 `Assign` 結構相同。

### Python 範例

```python
# 가상 보 1번에 PSC Composite I 설계용 단면 지정 (사전에 /db/VBEM 으로 가상 보 정의 필요)
secv_data = {
    "Assign": {
        "1": {
            "SECTTYPE": "COMPOSITE", "SECT_NAME": "VB_D1",
            "SECT_BEFORE": {
                "OFFSET_PT": "CC", "SHAPE": "CI",
                "SECT_I": {
                    "vSIZE_PSC_A": [0, 0.1016, 0.127, 0.0508, 0, 1.1684, 0.2286, 0, 0, 0.2032],
                    "vSIZE_PSC_B": [0.1016, 0.6096, 0.4318, 0, 0.3302, 0, 0],
                    "vSIZE_PSC_C": [0.1016, 0.127, 0.0508, 0, 1.1684, 0.2286, 0, 0, 0.2032],
                    "vSIZE_PSC_D": [0.1016, 0.6096, 0.4318, 0, 0.3302, 0, 0]
                },
                "MATL_ELAST": 1.1739, "MATL_DENS": 1,
                "MATL_POIS_S": 0.167, "MATL_POIS_C": 0.167, "MATL_THERMAL": 1
            },
            "SECT_AFTER": {"SLAB": [2.5, 0.22, 0.05, 0]}
        }
    }
}
midas_api("POST", "/db/SECV", secv_data)
```

---

## 34. `DESIGN/SECT`<a id="design-sect"></a>

> **Section for Design** — 定義設計用斷面。鍵為斷面 ID，每個值的結構與 [`/db/SECT`](#db-sect) 相同。

- **URL**: `{base url}/DESIGN/SECT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [DESIGN/SECT : Section for Design ↗](https://support.midasuser.com/hc/en-us/articles/59471991932441)

> ⚠️ 2026-11-26 文檔化。官方文章**沒有請求/回應範例**，正文字段引用 `/db/SECT` 各斷面類型的文章。下面的範例轉錄自本章第 12 節的 DB/User 斷面結構，

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵控物件（字典）。每個屬性名是斷面 ID 字符串（例如 "1"）。每個值使用與 /db/SECT 相同的 payload 結構。 | `"Assign"` | Object | - | **Required** |
| 1.1 | └ 斷面主體 ([/db/SECT](#db-sect)) | （斷面 ID） | Object | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "1": {
      "SECTTYPE": "DBUSER",
      "SECT_NAME": "H300x150",
      "SECT_BEFORE": {
        "OFFSET_PT": "CC",
        "USE_SHEAR_DEFORM": true,
        "SHAPE": "H",
        "DATATYPE": 1,
        "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H300x150x6.5/9"}
      }
    }
  }
}
```

### Python 範例

```python
# 설계용 단면 조회
midas_api("GET", "/DESIGN/SECT")
```

<!-- om-fields:59471991932441 -->
**OM 原文補充字段 — DESIGN/SECT : Section for Design ([59471991932441](https://support.midasuser.com/hc/en-us/articles/59471991932441))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`article`, `label`, `order`, `vSIZE`

<!-- /om-fields -->


---

## 35. `/db/CSGR`<a id="db-csgr"></a>

> **Castellated Section Group** — 定義蜂窩梁（Castellated）斷面組。指定組名稱和所屬單元編號列表。（2026-11-30 官方新增）

- **URL**: `{base url}/db/CSGR`
- **Methods**: `GET`, `POST`, `PUT`, `DELETE`
- **Source**: [Castellated Section Group ↗](https://support.midasuser.com/hc/en-us/articles/64860399526553)

### JSON Schema

```json
{
  "type": "object",
  "properties": {
    "NAME": { "type": "string", "minLength": 1, "maxLength": 30 },
    "ELEMLIST": { "type": "array", "minItems": 1, "items": { "type": "integer" } }
  },
  "required": ["NAME", "ELEMLIST"]
}
```

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵值物件（字典）。每個屬性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 組名稱 | `"NAME"` | string | - | **Required** |
| 2 | 單元列表 | `"ELEMLIST"` | array [integer] | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "4": { "NAME": "CB4", "ELEMLIST": [10, 8] }
  }
}
```

### Response Body (GET)

```json
{
  "CSGR": {
    "4": { "NAME": "CB4", "ELEMLIST": [10, 8] }
  }
}
```

### Python 範例

```python
csgr_data = {
    "Assign": {
        "4": {
            "NAME": "CB4",
            "ELEMLIST": [10, 8]
        }
    }
}
midas_api("POST", "/db/CSGR", csgr_data)
```

---

## 完整工作流範例 — 自動設置材料·斷面·厚度<a id="workflow-example"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY"

def midas_api(method, endpoint, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}

# ── Step 1: 재료 정의 ─────────────────────────────────────
midas_api("POST", "/db/MATL", {
    "Assign": {
        "1": {
            "TYPE": "CONC", "NAME": "C24",
            "bMASS_DENS": False, "DAMP_RAT": 0.05,
            "HE_SPEC": 0, "HE_COND": 0, "PLMT": 0, "P_NAME": "",
            "PARAM": [{"P_TYPE": 1, "STANDARD": "KS21(RC)", "CODE": "", "DB": "C24", "bELAST": False}]
        },
        "2": {
            "TYPE": "STEEL", "NAME": "SS400",
            "bMASS_DENS": False, "DAMP_RAT": 0.02,
            "HE_SPEC": 0, "HE_COND": 0, "PLMT": 0, "P_NAME": "",
            "PARAM": [{"P_TYPE": 1, "STANDARD": "KS21(S)", "CODE": "", "DB": "SS400", "bELAST": False}]
        }
    }
})

# ── Step 2: 단면 정의 (H형강 DB) ───────────────────────────
midas_api("POST", "/db/SECT", {
    "Assign": {
        "1": {
            "SECTTYPE": "DBUSER", "SECT_NAME": "H300x150",
            "SECT_BEFORE": {
                "OFFSET_PT": "CC",
                "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
                "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
                "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
                "USE_SHEAR_DEFORM": True, "USE_WARPING_EFFECT": True,
                "SHAPE": "H", "DATATYPE": 1,
                "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H300x150x6.5/9"}
            }
        },
        "2": {
            "SECTTYPE": "DBUSER", "SECT_NAME": "H400x200",
            "SECT_BEFORE": {
                "OFFSET_PT": "CC",
                "OFFSET_CENTER": 0, "USER_OFFSET_REF": 0,
                "HORZ_OFFSET_OPT": 0, "USERDEF_OFFSET_YI": 0,
                "VERT_OFFSET_OPT": 0, "USERDEF_OFFSET_ZI": 0,
                "USE_SHEAR_DEFORM": True, "USE_WARPING_EFFECT": True,
                "SHAPE": "H", "DATATYPE": 1,
                "SECT_I": {"DB_NAME": "KS21", "SECT_NAME": "H400x200x8/13"}
            }
        }
    }
})

# ── Step 3: 두께 정의 (슬래브, 벽체) ──────────────────────
midas_api("POST", "/db/THIK", {
    "Assign": {
        "1": {"NAME": "Slab_200",  "TYPE": "VALUE", "bINOUT": False, "T_IN": 0.20, "T_OUT": 0, "O_VALUE": 0},
        "2": {"NAME": "Wall_250",  "TYPE": "VALUE", "bINOUT": False, "T_IN": 0.25, "T_OUT": 0, "O_VALUE": 0},
        "3": {"NAME": "Slab_150",  "TYPE": "VALUE", "bINOUT": False, "T_IN": 0.15, "T_OUT": 0, "O_VALUE": 0},
    }
})

print("✓ 재료, 단면, 두께 정의 완료")
```
