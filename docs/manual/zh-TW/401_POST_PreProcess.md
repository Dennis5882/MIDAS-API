# 401. POST – Pre-Process Tables（前處理表格）

> **非官方參考譯文**，原文為 [401_POST_PreProcess.md](../401_POST_PreProcess.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

`POST` 部分用于提取前處理·後處理表格。該部分（前處理表格）的所有端點均使用**通用 URI `{base url}/post/TABLE`**，僅支持 `POST` 方法。通過請求本文 `"Argument"` 物件中的 `TABLE_TYPE` 值決定要提取哪個表格。

---

## 通用事項<a id="common"></a>

### Input URI（前處理表格通用）

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 結構

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "<테이블별 고유 값>",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON"
  }
}
```

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 (Output Title) | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 (JSON Format) | `"EXPORT_PATH"` | String | — | Optional |

> **注意：** 部分表格（例如不是 `NODALBODYFORCE` 的 `ELEMENTWEIGHT` 等）可通過 `NODE_ELEMS` 指定目標範圍，Story 系列表格另外支持 `UNIT`·`STYLES`·`COMPONENTS`。詳情請參見各節。

### 通用 Response 結構

所有回應均以 `TABLE_NAME`（請求時指定的名稱）為鍵，具有 `FORCE`·`DIST`（單位）、`HEAD`（列名陣列）、`DATA`（行陣列）結構。

```json
{
  "<TABLE_NAME>": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

---

## Endpoint(表格)列表<a id="endpoints"></a>

| No. | 表格 | `TABLE_TYPE` | 目標指定 |
|-----|--------|--------------|-----------|
| 1 | [Element Weight Table](#element-weight-table) | `ELEMENTWEIGHT` | `NODE_ELEMS` (3 種方式) |
| 2 | [Nodal Body Force Table](#nodal-body-force-table) | `NODALBODYFORCE` | 全部 |
| 3 | [Mass Summary Table](#mass-summary-table) | `MASS_SUMMARY_X/Y/Z` | 全部 |
| 4 | [Load Summary Table](#load-summary-table) | `LOAD_SUMMARY_X/Y/Z` | 全部 |
| 5 | [Material Table](#material-table) | `MATERIAL` | 全部 |
| 6 | [Section Table](#section-table) | `SECTIONALL` 之外 9 種 | 全部 |
| 7 | [Restraint Supports Table](#restraint-supports-table) | `SUPPORTS` | 全部 |
| 8 | [Story Mass Summary Table](#story-mass-summary-table) | `STORY_MASS` / `_X/_Y/_Z` | `UNIT`·`STYLES`·`COMPONENTS` |
| 9 | [Story Load Summary Table](#story-load-summary-table) | `STORY_LOAD_SUMMARY_X/Y/Z` | 全部 |
| 10 | [Story Weight Table](#story-weight-table) | `STORYWEIGHT` | 全部 |

---

## 1. Element Weight Table（單元重量表格）<a id="element-weight-table"></a>

> **功能：** 提取各單元的重量（單位重量·總重量等）。可通過 `NODE_ELEMS` 以 3 種方式之一指定目標單元，省略時以全部單元為物件。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "ElementWeightTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" },
          "NODE_ELEMS": {
            "type": "object",
            "properties": {
              "TO": { "type": "string" },
              "KEYS": { "type": "array", "items": { "type": "integer" } },
              "STRUCTURE_GROUP_NAME": { "type": "string" }
            },
            "anyOf": [
              { "required": ["TO"] },
              { "required": ["KEYS"] },
              { "required": ["STRUCTURE_GROUP_NAME"] },
              { "not": { "required": ["TO", "KEYS", "STRUCTURE_GROUP_NAME"] } }
            ]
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
| 1 | 表格名稱 · 回應表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "ELEMENTWEIGHT" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| 4-1 | 方式 1：逐個指定 ID（例：`[101, 102, 103]`） | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 4-2 | 方式 2：指定 ID 範圍（例：`"101 to 105"`） | `NODE_ELEMS.TO` | String | — | Optional |
| 4-3 | 方式 3：指定結構群組名稱（例：`"SG1"`） | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "ELEMENTWEIGHT",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Elementweight_all_Output.JSON",
    "NODE_ELEMS": { "TO": "1to5" }
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "No", "Type", "No", "Name", "No", "Name", "No", "Name", "Type", "Value", "UnitWeight", "TotalWeight"],
    "DATA": [
      ["1", "1", "BEAM", "1", "SS235", "1208", "H300x150x6.5/9", "-", "-", "L", "4.0000", "76980.0000", "1440.4500"],
      ["2", "2", "BEAM", "1", "SS235", "1208", "H300x150x6.5/9", "-", "-", "L", "4.0000", "76980.0000", "1440.4500"],
      ["3", "3", "BEAM", "1", "SS235", "1104", "H300x150x6.5/9", "-", "-", "L", "2.0615", "76980.0000", "742.3910"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 1~5번 요소의 중량 테이블 추출 ────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "ElemWeight",
        "TABLE_TYPE": "ELEMENTWEIGHT",
        "NODE_ELEMS": {"TO": "1to5"}   # 방식2: 범위 지정
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("ElemWeight", {})
print("HEAD:", table.get("HEAD"))
for row in table.get("DATA", []):
    print(row)

# ── 다른 대상 지정 방식 예시 ───────────────────────────────────────
# 방식1: {"KEYS": [1, 2, 3]}
# 방식3: {"STRUCTURE_GROUP_NAME": "SG1"}
# 생략 시 전체 요소
```

---

## 2. Nodal Body Force Table（節點體積力表格）<a id="nodal-body-force-table"></a>

> **功能：** 按載重狀況提取節點體積力（Nodal Body Force, FX/FY/FZ）。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "NodalBodyForceTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 結果表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "NODALBODYFORCE" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "NODALBODYFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\NodalBodyForce_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "LoadCase", "Node", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "EX", "1", "26.8158", "0.0000", "0.0000"],
      ["2", "EX", "2", "31.0746", "0.0000", "0.0000"],
      ["3", "EX", "3", "86.5800", "0.0000", "0.0000"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 절점 체적력 테이블 추출 ──────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "NodalBodyForce",
        "TABLE_TYPE": "NODALBODYFORCE"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("NodalBodyForce", {})
print("HEAD:", table.get("HEAD"))
print(f"총 {len(table.get('DATA', []))}개 행")
```

---

## 3. Mass Summary Table（質量彙總表格）<a id="mass-summary-table"></a>

> **功能：** 按 X/Y/Z 方向提取各節點的質量彙總（節點質量·載重質量·結構質量·合計）。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "MassSummaryTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 結果表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "MASS_SUMMARY_X" · "MASS_SUMMARY_Y" · "MASS_SUMMARY_Z" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body (X 方向)**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "MASS_SUMMARY_X",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Mass_Summary_X_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "Node", "NodalMass", "LoadToMass", "StructureMass", "Sum"],
    "DATA": [
      ["1", "1", "200.0000", "0.0000", "73.4631", "273.4631"],
      ["2", "2", "200.0000", "0.0000", "116.8933", "316.8933"],
      ["3", "3", "200.0000", "515.4224", "167.5067", "882.9290"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: X/Y/Z 3방향 질량 요약 테이블을 각각 추출 ─────────────────
for direction in ["X", "Y", "Z"]:
    payload = {
        "Argument": {
            "TABLE_NAME": f"Mass_{direction}",
            "TABLE_TYPE": f"MASS_SUMMARY_{direction}"
        }
    }
    resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
    table = resp.json().get(f"Mass_{direction}", {})
    total = sum(float(row[-1]) for row in table.get("DATA", []))
    print(f"{direction}방향 질량 합계: {total:.4f}")
```

---

## 4. Load Summary Table（載重彙總表格）<a id="load-summary-table"></a>

> **功能：** 按 X/Y/Z 方向提取各載重狀況的載重彙總（集中·梁·樓板·壓力·自重·合計）。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "LoadSummaryTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 結果表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "LOAD_SUMMARY_X" · "LOAD_SUMMARY_Y" · "LOAD_SUMMARY_Z" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body (Z 方向)**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "LOAD_SUMMARY_Z",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Load_Summary_Z_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "m",
    "HEAD": ["Index", "Load", "Concent", "Beam", "Floor", "Pressure", "SelfWeight", "Sum"],
    "DATA": [
      ["1", "DL", "-9.000e+02", "0.000e+00", "-6.469e+05", "0.000e+00", "-1.005e+05", "-7.483e+05"],
      ["2", "LL", "-7.200e+02", "0.000e+00", "-1.294e+06", "0.000e+00", "0.000e+00", "-1.295e+06"],
      ["9", "DW", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "-1.005e+05", "-1.005e+05"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: Z방향 하중 요약 테이블 추출 ──────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Load_Z",
        "TABLE_TYPE": "LOAD_SUMMARY_Z"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Load_Z", {})
for row in table.get("DATA", []):
    print(f"  하중케이스 {row[1]}: Sum={row[-1]}")
```

---

## 5. Material Table（材料表格）<a id="material-table"></a>

> **功能：** 提取材料特性表格（彈性模量·泊松比·熱膨脹係數·密度·質量密度等）。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "MaterialTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 結果表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "MATERIAL" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "MATERIAL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Material_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "ID", "Name", "Type", "Standard", "Code", "DB", "UseMassDensity", "Elasticity", "Poisson", "Thermal", "Density", "MassDensity", "Standard2", "Code2", "DB2", "Elasticity2", "Poisson2", "Thermal2", "Density2", "MassDensity2", "PlasticMatl.", "Sp.Heat", "HeatCo.", "MaterialType", "ShearMod._xy", "Elasticity_y", "Thermal_y", "ShearMod._xz", "Poisson_xz", "Elasticity_z", "Thermal_z", "ShearMod._yz", "Poisson_yz"],
    "DATA": [
      ["1", "1", "st", "Concrete", "KSCE-LSD15(RC)", "", "C45", "O", "3.1185e+07", "0.18", "1.0000e-05", "2.4517e+01", "2.5000e+00", "", "", "", "", "", "", "", "", "None", "0.0000", "0.0000", "Isotropic", "0.0000", "0.0000", "0.0000", "0.0000", "0", "0.0000", "0.0000", "0.0000", "0"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 재료 특성 테이블 추출 ────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Materials",
        "TABLE_TYPE": "MATERIAL"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Materials", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    mat = dict(zip(head, row))
    print(f"  [{mat['ID']}] {mat['Name']} ({mat['Type']}) E={mat['Elasticity']}")
```

---

## 6. Section Table（斷面表格）<a id="section-table"></a>

> **功能：** 提取斷面特性表格（面積·有效剪切面積·慣性矩·斷面模量·周長等）。通過 `TABLE_TYPE` 選擇斷面類型。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "SectionTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 結果表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "SECTIONALL" · "SECTIONCOMBINED" · "SECTIONCOMPOSITE" · "SECTIONCONSTRUCTION" · "SECTIONDB/USER" · "SECTIONPSC" · "SECTIONSRC" · "SECTIONSTEELGIRDER" · "SECTIONTAPERED" · "SECTIONVALUE" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |

**`TABLE_TYPE` 值列表**

| 值 | 說明 |
|----|------|
| `"SECTIONALL"` | 全部斷面 |
| `"SECTIONCOMBINED"` | Combined 斷面 |
| `"SECTIONCOMPOSITE"` | Composite 斷面 |
| `"SECTIONCONSTRUCTION"` | Construction 斷面 |
| `"SECTIONDB/USER"` | DB/User 斷面 |
| `"SECTIONPSC"` | PSC 斷面 |
| `"SECTIONSRC"` | SRC 斷面 |
| `"SECTIONSTEELGIRDER"` | Steel Girder 斷面 |
| `"SECTIONTAPERED"` | Tapered(變斷面) |
| `"SECTIONVALUE"` | Value 斷面 |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "SECTIONALL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Section_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "ID", "Type", "Shape", "Name", "Area", "Asy", "Asz", "Ixx", "Iyy", "Izz", "Cyp", "Cym", "Czp", "Czm", "Qyb", "Qzb", "Peri.(Out)", "Peri.(In)"],
    "DATA": [
      ["1", "1", "DB/User", "L", "Angle_DB", "0.0002", "0.0001", "0.0001", "0.0000", "0.0000", "0.0000", "0.0216", "0.0084", "0.0086", "0.0214", "0.0002", "0.0002", "0.1200", "0.0000"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 전체 단면 특성 테이블 추출 ───────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Sections",
        "TABLE_TYPE": "SECTIONALL"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Sections", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    sect = dict(zip(head, row))
    print(f"  [{sect['ID']}] {sect['Name']} ({sect['Shape']}) Area={sect['Area']}")
```

---

## 7. Restraint Supports Table（支承約束表格）<a id="restraint-supports-table"></a>

> **功能：** 提取支承約束條件表格（Dx/Dy/Dz/Rx/Ry/Rz/Rw 約束與否、邊界群組）。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "SupportsTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 結果表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "SUPPORTS" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "SUPPORTS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Supports_Output.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz", "Rw", "Group"],
    "DATA": [
      ["1", "2", "0", "0", "1", "0", "0", "0", "0", "Default"],
      ["2", "7", "1", "0", "1", "0", "0", "0", "0", "Default"],
      ["3", "9", "1", "0", "1", "0", "0", "0", "0", "Default"]
    ]
  }
}
```

> **注意：** `Dx`~`Rw` 值中，`1` 表示約束(Fixed)，`0` 表示自由(Free)。

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 지점 구속 조건 테이블 추출 ───────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Supports",
        "TABLE_TYPE": "SUPPORTS"
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Supports", {})
for row in table.get("DATA", []):
    node, dx, dy, dz = row[1], row[2], row[3], row[4]
    print(f"  Node {node}: Dx={dx} Dy={dy} Dz={dz}")
```

---

## 8. Story Mass Summary Table（樓層質量彙總表格）<a id="story-mass-summary-table"></a>

> **功能：** 提取各樓層的質量彙總。選填擇 `STORY_MASS`（方向合計）或 `STORY_MASS_X/Y/Z`（按方向），並可通過 `UNIT`·`STYLES`·`COMPONENTS` 控制單位·格式·顯示列。

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 回應表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 · "STORY_MASS" · "STORY_MASS_X" · "STORY_MASS_Y" · "STORY_MASS_Z" | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 回應單位設置 | `"UNIT"` | Object | System | Optional |
| 4-1 | └ 力單位 | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ 長度單位 | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ 熱量單位 | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ 溫度單位 | `UNIT.TEMP` | String | — | Optional |
| 5 | 回應數字格式 | `"STYLES"` | Object | System | Optional |
| 5-1 | └ 數字格式 · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ 小數位數 (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | 結果表格成分 | `"COMPONENTS"` | Array [String] | All | Optional |

### Request / Response JSON

**POST Request Body — STORY_MASS (方向合計)**

```json
{
  "Argument": {
    "TABLE_NAME": "Story Mass",
    "TABLE_TYPE": "STORY_MASS",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "COMPONENTS": ["Story", "Level", "X-DIR", "Y-DIR", "Rotational Mass", "X-Coord", "Y-Coord"]
  }
}
```

**POST Response Body — STORY_MASS**

```json
{
  "Story Mass": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Story", "Level", "X-DIR", "Y-DIR", "Rotational Mass", "X-Coord", "Y-Coord"],
    "DATA": [
      ["1", "Roof", "9.500", "1056.318", "1056.318", "221794.676", "17.930", "14.172"],
      ["2", "2F", "5.500", "1076.719", "1076.719", "226809.725", "18.021", "14.187"],
      ["3", "1F", "0.000", "0.000", "0.000", "0.000", "0.000", "0.000"],
      ["4", "", "Total", "11322.131", "11322.131", "", "", ""]
    ]
  }
}
```

**POST Request Body — STORY_MASS_X (按方向)**

```json
{
  "Argument": {
    "TABLE_NAME": "Story Mass X",
    "TABLE_TYPE": "STORY_MASS_X",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "COMPONENTS": ["Story", "Level", "NodalMass", "LoadToMass", "DiaphragmMass", "StructureMass", "Sum"]
  }
}
```

**POST Response Body — STORY_MASS_X**

```json
{
  "Story Mass X": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Story", "Level", "NodalMass", "LoadToMass", "DiaphragmMass", "StructureMass", "Sum"],
    "DATA": [
      ["1", "Roof", "9.500", "0.000", "541.887", "0.000", "514.431", "1056.318"],
      ["2", "2F", "5.500", "0.000", "541.887", "0.000", "534.832", "1076.719"],
      ["3", "1F", "0.000", "0.000", "0.000", "0.000", "147.850", "147.850"],
      ["4", "", "Total", "0.000", "6047.119", "0.000", "5422.862", "11469.981"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 층 질량 요약(방향 합산) 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Story Mass",
        "TABLE_TYPE": "STORY_MASS",
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
        "COMPONENTS": ["Story", "Level", "X-DIR", "Y-DIR", "Rotational Mass", "X-Coord", "Y-Coord"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Story Mass", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['Story'] or d['Level']}: X-DIR={d.get('X-DIR')}, Y-DIR={d.get('Y-DIR')}")
```

---

## 9. Story Load Summary Table（樓層載重彙總表格）<a id="story-load-summary-table"></a>

> **功能：** 按 X/Y/Z 方向提取各樓層的載重彙總（集中·梁·樓板·壓力·自重·合計）。
>
> ⚠️ **2026-08-25 複核後更正：** 舊版（2026-08-05 記載）把原文與第 8 項 Story Mass Summary Table 混淆，錯誤記載了 `UNIT`·`STYLES`·`COMPONENTS`·`LOAD_CASE_NAMES` 參數和 `TABLE_TYPE` 值 `"STORY_LOAD_X/Y/Z"`。直接重新抓取原文（文章 id `49514148775705`，`updated_at` 2026-08-05T07:40:56Z — 與本次複核時間點版本相同）對照後，確認 Specifications 表中只有 `TABLE_NAME`·`TABLE_TYPE`·`EXPORT_PATH` 3 個參數，且 3 個 Request 範例（X/Y/Z）的 `TABLE_TYPE` 值均為 `"STORY_LOAD_SUMMARY_X/Y/Z"`，因此全面更正了下列內容。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "StoryLoadSummaryTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 表格名稱 (Output Title) | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 (JSON Format) | `"EXPORT_PATH"` | String | — | Optional |

### Request / Response JSON

**POST Request Body (Z 方向)**

```json
{
  "Argument": {
    "TABLE_NAME": "StoryLoadZ",
    "TABLE_TYPE": "STORY_LOAD_SUMMARY_Z",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\story_load_summary_z_Out.JSON"
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Load", "Story", "Level", "Concent", "Beam", "Floor", "Pressure", "SelfWeight", "Sum"],
    "DATA": [
      ["1", "DL", "Roof", "9.500", "0.000", "-248.400", "-5730.624", "0.000", "-5044.509", "-10358.253"],
      ["2", "DL", "2F", "5.000", "0.000", "-248.400", "-5065.344", "0.000", "-5244.565", "-10558.309"],
      ["3", "DL", "1F", "0.000", "0.000", "0.000", "0.000", "0.000", "-1449.815", "-1449.815"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: X/Y/Z 3방향 층 하중 요약 테이블을 각각 추출 ──────────────
for direction in ["X", "Y", "Z"]:
    payload = {
        "Argument": {
            "TABLE_NAME": f"StoryLoad_{direction}",
            "TABLE_TYPE": f"STORY_LOAD_SUMMARY_{direction}",
            "EXPORT_PATH": f"C:\\\\MIDAS\\\\Result\\\\story_load_summary_{direction.lower()}_Out.JSON"
        }
    }
    resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
    table = resp.json().get(f"StoryLoad_{direction}", {})
    print(f"{direction}방향: {len(table.get('DATA', []))}개 행")
```

---

## 10. Story Weight Table（樓層重量表格）<a id="story-weight-table"></a>

> **功能：** 按單元類型（桁架·梁·膜·板·牆·實體·合計）提取各樓層重量。
>
> ⚠️ **已收錄 2026-08-05 原文更新：** 新增了 `UNIT`·`STYLES`·`COMPONENTS` 參數（與第 8 項 Story Mass Summary Table 結構相同）。`TABLE_TYPE` 值（`"STORYWEIGHT"`）本身沒有變化。

### JSON Schema

```json
{
  "TABLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "StoryWeightTable",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TABLE_NAME": { "type": "string" },
          "TABLE_TYPE": { "type": "string" },
          "EXPORT_PATH": { "type": "string" },
          "UNIT": { "type": "object" },
          "STYLES": { "type": "object" },
          "COMPONENTS": { "type": "array" }
        }
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 (Output Title) | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 (JSON Format) | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 回應單位設置 | `"UNIT"` | Object | System | Optional |
| 4-1 | └ 力單位 | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ 長度單位 | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ 熱量單位 | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ 溫度單位 | `UNIT.TEMP` | String | — | Optional |
| 5 | 回應數字格式 | `"STYLES"` | Object | System | Optional |
| 5-1 | └ 數字格式 · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ 小數位數 (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | 結果表格顯示列 | `"COMPONENTS"` | Array [String] | All | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "STORYWEIGHT",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "COMPONENTS": ["Story", "Level", "Truss", "Beam", "Membrane", "Plate", "Wall", "Solid", "Sum"]
  }
}
```

**POST Response Body**

```json
{
  "Example": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Story", "Level", "Truss", "Beam", "Membrane", "Plate", "Wall", "Solid", "Sum"],
    "DATA": [
      ["1", "Roof", "5.600", "0.000", "56.912", "0.000", "0.000", "104.321", "0.000", "161.233"],
      ["2", "2F", "2.800", "0.000", "70.257", "0.000", "0.000", "208.642", "0.000", "278.898"],
      ["3", "1F", "0.000", "0.000", "13.345", "0.000", "0.000", "104.321", "0.000", "117.666"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 층 중량 테이블 추출 ──────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_TYPE": "STORYWEIGHT",
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
        "COMPONENTS": ["Story", "Level", "Truss", "Beam", "Membrane", "Plate", "Wall", "Solid", "Sum"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Example", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['Story']} (Lv.{d['Level']}): 합계 중량 = {d['Sum']}")
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下是在分析執行後批量提取前處理彙總表格的工作流。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

def get_table(table_type, name, extra=None):
    """전처리 테이블 추출 공통 함수"""
    arg = {"TABLE_NAME": name, "TABLE_TYPE": table_type}
    if extra:
        arg.update(extra)
    resp = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    return resp.json().get(name, {})

# ── STEP 1: 재료·단면 확인 ─────────────────────────────────────────
mat = get_table("MATERIAL", "Mat")
print(f"STEP1 재료 {len(mat.get('DATA', []))}종")
sect = get_table("SECTIONALL", "Sect")
print(f"      단면 {len(sect.get('DATA', []))}종")

# ── STEP 2: 지점 구속 조건 확인 ────────────────────────────────────
sup = get_table("SUPPORTS", "Sup")
print(f"STEP2 지점 {len(sup.get('DATA', []))}개")

# ── STEP 3: 질량·하중 요약 (X/Y/Z) ─────────────────────────────────
for d in ["X", "Y", "Z"]:
    m = get_table(f"MASS_SUMMARY_{d}", f"Mass{d}")
    l = get_table(f"LOAD_SUMMARY_{d}", f"Load{d}")
    print(f"STEP3 {d}방향: 질량 {len(m.get('DATA', []))}행, 하중 {len(l.get('DATA', []))}행")

# ── STEP 4: 층별 요약 (질량·하중·중량) ─────────────────────────────
story_mass = get_table("STORY_MASS", "StoryMass",
                        extra={"UNIT": {"FORCE": "KN", "DIST": "M"},
                               "STYLES": {"FORMAT": "Fixed", "PLACE": 3}})
print(f"STEP4 층 질량 {len(story_mass.get('DATA', []))}행")
story_weight = get_table("STORYWEIGHT", "StoryWeight")
print(f"      층 중량 {len(story_weight.get('DATA', []))}행")

# ── STEP 5: 요소 중량 (전체) ───────────────────────────────────────
elem_w = get_table("ELEMENTWEIGHT", "ElemW")
print(f"STEP5 요소 중량 {len(elem_w.get('DATA', []))}행")
```
