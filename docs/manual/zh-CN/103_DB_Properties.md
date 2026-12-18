# 103. DB – Properties（属性）

> **非官方参考译文**，原文为 [103_DB_Properties.md](../103_DB_Properties.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **Source**: [MIDAS API Online Manual](https://support.midasuser.com/hc/ko/articles/33016922742937-MIDAS-API-Online-Manual)  
> **同步日期**: 2026-07-12  
> **涵盖的端点**: `/db/MATL`, `/db/MATL-M1`, `/db/IMFM`, `/db/IMFM-M1`, `/db/TDMF`, `/db/TDMT`, `/db/TDME`, `/db/EDMP`, `/db/TMAT`, `/db/EPMT`, `/db/EPMT-M1`, `/db/SECT`, `/db/THIK`, `/db/TSGR`, `/db/SECF`, `/db/RPSC`, `/db/STRPSSM`, `/db/PSSF`, `/db/VBEM`, `/db/VSEC`, `/db/EWSF`, `/db/IEHC`, `/db/IEHG`, `/db/IEHG-BEAM-M1`, `/db/IEHG-TRUSS-M1`, `/db/IEHG-GL-M1`, `/db/IEHG-PSS-M1`, `/db/FIMP`, `/db/FIBR`, `/db/GRDP`, `/db/ESSF`, `/db/MATD`, `/db/SECV`, `DESIGN/SECT`, `/db/CSGR`

---

## 目录<a id="contents"></a>

| No. | Endpoint | 功能 | Methods |
|-----|----------|------|---------|
| 1 | [`/db/MATL`](#db-matl) | 材料特性 | POST, GET, PUT, DELETE |
| 2 | [`/db/MATL-M1`](#db-matl-m1) | 材料特性 (Hyper-S) | POST, GET, PUT, DELETE |
| 3 | [`/db/IMFM`](#db-imfm) | 纤维模型非弹性材料特性 | POST, GET, PUT, DELETE |
| 4 | [`/db/IMFM-M1`](#db-imfm-m1) | 自动生成用非弹性材料链接 (Hyper-S) | POST, GET, PUT, DELETE |
| 5 | [`/db/TDMF`](#db-tdmf) | 时间依存材料 – 用户定义 | POST, GET, PUT, DELETE |
| 6 | [`/db/TDMT`](#db-tdmt) | 时间依存材料 – 徐变/收缩 | POST, GET, PUT, DELETE |
| 7 | [`/db/TDME`](#db-tdme) | 时间依存材料 – 抗压强度 | POST, GET, PUT, DELETE |
| 8 | [`/db/EDMP`](#db-edmp) | 变更特性 | POST, GET, PUT, DELETE |
| 9 | [`/db/TMAT`](#db-tmat) | 时间依存材料链接 | POST, GET, PUT, DELETE |
| 10 | [`/db/EPMT`](#db-epmt) | 塑性材料 | POST, GET, PUT, DELETE |
| 11 | [`/db/EPMT-M1`](#db-epmt-m1) | 塑性材料 (Hyper-S) | POST, GET, PUT, DELETE |
| 12 | [`/db/SECT`](#db-sect) | 截面特性 | POST, GET, PUT, DELETE |
| 13 | [`/db/THIK`](#db-thik) | 厚度 | POST, GET, PUT, DELETE |
| 14 | [`/db/TSGR`](#db-tsgr) | 变截面组 | POST, GET, PUT, DELETE |
| 15 | [`/db/SECF`](#db-secf) | 截面管理器 – 刚度 | POST, GET, PUT, DELETE |
| 16 | [`/db/RPSC`](#db-rpsc) | 截面管理器 – 钢筋 | POST, GET, PUT, DELETE |
| 17 | [`/db/STRPSSM`](#db-strpssm) | 截面管理器 – 应力点 | POST, GET, PUT, DELETE |
| 18 | [`/db/PSSF`](#db-pssf) | 截面管理器 – 板刚度比例系数 | POST, GET, PUT, DELETE |
| 19 | [`/db/VBEM`](#db-vbem) | 虚拟梁 | POST, GET, PUT, DELETE |
| 20 | [`/db/VSEC`](#db-vsec) | 虚拟截面 | POST, GET, PUT, DELETE |
| 21 | [`/db/EWSF`](#db-ewsf) | 有效宽度比例系数 | POST, GET, PUT, DELETE |
| 22 | [`/db/IEHC`](#db-iehc) | 非弹性铰控制数据 | POST, GET, PUT, DELETE |
| 23 | [`/db/IEHG`](#db-iehg) | 分配非弹性铰特性 | POST, GET, PUT, DELETE |
| 24 | [`/db/IEHG-BEAM-M1`](#db-iehg-beam-m1) | 分配非弹性铰 – 梁 (Hyper-S) | POST, GET, PUT, DELETE |
| 25 | [`/db/IEHG-TRUSS-M1`](#db-iehg-truss-m1) | 分配非弹性铰 – 桁架 (Hyper-S) | POST, GET, PUT, DELETE |
| 26 | [`/db/IEHG-GL-M1`](#db-iehg-gl-m1) | 分配非弹性铰 – 一般连接 (Hyper-S) | POST, GET, PUT, DELETE |
| 27 | [`/db/IEHG-PSS-M1`](#db-iehg-pss-m1) | 分配非弹性铰 – 点弹性支承 (Hyper-S) | POST, GET, PUT, DELETE |
| 28 | [`/db/FIMP`](#db-fimp) | 非弹性材料特性 | POST, GET, PUT, DELETE |
| 29 | [`/db/FIBR`](#db-fibr) | 截面纤维划分 | POST, GET, PUT, DELETE |
| 30 | [`/db/GRDP`](#db-grdp) | 组阻尼 | POST, GET, PUT, DELETE |
| 31 | [`/db/ESSF`](#db-essf) | 单元刚度比例系数 | POST, GET, PUT, DELETE |
| 32 | [`/db/MATD`](#db-matd) | 修改混凝土材料 | GET, PUT |
| 33 | [`/db/SECV`](#db-secv) | 设计用虚拟截面 | POST, GET, PUT, DELETE |
| 34 | [`DESIGN/SECT`](#design-sect) | 设计用截面 | POST, GET, PUT, DELETE |
| 35 | [`/db/CSGR`](#db-csgr) | 蜂窝梁截面组（Castellated） | GET, POST, PUT, DELETE |

---

## 通用设置<a id="common-settings"></a>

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

> **Material Properties** — 定义材料特性。支持 DB（标准）、Isotropic（各向同性）、Orthotropic（正交各向异性）3 种类型。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 材料类型 • 混凝土: `"CONC"` • 钢材: `"STEEL"` • SRC: `"SRC"` • 铝: `"ALUMINUM"` • 用户定义: `"USER"` | `"TYPE"` | String | - | **Required** |
| 2 | 材料名称 | `"NAME"` | String | - | **Required** |
| 3 | 比热 | `"HE_SPEC"` | Number | 0 | Optional |
| 4 | 热传导率 | `"HE_COND"` | Number | 0 | Optional |
| 5 | 塑性材料编号 | `"PLMT"` | Integer | 0 | Optional |
| 6 | 塑性材料名称 | `"P_NAME"` | String | Blank | Optional |
| 7 | 使用质量密度 | `"bMASS_DENS"` | Boolean | false | Optional |
| 8 | 阻尼比 | `"DAMP_RAT"` | Number | 0 | Optional |
| 9 | 材料参数 | `"PARAM"` | Object | - | **Required** |
| (1) | 材料类型 · 标准: 1 · 各向同性: 2 · 正交各向异性: 3 | `"P_TYPE"` | Integer | - | **Required** |

> ⚠️ 官方 Specifications 表将 `TYPE` 的 User Defined 值写为 `"User"`，但同一文章的请求示例使用 `"USER"`。已采用示例。

#### PARAM — P_TYPE = 1 (Standard / DB)

| 子编号 | 说明 | Key | 值类型 | 默认值 | 必填 |
|---------|-------------|-----|------------|---------|----------|
| (2) | 标准名称 | `"STANDARD"` | String | - | **Required** |
| (3) | 规范名称 | `"CODE"` | String | Blank | Optional |
| (4) | DB 名称 | `"DB"` | String | - | **Required** |
| (5) | [当材料类型 "P_TYPE" 为 1（Standard）时] 用户定义选项的弹性模量 · JTG3362-18(S) | `"bELAST"` | Boolean | false | Optional |

#### PARAM — P_TYPE = 2 (Isotropic / User)

| 子编号 | 说明 | Key | 值类型 | 默认值 | 必填 |
|---------|-------------|-----|------------|---------|----------|
| (2) | 弹性模量 | `"ELAST"` | Number | - | **Required** |
| (3) | [当材料类型 "P_TYPE" 为 2（Isotropic）时] 泊松比 | `"POISN"` | Number | - | **Required** |
| (4) | 热膨胀系数 | `"THERMAL"` | Number | - | **Required** |
| (5) | [当材料类型 "P_TYPE" 为 2（Isotropic）时] 重度 | `"DEN"` | Number | - | **Required** |
| (6) | 质量密度 | `"MASS"` | Number | - | **Required** |

#### PARAM — P_TYPE = 3 (Orthotropic / User)

| 子编号 | 说明 | Key | 值类型 | 默认值 | 必填 |
|---------|-------------|-----|------------|---------|----------|
| (2) | [当材料类型 "P_TYPE" 为 3（Orthotropic）时] 弹性模量 | `"ELAST_M"` | Array[Number] | - | **Required** |
| (3) | [当材料类型 "P_TYPE" 为 3（Orthotropic）时] 泊松比 | `"POISN_M"` | Array[Number] | - | **Required** |
| (4) | [当材料类型 "P_TYPE" 为 3（Orthotropic）时] 热膨胀系数 | `"THERMAL_M"` | Array[Number] | - | **Required** |
| (5) | [当材料类型 "P_TYPE" 为 3（Orthotropic）时] 剪切模量 | `"SHEAR_M"` | Array[Number] | - | **Required** |
| (6) | [当材料类型 "P_TYPE" 为 3（Orthotropic）时] 重度 | `"DEN"` | Number | - | **Required** |
| (7) | 质量密度 | `"MASS"` | Number | - | **Required** |

### Request Body 示例

#### Standard DB 材料（钢材 + 混凝土）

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

### Python 示例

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

> **Material Properties (Hyper-S)** — Hyper-S 求解器专用的材料特性定义。  
> ¹⁾ 使用相同的 `/db/MATL` 端点，但额外支持 Hyper-S 专用参数。

- **URL**: `{base url}/db/MATL-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Material Properties (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56396523438873)

> **Note**: 这是 Hyper-S 求解器专用端点。基本材料结构与 `/db/MATL` 相同，并额外支持 Hyper-S 专用的超弹性（Hyperelastic）材料模型。

```python
# Hyper-S 재료 조회
result = midas_api("GET", "/db/MATL-M1")
```

<!-- om-fields:56396523438873 -->
**OM 原文补充字段 — Material Properties ([56396523438873](https://support.midasuser.com/hc/en-us/articles/56396523438873))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

> **Inelastic Material Properties for Fiber Model** — 分配纤维模型（Fiber Model）非弹性材料特性。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 混凝土非弹性材料 | `"CONC_NAME"` | String | Blank | Optional |
| 2 | 柱约束混凝土 | `"CONFINED_CONC_NAME"` | String | Blank | Optional |
| 3 | 钢筋非弹性材料 | `"REBAR_NAME"` | String | Blank | Optional |

#### 钢材材料

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 钢材非弹性材料 | `"STEEL_NAME"` | String | Blank | Optional |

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

### Python 示例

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

> **Inelastic Material Link for Auto Generation (Hyper-S)** — Hyper-S 专用的非弹性材料自动生成链接。

- **URL**: `{base url}/db/IMFM-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Inelastic Material Link for Auto Generation ↗](https://support.midasuser.com/hc/ko/articles/56375076523929)

```python
result = midas_api("GET", "/db/IMFM-M1")
```

<!-- om-fields:56375076523929 -->
**OM 原文补充字段 — Inelastic Material Link for Auto Generation ([56375076523929](https://support.midasuser.com/hc/en-us/articles/56375076523929))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

> **Time Dependent Material – User Defined** — 定义徐变/收缩/松弛的用户自定义函数。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 材料函数名称 | `"NAME"` | String | - | **Required** |
| 2 | 材料函数类型 • 徐变: `"CREEP"` • 收缩应变: `"SHRINK"` • 松弛: `"RELAX"` | `"FTYPE"` | String | - | **Required** |
| 3 | 比例系数 | `"SCALE"` | Number | - | **Required** |
| 4 | 说明 | `"DESC"` | String | Blank | Optional |
| 5 | 函数数据 · 以对象形式输入数据 | `"vDAY"` | Array[Object] | - | **Required** |
| (1) | 时间 | `"DAY"` | Number | - | **Required** |
| (2) | 值 | `"VALUE"` | Number | - | **Required** |
| 6 (Creep only) | 徐变类型 • 比徐变: `"SC"` • 徐变函数: `"CF"` • 徐变系数: `"CC"` | `"CTYPE"` | String | - | **Required** |
| 6 (Relax only) | 松弛时间 • 小时: 0 • 天: 1 | `"RELAXATION"` | Integer | - | **Required** |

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

### Python 示例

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
**OM 原文补充字段 — Time Dependent Material Properties - User Defined ([35807665049369](https://support.midasuser.com/hc/en-us/articles/35807665049369))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ELAST`

<!-- /om-fields -->


---

## 6. `/db/TDMT`<a id="db-tdmt"></a>

> **Time Dependent Material – Creep/Shrinkage** — 定义基于规范的徐变/收缩材料特性。支持 CEB-FIP（2010/1990/1978）、ACI、KDS 等多种国际/国内规范。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 时间依存材料名称 | `"NAME"` | String | - | **Required** |
| 2 | 规范名称 ¹⁾ | `"CODE"` | String | - | **Required** |
| 3 | 抗压强度 | `"STR"` | Number | - | **Required** |
| 4 | 相对湿度（CEB-FIP 2010/1990: 40~99%; 1978: 40~100%） | `"HU"` | Number | - | **Required** |
| 5 (CEB-FIP) | 构件名义尺寸 | `"MSIZE"` | Number | - | **Required** |
| 6 | 水泥类型 ²⁾ | `"CTYPE"` | String | `"RS"` | Optional |
| 7 | 混凝土龄期 | `"AGE"` | Number | - | **Required** |
| 8 (CEB-FIP 2010) | [CEB-FIP 2010, 1990, 1978] 骨料类型 <strong> · </strong>仅适用于 CEB-FIP 2010 / 玄武岩、致密石灰岩骨料: 0 / 石英岩骨料: 1 / 石灰岩骨料: 2 / 砂岩骨料: 3 | `"TYPEOFAFFR"` | Integer | 0 | Optional |
| 5 (ACI) | 体积/表面积比 | `"VOL"` | Number | - | **Required** |
| 7 (ACI) | [ACI] 养护方式 · 湿养护: "MOIST" · 蒸汽养护: "STEAM" | `"CMETHOD"` | String | `"MOIST"` | Optional |

#### ¹⁾ Code Name 代码表 (`TDMT.CODE`)

| 显示名称 | `"CODE"` |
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
| 欧洲 | `"EUROPEAN"` |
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
| 用户定义 | `"USER_DEFINED"` |

> ⚠️ **2026-08-25 复核补充：** 对照原文（文章 id `35808006330009`）补充了代码表中遗漏的 5 项（`INDIA_IRC_112_2020`, `AS_2017_AMD_2024`, `AS_2018_AMD_2021`, `NEWZEALAND_2022`, `CHJTG_T_D65_2015`）。
>
> ⚠️ **2026-07-25 更正：** `CODE` 值不是 `"KDS2016"`（无分隔符），而是 **`"KDS_2016"`**（下划线）。此前版本文档和下方示例的写法有误。已通过官方文章 Request Examples（`"KDS-2016, KCI-USD12, KSCE 2010, Korea Standard"` 示例）中的实际 payload 确认。`/db/TDME`（§7）中同类字段 `CODENAME` 则不同，使用 `"KDS-2016"`（连字符），请勿混淆 — 两个端点对同一韩国规范使用不同的字面值。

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

### Python 示例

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
**OM 原文补充字段 — Time Dependent Material Properties - Creep/Shrinkage ([35808006330009](https://support.midasuser.com/hc/en-us/articles/35808006330009))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`EXPOSURE`, `US`, `iCTYPE`

<!-- /om-fields -->


---

## 7. `/db/TDME`<a id="db-tdme"></a>

> **Time Dependent Material – Compressive Strength** — 定义混凝土抗压强度的时间依存性。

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

> ⚠️ **2026-08-25 复核全面更正。** 此前版本把 `A`/`B`（Factor a, b）组归为 "ACI/KDS"，**错误地写成 `KDS-2016` 也使用 A/B 系数**。对照原文（文章 id `35808102389401`）确认，A/B 系数组为 **`ACI`·`Korean Standard`**（CODENAME `"Korean Standard"`，第 20 项 — 与 `KDS-2016` 是不同的独立规范），**`KDS-2016` 实际属于 `iCTYPE`（Cement Type）+ `DENSITY`（Weight Density）组**（与 `GILBERT AND RANZI` 结构相同）。由于韩国用户最常用的规范其必填字段有误，已按规范分组重写整个表。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 材料名称 | `"NAME"` | String | - | **Required** |
| 2 | 材料类型 · 规范: `"CODE"` / 用户: `"USER"` | `"TYPE"` | String | - | **Required** |
| 3 (TYPE=CODE) | 规范名称 ¹⁾ | `"CODENAME"` | String | - | **Required** |
| 4 (TYPE=CODE) | 抗压强度 | `"STRENGTH"` | Number | - | **Required** |

仅需通用 4 个字段的规范：`INDIA(IRC:18-2000)` · `CEB-FIP(1978)` · `AS 5100.5-2017` · `AS 5100.5-2016` · `AS/RTA 5100.5-2011` · `AS 3600-2009`。

#### `ACI`、`Korean Standard` 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 系数 a | `"A"` | Number | - | **Required** |
| 6 | 系数 b | `"B"` | Number | - | **Required** |

#### `CEB-FIP(1990)` · `Ohzagi` · `European` · `INDIA(IRC:112-2011)` · `KCI-USD12` 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥类型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |

#### `CEB-FIP(2010)` · `INDIA(IRC:112-2020)` 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥类型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |
| 6 | [CEB-FIP (2010), INDIA (IRC:112-2020)] 骨料类型 · 玄武岩、致密石灰岩骨料 (1.2): 0 · 石英岩骨料: 1 · 石灰岩骨料: 2 · 砂岩骨料: 3 | `"nAGGRE"` | Integer | - | **Required** |

#### `Russian` 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥类型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |
| 6 | [Russian] 养护方式 · 自然养护: 0 · 蒸汽养护: 1 | `"CMETH"` | Integer | - | **Required** |
| 7 | 混凝土类型 · 重混凝土: `0` / 细粒混凝土: `1` | `"CTYPE"` | Integer | - | **Required** |
| 8 | 最大骨料粒径 | `"MAXS"` | Number | - | **Required** |
| 9 | 水泥浆比含量 | `"PZ"` | Number | - | **Required** |

> ⚠️ 该组的 `"CTYPE"`（Concrete Type，Integer）与顶层 `"TYPE"`（Code/User 区分，String）名称相近，但是不同的字段。已按原文照录。

#### `GILBERT AND RANZI`、**`KDS-2016`** 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 水泥类型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |
| 6 | 重度 | `"DENSITY"` | Number | - | **Required** |

#### `Japan (Hydration)` 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 抗拉强度系数 | `"TENS_STRN_FACTOR"` | Number | - | **Required** |
| 6 | 使用混凝土数据选项 | `"bUSE"` | Boolean | `false` | Optional |
| 7 (bUSE=false) | 系数 a | `"A"` | Number | - | **Required** |
| 8 (bUSE=false) | 系数 b | `"B"` | Number | - | **Required** |
| 9 (bUSE=false) | 系数 d | `"D"` | Number | - | **Required** |
| 7 (bUSE=true) | 水泥类型 ²⁾ | `"iCTYPE"` | Integer | - | **Required** |

#### `Japan (Elastic)` 专用附加字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | [Japan (Elastic)] 弹性水泥类型 · 普通型: 0 · 早强型: 1 | `"iECTYPE"` | Integer | - | **Required** |

#### `TYPE = "USER"`（User Defined）专用字段

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 5 | 比例系数 | `"SCALE"` | Number | - | **Required** |
| 6 | 函数数据（`{TIME, COMP, TENS, ELAST}` 的数组） | `"SCALE"` | Array [Object] | - | **Required** |
| (1) | 时间（天） | `"TIME"` | Number | - | **Required** |
| (2) | 抗压强度 | `"COMP"` | Number | - | **Required** |
| (3) | 抗拉强度 | `"TENS"` | Number | - | **Required** |
| (4) | 弹性模量 | `"ELAST"` | Number | - | **Required** |

> ⚠️ 原文 Specifications 表在 "Scale Factor"（Number）和 "Function Data"（Array[Object]）两个字段上都重复标注了 Key `"SCALE"`。看起来是笔误，但没有示例可确认实际 Key 名，因此按原文照录并以此注释说明。

#### ¹⁾ Code Name 代码表 (`TDME.CODENAME`)

| No. | 显示名称 | `"CODENAME"` |
| --- | --- | --- |
| 1 | ACI | `"ACI"` |
| 2 | CEB-FIP (2010) | `"CEB-FIP(2010)"` |
| 3 | CEB-FIP (1990) | `"CEB-FIP(1990)"` |
| 4 | Ohzagi | `"Ohzagi"` |
| 5 | 欧洲 | `"European"` |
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

> ⚠️ **2026-07-25 更正：** `CODENAME` 值不是 `"KDS2016"`（无分隔符），而是 **`"KDS-2016"`**（连字符）。此前版本文档和下方示例的写法有误。`/db/TDMT`（§6）的 `CODE` 字段对同一韩国规范使用下划线写法 `"KDS_2016"`，因此两个端点的写法不同 — 请逐个端点确认准确的字面值。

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

> ⚠️ `KDS-2016` 仅靠 `STRENGTH` 无法完成 — `iCTYPE`（Cement Type）和 `DENSITY`（Weight Density）也是 **Required**。上方示例原样照录了原文 Request Example（文章 id `35808102389401`）的实际 payload。

### Python 示例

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
**OM 原文补充字段 — Time Dependent Material Properties - Compressive Strength ([35808102389401](https://support.midasuser.com/hc/en-us/articles/35808102389401))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`aDATA`

<!-- /om-fields -->


---

## 8. `/db/EDMP`<a id="db-edmp"></a>

> **Change Property** — 按单元变更时间依存材料特性（名义尺寸或体积/表面积比）。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 变更特性方式 · 构件名义尺寸: "NSM" · 体积表面积比: "VSR" | `"TYPE"` | String | - | **Required** |
| 2 | 变更特性值 · 构件名义尺寸: h · 体积表面积比: v/s | `"H_VS"` | Number | - | **Required** |

### Request Body

```json
{
  "Assign": {
    "10": { "TYPE": "NSM", "H_VS": 0.10 },
    "20": { "TYPE": "VSR", "H_VS": 0.15 }
  }
}
```

### Python 示例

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

> **Time Dependent Material Link** — 将时间依存特性（徐变/收缩 + 抗压强度）链接到材料。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 徐变/收缩名称 | `"TDMT_NAME"` | String | - | **Required** |
| 2 | 抗压强度名称 | `"TDME_NAME"` | String | - | **Required** |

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

### Python 示例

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

> **Plastic Material** — 定义塑性材料模型。支持 Tresca、Von-Mises、Mohr-Coulomb、Drucker-Prager、Masonry、Concrete Damage 等 6 种模型。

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

> ⚠️ **2026-08-25 复核补充。** 此前版本完全缺少 `MODEL_TYPE` 为 `"DP"`（Drucker-Prager）·`"MA"`（Masonry）·`"DM"`（Concrete Damage）时所需的 `DRUCKER`/`MASONRY`/`CONCDMG` 对象结构。此外 Tresca/Von-Mises/Mohr-Coulomb 通用参数中的 `HARDENING_COEF` 实际为 **Required**（以原文为准，当 `OPT_HARDENING` 为默认值 `0`=Activated 时），而此前版本误写为 Optional。已对照原文（文章 id `35808376517913`）全面补充。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 塑性材料名称 | `"NAME"` | String | - | **Required** |
| 2 | 模型类型 · `"TR"`(Tresca) / `"VM"`(Von-Mises) / `"MC"`(Mohr-Coulomb) / `"DP"`(Drucker-Prager) / `"MA"`(Masonry) / `"DM"`(Concrete Damage) | `"MODEL_TYPE"` | String | - | **Required** |

#### Tresca / Von-Mises 通用参数（`"TRESCA"` or `"VMISES"` 对象）

| Key | 说明 | 默认值 | 必填 |
| --- | --- | --- | --- |
| `"INIT_YIELD_STRESS"` | 初始单轴屈服应力 | - | **Required** |
| `"OPT_HARDENING"` | 硬化选项 · 激活: `0` / 未激活: `1` | `0` | Optional |
| `"HARDENING_TYPE"` | （仅当 `OPT_HARDENING`=0 时）`"ISO"` / `"KIN"` / `"MIX"` | `"ISO"` | Optional |
| `"HARDENING_COEF"` | （当 `OPT_HARDENING`=0 时）硬化系数 | - | **Required** |
| `"BACK_STRESS_COEF"` | （当 `HARDENING_TYPE`=`"MIX"` 时）背应力系数 | - | **Required** |

#### Mohr-Coulomb / Drucker-Prager 通用参数（`"MOHRCL"` or `"DRUCKER"` 对象）

| Key | 说明 | 默认值 | 必填 |
| --- | --- | --- | --- |
| `"INIT_COHESION"` | 初始黏聚力 | - | **Required** |
| `"INIT_FRIC_ANGLE"` | 初始摩擦角 (deg) | - | **Required** |
| `"OPT_HARDENING"` | 硬化选项 · 激活: `0` / 未激活: `1` | `0` | Optional |
| `"HARDENING_TYPE"` | （仅当 `OPT_HARDENING`=0 时）`"ISO"` / `"KIN"` / `"MIX"` | `"ISO"` | Optional |
| `"HARDENING_COEF"` | （当 `OPT_HARDENING`=0 时）硬化系数 | - | **Required** |
| `"BACK_STRESS_COEF"` | （当 `HARDENING_TYPE`=`"MIX"` 时）背应力系数 | - | **Required** |

#### Masonry 参数（`"MASONRY"` 对象）

Brick(`"BM"`)·Bed Joint(`"BED_JOINT"`)·Head Joint(`"HEAD_JOINT"`) 3 个材料对象各自具有与下述相同的子结构（均为 **Required**）：

| Key | 说明 |
| --- | --- |
| `"YOUNG_S_MODULUS"` | 杨氏模量 |
| `"POSSIONS_S_RATIO"` | 泊松比 |
| `"TENSION_STRENGTH"` | 抗拉强度 |
| `"SOFTENING_PARAMETER"`(BM) / `"HARDENING_PARAM"`(BED_JOINT·HEAD_JOINT) | 刚度折减系数 |

此外还需要形状信息对象 `"GEOM"`（**Required**）：

| Key | 说明 | 必填 |
| --- | --- | --- |
| `"BRICK_LENGTH"` | 砖长 | **Required** |
| `"BRICK_HEIGHT"` | 砖高 | **Required** |
| `"THICKNESS_BED"` | 水平灰缝厚度 | **Required** |
| `"THICKNESS_HEAD"` | 竖向灰缝厚度 | **Required** |
| `"COORD_TYPE"` | 材料坐标系（垂直/水平）· Global-Y/Global-X: `0` / Local-y/Local-z: `-1` / Global-Z/Angle: `-4` | **Required** |
| `"COORD_ANGLE"` | （当 `COORD_TYPE`=`-4` 时）相对于整体 X 轴的角度 | **Required** |

#### Concrete Damage 参数（`"CONCDMG"` 对象）

| Key | 说明 | 必填 |
| --- | --- | --- |
| `"DILIATION_ANGLE"` | 膨胀角 | **Required** |
| `"ECCEN"` | 偏心 | **Required** |
| `"FBO_FCO"` | fbo/fco | **Required** |
| `"K"` | K | **Required** |
| `"VISCOSITY_PARAM"` | 黏性参数 | **Required** |
| `"COMP_ITEMS"` | 受压行为 — `{INELASTIC_STRAIN, YIELD_STRESS, DAMAGE}` 的数组 | **Required** |
| `"TENSILE_ITEMS"` | 受拉行为 — `{INELASTIC_STRAIN, YIELD_STRESS, DAMAGE}` 的数组 | **Required** |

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

### Python 示例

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
**OM 原文补充字段 — Plastic Material ([35808376517913](https://support.midasuser.com/hc/en-us/articles/35808376517913))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`BOND_WRENCH_STRENGTH`, `COMP_STRENGTH`, `FRICTION_ANGLE`, `MICROPL`, `MU`, `PARAM_C`, `PARAM_K`, `V1`, `V2`, `V3`, `V4`, `V5`, `V6`, `V7`

<!-- /om-fields -->


---

## 11. `/db/EPMT-M1`<a id="db-epmt-m1"></a>

> **Plastic Material (Hyper-S)** — Hyper-S 专用塑性材料模型。

- **URL**: `{base url}/db/EPMT-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Plastic Material (Hyper-S) ↗](https://support.midasuser.com/hc/ko/articles/56511025581337)

```python
result = midas_api("GET", "/db/EPMT-M1")
```

<!-- om-fields:56511025581337 -->
**OM 原文补充字段 — Plastic Material ([56511025581337](https://support.midasuser.com/hc/en-us/articles/56511025581337))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

> **Section Properties** — 定义截面特性。根据 `SECTTYPE` 值支持 DB/User、Value、SRC、Combined、PSC、Tapered、Composite、Steel Girder 等多种子类型。

- **URL**: `{base url}/db/SECT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Properties - Common ↗](https://support.midasuser.com/hc/en-us/articles/35808653964185)

### SECTTYPE 代码表

| SECTTYPE | 说明 |
|----------|------|
| `"DBUSER"` | DB / User 定义截面 |
| `"VALUE"` | 直接输入数值的截面 |
| `"SRC"` | SRC（Steel-Reinforced Concrete）组合截面 |
| `"COMBINED"` | 联合截面 |
| `"PSC"` | PSC（Prestressed Concrete）截面 |
| `"TAPERED"` | 变截面（渐变） |
| `"COMPOSITE"` | 钢-混凝土组合截面（PSC 或 Steel） |
| `"SOD"` | 钢主梁（Steel Girder） |
| `"CASTELLATED"` | 蜂窝梁 / 圆孔梁（Castellated/Cellular）截面 |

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 截面数据类型 ¹⁾ | `"SECTTYPE"` | String | - | **Required** |
| 2 | 截面名称 | `"SECT_NAME"` | String | - | **Required** |
| 3 | 截面数据（Before Stage） | `"SECT_BEFORE"` | Object | - | **Required** |
| (1) | 截面形状 ²⁾ | `"SHAPE"` | String | - | **Required** |
| (2) | 偏移方向 | `"OFFSET_PT"` | String | `"CC"` | Optional |
| (3) | [偏移设置 ³⁾] 中心位置 · 形心: 0 · 截面中心: 1 | `"OFFSET_CENTER"` | Integer | 0 | Optional |
| (4) | [偏移设置 ³⁾] 水平偏移选项 · 至最外纤维: 0 · 用户: 1 | `"HORZ_OFFSET_OPT"` | Integer | 0 | Optional |
| (5) | [偏移设置 ³⁾] I 端水平偏移值 · 用于 User 类型 | `"USERDEF_OFFSET_YI"` | Number | 0 | Optional |
| (6) | [偏移设置 ³⁾] J 端水平偏移值 · 用于 User 类型和变截面 | `"USERDEF_OFFSET_YJ"` | Number | 0 | Optional |
| (7) | [偏移设置 ³⁾] 垂直偏移选项 · 至最外纤维: 0 · 用户: 1 | `"VERT_OFFSET_OPT"` | Integer | 0 | Optional |
| (8) | [偏移设置 ³⁾] I 端垂直偏移值 · 用于 User 类型 | `"USERDEF_OFFSET_ZI"` | Number | 0 | Optional |
| (9) | [偏移设置 ³⁾] J 端垂直偏移值 · 用于 User 类型和变截面 | `"USERDEF_OFFSET_ZJ"` | Number | 0 | Optional |
| (10) | [偏移设置 ³⁾] User 类型偏移参考位置 · 形心: 0 · 最外纤维: 1 | `"USER_OFFSET_REF"` | Integer | 0 | Optional |
| (11) | 考虑剪切变形 | `"USE_SHEAR_DEFORM"` | Boolean | false | Optional |
| (12) | 考虑翘曲效应 | `"USE_WARPING_EFFECT"` | Boolean | false | Optional |

#### 偏移方向代码表

| 代码 | 位置 |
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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| (1) | 数据类型 • DB: 1 • User: 2 | `"DATATYPE"` | Integer | - | **Required** |
| (2) | 截面 Specifications | `"SECT_I"` | Object | - | **Required** |
| DB | DB 名称 | `"DB_NAME"` | String | - | **Required** |
| DB | DB 截面名称 | `"SECT_NAME"` | String | - | **Required** |
| User | [用户截面] 截面尺寸 ¹⁾ | `"vSIZE"` | Array[Number] | - | **Required** |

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 计算选项 ¹⁾ | `"CALC_OPT"` | Boolean | true | Create Only |
| (1) | 截面尺寸 ³⁾ | `"vSIZE"` | Array[Number] | - | **Required** |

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| (1) | SRC 类型 • DB: 1 • User: 2 | `"SRC_TYPE"` | Integer | - | **Required** |
| (3) | 钢材相对于混凝土的弹性模量比 | `"MATL_ELAST"` | Number | - | **Required** |
| (4) | 钢材相对于混凝土的重度比 | `"MATL_DENS"` | Number | - | **Required** |
| (5) | 钢材泊松比 | `"MATL_POIS_S"` | Number | - | **Required** |
| (6) | 混凝土泊松比 | `"MATL_POIS_C"` | Number | - | **Required** |
| (7) | 混凝土刚度折减系数 | `"MATL_STIF_FACTOR"` | Number | - | **Required** |
| (9) DB | 钢截面（DB/User） | `"SECT_I"` | Object | - | **Required** |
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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| i | 外高 ¹⁾ | `"vSIZE_PSC_A"` | Array[Number] | - | **Required** |
| ii | 外宽 ¹⁾ | `"vSIZE_PSC_B"` | Array[Number] | - | **Required** |
| iii | 内高 ¹⁾ | `"vSIZE_PSC_C"` | Array[Number] | - | **Required** |
| iv | 内宽 ¹⁾ | `"vSIZE_PSC_D"` | Array[Number] | - | **Required** |
| (6) | I、J 端腹板厚度扭转验算 · [i, j] | `"USE_WEB_THICK"` | Array[Boolean] | false | **Required** |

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

Tapered 截面除 `"SECT_BEFORE"`（I 端）外，还需额外定义 `"SECT_AFTER"`（J 端）。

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

带有 Castellated（蜂窝）·Cellular（圆孔）开孔的 H 型钢梁截面。在 `SECT_BEFORE` 中指定原截面，在 `CASTELLATED` 中指定开孔形状。条件行（**When …**）照录官方表中的写法。（2026-11-30 官方新增）

#### Specifications — Castellated

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键控对象（字典）。每个属性名为一个截面 ID（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 截面类型 · Castellated/Cellular: "CASTELLATED" | `"SECTTYPE"` | string (enum) | - | **Required** |
| 2 | 名称 | `"SECT_NAME"` | string | - | **Required** |
| 3 | 截面数据 | `"SECT_BEFORE"` | object | - | **Required** |
| (1) | └ 截面形状 · H 型截面: "H" | `"SHAPE"` | string (enum) | "H" | Optional |
| (2) | └ User / DB · User: 2 · DB: 1 | `"DATATYPE"` | integer (enum) | - | **Required** |
| (3) | └ 上部 | `"SECT_I"` | object | - | **Required** |
|  | **当 DATATYPE = 1 时** |  |  |  |  |
| a | 　└ DB | `"DB_NAME"` | string | - | Conditional |
| b | 　└ 截面名称 | `"SECT_NAME"` | string | - | Conditional |
| c | 　└ H, B, tw, tf, r1 WHEN DATATYPE = 2 | `"vSIZE"` | array [number] | - | Conditional |
|  | **当 CASTELLATED.SAME_TOP_BOT = false 时** |  |  |  |  |
| (4) | └ 下部 | `"SECT_J"` | object | - | Conditional |
| a | 　└ 截面名称 WHEN DATATYPE = 1 | `"SECT_NAME"` | string | - | Conditional |
| b | 　└ H', B', tw', tf', r1' WHEN DATATYPE = 2 | `"vSIZE"` | array [number] | - | Conditional |
| (5) | └ 偏移 · 左上: "LT" · 中上: "CT" · 右上: "RT" · 左中: "LC" · 中心: "CC" · 右中: "RC" · 左下: "LB" · 中下: "CB" · 右下: "RB" | `"OFFSET_PT"` | string (enum) | "CC" | Optional |
| (6) | └ 中心位置 · 形心: 0 · 截面中心: 1 | `"OFFSET_CENTER"` | integer (enum) | 0 | Optional |
| (7) | └ 用户偏移参考 · 形心: 0 · 最外纤维: 1 | `"USER_OFFSET_REF"` | integer (enum) | 0 | Optional |
| (8) | └ 水平偏移 · 至最外纤维: 0 · 用户: 1 | `"HORZ_OFFSET_OPT"` | integer (enum) | 0 | Optional |
| (9) | └ 水平偏移值 WHEN HORZ_OFFSET_OPT = 1 | `"USERDEF_OFFSET_YI"` | number | 0 | Optional |
| (10) | └ 垂直偏移 · 至最外纤维: 0 · 用户: 1 | `"VERT_OFFSET_OPT"` | integer (enum) | 0 | Optional |
| (11) | └ 垂直偏移值 WHEN VERT_OFFSET_OPT = 1 | `"USERDEF_OFFSET_ZI"` | number | 0 | Optional |
| (12) | └ 考虑剪切变形。 | `"USE_SHEAR_DEFORM"` | boolean | false | Optional |
| 4 | Castellated/Cellular | `"CASTELLATED"` | object | - | **Required** |
| (1) | └ 开孔类型 · Castellated: "CASTELLATED" · Cellular: "CELLULAR" | `"OPENING_TYPE"` | string (enum) | "CASTELLATED" | Optional |
| (2) | └ 上下截面相同 | `"SAME_TOP_BOT"` | boolean | true | Optional |
| (3) | └ 间距 (S) 范围: \>= 1.1 × 开孔宽度 (w or D) 范围: \< 2 × w（Castellated），\<= 2 × D（Cellular） | `"SPACING"` | number | - | **Required** |
|  | **当 OPENING_TYPE = "CASTELLATED" 时** |  |  |  |  |
| (4) | └ 宽度 (w) | `"WIDTH"` | number | - | Conditional |
| (5) | └ 高度 (h) | `"HEIGHT"` | number | - | Conditional |
| (6) | └ 直径 (D) WHEN OPENING_TYPE = "CELLULAR" | `"DIAMETER"` | number | - | Conditional |
| (7) | └ 首个偏移 (e1) WHEN USE_DEFAULT_OFFSET = false | `"FIRST_OFFSET"` | number | - | Conditional |
| (8) | └ 使用默认值 (=e) | `"USE_DEFAULT_OFFSET"` | boolean | true | Optional |

#### Request Examples — Castellated

**Castellated - 用户截面**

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

**Cellular - DB 截面及首个偏移**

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

**Castellated - 上下截面不同**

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

**Castellated - 用户截面**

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

**Cellular - DB 截面及首个偏移**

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

**Castellated - 上下截面不同**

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

由两个截面组合而成的截面。在 `SECT_I`（Section Data 1）和 `SECT_J`（Section Data 2）中分别指定各截面，并通过 `DATATYPE` 区分 DB 截面（1）和用户尺寸（2）。通用 Key（`SECTTYPE`·`SECT_NAME`·Offset 等）遵循 [通用 Specifications](#specifications-section)。

#### Specifications — Combined

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 通用 · 参见通用页面 | - | - | - | - |
| 2 | 截面数据 | `"SECT_BEFORE"` | Object | - | **Required** |
| (1) | └ 数据类型 · DB: 1 · User: 2 | `"DATATYPE"` | Integer | - | **Required** |
|  | **DB 截面 ²⁾** |  |  |  |  |
| (2) | └ 截面数据 1 | `"SECT_I"` | Object | - | **Required** |
| i. | 　└ DB 名称 | `"DB_NAME"` | String | - | **Required** |
| ii. | 　└ DB 截面名称 | `"SECT_NAME"` | String | - | **Required** |
| iii. | 　└ 截面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |
| (3) | └ 截面数据 2 | `"SECT_J"` | Object | - | **Required** |
| i. | 　└ DB 截面名称 | `"SECT_NAME"` | String | - | **Required** |
| ii. | 　└ 截面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |
|  | **用户截面** |  |  |  |  |
| (2) | └ 截面数据 1 | `"SECT_I"` | Object | - | **Required** |
| i. | 　└ 截面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |
| (3) | └ 截面数据 2 | `"SECT_J"` | Object | - | **Required** |
| i. | 　└ 截面尺寸 ¹⁾ | `"vSIZE"` | Array [Number] | - | **Required** |

#### ¹⁾ 联合截面尺寸表

| 索引 / 形状 | Data 1 [0] | Data 1 [1] | Data 1 [2] | Data 1 [3] | Data 1 [4] | Data 2 [0] | Data 2 [1] | Data 2 [2] | Data 2 [3] |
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

#### ²⁾ 按 DB 截面形状可用的数据

| 索引 / 形状 | Data 1 `"DB_NAME"` | Data 1 `"SECT_NAME"` | Data 1 `"vSIZE"` | Data 2 `"SECT_NAME"` | Data 2 `"vSIZE"` |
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

官方示例 28 个（形状 14 种 × DB/User）照录。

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

> ⚠️ 官方示例原文的顶层键写作 `"SECT"` 而不是 `"Assign"`（其余 27 个示例均为 `"Assign"`）。按原文照录，实际请求时看起来应像其他示例一样使用 `"Assign"`。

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

### Python 示例（SECT 全部）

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
**OM 原文补充字段 — Section Properties - Common ([35808653964185](https://support.midasuser.com/hc/en-us/articles/35808653964185))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`TYPE`, `Y_VAR`, `Z_VAR`

<!-- /om-fields -->

<!-- om-fields:35809067039513 -->
**OM 原文补充字段 — Section Properties - DB/User ([35809067039513](https://support.midasuser.com/hc/en-us/articles/35809067039513))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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
**OM 原文补充字段 — Section Properties - Value ([35839753881497](https://support.midasuser.com/hc/en-us/articles/35839753881497))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`IW`

<!-- /om-fields -->

<!-- om-fields:35845378225689 -->
**OM 原文补充字段 — Section Properties - SRC ([35845378225689](https://support.midasuser.com/hc/en-us/articles/35845378225689))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (8) | Assign Steel to be the Reference When Calculating Stiffness of a Composite Section | `"MATL_THERMAL"` | Integer | - | Read Only |
| iii. | [DB Section] Section Name of DB · Only for Rect-Cross H and Rec-Combined T | `"SECT_NAME2"` | String | - | **Required** |
| (11) | [User Section] Number of Stiffeners 1 · SRC-Box/Pipe-Stiffener (N1) | `"CELL_SHAPE"` | Integer | - | **Required** |
| (12) | Number of Stiffeners 2 · SRC-Box-Stiffener (N2) | `"CELL_TYPE"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35851688190105 -->
**OM 原文补充字段 — Section Properties - PSC ([35851688190105](https://support.midasuser.com/hc/en-us/articles/35851688190105))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AUTO_SHEAR_CHK_POS`, `SHEAR_CHK`, `USE_AUTO_SHEAR_CHK_POS`

<!-- /om-fields -->

<!-- om-fields:35852806893593 -->
**OM 原文补充字段 — Section Properties - Tapered - DB/User ([35852806893593](https://support.midasuser.com/hc/en-us/articles/35852806893593))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · DB: 1 · User: 2 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35938685208089 -->
**OM 原文补充字段 — Section Properties - Tapered - Value ([35938685208089](https://support.midasuser.com/hc/en-us/articles/35938685208089))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · Value: 3 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| ii. | Inside perimeter length of a hollow section ¹⁾ | `"PERIIN"` | Number | 0 | Optional |
| iii. | Total perimeter of the section ¹⁾ | `"PERIOUT"` | Number | 0 | Optional |
| iv. | Section Stiffness ¹⁾ | `"STIFF"` | Object | - | Optional |

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AREA`, `ASY`, `ASZ`, `CYM`, `CYP`, `CZM`, `CZP`, `QYB`, `QZB`, `RXX`, `RYY`, `RZZ`, `Y`, `YBAR`, `Z`, `ZBAR`, `ZYY`, `ZZZ`

<!-- /om-fields -->

<!-- om-fields:35938998724377 -->
**OM 原文补充字段 — Section Properties - Composite - PSC ([35938998724377](https://support.midasuser.com/hc/en-us/articles/35938998724377))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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
**OM 原文补充字段 — Section Properties - Composite - Steel ([35939122737689](https://support.midasuser.com/hc/en-us/articles/35939122737689))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`STIFF`

<!-- /om-fields -->

<!-- om-fields:35939506348697 -->
**OM 原文补充字段 — Section Properties - Steel Girder ([35939506348697](https://support.midasuser.com/hc/en-us/articles/35939506348697))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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
**OM 原文补充字段 — Section Properties - Tapered - PSC ([35941360898713](https://support.midasuser.com/hc/en-us/articles/35941360898713))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AUTO_SHEAR_CHK_POS`, `MESHSIZE`, `SHEAR_CHK`, `USE_AUTO_SHEAR_CHK_POS`

<!-- /om-fields -->

<!-- om-fields:35941514067225 -->
**OM 原文补充字段 — Section Properties - Tapered - Composite PSC ([35941514067225](https://support.midasuser.com/hc/en-us/articles/35941514067225))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`USE_SYMMETRIC`

<!-- /om-fields -->

<!-- om-fields:35941644806553 -->
**OM 原文补充字段 — Section Properties - Tapered - Composite Steel ([35941644806553](https://support.midasuser.com/hc/en-us/articles/35941644806553))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`DATA`, `DECKSTIFFNO`, `DECK_NAME`, `DECK_PART`, `DECK_POS`, `EACHSTIFFNOS`, `NUM`, `POSITION`, `REFERENCE_OF_D`, `REF_POS`, `SHAPE_NAME`, `SHAPE_TYPE`, `SIZE`, `STIFF`, `STIFF_BOT`, `STIFF_CNT`, `STIFF_LEFT`, `STIFF_RIGHT`, `STIFF_SHAPE`, `STIFF_TOP`, `STIF_NAME`, `STIF_POS`, `SUB`, `TOSTIFNOS`, `USE_CALC`

<!-- /om-fields -->

<!-- om-fields:35941809011225 -->
**OM 原文补充字段 — Section Properties - Tapered - Steel Girder ([35941809011225](https://support.midasuser.com/hc/en-us/articles/35941809011225))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Tapered Type · Steel Box: 17 · Steel I: 18 | `"TYPE"` | Integer | - | **Required** |
| (2) | Y Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Y_VAR"` | Integer | - | **Required** |
| (3) | Z Axis Variations · Linear: 1 · Parabolic: 2 · Cubic: 3 | `"Z_VAR"` | Integer | - | **Required** |
| - | Symmetric Section Auto Calculation | `"USE_SYM_CALC"` | Boolean | false | Optional |
| - | Stiffener ¹⁾ | `"SODSTIFF"` | Object | - | Optional |

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`DATA`, `DECKSTIFFNO`, `DECK_NAME`, `DECK_PART`, `DECK_POS`, `EACHSTIFFNOS`, `NUM`, `REF_POS`, `SHAPE_NAME`, `SHAPE_TYPE`, `SIZE`, `STIF_NAME`, `STIF_POS`, `SUB`, `TOSTIFNOS`, `USE_CALC`

<!-- /om-fields -->

<!-- om-fields:39233604772633 -->
**OM 原文补充字段 — Section Properties - PSC Value ([39233604772633](https://support.midasuser.com/hc/en-us/articles/39233604772633))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AREA`, `ASY`, `ASZ`, `BUILT_FLAG`, `CXY`, `CXZ`, `CYM`, `CYP`, `CZM`, `CZP`, `IP`, `IW`, `QYB`, `QZB`, `RXX`, `RYY`, `RZZ`, `VERTEX`, `W`, `YBAR`, `YS_YC`, `Z`, `ZBAR`, `ZS_ZC`, `ZYY`, `ZZZ`

<!-- /om-fields -->

<!-- om-fields:39233752695321 -->
**OM 原文补充字段 — Section Properties - Tapered - PSC Value ([39233752695321](https://support.midasuser.com/hc/en-us/articles/39233752695321))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AREA`, `ASY`, `ASZ`, `BUILT_FLAG`, `CXY`, `CXZ`, `CYM`, `CYP`, `CZM`, `CZP`, `Calc_OPT`, `IP`, `IW`, `QYB`, `QZB`, `RXX`, `RYY`, `RZZ`, `VERTEX`, `W`, `X`, `Y`, `YBAR`, `YS_YC`, `Z`, `ZBAR`, `ZS_ZC`, `ZYY`, `ZZZ`

<!-- /om-fields -->


---

## 13. `/db/THIK`<a id="db-thik"></a>

> **Thickness** — 定义板（Plate/Wall）单元的厚度。支持 Value 和 Stiffened（加劲板）共 4 种子类型。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 厚度名称 | `"NAME"` | String | - | **Required** |
| 2 | 厚度类型 • 数值: `"VALUE"` • 加劲: `"STIFFENED"` | `"TYPE"` | String | - | **Required** |
| 3 | 平面 · 面内与面外: false · 面内 / 面外: true | `"bINOUT"` | Boolean | false | Optional |
| 4 | 面内厚度 | `"T_IN"` | Number | - | **Required** |
| 5 | 面外厚度（当 `"bINOUT"` 为 true 时） | `"T_OUT"` | Number | - | Required |
| 6 | 板偏移选项 • 无: 0 • 厚度比: 1 • 数值: 2 | `"OFFSET"` | Integer | 0 | Optional |
| 7 | 局部 z 方向偏移值 · 当 "OFFSET" 为 1 或 2 时 | `"O_VALUE"` | Number | 0 | Optional |

### Specifications — Stiffened DB (`"STYPE": "DB"`)

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 厚度类型 · 数值: "VALUE" · 加劲: "STIFFENED" | `"TYPE"` | String | - | **Required** |
| 2 | 加劲厚度子类型 • 数值: `"VALUE"` • 用户: `"USER"` • DB: `"DB"` | `"STYPE"` | String | - | **Required** |
| 3 | 肋位置 • `"LOWER"` • `"UPPER"` | `"RIB_POS"` | String | - | **Required** |
| 4 | 已定义加劲肋 | `"SECTION"` | Object | - | **Required** |
| (1) | 厚度 | `"THIKNESS"` | Number | - | **Required** |
| (2) | DB 名称 ²⁾ | `"DBNAME"` | String | - | **Required** |
| (3) | XZ 截面 | `"XZ"` | Object | - | **Required** |
| i | 使用附着肋 | `"bRIB"` | Boolean | false | Optional |
| ii | 形状 | `"SHAPE"` | String | - | **Required** |
| iii | 截面名称 | `"NAME"` | String | - | **Required** |
| iv | 肋间距 | `"DIST"` | Number | - | **Required** |

### Request Body 示例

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

### Python 示例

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
**OM 原文补充字段 — Thickness - Stiffened DB ([35942342783769](https://support.midasuser.com/hc/en-us/articles/35942342783769))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | YZ Section | `"YZ"` | Object | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35942603029401 -->
**OM 原文补充字段 — Thickness - Stiffened User ([35942603029401](https://support.midasuser.com/hc/en-us/articles/35942603029401))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| - | iv) Size | `"SIZE"` | Array [Number] | - | **Required** |
| (3) | YZ Section | `"YZ"` | Object | - | **Required** |

<!-- /om-fields -->

<!-- om-fields:35942739673369 -->
**OM 原文补充字段 — Thickness - Stiffened Value ([35942739673369](https://support.midasuser.com/hc/en-us/articles/35942739673369))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Thickness weight data of plate element | `"WEIGHT"` | Number | - | **Required** |
| v. | Distance from the neutral axis to the extreme fiber of the rib | `"HL"` | Number | - | Optional |
| (3) | YZ SECT | `"YZ"` | Object | - | Optional |
| - | v) Hl: Distance from the neutral axis to the extreme fiber of the rib | `"HL"` | Number | - | Optional |

<!-- /om-fields -->


---

## 14. `/db/TSGR`<a id="db-tsgr"></a>

> **Tapered Group** — 定义变截面组。设置线性（Linear）或多项式（Polynomial）截面变化。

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

> ⚠️ **2026-08-25 复核补充：** 缺少 Y 轴多项式系列字段（`YEXP`/`YFROM`/`YDIST`），已与 Z 轴对称补充（文章 id `35942955627673`）。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 变截面组名称 | `"NAME"` | String | - | **Required** |
| 2 | 单元号 | `"ELEMLIST"` | Array[Integer] | - | **Required** |
| 3 | 截面形状变化 · 线性: "LINEAR" · 多项式: "POLY" | `"ZVAR"` | String | - | **Required** |
| 4 | 截面形状变化 · 线性: "LINEAR" · 多项式: "POLY" | `"YVAR"` | String | - | **Required** |
| 5 (ZVAR=POLY) | [当截面形状变化 "YVAR"、"ZVAR" 为 "POLY"（多项式）时] Z 轴 - 指数 | `"ZEXP"` | Number | - | **Required** |
| 6 (ZVAR=POLY) | [当截面形状变化 "YVAR"、"ZVAR" 为 "POLY"（多项式）时] Z 轴 - 距 i 端或 j 端的对称面 · "i" or "j" | `"ZFROM"` | String | `"i"` | Optional |
| 7 (ZVAR=POLY) | [当截面形状变化 "YVAR"、"ZVAR" 为 "POLY"（多项式）时] Z 轴 - 对称面距离 (m) | `"ZDIST"` | Number | 0 | Optional |
| 8 (YVAR=POLY) | Y 轴指数 | `"YEXP"` | Number | - | **Required** |
| 9 (YVAR=POLY) | Y 轴距 i 端或 j 端的对称面 | `"YFROM"` | String | `"i"` | Optional |
| 10 (YVAR=POLY) | Y 轴对称面距离 (m) | `"YDIST"` | Number | 0 | Optional |

### Request Body

```json
{
  "Assign": {
    "1": { "NAME": "LinearGroup", "ELEMLIST": [1, 2, 3], "ZVAR": "LINEAR", "YVAR": "LINEAR" },
    "2": { "NAME": "PolyGroup",   "ELEMLIST": [4, 5, 6], "ZVAR": "POLY",   "YVAR": "LINEAR", "ZEXP": 2.0, "ZFROM": "i", "ZDIST": 0 }
  }
}
```

### Python 示例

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

> **Section Manager – Stiffness** — 分配截面刚度修正系数。按施工阶段、地震、设计等各组设置刚度比例。

- **URL**: `{base url}/db/SECF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Stiffness ↗](https://support.midasuser.com/hc/en-us/articles/35943174833177)

### Specifications

> ⚠️ **2026-08-25 复核补充：** 变截面（Tapered）J 端系数 11 个字段（`W_SF`·`IPART`·`bDiffIJ`· `J1`~`J8`）完全缺失（文章 id `35943174833177`）。J 端字段的命名规则与 I 端不同，不是 `AREA_SF_J`，而是 **`J1`~`J8`**（依次为 Area/Asy/Asz/Ixx/Iyy/Izz/Weight/Warping），因此按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 刚度 · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 面积 - I 部分 | `"AREA_SF"` | Number | 1 | Optional |
| (4) | Asy - I 部分 | `"ASY_SF"` | Number | 1 | Optional |
| (5) | Asz - I 部分 | `"ASZ_SF"` | Number | 1 | Optional |
| (6) | Ixx - I 部分 | `"IXX_SF"` | Number | 1 | Optional |
| (7) | Iyy - I 部分 | `"IYY_SF"` | Number | 1 | Optional |
| (8) | Izz - I 部分 | `"IZZ_SF"` | Number | 1 | Optional |
| (9) | 重量 - I 部分 | `"WGT_SF"` | Number | 1 | Optional |
| (10) | 翘曲比例系数 (I) | `"W_SF"` | Number | 1 | Optional |
| (11) | 用于组合截面 · Before 开, After 关: 1 · Before 关, After 开: 2 · Before 开, After 开: 3 | `"IPART"` | Integer | 1 | Optional |
| (12) | [用于变截面] J 部分激活选项 | `"bDiffIJ"` | Boolean | `true` | Optional |
| (13) | 面积比例系数（J，变截面） | `"J1"` | Number | 1 | Optional |
| (14) | [用于变截面] Asy - J 部分 | `"J2"` | Number | 1 | Optional |
| (15) | [用于变截面] Asz - J 部分 | `"J3"` | Number | 1 | Optional |
| (16) | [用于变截面] Ixx - J 部分 | `"J4"` | Number | 1 | Optional |
| (17) | [用于变截面] Iyy - J 部分 | `"J5"` | Number | 1 | Optional |
| (18) | [用于变截面] Izz - J 部分 | `"J6"` | Number | 1 | Optional |
| (19) | [用于变截面] 重量 - J 部分 | `"J7"` | Number | 1 | Optional |
| (20) | 翘曲比例系数 (J) | `"J8"` | Number | 1 | Optional |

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

### Python 示例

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

> **Section Manager – Reinforcements** — 设置 PSC/RC 截面的钢筋配筋数据。键为截面 ID。

- **URL**: `{base url}/db/RPSC`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Reinforcements ↗](https://support.midasuser.com/hc/en-us/articles/35943227821465)

### ADDITIONAL — 纵向钢筋结构修订（2026-11-25 官方更新）

> - 纵向钢筋不再位于顶层 `"MBAR_ITEMS"`，而是 **`"MBARS"[].MBAR_ITEMS`** 结构。
> - `"OPT_CRACKED"` 由 Required 改为 Optional，并新增 `"CONTRIBUTION_FACTOR"`。
> - `"LBAR_INC_FC"` 类型由 Integer(`0`/`1`) 改为 Boolean。
> - 在 PUT 中发送 `"MBARS": []`，或不含 `MBAR_ITEMS` 的对象（`{}`，GET 响应形式）时，该截面现有的纵向钢筋将被保留。要删除请发送 `{"MBAR_ITEMS": []}`。仅修改抗剪钢筋时，发送上述三种形式中的任意一种即可。
>
> 以官方文档为准。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | I/J 端纵向钢筋相同 | `"OPT_MBAR_J"` | Boolean | - | **Required** |
| 2 | I/J 端抗剪钢筋相同 | `"OPT_SBAR_J"` | Boolean | - | **Required** |
| 3 | 开裂截面 仅对组合截面显示。省略时保留已存储的值（新记录为 false）。 | `"OPT_CRACKED"` | Boolean | - | Optional |
| 4 | 混凝土贡献系数 仅适用于钢组合 Type 2 截面。当 OPT_CRACKED 为 true 时应用（否则重置为 1）。 | `"CONTRIBUTION_FACTOR"` | Number | `1` | Optional |
| 5 | 抗剪钢筋项 约束: · 项数: 1 ~ 2 Index 0: i 截面, Index 1: j 截面（当 OPT_SBAR_J 为 false 时） | `"SBAR_ITEMS"` | Array[Object] | - | **Required** |
| 6 | 纵向钢筋 约束: · 项数: 0 ~ 2 Index 0: i 截面, Index 1: j 截面（当 OPT_MBAR_J 为 false 时）。PUT 时，[] 或不含 MBAR_ITEMS 的对象（{}，如 GET 返回）将保留该截面现有的纵向钢筋。 | `"MBARS"` | Array[Object] | - | **Required** |
| 6.1 | └ 纵向钢筋项 约束: · 项数: 最少 0 省略时保留该截面现有钢筋 (PUT)。[] 则删除。 | `"MBAR_ITEMS"` | Array[Object] | - | Optional |

#### `SBAR_ITEMS[]` — 抗剪钢筋

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | 斜向钢筋 | `"OPT_DR"` | Boolean | `false` | Optional |
| (2) | [当 "OPT_DR" 为 true 时] [DR] 间距 | `"DR_PITCH"` | Number | - | **Required** |
| (3) | [当 "OPT_DR" 为 true 时] [DR] 角度 | `"DR_THETA"` | Number | `0` | Optional |
| (4) | [当 "OPT_DR" 为 true 时] [DR] 面积 | `"DR_AW"` | Number | - | **Required** |
| (5) | 腹板用钢筋 | `"OPT_SBW"` | Boolean | `false` | Optional |
| (6) | [当 "OPT_SBW" 为 true 时] [SBW] 间距 | `"SBW_PITCH"` | Number | - | **Required** |
| (7) | [当 "OPT_SBW" 为 true 时] [SBW] 角度 | `"SBW_ANGLE"` | Number | `90` | Optional |
| (8) | [当 "OPT_SBW" 为 true 时] [SBW] 面积 | `"SBW_AP"` | Number | - | **Required** |
| (9) | [当 "OPT_SBW" 为 true 时] [SBW] 预加力 | `"SBW_PS"` | Number | - | **Required** |
| (10) | [当 "OPT_SBW" 为 true 时] [SBW] 抗剪折减系数 | `"SBW_FACTOR"` | Number | `1` | Optional |
| (11) | 抗扭钢筋 | `"OPT_TR"` | Boolean | `false` | Optional |
| (12) | [当 "OPT_TR" 为 true 时] [TR] 间距 | `"TR_PITCH"` | Number | - | **Required** |
| (13) | [当 "OPT_TR" 为 true 时] [TR] 面积（腹板） | `"TR_AWT"` | Number | - | **Required** |
| (14) | [当 "OPT_TR" 为 true 时] [TR] 面积（纵向） | `"TR_ALT"` | Number | - | **Required** |
| (15) | 箍筋 | `"OPT_SR"` | Boolean | `false` | Optional |
| (16) | [当 "OPT_SR" 为 true 时] [SR] 间距 | `"SR_PITCH"` | Number | - | **Required** |
| (17) | [当 "OPT_SR" 为 true 时] [SR] 面积 | `"SR_AW"` | Number | - | **Required** |
| (18) | 封闭箍筋 | `"OPT_LBAR_FLG"` | Boolean | `false` | Optional |
| (19) | [当 "OPT_LBAR_FLG" 为 true 时] 保护层厚度 | `"LBAR_THICK"` | Number | - | **Required** |
| (20) | 包含翼缘/悬臂 | `"LBAR_INC_FC"` | Boolean | `false` | Optional |

> 官方 JSON Schema 约束：`DR_PITCH`·`DR_AW`·`SBW_PITCH`·`SBW_AP`·`SBW_PS`·`SBW_FACTOR`·`TR_PITCH`·`TR_AWT`·`TR_ALT`·`SR_PITCH`·`SR_AW`·`LBAR_THICK` 在 Schema 的条件（`if`/`then`）块中为 `"exclusiveMinimum": 0`（必须大于 0）。

#### `MBARS[].MBAR_ITEMS[]` — 纵向钢筋

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | [General] 截面位置 - I / J · I: "I" · J: "J" | `"IJ"` | String | - | **Required** |
| (2) | [General] 钢筋名称 约束: · 长度: 最小 1 必须是模型混凝土钢筋规范中的钢筋名称（例如 D16, #5）。否则请求将被拒绝。 | `"NAME"` | String | - | **Required** |
| (3) | [General] 参考 Y · 形心: "0" · 左: "1" | `"REF_Y"` | Integer | - | **Required** |
| (4) | [General] 距 Y 方向参考点的距离 | `"Y"` | Number | `0` | Optional |
| (5) | [General] 参考 Z · 顶: "0" · 底: "1" | `"REF_Z"` | Integer | - | **Required** |
| (6) | [General] 距 Z 方向参考点的距离 | `"Z"` | Number | `0` | Optional |
| (7) | [General] 钢筋根数 约束: · 取值范围: >= 0 | `"NUM"` | Integer | - | **Required** |
| (8) | [General] 间距 约束: · 取值范围: >= 0 | `"SPACING"` | Number | `0` | Optional |
| (9) | [General] Part · 0: "0" · 1: "1" · 2: "2" | `"PART"` | Integer | - | **Required** |

> 官方 JSON Schema 中 `PART` 的说明："Part. Allowed values depend on the section: non-composite 0, 1 or 2; concrete composite 1 or 2; steel composite 2."

### Request / Response JSON

**纵向钢筋** — 官方示例 I、J 端各 14 根，下面仅摘录各端的前 2 根。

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

**抗剪钢筋**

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

### Python 示例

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

> **Section Manager – Stress Points** — 定义截面附加应力计算点。

- **URL**: `{base url}/db/STRPSSM`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Stress Points ↗](https://support.midasuser.com/hc/en-us/articles/35943448721177)

### ADDITIONAL — 坐标 Key 修订（2026-11-25 官方更新）

> 坐标对象的 Key 由 `"PY"`/`"PZ"` 改为 **`"Y"`/`"Z"`**，JSON Schema 不允许其他 Key（`additionalProperties: false`）。以官方文档为准。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | i 端和 j 端使用相同的附加应力点数据 当为 true 时，POINT1 也应用于 j 端，POINT2 被忽略。PUT 时省略则保留已存储的值。 | `"OPT_SAME_J"` | Boolean | `true` | Optional |
| 2 | I 端应力点数量 作为 POINT1 中的项数存储；不同的值将被忽略。 | `"POINT_SIZE_1"` | Integer | - | **Required** |
| 3 | J 端应力点数量 作为 POINT2 中的项数存储；不同的值将被忽略。 | `"POINT_SIZE_2"` | Integer | - | **Required** |
| 4 | I 端应力点坐标 · 以对象形式输入数据 | `"POINT1"` | Array[Object] | - | **Required** |
| (1) | └ 点 Y | `"Y"` | Number | - | **Required** |
| (2) | └ 点 Z | `"Z"` | Number | - | **Required** |
| 5 | J 端应力点坐标 · 以对象形式输入数据 仅在 OPT_SAME_J 为 false 时使用。 | `"POINT2"` | Array[Object] | - | **Required** |
| (1) | └ 点 Y | `"Y"` | Number | - | **Required** |
| (2) | └ 点 Z | `"Z"` | Number | - | **Required** |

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

### Python 示例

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

> **Section Manager – Plate Stiffness Scale Factor** — 设置板单元刚度修正系数。

- **URL**: `{base url}/db/PSSF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Plate Stiffness Scale Factor ↗](https://support.midasuser.com/hc/en-us/articles/35943557337753)

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 板刚度比例系数 · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 轴向 (Fxx) | `"AXIAL_X"` | Number | 1 | Optional |
| (4) | 轴向 (Fyy) | `"AXIAL_Y"` | Number | 1 | Optional |
| (5) | 剪切 (Fxy) | `"SHEAR"` | Number | 1 | Optional |
| (6) | 弯曲 (Mxx) | `"OUT_BENDING_X"` | Number | 1 | Optional |
| (7) | 弯曲 (Myy) | `"OUT_BENDING_Y"` | Number | 1 | Optional |
| (8) | 弯曲 (Mxy) | `"OUT_TORSION"` | Number | 1 | Optional |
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

> **Virtual Beam** — 定义用于内力计算的虚拟梁截面。由 2 个虚拟截面组成。

- **URL**: `{base url}/db/VBEM`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Virtual Beam ↗](https://support.midasuser.com/hc/en-us/articles/35943802727065)

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 虚拟截面 1 | `"VSEC1"` | Integer | - | **Required** |
| 2 | 虚拟截面 2 | `"VSEC2"` | Integer | - | **Required** |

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

> **Virtual Section** — 定义用于内力计算的虚拟截面。使用节点列表和法向量。

- **URL**: `{base url}/db/VSEC`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Manager - Virtual Section ↗](https://support.midasuser.com/hc/en-us/articles/35943859944729)

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 名称 | `"NAME"` | String | - | **Required** |
| 2 | 形心计算类型 · 0 | `"CENT_CALC_TYPE"` | Integer | - | **Required** |
| 3 | 形心 X (整体) | `"CEN_PT_X"` | Number | - | **Required** |
| 4 | 形心 Y (整体) | `"CEN_PT_Y"` | Number | - | **Required** |
| 5 | 形心 Z (整体) | `"CEN_PT_Z"` | Number | - | **Required** |
| 6 | 方向法向量 (X) | `"NORMAL_X"` | Number | - | **Required** |
| 7 | 方向法向量 (Y) | `"NORMAL_Y"` | Number | - | **Required** |
| 8 | 方向法向量 (Z) | `"NORMAL_Z"` | Number | - | **Required** |
| 9 | 节点列表 | `"NODE_LIST"` | Integer | - | **Required** |
| 10 | 单元列表 | `"ELEM_LIST"` | Integer | - | **Required** |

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
**OM 原文补充字段 — Section Manager - Section for Resultant Forces - Virtual Section ([35943859944729](https://support.midasuser.com/hc/en-us/articles/35943859944729))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`__DESC__`, `__TYPE__`

<!-- /om-fields -->


---

## 21. `/db/EWSF`<a id="db-ewsf"></a>

> **Effective Width Scale Factor** — 向截面分配有效宽度折减系数。

- **URL**: `{base url}/db/EWSF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Effective Width Scale Factor ↗](https://support.midasuser.com/hc/en-us/articles/35943954272281)

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 有效宽度比例系数 · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 边界组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Sbz 的 ly 比例系数 (I 端) | `"LYSCALE"` | Real | 1 | **Required** |
| (4) | z_top 比例系数 (I 端) | `"ZTSCALE"` | Real | 1 | **Required** |
| (5) | z_bot 比例系数 (I 端) | `"ZBSCALE"` | Real | 1 | **Required** |
| (6) | J 端选项 | `"bJ"` | Boolean | false | **Required** |
| (7) | [当 J 端选项 "bJ" 为 True 时] Sbz 的 ly 比例系数 (J 端) | `"LYSCALE_J"` | Real | 1 | Optional |
| (8) | z_top 比例系数 (J 端) | `"ZTSCALE_J"` | Real | 1 | Optional |
| (9) | z_bot 比例系数 (J 端) | `"ZBSCALE_J"` | Real | 1 | Optional |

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

> **Inelastic Hinge Control Data** — 设置非弹性铰控制数据（纤维划分数等）。

- **URL**: `{base url}/db/IEHC`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Inelastic Hinge Control Data ↗](https://support.midasuser.com/hc/en-us/articles/35944093809689)

### Specifications

> ⚠️ **2026-08-25 复核全面补充。** 完全缺少与 Cover（保护层）相关的 Beam 字段 2 个，以及 GEN 专用 Wall 相关字段 9 个（文章 id `35944093809689`）。原有 Request Body 示例也使用了原文中不存在的 Key，如 `CoverDivNumNy`/`CoverDivNumNz`，实际 Key 为 `BeamDivNumNyCover`/`BeamDivNumNzCover` — 已按原文 Examples 原样替换。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 分布铰参考位置 · I 端: 0 · 中心: 1 · J 端: 2 | `"BEAM_LOC"` | Integer | - | **Required** |
| 2 | 考虑钢筋面积 | `"OPT_ConsiderRebarArea1D"` | Boolean | - | **Required** |
| 3 | 纤维梁面积 核心 · 自动尺寸: 0 · 等尺寸: 1 | `"FAreaSizeCore"` | Integer | - | **Required** |
| 4 | 划分数（梁柱）· Ny (y 向) | `"BeamDivNumNy"` | Integer | - | **Required** |
| 5 | 划分数（梁柱）· Nz (z 向) | `"BeamDivNumNz"` | Integer | - | **Required** |
| 6 | 纤维梁面积 保护层 · 自动尺寸: 0 · 等尺寸: 1 | `"FAreaSizeCover"` | Integer | - | **Required** |
| 7 | 划分数（梁柱，保护层）— Ny | `"BeamDivNumNyCover"` | Integer | - | **Required** |
| 8 | 划分数（梁柱，保护层）— Nz | `"BeamDivNumNzCover"` | Integer | - | **Required** |

#### GEN 专用字段（Wall/墙体）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | 考虑板类型的面外非线性 | `"WallConsOut"` | Boolean | - | **Required** |
| 10 | 纤维墙面积 核心 | `"WAreaSize"` | Integer | - | **Required** |
| 11 | [GEN Only] 划分数 - z，核心 | `"WallDivNumZ"` | Integer | - | **Required** |
| 12 | [GEN Only] 划分数 - y，核心 | `"WallDivNumY"` | Integer | - | **Required** |
| 13 | 纤维墙面积 保护层 | `"WAreaSizeCover"` | Integer | - | **Required** |
| 14 | [GEN Only] 划分数 - z，保护层 | `"WallDivNumZCover"` | Integer | - | **Required** |
| 15 | [GEN Only] 划分数 - y，保护层 | `"WallDivNumYCover"` | Integer | - | **Required** |
| 16 | 墙，考虑钢筋面积 | `"OPT_ConsiderRebarAreaWall"` | Boolean | - | **Required** |
| 17 | 剪切弹簧位置 | `"dR"` | Real | - | **Required** |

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

> ⚠️ 原文 Specifications 表将 `"WAreaSize"` 标为 Integer，但原文 Request Example 直接发送字符串 `"AUTO"`。按本仓库惯例示例优先于表，因此照录示例值 — 实际发送时请注意写法（Integer vs `"AUTO"`）。

---

## 23. `/db/IEHG`<a id="db-iehg"></a>

> **Assign Inelastic Hinge Properties** — 向单元分配非弹性铰特性（Inelastic Hinge Property + Fiber Division）。

- **URL**: `{base url}/db/IEHG`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinge Properties ↗](https://support.midasuser.com/hc/en-us/articles/35944228031001)

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 非弹性铰特性名称 | `"PROP_NAME"` | String | - | **Required** |
| 2 | 纤维划分名称 | `"FIBER_NAME"` | String | - | **Required** |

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

> **Assign Inelastic Hinges – Beam (Hyper-S)** — Hyper-S 专用梁单元非弹性铰分配。

- **URL**: `{base url}/db/IEHG-BEAM-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - Beam ↗](https://support.midasuser.com/hc/ko/articles/57668691043865)

```python
result = midas_api("GET", "/db/IEHG-BEAM-M1")
```

<!-- om-fields:57656773423385 -->
**OM 原文补充字段 — Assign Inelastic Hinges - Beam ([57656773423385](https://support.midasuser.com/hc/en-us/articles/57656773423385))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 25. `/db/IEHG-TRUSS-M1`<a id="db-iehg-truss-m1"></a>

> **Assign Inelastic Hinges – Truss (Hyper-S)** — Hyper-S 专用桁架单元非弹性铰分配。

- **URL**: `{base url}/db/IEHG-TRUSS-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - Truss ↗](https://support.midasuser.com/hc/ko/articles/57668724267545)

```python
result = midas_api("GET", "/db/IEHG-TRUSS-M1")
```

<!-- om-fields:57656796689177 -->
**OM 原文补充字段 — Assign Inelastic Hinges - Truss ([57656796689177](https://support.midasuser.com/hc/en-us/articles/57656796689177))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 26. `/db/IEHG-GL-M1`<a id="db-iehg-gl-m1"></a>

> **Assign Inelastic Hinges – General Link (Hyper-S)** — Hyper-S 专用一般连接非弹性铰分配。

- **URL**: `{base url}/db/IEHG-GL-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - General Link ↗](https://support.midasuser.com/hc/ko/articles/57668691115801)

```python
result = midas_api("GET", "/db/IEHG-GL-M1")
```

<!-- om-fields:57656799110937 -->
**OM 原文补充字段 — Assign Inelastic Hinges - General Link ([57656799110937](https://support.midasuser.com/hc/en-us/articles/57656799110937))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 27. `/db/IEHG-PSS-M1`<a id="db-iehg-pss-m1"></a>

> **Assign Inelastic Hinges – Point Spring Support (Hyper-S)** — Hyper-S 专用点弹性支承非弹性铰分配。

- **URL**: `{base url}/db/IEHG-PSS-M1`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Assign Inelastic Hinges - Point Spring Support ↗](https://support.midasuser.com/hc/ko/articles/57668755432473)

```python
result = midas_api("GET", "/db/IEHG-PSS-M1")
```

<!-- om-fields:57656826629657 -->
**OM 原文补充字段 — Assign Inelastic Hinges - Point Spring Support ([57656826629657](https://support.midasuser.com/hc/en-us/articles/57656826629657))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Inelastic Hinge Property | `"INEL_PROP_NAME"` | string | - | **Required** |

<!-- /om-fields -->


---

## 28. `/db/FIMP`<a id="db-fimp"></a>

> **Inelastic Material Properties** — 定义纤维模型非弹性材料。支持混凝土（Kent&Park、Mander 等）和钢材（Bilinear、Menegotto-Pinto 等）多种滞回模型。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 材料名称 | `"NAME"` | String | - | **Required** |
| 2 | 材料类型 • 混凝土: `"CONC"` • 钢材: `"STEEL"` | `"MATL_TYPE"` | String | - | **Required** |
| 3 | 滞回模型 ¹⁾ | `"HYS_MODEL"` | String | - | **Required** |

> ⚠️ FIMP 原文（文章 id `35944335180569`）是一份篇幅庞大（5900 多行）的文档，涵盖混凝土（Kent&Park·Japanese Standard·Mander 等）和钢材（Bilinear·Menegotto-Pinto 等）的大量滞回模型。本仓库仅**以最常用的 Kent & Park 模型为代表详细记录**，其余模型只说明它们通过 `MATL_TYPE`/`HYS_MODEL` 组合存在，不逐一列出。

#### 混凝土 — Kent & Park (`"HYS_MODEL": "KPM"`)

| Key | 说明 | 必填 |
| --- | --- | --- |
| `"KENPAR"."FC"` | 混凝土强度 (fc') | **Required** |
| `"KENPAR"."PARTIAL_FACT"` | 分项安全系数 | **Required** |
| `"KENPAR"."K"` | 强度/应变系数 | **Required** |
| `"KENPAR"."EC0"` | 峰值应变 (εc0) | **Required** |
| `"KENPAR"."EC1_METHOD"` | 硬化应变方法 · 手动: `0` / 计算: `1` | **Required** |
| `"KENPAR"."EC1"` | 硬化应变 手动 (εc1) | **Required** |
| `"KENPAR"."Z"` | 硬化应变 计算 (Z) | **Required** |
| `"KENPAR"."ECU"` | 极限应变 (εcu) | **Required** |
| `"KENPAR"."STRENGTH_AFTER"` | 临界应变后强度 · 零: `0` / 保持: `1` | **Required** |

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

### Python 示例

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
**OM 原文补充字段 — Inelastic Material Properties ([35944335180569](https://support.midasuser.com/hc/en-us/articles/35944335180569))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ASSIGN_TYPE`, `A_B_M`, `A_B_P`, `C_M`, `C_P`, `D_M`, `D_P`, `ELASTIC_MODULUS`, `ENRGDS`, `EPSILON_C`, `EU`, `EUY`, `E_M`, `E_P`, `FMR_ITEMS`, `FSTR`, `FYR`, `INPUT_TYPE`, `ITEMS`, `JPROAD`, `OPT_CYCLIC_DEGRATION`, `OPT_STRENGTH_LOSS`, `OPT_SYMMETRIC`, `OPT_TOTAL_STR_LOSS_AT_E`, `OPT_UNLOADING_STIFF_FACTOR`, `OPT_USE_STRENGTH_LOSS`, `OPT_USE_TOTAL_STR_LOSS_AT_E`, `OPT_USE_YIELD_STRAIN`, `SHAPE_OF_CURVE`, `UNLOADING_STIFF_FACTOR`, `YIELD_STRAINS`, `YIELD_STRENGTHS`

<!-- /om-fields -->


---

## 29. `/db/FIBR`<a id="db-fibr"></a>

> **Fiber Division of Section** — 将截面划分为纤维（Fiber），并分配非弹性材料。

- **URL**: `{base url}/db/FIBR`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Fiber Division of Section ↗](https://support.midasuser.com/hc/en-us/articles/35944476555801)

### Specifications

> ⚠️ **2026-08-25 复核全面补充。** 完全缺少 `FIBR_BASE[]` 各纤维的实际属性（REBAR_NAME/AREA/坐标/材料链接等）8 个字段，以及顶层的监测纤维指定 2 个字段（文章 id `35944476555801`）。此外 `FIBR_BASE_KEY` 在表中写为 Boolean，但原文 JSON Schema 和 Request Example 均按 **Integer**（纤维标识键值，例如 `752`）处理，已更正。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 纤维划分名称 | `"NAME"` | String | - | **Required** |
| 2 | 已分配的截面 ID | `"SECT_KEY"` | Integer | - | **Required** |
| 3 | 分配类型 | `"ASSIGN_TYPE"` | Integer | - | **Required** |
| 4 | 非弹性材料特性名称 | `"FIMP_NAME"` | Array[String, 6] | - | **Required** |
| 5 | 非弹性材料特性颜色 | `"FIMP_COLOR"` | Array[Object, 6] | - | Optional |
| (1) R/G/B | 颜色分量 | `"R"` `"G"` `"B"` | Integer | 0 | Optional |
| 6 | 纤维划分基础数据 | `"FIBR_BASE"` | Array[Object] | - | **Required** |
| (1) | 纤维基础 Key | `"FIBR_BASE_KEY"` | Integer | - | **Required** |
| (2) | 钢筋名称 | `"REBAR_NAME"` | String | - | **Required** |
| (3) | 面积 | `"AREA"` | Number | - | **Required** |
| (4) | 中心 Y | `"CENTER_Y"` | Number | - | **Required** |
| (5) | 中心 Z | `"CENTER_Z"` | Number | - | **Required** |
| (6) | 纤维材料 ID | `"FIBER_MATL_ID"` | Number | - | **Required** |
| (7) | 面积（考虑钢筋） | `"AREA_CONSIDER_REBAR"` | Number | - | **Required** |
| (8) | 钢筋选项 | `"OPT_IS_REBAR"` | Boolean | - | **Required** |
| (9) | 点 Y | `"POINT_Y"` | Array[Number] | - | **Required** |
| (10) | 点 Z | `"POINT_Z"` | Array[Number] | - | **Required** |
| 7 | 监测纤维选项 | `"OPT_MONITORED_FIBER"` | Boolean | - | **Required** |
| 8 | 监测纤维 | `"MONITORED_FIBER"` | Array[Integer] | - | Require |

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

> **Group Damping** — 按材料组、结构组、边界组设置阻尼比。

- **URL**: `{base url}/db/GRDP`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Group Damping ↗](https://support.midasuser.com/hc/en-us/articles/35944577940633)

### Specifications

> ⚠️ **2026-08-25 复核全面补充。** 该端点同时涵盖两种阻尼比指定方式 — **Strain Energy Proportional**（应变能比例，按模态计算阻尼比）和 **Element Mass & Stiffness Proportional**（Rayleigh 阻尼系数直接/基于模态计算）— 但此前版本只有 Strain Energy 一侧的部分（3 个字段），Element Mass & Stiffness Proportional 系列 18 个字段（包括用于分组覆盖的 `GROUP_DAMPING_ITEMS[]` 的 13 个子字段）以及组优先级 4 个字段完全缺失（文章 id `35944577940633`）。

#### Strain Energy Proportional

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Strain Energy Proportional | `"bExistStrain"` | Boolean | - | **Required** |
| 2 | [Strain Energy Proportional] 指定单元和边界的阻尼比 · 以对象形式输入数据 | `"STRAIN_GROUP_ITEMS"` | Array[Object] | - | **Required** |
| (1) | 阻尼比类型 · 材料: `"MATERIAL"` / 结构组: `"STRUCTURE"` / 边界: `"BOUNDARY"` | `"GROUP_TYPE"` | String | - | **Required** |
| (2) | 阻尼比名称 · 材料: ID · 结构组: 名称 · 边界: 名称 | `"GROUP_NAME"` | String | - | **Required** |
| (3) | 阻尼比 | `"DAMPING_RATIO"` | Number | - | **Required** |
| 3 | 仅在使用时计算 | `"OPT_CALC_WHEN_USED"` | Boolean | - | **Required** |
| 4 | 材料数据与结构组之间的优先级 · 材料数据: 0 · 结构组: 1 | `"STRAIN_GROUP_PRIORITY"` | Integer | - | **Required** |
| 5 | 结构组之间的优先级 · 最小阻尼比: 0 · 最大阻尼比: 1 | `"STRAIN_VALUE_PRIORITY"` | Integer | - | **Required** |

#### Element Mass & Stiffness Proportional

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 6 | Element Mass & Stiffness Proportional | `"bExistElement"` | Boolean | - | **Required** |
| 7 | [Element Mass & Stiffness Proportional] 未指定的节点、单元和边界 · 质量比例选项 | `"OPT_MASS_PROP_DEFAULT"` | Boolean | `false` | Optional |
| 8 | [Element Mass & Stiffness Proportional] 未指定的节点、单元和边界 · 刚度比例 | `"OPT_STIFF_PROP_DEFAULT"` | Boolean | `false` | Optional |
| 9 | [Element Mass & Stiffness Proportional] 由模态阻尼计算 · 直接指定: 0 · 由模态阻尼计算: 1 | `"DIRECT_CALC_MODE_DEFAULT"` | Integer | - | **Required** |
| 10 | [Element Mass & Stiffness Proportional] 质量比例值 · 直接指定: 用户输入 · 由模态阻尼计算: 自动计算 | `"MASS_COEF_DEFAULT"` | Number | - | **Required** |
| 11 | [Element Mass & Stiffness Proportional] 刚度比例值 · 直接指定: 用户输入 · 由模态阻尼计算: 自动计算 | `"STIFF_COEF_DEFAULT"` | Number | - | **Required** |
| 12 | [Element Mass & Stiffness Proportional] 系数计算 · 频率: 0 · 周期: 1 | `"FREQ_PERIOD_MODE_DEFAULT"` | Integer | - | **Required** |
| 13 | 频率 模态 1 值 | `"FREQ_MODE_1_DEFAULT"` | Number | - | **Required** |
| 14 | 频率 模态 2 值 | `"FREQ_MODE_2_DEFAULT"` | Number | - | **Required** |
| 15 | 周期 模态 1 值 | `"PERIOD_MODE_1_DEFAULT"` | Number | - | **Required** |
| 16 | 周期 模态 2 值 | `"PERIOD_MODE_2_DEFAULT"` | Number | - | **Required** |
| 17 | 阻尼比 模态 1 值 | `"DAMPING_MODE_1_DEFAULT"` | Number | - | **Required** |
| 18 | 阻尼比 模态 2 | `"DAMPING_MODE_2_DEFAULT"` | Number | - | **Required** |
| 19 | [Element Mass & Stiffness Proportional] 指定材料数据/组的阻尼系数 · 以对象形式输入数据 | `"GROUP_DAMPING_ITEMS"` | Array[Object] | - | **Required** |
| 20 | [Element Mass & Stiffness Proportional] 材料数据与结构组之间的优先级 · 材料数据: 0 · 结构组: 1 | `"ELEM_GROUP_PRIORITY"` | Integer | - | **Required** |
| 21 | [Element Mass & Stiffness Proportional] 结构组之间的优先级 · 最小阻尼比: 0 · 最大阻尼比: 1 | `"ELEM_VALUE_PRIORITY"` | Integer | - | **Required** |

> ⚠️ **第 18 项 `DAMPING_MODE_2_DEFAULT` 说明：** 官方 Specifications 表原文为 `Damping Ratio Mode 2 value6`，末尾多了数字 `6`。视为笔误，保留仓库的写法。

`GROUP_DAMPING_ITEMS[]` 以组为单位覆盖与上述第 7~18 项含义相同的字段，使用去掉 `"_DEFAULT"` 后缀的名称：`GROUP_TYPE`/`GROUP_NAME`（与上方 `STRAIN_GROUP_ITEMS` 相同的 3 种规则）+ `STIFF_COEF`/`OPT_STIFF_PROP`/`MASS_COEF`/`OPT_MASS_PROP`/ `DIRECT_CALC_MODE`/`FREQ_PERIOD_MODE`/`FREQ_MODE_1`/`FREQ_MODE_2`/`PERIOD_MODE_1`/ `PERIOD_MODE_2`/`DAMPING_RATIO_MODE`/`DAMPING_RATIO_MODE_1`/`DAMPING_RATIO_MODE_2`。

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

### Python 示例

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

> **Element Stiffness Scale Factor** — 直接分配各单元的截面刚度修正系数。

- **URL**: `{base url}/db/ESSF`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Element Stiffness Scale Factor ↗](https://support.midasuser.com/hc/en-us/articles/44613910309401)

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 项（对象数组） | `"ITEMS"` | Array[Object] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | **Required** |
| (2) | Area · 截面面积 | `"AREA_SF"` | Number | 1.0 | Optional |
| (3) | Asy · 抵抗单元局部 y 轴剪力的有效剪切面积 | `"ASY_SF"` | Number | 1.0 | Optional |
| (4) | Asz · 抵抗单元局部 z 轴剪力的有效剪切面积 | `"ASZ_SF"` | Number | 1.0 | Optional |
| (5) | Ixx · 绕单元局部 a 轴的抗扭惯性矩 | `"IXX_SF"` | Number | 1.0 | Optional |
| (6) | Iyy · 绕单元局部 y 轴的截面惯性矩 | `"IYY_SF"` | Number | 1.0 | Optional |
| (7) | Izz · 绕单元局部 z 轴的截面惯性矩 | `"IZZ_SF"` | Number | 1.0 | Optional |
| (8) | Weight · 用于计算自重的截面面积 | `"WGT_SF"` | Number | 1.0 | Optional |
| (9) | 边界组 | `"GROUP_NAME"` | String | Blank | Optional |
| (10) | Part · 对于定义为组合类型的截面，可以分别为 "Before"（组合作用前）、"After"（组合作用后）和 "All" 定义比例系数。 | `"iPart"` | String | `"Before"` | Optional |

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

> ⚠️ **2026-08-25 复核补充：** 缺少组合截面专用字段 `iPart`（Before/After/All），已补充（文章 id `44613910309401`）。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `ID` 类型（文档 `Integer`，官方表 `Array [Object]`）— 官方文章 44613910309401 的请求示例「Element Stiffness Scale Factor - Single」中的 `Assign.1.ITEMS.ID` 使用 `1`（integer）。

### Python 示例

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

> **Modify Concrete Materials** — 查询、修改现有混凝土材料（`TYPE:"CONC"`）的设计值（强度）和钢筋等级。与 `/db/MATL` 不同，**仅支持 GET/PUT**。

- **URL**: `{base url}/db/MATD`
- **Methods**: `GET`, `PUT`
- **Source**: [Modify Concrete Materials ↗](https://support.midasuser.com/hc/en-us/articles/35993732216985-Modify-Concrete-Materials)

### Specifications

> ✅ **2026-09-06 确认已解决：** 原文 Specifications 表第 4 项 Key 为 `"RABAR_CODENAME"`（缺少 E 的笔误），2026-09-01 原文更新后已更正为 `"REBAR_CODENAME"`（复核时 `REBAR_CODENAME` 出现 3 次，`RABAR_CODENAME` 0 次）。本文档一开始就是正确写法。

> ⚠️ **仅存在于 Schema 的字段（无说明依据）。** `DATA1.DESIGN` 下的 `bLAMBDA`/`dLAMBDA`/`bTRANSFER`/`dTRANSFERFCI` 4 个字段只存在于 JSON Schema，原文 Specifications 表和 Request Example 中都没有说明或示例 — 推测与轻量混凝土 λ 系数、预应力传递强度有关，但没有必填与否、默认值的依据，仅供参考。此外，**2026-09-01 更新在顶层新增了 3 个字段**（见下表），它们同样只存在于 Schema，表和示例中没有。
>
> ✅ **原文 JSON Schema 语法错误 — 2026-10-04 确认已解决。** 2026-09-06 发现的 `"bSERVCHECK"` 前缺少逗号（`..."type": "number" } "bSERVCHECK": {...`）已在原文更新（2026-09-28）中更正。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `DATA1.DESIGN` 类型（文档 `Object`，官方表 `String`）— 官方文章 35993732216985 的请求示例「Modify Concrete Materials」中的 `Assign.1.DATA1.DESIGN` 使用 `{"C_FC":16000,"C_FCI":11200}`（object）。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 材料类型 · 混凝土: "CONC" | `"TYPE"` | String | - | **Required** |
| 2 | 材料名称 | `"NAME"` | String | - | **Required** |
| 3 | 混凝土材料信息 | `"DATA1"` | Object | - | **Required** |
| 3-(1) | 材料规范名称 | `"DATA1.CODENAME"` | String | - | **Required** |
| 3-(3) | 材料等级 | `"DATA1.CODEMATLNAME"` | String | - | **Required** |
| 3-(4) | 材料设计值 | `"DATA1.DESIGN"` | Object | - | **Required** |
| 3-(4)-i | 强度 | `"DATA1.DESIGN.C_FC"` | Number | - | GET only |
| 3-(4)-ii | （推测）是否应用 Lambda ⚠️表和示例中无依据 | `"DATA1.DESIGN.bLAMBDA"` | Boolean | - | 不明 |
| 3-(4)-iii | （推测）Lambda 值 ⚠️表和示例中无依据 | `"DATA1.DESIGN.dLAMBDA"` | Number | - | 不明 |
| 3-(4)-iv | 强度（初始） | `"DATA1.DESIGN.C_FCI"` | Number | - | GET only |
| 3-(4)-v | （推测）是否应用 Transfer ⚠️表和示例中无依据 | `"DATA1.DESIGN.bTRANSFER"` | Boolean | - | 不明 |
| 3-(4)-vi | （推测）Transfer 时的 fci 值 ⚠️表和示例中无依据 | `"DATA1.DESIGN.dTRANSFERFCI"` | Number | - | 不明 |
| 4 | 钢筋规范名称 | `"REBAR_CODENAME"` | String | - | **Required** |
| 5 | 主筋名称 | `"MAINREBAR_REBARNAME"` | String | - | **Required** |
| 6 | 次要钢筋名称 | `"SUBREBAR_REBARNAME"` | String | Blank | Optional |
| 7 | 主筋 (fy) | `"MAINREBAR_B_FY"` | Number | 0 | GET only |
| 8 | 次要钢筋 (fy) | `"SUBREBAR_B_FY"` | Number | 0 | GET only |
| 9 | 弹性模量比输入选项 | `"bSERVCHECK"` | Boolean | `true` | Optional |
| 10 | 弹性模量短期比 | `"dSHORTTERM"` | Number | - | Optional |
| 11 | 弹性模量长期比 | `"dLONGTERM"` | Number | - | Optional |

> ⚠️ 官方 Specifications 表将 `MAINREBAR_B_FY`·`SUBREBAR_B_FY` 的必填栏写为 `"GET"only`。视为写法损坏，写作 `GET only`。

> `C_FC`·`C_FCI`·`MAINREBAR_B_FY`·`SUBREBAR_B_FY` 是依赖 `CODENAME`/`CODEMATLNAME`/`REBAR_CODENAME` 的计算值，仅在 GET 响应中填充，PUT 请求时会被忽略。
>
> 第 9~11 项（`bSERVCHECK`/`dSHORTTERM`/`dLONGTERM`）在 2026-09-01 原文更新中被添加到 JSON Schema 顶层，**2026-09-28 原文更新后 Specifications 表中也新增了相应行**（上表为原文写法原样）。
>
> ✅ **2026-10-04 复核：** 原文 JSON Schema 中 `SUBREBAR_B_FY` 块后缺少逗号（上述 2026-09-06 语法错误）现已修正为正常逗号，因此该块是有效的 JSON。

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

### Python 示例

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

> **Virtual Section for Design** — 定义分配给设计用虚拟梁（Virtual Beam）的组合截面。键必须与现有虚拟梁编号（`/db/VBEM`）一致。

- **URL**: `{base url}/db/SECV`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [Section Properties - Virtual Section for Design ↗](https://support.midasuser.com/hc/en-us/articles/64608751935897-Section-Properties-Virtual-Section-for-Design)

> ⚠️ 官方文章 `SECTTYPE` 只允许 `"COMPOSITE"` 一种，`SHAPE` 有 `GI`/`CI`/`CT` 3 种。`SECT_AFTER.SLAB` 在官方 Specifications 表中标为 `Array [any]`，但 JSON Schema 定义为 `[Bc, tc, Hh[, Sg]]` 3~4 个 number，因此以 Schema 为准。字段构成与 `/db/SECT` 的 `COMPOSITE` 相似，但是独立的端点。
>
> ⚠️ 2026-11-26 官方修订：JSON Schema 中"`SECT_BEFORE.SHAPE` 为 `CI`/`CT` 时需要 `SECT_AFTER.SLAB`（3~4 个）"这一条件（`allOf` / `if`·`then`）已被删除。`SLAB` 本身的 `minItems: 3`·`maxItems: 4` 保持不变，Specifications 表仍将 `SLAB` 标为 Required(CI/CT)，因此下表仍以表为准。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 截面数据类型 | `"SECTTYPE"` | String | - | **Required** |
| 2 | 截面名称 约束: · 长度: 最小 1 | `"SECT_NAME"` | String | - | **Required** |
| 3 | 截面数据 - Before | `"SECT_BEFORE"` | Object | - | Optional |
| 3.1 | └ 基准点 (Cardinal Point) | `"OFFSET_PT"` | String | - | Optional |
| 3.2 | └ 偏移中心 | `"OFFSET_CENTER"` | Integer | - | Optional |
| 3.3 | └ 用户偏移参考 | `"USER_OFFSET_REF"` | Integer | - | Optional |
| 3.4 | └ 水平偏移选项 | `"HORZ_OFFSET_OPT"` | Integer | - | Optional |
| 3.5 | └ I 端用户偏移 Y | `"USERDEF_OFFSET_YI"` | Number | - | Optional |
| 3.6 | └ J 端用户偏移 Y | `"USERDEF_OFFSET_YJ"` | Number | - | Optional |
| 3.7 | └ 垂直偏移选项 | `"VERT_OFFSET_OPT"` | Integer | - | Optional |
| 3.8 | └ I 端用户偏移 Z | `"USERDEF_OFFSET_ZI"` | Number | - | Optional |
| 3.9 | └ J 端用户偏移 Z | `"USERDEF_OFFSET_ZJ"` | Number | - | Optional |
| 3.10 | └ 考虑剪切变形 | `"USE_SHEAR_DEFORM"` | Boolean | false | Optional |
| 3.11 | └ 考虑翘曲效应 | `"USE_WARPING_EFFECT"` | Boolean | false | Optional |
| 3.12 | └ Hambly 等效截面 | `"USE_HAMBLY_EQ"` | Boolean | false | Optional |
| 3.13 | └ 主梁形状 · 钢组合 I: "GI" · PSC 组合 I: "CI" · PSC 组合 T: "CT" | `"SHAPE"` | String | - | **Required**（指定 `SECT_BEFORE` 时） |
| 3.14 | └ 截面数据类型 | `"DATATYPE"` | Integer | - | Optional |
| 3.15 | └ 截面类型 | `"TYPE"` | Integer | - | Optional |
| 3.16 | └ I 端主梁截面 | `"SECT_I"` | Object | - | Optional |
| 3.16.1 | 　　└ [General] I 端截面尺寸 | `"vSIZE"` | Array[Number] | - | Optional |
| 3.16.2 | 　　└ [General] PSC 尺寸 A | `"vSIZE_PSC_A"` | Array[Number] | - | Optional |
| 3.16.3 | 　　└ [General] PSC 尺寸 B | `"vSIZE_PSC_B"` | Array[Number] | - | Optional |
| 3.16.4 | 　　└ [General] PSC 尺寸 C | `"vSIZE_PSC_C"` | Array[Number] | - | Optional |
| 3.16.5 | 　　└ [General] PSC 尺寸 D | `"vSIZE_PSC_D"` | Array[Number] | - | Optional |
| 3.16.6 | 　　└ [General] 使用对称计算 | `"USE_SYM_CALC"` | Boolean | - | Optional |
| 3.16.7 | 　　└ [General] 截面刚度 | `"SODSTIFF"` | Object | - | Optional |
| 3.16.7.1 | 　　　　└ [General] 抗扭刚度编号 | `"TOSTIFNOS"` | Integer | - | Optional |
| 3.16.7.2 | 　　　　└ [General] 桥面板刚度编号 | `"DECKSTIFFNO"` | Integer | - | Optional |
| 3.17 | └ J 端主梁截面 | `"SECT_J"` | Object | - | Optional |
| 3.17.1 | 　　└ [General] J 端截面尺寸 | `"vSIZE"` | Array[Number] | - | Optional |
| 3.18 | └ Y 向变化 | `"Y_VAR"` | Integer | - | Optional |
| 3.19 | └ Z 向变化 | `"Z_VAR"` | Integer | - | Optional |
| 3.20 | └ 源截面类型 | `"SRC_TYPE"` | Integer | - | Optional |
| 3.21 | └ 弹性模量比，钢/混凝土 | `"MATL_ELAST"` | Number | - | Optional |
| 3.22 | └ 重度比，钢/混凝土 | `"MATL_DENS"` | Number | - | Optional |
| 3.23 | └ 钢材泊松比 | `"MATL_POIS_S"` | Number | - | Optional |
| 3.24 | └ 混凝土泊松比 | `"MATL_POIS_C"` | Number | - | Optional |
| 3.25 | └ 材料刚度系数 | `"MATL_STIF_FACTOR"` | Number | - | Optional |
| 3.26 | └ 热膨胀比 | `"MATL_THERMAL"` | Number | - | Optional |
| 3.27 | └ 刚度计算选项 | `"CALC_STIFF_OPT"` | Integer | - | Optional |
| 3.28 | └ 多重弹性模量选项 | `"USE_MULTI_ELAST"` | Boolean | false | Optional |
| 3.29 | └ PSC 形状选项 1 | `"PSC_OPT1"` | String | - | Optional |
| 3.30 | └ PSC 形状选项 2 | `"PSC_OPT2"` | String | - | Optional |
| 3.31 | └ 连接选项 | `"JOINT"` | Array[Boolean] | - | Optional |
| 3.32 | └ 长期 Es/Ec | `"LONGTERM_ESEC"` | Number | - | Optional |
| 3.33 | └ 收缩 Es/Ec | `"SHRINK_ESEC"` | Number | - | Optional |
| 4 | 截面数据 - After | `"SECT_AFTER"` | Object | - | Optional |
| 4.1 | └ 组合后截面 | `"SECT_I"` | Object | - | Optional |
| 4.1.1 | 　　└ [General] 组合后 I 端尺寸 | `"vSIZE"` | Array[Number] | - | Optional |
| 4.2 | └ 板尺寸 约束: · 项数: 3 ~ 4 [Bc, tc, Hh[, Sg]]；CI/CT 需要 3 或 4 个值。 | `"SLAB"` | Array[Number] | - | **Required** (`CI`/`CT`) |
| 5 | 组合 J 端 | `"COMPOSITE_J"` | Object | - | Optional |
| 5.1 | └ 基础截面名称 | `"DB_NAME"` | String | - | Optional |
| 5.2 | └ J 端截面名称 | `"SECT_NAME"` | String | - | Optional |
| 5.3 | └ J 端组合尺寸 | `"vSIZE"` | Array[Number] | - | Optional |

> 官方 JSON Schema 中 `vSIZE` 的说明："Primary section dimensions. GI uses [B1, B2, B3, B4, H, t1, t2, tw]."

> 官方 JSON Schema 中 `vSIZE` 的说明："After-composite dimensions. GI uses [Sg, Top, Bot]."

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

> GET 响应的顶层键为 `"SECV"`，其下与 `Assign` 结构相同。

### Python 示例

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

> **Section for Design** — 定义设计用截面。键为截面 ID，每个值的结构与 [`/db/SECT`](#db-sect) 相同。

- **URL**: `{base url}/DESIGN/SECT`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**: [DESIGN/SECT : Section for Design ↗](https://support.midasuser.com/hc/en-us/articles/59471991932441)

> ⚠️ 2026-11-26 文档化。官方文章**没有请求/响应示例**，正文字段引用 `/db/SECT` 各截面类型的文章。下面的示例转录自本章第 12 节的 DB/User 截面结构，

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键控对象（字典）。每个属性名是截面 ID 字符串（例如 "1"）。每个值使用与 /db/SECT 相同的 payload 结构。 | `"Assign"` | Object | - | **Required** |
| 1.1 | └ 截面主体 ([/db/SECT](#db-sect)) | （截面 ID） | Object | - | **Required** |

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

### Python 示例

```python
# 설계용 단면 조회
midas_api("GET", "/DESIGN/SECT")
```

<!-- om-fields:59471991932441 -->
**OM 原文补充字段 — DESIGN/SECT : Section for Design ([59471991932441](https://support.midasuser.com/hc/en-us/articles/59471991932441))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`article`, `label`, `order`, `vSIZE`

<!-- /om-fields -->


---

## 35. `/db/CSGR`<a id="db-csgr"></a>

> **Castellated Section Group** — 定义蜂窝梁（Castellated）截面组。指定组名称和所属单元编号列表。（2026-11-30 官方新增）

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 组名称 | `"NAME"` | string | - | **Required** |
| 2 | 单元列表 | `"ELEMLIST"` | array [integer] | - | **Required** |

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

### Python 示例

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

## 完整工作流示例 — 自动设置材料·截面·厚度<a id="workflow-example"></a>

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
