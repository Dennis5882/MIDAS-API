# 302. VIEW – Result Graphic 各結果模式的請求

> **非官方參考譯文**，原文為 [302_VIEW_ResultGraphic.md](../302_VIEW_ResultGraphic.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **Source**: [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937) **編寫日期**：2026-11-26（以 33 篇官方單篇文章為准。2026-12-17 將 5 個水化熱結果模式從 405 章移入）

這是 [301 章第 7 節 `/view/RESULTGRAPHIC`](.././301_VIEW.md#view-resultgraphic) 中各結果模式（`CURRENT_MODE`）的參數及請求範例。`TYPE_OF_DISPLAY` 下級項的通用詳細說明請見 301 章第 7 節。水化熱結果模式見 [第 29~33 節](#hydration-result-common)。

## 通用事項<a id="common"></a>

- **Input URI**: `{base url}/view/RESULTGRAPHIC`
- **Active Methods**: `POST`
- 請求本文為 `"Argument"` 物件。

> ⚠️ **`CURRENT_MODE` 寫法：** 官方 Specifications 表寫成 `"Plate Forces/Moments"` 這樣帶空格的形式，而請求範例和 JSON Schema 大多寫成 `"PlateForces/Moments"` 這樣不帶空格的形式。本文采用**範例寫法**。參數說明按官方原文（英文）照錄。

<!-- om-fields:35997813329177 -->
**OM 原文補充字段 — Plate Forces/Moments - Result Display ([35997813329177](https://support.midasuser.com/hc/en-us/articles/35997813329177))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_CUR_STEP_FORCE`, `OPT_MAXMIN_DIAGRAM`

<!-- /om-fields -->


## 結果模式列表（33 個）<a id="result-modes"></a>

| No. | 結果 | `CURRENT_MODE` | 範例數 |
| --- | --- | --- | --- |
| 1 | [Reaction Forces/Moments (Result Display)](#reaction-forces-moments-result-display) | `"ReactionForces/Moments"` | 1 |
| 2 | [Soil Pressure (Result Display)](#soil-pressure-result-display) | `"SoilPressure"` | 1 |
| 3 | [Deformed Shape (Result Display)](#deformed-shape-result-display) | `"DeformedShape"` | 1 |
| 4 | [Displacement Contour (Result Display)](#displacement-contour-result-display) | `"DisplacementContour"` | 1 |
| 5 | [Truss Forces (Result Display)](#truss-forces-result-display) | `"TrussForces"` | 1 |
| 6 | [Beam Forces/Moments (Result Display)](#beam-forces-moments-result-display) | `"BeamForces/Moments"` | 1 |
| 7 | [Beam Diagrams (Result Display)](#beam-diagrams-result-display) | `"BeamDiagrams"` | 1 |
| 8 | [Plate Forces/Moments (Result Display)](#plate-forces-moments-result-display) | `"PlateForces/Moments"` | 4 |
| 9 | [Plate Cutting Line Diagram (Result Display)](#plate-cutting-line-diagram-result-display) | `"PlateCuttingLineDiagram"` | 2 |
| 10 | [Resultant Force Diagram (Result Display)](#resultant-force-diagram-result-display) | `"Resultant Force Diagram"` | 1 |
| 11 | [Truss Stresses (Result Display)](#truss-stresses-result-display) | `"TrussStresses"` | 1 |
| 12 | [Beam Stresses (Result Display)](#beam-stresses-result-display) | `"BeamStresses"` | 1 |
| 13 | [Beam Stresses Diagram (Result Display)](#beam-stresses-diagram-result-display) | `"BeamStressesDiagram"` | 1 |
| 14 | [Beam Stresses (Equivalent) (Result Display)](#beam-stresses-equivalent-result-display) | `"BeamStresses(Equivalent)"` | 1 |
| 15 | [Beam Stresses Diagram (Equivalent) (Result Display)](#beam-stresses-diagram-equivalent-result-display) | `"BeamStressesDiagram(Equivalent)"` | 1 |
| 16 | [Beam Stresses (PSC) (Result Display)](#beam-stresses-psc-result-display) | `"BeamStresses(PSC)"` | 1 |
| 17 | [Plane-Stress/Plate Stresses (Result Display)](#plane-stress-plate-stresses-result-display) | `"Plane-Stress/PlateStresses"` | 3 |
| 18 | [Plane Strain Stresses (Result Display)](#plane-strain-stresses-result-display) | `"PlaneStrainStresses"` | 3 |
| 19 | [Axisymmetric Stresses (Result Display)](#axisymmetric-stresses-result-display) | `"AxisymmetricStresses"` | 3 |
| 20 | [Solid Stresses (Result Display)](#solid-stresses-result-display) | `"SolidStresses"` | 3 |
| 21 | [Reactions (Moving Tracer Display)](#reactions-moving-tracer-display) | `"MVLTRC_Reactions"` | 1 |
| 22 | [Displacements (Moving Tracer Display)](#displacements-moving-tracer-display) | `"MVLTRC_Displacements"` | 1 |
| 23 | [Truss Forces (Moving Tracer Display)](#truss-forces-moving-tracer-display) | `"MVLTRC_TrussForces"` | 1 |
| 24 | [Beam Forces/Moments (Moving Tracer Display)](#beam-forces-moments-moving-tracer-display) | `"MVLTRC_BeamForces/Moments"` | 1 |
| 25 | [Plate Forces/Moments (Moving Tracer Display)](#plate-forces-moments-moving-tracer-display) | `"MVLTRC_PlateForces/Moments"` | 1 |
| 26 | [Beam Stresses (Moving Tracer Display)](#beam-stresses-moving-tracer-display) | `"MVLTRC_BeamStresses"` | 1 |
| 27 | [Vibration Mode Shapes (Mode Shapes Display)](#vibration-mode-shapes-mode-shapes-display) | `"VibrationModeShapes"` | 1 |
| 28 | [Buckling Mode Shapes (Mode Shapes Display)](#buckling-mode-shapes-mode-shapes-display) | `"Buckling Mode Shapes"` | 1 |
| 29 | [Stress (Heat of Hydration Display)](#stress-heat-of-hydration-display) | `"HY_STRESS"` | 2 |
| 30 | [Temperature (Heat of Hydration Display)](#temperature-heat-of-hydration-display) | `"HY_TEMPERATURE"` | 1 |
| 31 | [Displacements (Heat of Hydration Display)](#displacements-heat-of-hydration-display) | `"HY_DISPLACEMENTS"` | 1 |
| 32 | [Allowable Tensile Stress (Heat of Hydration Display)](#allowable-tensile-stress-heat-of-hydration-display) | `"HY_ALLOWABLETENSILESTRESS"` | 1 |
| 33 | [Crack Ratio (Heat of Hydration Display)](#crack-ratio-heat-of-hydration-display) | `"HY_CRACKRATIO"` | 1 |

<!-- om-fields:35996812786841 -->
**OM 原文補充字段 — Type of Display ([35996812786841](https://support.midasuser.com/hc/en-us/articles/35996812786841))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Contour Line Color | `"CONTOUR_LINE_COLOR"` | Object | - | Optional |
| (5) | Element Edge Color | `"ELEMENT_EDGE_COLOR"` | Object | - | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_INCLUDE_IMPFACT_FACTOR`

<!-- /om-fields -->

<!-- om-fields:35997661413785 -->
**OM 原文補充字段 — Truss Forces - Result Display ([35997661413785](https://support.midasuser.com/hc/en-us/articles/35997661413785))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_IJ_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:35997711810969 -->
**OM 原文補充字段 — Beam Forces/Moments - Result Display ([35997711810969](https://support.midasuser.com/hc/en-us/articles/35997711810969))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36001119330969 -->
**OM 原文補充字段 — Beam Stresses - Result Display ([36001119330969](https://support.midasuser.com/hc/en-us/articles/36001119330969))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36001679829785 -->
**OM 原文補充字段 — Beam Stresses Diagram - Result Display ([36001679829785](https://support.midasuser.com/hc/en-us/articles/36001679829785))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002326176665 -->
**OM 原文補充字段 — Beam Stresses (Equivalent) - Result Display ([36002326176665](https://support.midasuser.com/hc/en-us/articles/36002326176665))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002496760217 -->
**OM 原文補充字段 — Beam Stresses Diagram (Equivalent) - Result Display ([36002496760217](https://support.midasuser.com/hc/en-us/articles/36002496760217))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002716977817 -->
**OM 原文補充字段 — Beam Stresses (PSC) - Result Display ([36002716977817](https://support.midasuser.com/hc/en-us/articles/36002716977817))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36006059687449 -->
**OM 原文補充字段 — Stress - Heat of Hydration Display ([36006059687449](https://support.midasuser.com/hc/en-us/articles/36006059687449))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| ii. | Avg.Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Object | - | **Required** |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

<!-- om-fields:36006173505433 -->
**OM 原文補充字段 — Temperature - Heat of Hydration Display ([36006173505433](https://support.midasuser.com/hc/en-us/articles/36006173505433))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

<!-- om-fields:36006239859225 -->
**OM 原文補充字段 — Displacements - Heat of Hydration Display ([36006239859225](https://support.midasuser.com/hc/en-us/articles/36006239859225))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 1. Reaction Forces/Moments (Result Display)（反力/反力矩（結果顯示））<a id="reaction-forces-moments-result-display"></a>

> **Source**: [Reaction Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997222326937)
>
> **`CURRENT_MODE`**: `"ReactionForces/Moments"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Reaction Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "FX", "FY", "FZ", "FXYZ" · "MX", "MY", "MZ", "MXYZ" · "Mb" | `"COMP"` | String | "FX" | Optional |
| (2) | └ 節點局部軸（若已定義）· 局部座標系: true · 整體座標系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 箭頭比例係數 | `"ARROW_SCALE_FACTOR"` | Number | 1 | Optional |

### Request JSON

**Reaction Forces/Moments**

```json
{
  "Argument": {
    "CURRENT_MODE": "ReactionForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "ST", "MINMAX": "max", "NAME": "DL", "STEP_INDEX": 1},
    "COMPONENTS": {"COMP": "Fxyz", "OPT_LOCAL_CHECK": true},
    "TYPE_OF_DISPLAY": {"VALUES": {"OPT_CHECK": true}, "LEGEND": {"OPT_CHECK": true}, "ARROW_SCALE_FACTOR": 1.0}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'ReactionForces/Moments',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'MINMAX': 'max', 'NAME': 'DL', 'STEP_INDEX': 1},
        'COMPONENTS': {'COMP': 'Fxyz', 'OPT_LOCAL_CHECK': True},
        'TYPE_OF_DISPLAY': {
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'ARROW_SCALE_FACTOR': 1.0
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 2. Soil Pressure (Result Display)（地基反力（結果顯示））<a id="soil-pressure-result-display"></a>

> **Source**: [Soil Pressure - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997247818393)
>
> **`CURRENT_MODE`**: `"SoilPressure"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Soil Pressure" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "PX", "PY", "PZ" | `"COMP"` | String | "PX" | Optional |
| (2) | └ 節點局部軸（若已定義）· 局部座標系: true · 整體座標系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |

### Request JSON

**Soil Pressure**

```json
{
  "Argument": {
    "CURRENT_MODE": "SoilPressure",
    "LOAD_CASE_COMB": {"TYPE": "ST", "MINMAX": "max", "NAME": "DL", "STEP_INDEX": 1},
    "COMPONENTS": {"COMP": "Pz", "OPT_LOCAL_CHECK": true},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true}
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'SoilPressure',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'MINMAX': 'max', 'NAME': 'DL', 'STEP_INDEX': 1},
        'COMPONENTS': {'COMP': 'Pz', 'OPT_LOCAL_CHECK': True},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'MIRRORED': {'OPT_CHECK': True},
            'DEFORM': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True}
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 3. Deformed Shape (Result Display)（變形形狀（結果顯示））<a id="deformed-shape-result-display"></a>

> **Source**: [Deformed Shape - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997589496089)
>
> **`CURRENT_MODE`**: `"DeformedShape"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Deformed Shape" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 時程函數類型 · 位移: "Displacement" · 速度: "Velocity" · 加速度: "Acceleration" · 絕對加速度: "Absolute Acceleration" | `"TH_OPTION"` | String | "Displacement" | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "DX", "DY", "DZ" · "DXY", "DYZ", "DXZ" · "DXYZ" | `"COMP"` | String | "DX" | Optional |
| (2) | └ 節點局部軸（若已定義）· 局部座標系: true · 整體座標系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (2) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (6) | └ 目前步位移 | `"OPT_CUR_STEP_DISPLACEMENT"` | Boolean | false | Optional |
| (7) | └ 階段/步實際位移 | `"OPT_STAGE_STEP_REAL_DISPLACEMENT"` | Boolean | false | Optional |
| (8) | └ 包含預拱度位移 | `"OPT_INCLUDING_CAMBER_DISPLACEMENT"` | Boolean | false | Optional |

### Request JSON

**Deformed Shape**

```json
{
  "Argument": {
    "CURRENT_MODE": "DeformedShape",
    "LOAD_CASE_COMB": {"TYPE": "st", "MINMAX": "max", "NAME": "DL", "STEP_INDEX": 1, "TH_OPTION": "Displacement"},
    "COMPONENTS": {"COMP": "Dz", "OPT_LOCAL_CHECK": true},
    "TYPE_OF_DISPLAY": {
      "DEFORM": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "OPT_CUR_STEP_DISPLACEMENT": true,
      "OPT_STAGE_STEP_REAL_DISPLACEMENT": true,
      "OPT_INCLUDING_CAMBER_DISPLACEMENT": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'DeformedShape',
        'LOAD_CASE_COMB': {
            'TYPE': 'st',
            'MINMAX': 'max',
            'NAME': 'DL',
            'STEP_INDEX': 1,
            'TH_OPTION': 'Displacement'
        },
        'COMPONENTS': {'COMP': 'Dz', 'OPT_LOCAL_CHECK': True},
        'TYPE_OF_DISPLAY': {
            'DEFORM': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'MIRRORED': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'OPT_CUR_STEP_DISPLACEMENT': True,
            'OPT_STAGE_STEP_REAL_DISPLACEMENT': True,
            'OPT_INCLUDING_CAMBER_DISPLACEMENT': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 4. Displacement Contour (Result Display)（位移等值線（結果顯示））<a id="displacement-contour-result-display"></a>

> **Source**: [Displacement Contour - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997611572505)
>
> **`CURRENT_MODE`**: `"DisplacementContour"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Displacement Contour" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 時程函數類型 · 位移: "Displacement" · 速度: "Velocity" · 加速度: "Acceleration" · 絕對加速度: "Absolute Acceleration" | `"TH_OPTION"` | String | "Displacement" | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "DX", "DY", "DZ" · "RX", "RY", "RZ", "RW" · "DXY", "DYZ", "DXZ", "DXYZ" | `"COMP"` | String | "DX" | Optional |
| (2) | └ 節點局部軸（若已定義）· 局部座標系: true · 整體座標系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 剖切圖形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |
| (8) | └ 目前步位移（尚未提供的功能） | `"OPT_CUR_STEP_DISPLACEMENT"` | Boolean | false | Optional |
| (9) | └ 階段/步實際位移（尚未提供的功能） | `"OPT_STAGE_STEP_REAL_DISPLACEMENT"` | Boolean | false | Optional |
| (10) | └ 包含預拱度位移（尚未提供的功能） | `"OPT_INCLUDING_CAMBER_DISPLACEMENT"` | Boolean | false | Optional |

### Request JSON

**Displacement Contour**

```json
{
  "Argument": {
    "CURRENT_MODE": "DisplacementContour",
    "LOAD_CASE_COMB": {"TYPE": "String", "MINMAX": "String", "NAME": "String", "STEP_INDEX": 1, "TH_OPTION": "Integer"},
    "COMPONENTS": {"COMP": "String", "OPT_LOCAL_CHECK": true},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "CUTTING_DIAGRAM": {"OPT_CHECK": true},
      "OPT_CUR_STEP_DISPLACEMENT": true,
      "OPT_STAGE_STEP_REAL_DISPLACEMENT": true,
      "OPT_INCLUDING_CAMBER_DISPLACEMENT": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'DisplacementContour',
        'LOAD_CASE_COMB': {
            'TYPE': 'String',
            'MINMAX': 'String',
            'NAME': 'String',
            'STEP_INDEX': 1,
            'TH_OPTION': 'Integer'
        },
        'COMPONENTS': {'COMP': 'String', 'OPT_LOCAL_CHECK': True},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'DEFORM': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'MIRRORED': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'CUTTING_DIAGRAM': {'OPT_CHECK': True},
            'OPT_CUR_STEP_DISPLACEMENT': True,
            'OPT_STAGE_STEP_REAL_DISPLACEMENT': True,
            'OPT_INCLUDING_CAMBER_DISPLACEMENT': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 5. Truss Forces (Result Display)（桁架內力（結果顯示））<a id="truss-forces-result-display"></a>

> **Source**: [Truss Forces - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997661413785)
>
> **`CURRENT_MODE`**: `"TrussForces"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Truss Forces" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · 絕對值最大: "All" · 拉力: "Tens." · 壓力: "Comp." | `"COMP"` | String | "All" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 目前步力 | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| 5 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 可用選項 · 內側: "I" · 外側: "J" · 絕對值最大: "Max" · 兩者: "All" | `"OPT_I_J_MAX_ALL"` | String | "I" | Optional |

### Request JSON

**Truss Forces**

```json
{
  "Argument": {
    "CURRENT_MODE": "TrussForces",
    "LOAD_CASE_COMB": {"TYPE": "st", "MINMAX": "max", "NAME": "dl", "STEP_INDEX": 1},
    "COMPONENTS": {"COMP": "All"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "OPT_CUR_STEP_FORCE": false
    },
    "OUTPUT_SECT_LOCATION": {"OPT_I_J_MAX_ALL": "i"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'TrussForces',
        'LOAD_CASE_COMB': {'TYPE': 'st', 'MINMAX': 'max', 'NAME': 'dl', 'STEP_INDEX': 1},
        'COMPONENTS': {'COMP': 'All'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'DEFORM': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'MIRRORED': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'OPT_CUR_STEP_FORCE': False
        },
        'OUTPUT_SECT_LOCATION': {'OPT_I_J_MAX_ALL': 'i'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 6. Beam Forces/Moments (Result Display)（梁內力/彎矩（結果顯示））<a id="beam-forces-moments-result-display"></a>

> **Source**: [Beam Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997711810969)
>
> **`CURRENT_MODE`**: `"BeamForces/Moments"`
>
> ⚠️ 官方範例中的 `"OPE_J"` 判斷為表·JSON Schema 中 `"OPT_J"`（Output End Location）的筆誤，已在範例中更正為 `"OPT_J"`。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工階段聯合斷面中定義的部分名稱 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名稱 · "Fx", "Fy", "Fz" · "Mx, "My", "Mz" · "Mb", "Mt, "Mw" | `"COMP"` | String | "Fx" | Optional |
| (3) | └ 顯示桁架內力 | `"OPT_SHOW_TRUSS_FORCES"` | Boolean | false | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 目前步力 | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| (8) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |
| 5 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 按構件 | `"OPT_BY_MEMBER"` | Boolean | false | Optional |
| (2) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (3) | └ 輸出中心/中間位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (4) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (2) | └ [按單元值輸出] 輸出斷面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Forces/Moments**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "st", "MINMAX": "max", "NAME": "dl", "STEP_INDEX": 1},
    "COMPONENTS": {"PART": "total", "COMP": "Fx", "OPT_SHOW_TRUSS_FORCES": true},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": false},
      "MIRRORED": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "OPT_CUR_STEP_FORCE": false,
      "YIELD_POINT": {"OPT_CHECK": true}
    },
    "OUTPUT_SECT_LOCATION": {"OPT_I": true, "OPT_CENTER_MID": true, "OPT_J": true, "OPT_BY_MEMBER": true}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamForces/Moments',
        'LOAD_CASE_COMB': {'TYPE': 'st', 'MINMAX': 'max', 'NAME': 'dl', 'STEP_INDEX': 1},
        'COMPONENTS': {'PART': 'total', 'COMP': 'Fx', 'OPT_SHOW_TRUSS_FORCES': True},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'DEFORM': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': False},
            'MIRRORED': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'OPT_CUR_STEP_FORCE': False,
            'YIELD_POINT': {'OPT_CHECK': True}
        },
        'OUTPUT_SECT_LOCATION': {'OPT_I': True, 'OPT_CENTER_MID': True, 'OPT_J': True, 'OPT_BY_MEMBER': True}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 7. Beam Diagrams (Result Display)（梁圖形（結果顯示））<a id="beam-diagrams-result-display"></a>

> **Source**: [Beam Diagrams - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997754209817)
>
> **`CURRENT_MODE`**: `"BeamDiagrams"`
>
> ⚠️ 官方範例中的 `"OPE_J"` 判斷為表·JSON Schema 中 `"OPT_J"`（Output End Location）的筆誤，已在範例中更正為 `"OPT_J"`。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Diagrams" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 顯示包絡絕對最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工階段聯合斷面中定義的部分名稱 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名稱 · "Fx", "Mx" · "Fy", "Fz", "Fyz" · "My, "Mz", "Myz" · "Mb", "Mt, "Mw" | `"COMP"` | String | "Fx" | Optional |
| (3) | └ 顯示桁架內力 | `"OPT_SHOW_TRUSS_FORCES"` | Boolean | false | Optional |
| (4) | └ 僅桁架內力 | `"OPT_ONLY_TRUSS_FORCES"` | Boolean | false | Optional |
| 4 | 顯示選項 | `"DISPLAY_OPTIONS"` | Object | - | **Required** |
| (1) | └ 圖形精度 · "Exact" · "5 Points" | `"FIDELITY"` | String | "5 Points" | Optional |
| (2) | └ 圖形填充 · 不填充: "No" · 線填充: "Line" · 實體填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (3) | └ 圖形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 目前步力 | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| (8) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |
| 6 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 按構件 | `"OPT_BY_MEMBER"` | Boolean | false | Optional |
| (2) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (3) | └ 輸出中心/中間位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (4) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (2) | └ [按單元值輸出] 輸出斷面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Diagrams**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamDiagrams",
    "LOAD_CASE_COMB": {"TYPE": "st", "MINMAX": "max", "NAME": "dl", "STEP_INDEX": 1, "OPT_MAXMIN_DIAGRAM": true},
    "COMPONENTS": {"PART": "total", "COMP": "Fx", "OPT_SHOW_TRUSS_FORCES": true, "OPT_ONLY_TRUSS_FORCES": true},
    "DISPLAY_OPTIONS": {"FIDELITY": "Exact", "FILL": "Solid", "SCALE": 1.0},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": false},
      "MIRRORED": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "OPT_CUR_STEP_FORCE": false
    },
    "OUTPUT_SECT_LOCATION": {
      "OPT_I": true,
      "OPT_CENTER_MID": true,
      "OPT_J": true,
      "OPT_MAX_MINMAX_ALL": "absmax",
      "OPT_BY_MEMBER": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamDiagrams',
        'LOAD_CASE_COMB': {
            'TYPE': 'st',
            'MINMAX': 'max',
            'NAME': 'dl',
            'STEP_INDEX': 1,
            'OPT_MAXMIN_DIAGRAM': True
        },
        'COMPONENTS': {
            'PART': 'total',
            'COMP': 'Fx',
            'OPT_SHOW_TRUSS_FORCES': True,
            'OPT_ONLY_TRUSS_FORCES': True
        },
        'DISPLAY_OPTIONS': {'FIDELITY': 'Exact', 'FILL': 'Solid', 'SCALE': 1.0},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'DEFORM': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': False},
            'MIRRORED': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'OPT_CUR_STEP_FORCE': False
        },
        'OUTPUT_SECT_LOCATION': {
            'OPT_I': True,
            'OPT_CENTER_MID': True,
            'OPT_J': True,
            'OPT_MAX_MINMAX_ALL': 'absmax',
            'OPT_BY_MEMBER': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 8. Plate Forces/Moments (Result Display)（板內力/彎矩（結果顯示））<a id="plate-forces-moments-result-display"></a>

> **Source**: [Plate Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997813329177)
>
> **`CURRENT_MODE`**: `"PlateForces/Moments"`
>
> ⚠️ Wood Armer Moment 選項的位置 Key 在表·Schema 中為 `"TYPE"`，範例中為 `"POSITION"`。範例保留原文。
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`COMPONENTS.WOOD_ARMER_MOMENT_OPTION.POSITION`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Plate Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板內力選項 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 座標系選項 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 座標系 · 使用者座標系: "UCS" · 局部座標系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 使用者座標系名稱 · 當 "TYPE" 為 UCS 時 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 顯示 UCS 軸 · 當 "TYPE" 為 UCS 時 / 顯示 UCS 軸: true / 隱藏 UCS 軸: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 結果類型選項 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均計算方法 · 單元內力: "Element" · 節點平均內力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 僅限啟用單元的節點平均 · 當 "TYPE" 為 Avg.Nodal 時 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · Local/UCS / "Fxx", "Fyy", "Fxy" / "Fmax", "Fmin", "FMax" / "Mxx, "Myy", "Mxy" / "Mmax", "Mmin, "MMax" / "Vxx", "Vyy", "VMax" / "Wood Armer Moment" / "Fvector", "Mvector" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Wood Armer Moment 選項 | `"WOOD_ARMER_MOMENT_OPTION"` | Object | - | Optional |
| i. | 　　└ 位置 · "TOP", "Bottom", "Both" | `"TYPE"` | String | "TOP" | Optional |
| ii. | 　　└ 方向 · "Dir1", "Dir2" | `"DIRECTION"` | String | "Dir1" | Optional |
| iii. | 　　└ 應用物件 · 啟用: true · 未啟用: false | `"OPT_APPLY_UPON_OK"` | String | true | Optional |
| (3) | └ 矢量選項 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量顯示主內力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量顯示主內力的負值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量圖比例係數 長度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量圖比例係數 粗細 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 顯示選項詳細 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 剖切圖形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |

### Request JSON

**Plate Options (Local)**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlateForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "ST", "MINMAX": "Max", "NAME": "DEADLOAD", "STEP_INDEX": 1},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element"}},
    "COMPONENTS": {"COMP": "MMax"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "CUTTING_DIAGRAM": {"OPT_CHECK": true}
    }
  }
}
```

**Plate Options (Local - Wood Armer Moment )**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlateForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "ST", "MINMAX": "Max", "NAME": "DEADLOAD", "STEP_INDEX": 1},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element"}},
    "COMPONENTS": {"COMP": "WoodArmerMoment", "WOOD_ARMER_MOMENT_OPTION": {"POSITION": "Top", "DIRECTION": "Dir.1"}},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "CUTTING_DIAGRAM": {"OPT_CHECK": true}
    }
  }
}
```

**Plate Options (Local - Vector)**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlateForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "ST", "MINMAX": "Max", "NAME": "DEADLOAD", "STEP_INDEX": 1},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element", "OPT_ACTIVE_ONLY": true}},
    "COMPONENTS": {
      "COMP": "Mvector",
      "VECTOR_OPTION": {"OPT_POSITIVE": true, "OPT_NEGATIVE": true, "SCALE_FACTOR_LENGTH": 1.0, "SCALE_FACTOR_THICKNESS": 1}
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "CUTTING_DIAGRAM": {"OPT_CHECK": true}
    }
  }
}
```

**Plate Options (UCS)**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlateForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "ST", "MINMAX": "Max", "NAME": "DEADLOAD", "STEP_INDEX": 1},
    "OPTIONS": {
      "LOCAL_UCS": {"TYPE": "UCS", "UCS_NAME": "CurrentUCS", "OPT_PRINT_UCS_AXIS": true},
      "AVERAGE_NODAL": {"TYPE": "Avg.Nodal", "OPT_ACTIVE_ONLY": true}
    },
    "COMPONENTS": {"COMP": "MMax"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "DEFORM": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "MIRRORED": {"OPT_CHECK": true},
      "CUTTING_DIAGRAM": {"OPT_CHECK": true}
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'PlateForces/Moments',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'MINMAX': 'Max', 'NAME': 'DEADLOAD', 'STEP_INDEX': 1},
        'OPTIONS': {'LOCAL_UCS': {'TYPE': 'Local'}, 'AVERAGE_NODAL': {'TYPE': 'Element'}},
        'COMPONENTS': {'COMP': 'MMax'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'DEFORM': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'MIRRORED': {'OPT_CHECK': True},
            'CUTTING_DIAGRAM': {'OPT_CHECK': True}
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 9. Plate Cutting Line Diagram (Result Display)（板剖切線圖形（結果顯示））<a id="plate-cutting-line-diagram-result-display"></a>

> **Source**: [Plate Cutting Line Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36000934415257)
>
> **`CURRENT_MODE`**: `"PlateCuttingLineDiagram"`
>
> ⚠️ 表中為 `"NORMAL_TO_PLATE"`，範例中為 `"NORMAL_TO_PLANE"`（說明為 "Normal: true / In Plane: false"）。範例保留原文。
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`OPTIONS.PLATE_DIAGRAM.NORMAL_TO_PLANE`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Plate Cutting Line Diagram" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 剖切線 ¹⁾ | `"CUTTING_NAME"` | Array [String] | - | **Required** |
| 4 | 選項 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 板內力選項 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均計算方法 · 單元內力: "Element" · 節點平均內力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 僅限啟用單元的節點平均 · 當 "TYPE" 為 Avg.Nodal 時 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| (2) | └ 結果類型選項 | `"PLATE_DIAGRAM"` | Object | - | Optional |
| i. | 　　└ 選項 · 法向: true · 面內: false | `"NORMAL_TO_PLATE"` | Boolean | - | **Required** |
| ii. | 　　└ 比例係數 | `"SCALE_FACTOR"` | Number | 1 | Optional |
| iii. | 　　└ 反向 | `"REVERSE"` | Boolean | false | Optional |
| iv. | 　　└ 數值輸出 | `"VALUE_OUTPUT"` | Boolean | false | Optional |
| v. | 　　└ 僅顯示最大最小值 | `"MINMAX_ONLY"` | Boolean | false | Optional |
| 5 | 選擇剖切線 | `"CUTTING_NAME"` | Array [String] | - | **Required** |
| 6 | 分量 | `"COMPONENTS"` | Object | - | **Required** |
| (1) | └ 分量名稱 · "Fxx", "Fyy", "Fxy" · "Mxx", "Myy", "Mxy" · "Vxx", "Vyy" | `"COMP"` | String | "Fxx" | Optional |

### Request JSON

**Average Nodal, Mxx Options**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlateCuttingLineDiagram",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad"},
    "OPTIONS": {
      "AVERAGE_NODAL": {"TYPE": "Avg.Nodal", "OPT_ACTIVE_ONLY": true},
      "PLATE_DIAGRAM": {
        "NORMAL_TO_PLANE": true,
        "SCALE_FACTOR": 1.1,
        "REVERSE": false,
        "VALUE_OUTPUT": true,
        "MINMAX_ONLY": true
      }
    },
    "CUTTING_NAME": ["CUT1"],
    "COMPONENTS": {"COMP": "Mxx"}
  }
}
```

**Element, Fxx Options**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlateCuttingLineDiagram",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad"},
    "OPTIONS": {
      "AVERAGE_NODAL": {"TYPE": "Element"},
      "PLATE_DIAGRAM": {
        "NORMAL_TO_PLANE": true,
        "SCALE_FACTOR": 1.1,
        "REVERSE": false,
        "VALUE_OUTPUT": true,
        "MINMAX_ONLY": true
      }
    },
    "CUTTING_NAME": ["CUT1"],
    "COMPONENTS": {"COMP": "Fxx"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'PlateCuttingLineDiagram',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'DeadLoad'},
        'OPTIONS': {
            'AVERAGE_NODAL': {'TYPE': 'Avg.Nodal', 'OPT_ACTIVE_ONLY': True},
            'PLATE_DIAGRAM': {
                'NORMAL_TO_PLANE': True,
                'SCALE_FACTOR': 1.1,
                'REVERSE': False,
                'VALUE_OUTPUT': True,
                'MINMAX_ONLY': True
            }
        },
        'CUTTING_NAME': ['CUT1'],
        'COMPONENTS': {'COMP': 'Mxx'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 10. Resultant Force Diagram (Result Display)（合力圖形（結果顯示））<a id="resultant-force-diagram-result-display"></a>

> **Source**: [Resultant Force Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/50694881913241)
>
> **`CURRENT_MODE`**: `"Resultant Force Diagram"`
>
> ⚠️ Specifications 表將 `CURRENT_MODE` 寫為 `"Beam Diagrams"`，但範例為 `"Resultant Force Diagram"`。以範例為准。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Diagrams" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · ST, CS, RS, TH, MV, SM, CB | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · Max, Min, All | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · Fx, Fy, Fz, Mx, My, Mz | `"COMP"` | String | "Fx" | Optional |
| 4 | 選項 | `"OPTIONS"` | Object | - | **Required** |
| (1) | └ 比例係數 | `"SCALE_FACTOR"` | Number | 1 | Optional |
| (2) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (3) | └ 反向 | `"OPT_REVERSE"` | Boolean | false | Optional |
| (4) | └ 頂部對齊 | `"OPT_TOP_ALIGNMENT"` | Boolean | false | Optional |
| 5 | 輸出斷面位置 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 可用選項 · I, J, All | `"OPT_I_J_ALL"` | String | "I" | Optional |

### Request JSON

**Resultant Force Diagram**

```json
{
  "Argument": {
    "CURRENT_MODE": "Resultant Force Diagram",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DC2"},
    "COMPONENTS": {"COMP": "Fx"},
    "OPTIONS": {"SCALE_FACTOR": 1.1, "VALUES": {"OPT_CHECK": true}, "OPT_REVERSE": true, "OPT_TOP_ALIGNMENT": true},
    "OUTPUT_SECT_LOCATION": {"OPT_I_J_ALL": "I"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'Resultant Force Diagram',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'DC2'},
        'COMPONENTS': {'COMP': 'Fx'},
        'OPTIONS': {
            'SCALE_FACTOR': 1.1,
            'VALUES': {'OPT_CHECK': True},
            'OPT_REVERSE': True,
            'OPT_TOP_ALIGNMENT': True
        },
        'OUTPUT_SECT_LOCATION': {'OPT_I_J_ALL': 'I'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 11. Truss Stresses (Result Display)（桁架應力（結果顯示））<a id="truss-stresses-result-display"></a>

> **Source**: [Truss Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001099992985)
>
> **`CURRENT_MODE`**: `"TrussStresses"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Truss Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · 絕對值最大: "All" · 拉應力: "Tens." · 壓應力: "Comp." | `"COMP"` | String | "All" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |
| 5 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 可用選項 · 內側: "I" · 外側: "J" · 絕對值最大: "Max" · 兩者: "All" | `"OPT_I_J_MAX_ALL"` | String | "I" | Optional |

### Request JSON

**Truss Stresses**

```json
{
  "Argument": {
    "CURRENT_MODE": "TrussStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "SelfWeight"},
    "COMPONENTS": {"COMP": "All", "STEP_INDEX": 10},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_I_J_MAX_ALL": "All"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'TrussStresses',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'SelfWeight'},
        'COMPONENTS': {'COMP': 'All', 'STEP_INDEX': 10},
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}, 'VALUES': {'OPT_CHECK': True}},
        'OUTPUT_SECT_LOCATION': {'OPT_I_J_MAX_ALL': 'All'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 12. Beam Stresses (Result Display)（梁應力（結果顯示））<a id="beam-stresses-result-display"></a>

> **Source**: [Beam Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001119330969)
>
> **`CURRENT_MODE`**: `"BeamStresses"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工階段聯合斷面中定義的部分名稱 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名稱 · "Sax", "Ssy", "Ssz" · "Sby","Sbz", "Combined" · "7th DOF" | `"COMP"` | String | "Sax" | Optional |
| (3) | └ 當 "COMP" 為 7th DOF 時 · "Sax(Warping)" · "Ssy(Mt)" · "Ssy(Mw)" · "Ssz(Mw)" · "Combined(Ssy)" · "Combined(Ssz)" | `"COMP_7TH_DOF"` | String | "Sax(Warping)" | Optional |
| (4) | └ 當 "COMP" 為 7th DOF 或 Combined 時 · "Maximum" · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| 5 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 輸出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按單元值輸出] 輸出斷面位置 · "Max" · "All" | `"OPT_MAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Stresses**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "SelfWeight", "STEP_INDEX": 10},
    "COMPONENTS": {"PART": "Total", "COMP": "7thDOF", "COMP_7TH_DOF": "Combined(Ssy)", "COMP_SUB": "Maximum"},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_MAX_ALL": "Max"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamStresses',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'SelfWeight', 'STEP_INDEX': 10},
        'COMPONENTS': {
            'PART': 'Total',
            'COMP': '7thDOF',
            'COMP_7TH_DOF': 'Combined(Ssy)',
            'COMP_SUB': 'Maximum'
        },
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}, 'VALUES': {'OPT_CHECK': True}},
        'OUTPUT_SECT_LOCATION': {'OPT_MAX_ALL': 'Max'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 13. Beam Stresses Diagram (Result Display)（梁應力圖形（結果顯示））<a id="beam-stresses-diagram-result-display"></a>

> **Source**: [Beam Stresses Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001679829785)
>
> **`CURRENT_MODE`**: `"BeamStressesDiagram"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Stresses Diagram" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 顯示包絡絕對最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工階段聯合斷面中定義的部分名稱 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名稱 · "Sax", "Ssy", "Ssz" · "Sby","Sbz", "Combined" · "7th DOF" | `"COMP"` | String | "Sax" | Optional |
| (3) | └ 當 "COMP" 為 7th DOF 時 · "Sax(Warping)" · "Ssy(Mt)" · "Ssy(Mw)" · "Ssz(Mw)" · "Combined(Ssy)" · "Combined(Ssz)" | `"COMP_7TH_DOF"` | String | "Sax(Warping)" | Optional |
| (4) | └ 當 "COMP" 為 7th DOF 或 Combined 時 · "Maximum" · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 顯示選項 | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ 圖形填充 · 不填充: "No" · 線填充: "Line" · 實體填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ 圖形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| 6 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 輸出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按單元值輸出] 輸出斷面位置 · "Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Stresses Diagram**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamStressesDiagram",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "SelfWeight", "STEP_INDEX": 10},
    "COMPONENTS": {"PART": "Total", "COMP": "7thDOF", "COMP_7TH_DOF": "Combined(Ssy)", "COMP_SUB": "Maximum"},
    "DISPLAY_OPTIONS": {"SCALE": 1.0, "FILL": "Solid"},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_MAX_MINMAX_ALL": "all"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamStressesDiagram',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'SelfWeight', 'STEP_INDEX': 10},
        'COMPONENTS': {
            'PART': 'Total',
            'COMP': '7thDOF',
            'COMP_7TH_DOF': 'Combined(Ssy)',
            'COMP_SUB': 'Maximum'
        },
        'DISPLAY_OPTIONS': {'SCALE': 1.0, 'FILL': 'Solid'},
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}, 'VALUES': {'OPT_CHECK': True}},
        'OUTPUT_SECT_LOCATION': {'OPT_MAX_MINMAX_ALL': 'all'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 14. Beam Stresses (Equivalent) (Result Display)（梁等效應力（結果顯示））<a id="beam-stresses-equivalent-result-display"></a>

> **Source**: [Beam Stresses (Equivalent) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002326176665)
>
> **`CURRENT_MODE`**: `"BeamStresses(Equivalent)"`
>
> ⚠️ 斷面輸出位置 Key 在表中為 `"OPT_MAX_MINMAX_ALL"`，範例中為 `"OPT_MAX_ALL"`。範例保留原文。
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`OUTPUT_SECT_LOCATION.OPT_MAX_ALL`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Stresses(Equivalent)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "Normal", · "Tau_xy" · "Tau_xz" · "Von-Mises" · "Max-Shear" · "Princ.(max)" · "Princ.(min)" | `"COMP"` | String | "Normal" | Optional |
| (2) | └ 應力顯示位置 · "Maximum" · "1(-y, +z)" · "2(+y, +z)" · "3(+y, -z)" · "4(-y, -z)" · "5(N.A. -y)" · "6(N.A. +y)" · "7(N.A. -z)" · "8(N.A. +z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| 5 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 輸出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按單元值輸出] 輸出斷面位置 · "Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Stresses(Equivalent)**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamStresses(Equivalent)",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "SelfWeight", "STEP_INDEX": 10},
    "COMPONENTS": {"COMP": "Max-Shear", "COMP_SUB": "Maximum"},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_MAX_ALL": "all"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamStresses(Equivalent)',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'SelfWeight', 'STEP_INDEX': 10},
        'COMPONENTS': {'COMP': 'Max-Shear', 'COMP_SUB': 'Maximum'},
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}, 'VALUES': {'OPT_CHECK': True}},
        'OUTPUT_SECT_LOCATION': {'OPT_MAX_ALL': 'all'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 15. Beam Stresses Diagram (Equivalent) (Result Display)（梁等效應力圖形（結果顯示））<a id="beam-stresses-diagram-equivalent-result-display"></a>

> **Source**: [Beam Stresses Diagram (Equivalent) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002496760217)
>
> **`CURRENT_MODE`**: `"BeamStressesDiagram(Equivalent)"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Stresses Diagram (Equivalent)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 顯示包絡絕對最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "Normal" · "Tau_xy" · "Tau_xz" · "Von-Mises" · "Max-Shear" · "Princ.(max)" · "Princ.(min)" | `"COMP"` | String | "Normal" | Optional |
| (2) | └ 應力顯示位置。 · "Maximum" · "1(-y, +z)" · "2(+y, +z)" · "3(+y, -z)" · "4(-y, -z)" · "5(N.A. -y)" · "6(N.A. +y)" · "7(N.A. -z)" · "8(N.A. +z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 顯示選項 | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ 圖形填充 · 不填充: "No" · 線填充: "Line" · 實體填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ 圖形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| 6 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 輸出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按單元值輸出] 輸出斷面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Stresses Diagram (Equivalent)**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamStressesDiagram(Equivalent)",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "SelfWeight", "STEP_INDEX": 10},
    "COMPONENTS": {"COMP": "Max-Shear", "COMP_SUB": "Maximum"},
    "DISPLAY_OPTIONS": {"SCALE": 1.0, "FILL": "Solid"},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_MAX_MINMAX_ALL": "all"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamStressesDiagram(Equivalent)',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'SelfWeight', 'STEP_INDEX': 10},
        'COMPONENTS': {'COMP': 'Max-Shear', 'COMP_SUB': 'Maximum'},
        'DISPLAY_OPTIONS': {'SCALE': 1.0, 'FILL': 'Solid'},
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}, 'VALUES': {'OPT_CHECK': True}},
        'OUTPUT_SECT_LOCATION': {'OPT_MAX_MINMAX_ALL': 'all'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 16. Beam Stresses (PSC) (Result Display)（梁應力（PSC）（結果顯示））<a id="beam-stresses-psc-result-display"></a>

> **Source**: [Beam Stresses (PSC) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002716977817)
>
> **`CURRENT_MODE`**: `"BeamStresses(PSC)"`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Beam Stresses (PSC)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 顯示包絡絕對最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "Sig-xx(Axial)" · "Sig-xx(Moment-y)" · "Sig-xx(Moment-z)" · "Sig-xx(Bar)" · "Sig-xx(Summation)" · "Sig-zz" · "Sig-xz(Shear)" · "Sig-xz(torsion)" · "Sig-xz(bar)" · "Sig-Is(shear)" · "Sig-Is(shear+torsion)" | `"COMP"` | String | "Sig-xx(Axial)" | Optional |
| (2) | └ 應力顯示位置 · "Position 1" 至 "Position 16" · "Max", "Min" · "Max/Min", "Abs Max" | `"COMP_SUB"` | String | "Position 1" | Optional |
| 4 | 顯示選項 | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ 圖形填充 · 不填充: "No" · 線填充: "Line" · 實體填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ 圖形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| 6 | 輸出斷面位置 · 當 "VALUES" 為 True 時 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按單元位置輸出] 輸出起點位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 輸出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 輸出終點位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按單元值輸出] 輸出斷面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

### Request JSON

**Beam Stresses (PSC)**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamStresses(PSC)",
    "LOAD_CASE_COMB": {"TYPE": "SM", "MINMAX": "Max", "NAME": "Settlement"},
    "COMPONENTS": {"COMP_SUB": "Position1", "COMP": "Sig-xx(Axial)"},
    "DISPLAY_OPTIONS": {"SCALE": 1.0, "FILL": "Solid"},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_MAX_MINMAX_ALL": "all"}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'BeamStresses(PSC)',
        'LOAD_CASE_COMB': {'TYPE': 'SM', 'MINMAX': 'Max', 'NAME': 'Settlement'},
        'COMPONENTS': {'COMP_SUB': 'Position1', 'COMP': 'Sig-xx(Axial)'},
        'DISPLAY_OPTIONS': {'SCALE': 1.0, 'FILL': 'Solid'},
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}, 'VALUES': {'OPT_CHECK': True}},
        'OUTPUT_SECT_LOCATION': {'OPT_MAX_MINMAX_ALL': 'all'}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 17. Plane-Stress/Plate Stresses (Result Display)（平面應力/板應力（結果顯示））<a id="plane-stress-plate-stresses-result-display"></a>

> **Source**: [Plane-Stress/Plate Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002978639641)
>
> **`CURRENT_MODE`**: `"Plane-Stress/PlateStresses"`
>
> ⚠️ 本文的首個範例 "Stress Options (Local)" 的 `CURRENT_MODE` 為 `"BeamStresses(PSC)"`，似乎混入了 Beam Stresses (PSC) 的範例。Plane-Stress/Plate 請求請使用其餘範例。
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.VALUES.DECIMAL_PT`、`TYPE_OF_DISPLAY.VALUES.VALUE_EXP`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Plane-Stress/Plate Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板內力選項 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 座標系選項 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 座標系 · 使用者座標系: "UCS" · 局部座標系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 使用者座標系名稱 · 當 "TYPE" 為 UCS 時 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 顯示 UCS 軸 · 當 "TYPE" 為 UCS 時 / 顯示 UCS 軸: true / 隱藏 UCS 軸: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 結果類型選項 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均計算方法 · 單元內力: "Element" · 節點平均內力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 僅限啟用單元的節點平均 · 當 "TYPE" 為 Avg.Nodal 時 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-max" / "Sig-min" / "Sig-eff" / "Max-Shear" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量選項 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量顯示主內力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量顯示主內力的負值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量圖比例係數 長度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量圖比例係數 粗細 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 顯示選項詳細 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ 剖切圖形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |

### Request JSON

**Stress Options (Local)（原文錯誤：其他結果模式的範例）**

```json
{
  "Argument": {
    "CURRENT_MODE": "BeamStresses(PSC)",
    "LOAD_CASE_COMB": {"TYPE": "SM", "MINMAX": "Max", "NAME": "Settlement"},
    "COMPONENTS": {"COMP_SUB": "Position1", "COMP": "Sig-xx(Axial)"},
    "DISPLAY_OPTIONS": {"SCALE": 1.0, "FILL": "Solid"},
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}, "VALUES": {"OPT_CHECK": true}},
    "OUTPUT_SECT_LOCATION": {"OPT_MAX_MINMAX_ALL": "all"}
  }
}
```

**Stress Options (Local - Vector)**

```json
{
  "Argument": {
    "CURRENT_MODE": "Plane-Stress/PlateStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element"}, "SURFACE": "Top"},
    "COMPONENTS": {
      "COMP": "Vector",
      "VECTOR_OPTION": {"OPT_POSITIVE": true, "OPT_NEGATIVE": true, "SCALE_FACTOR_LENGTH": 1.0, "SCALE_FACTOR_THICKNESS": 2}
    },
    "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": true}}
  }
}
```

**Stress Options (UCS)**

```json
{
  "Argument": {
    "CURRENT_MODE": "Plane-Stress/PlateStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {
      "LOCAL_UCS": {"TYPE": "UCS", "UCS_NAME": "CurrentUCS"},
      "AVERAGE_NODAL": {"TYPE": "Element"},
      "SURFACE": "Top"
    },
    "COMPONENTS": {"COMP": "Sig-eff"},
    "TYPE_OF_DISPLAY": {"VALUES": {"OPT_CHECK": true, "DECIMAL_PT": 5, "VALUE_EXP": true}}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'Plane-Stress/PlateStresses',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'DeadLoad', 'STEP_INDEX': 10},
        'OPTIONS': {'LOCAL_UCS': {'TYPE': 'Local'}, 'AVERAGE_NODAL': {'TYPE': 'Element'}, 'SURFACE': 'Top'},
        'COMPONENTS': {
            'COMP': 'Vector',
            'VECTOR_OPTION': {
                'OPT_POSITIVE': True,
                'OPT_NEGATIVE': True,
                'SCALE_FACTOR_LENGTH': 1.0,
                'SCALE_FACTOR_THICKNESS': 2
            }
        },
        'TYPE_OF_DISPLAY': {'CONTOUR': {'OPT_CHECK': True}}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 18. Plane Strain Stresses (Result Display)（平面應變應力（結果顯示））<a id="plane-strain-stresses-result-display"></a>

> **Source**: [Plane Strain Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36003113196441)
>
> **`CURRENT_MODE`**: `"PlaneStrainStresses"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`、`TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`、`TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`、`TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Plane Strain Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板內力選項 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 座標系選項 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 座標系 · 使用者座標系: "UCS" · 局部座標系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 使用者座標系名稱 <strong>· </strong>當 "TYPE" 為 UCS 時 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 顯示 UCS 軸 <strong>· </strong>當 "TYPE" 為 UCS 時 / 顯示 UCS 軸：true / 隱藏 UCS 軸：false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 結果類型選項 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均計算方法 · 單元內力: "Element" · 節點平均內力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 僅限啟用單元的節點平均 · 當 "TYPE" 為 Avg.Nodal 時 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量選項 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量顯示主內力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量顯示主內力的負值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量圖比例係數 長度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量圖比例係數 粗細 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 顯示選項詳細 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ 剖切圖形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |

### Request JSON

**Stress Options (Local)**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlaneStrainStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 1},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Avg.Nodal"}, "SURFACE": "Top"},
    "COMPONENTS": {"COMP": "Sig-xx"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 6,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**Stress Options (Local - Vector)**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlaneStrainStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element"}},
    "COMPONENTS": {
      "COMP": "Vector",
      "VECTOR_OPTION": {"OPT_POSITIVE": true, "OPT_NEGATIVE": true, "SCALE_FACTOR_LENGTH": 1.0, "SCALE_FACTOR_THICKNESS": 2}
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**Stress Options (UCS)**

```json
{
  "Argument": {
    "CURRENT_MODE": "PlaneStrainStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "UCS", "UCS_NAME": "CurrentUCS"}, "AVERAGE_NODAL": {"TYPE": "Avg.Nodal"}},
    "COMPONENTS": {"COMP": "Sig-eff"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'PlaneStrainStresses',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'DeadLoad', 'STEP_INDEX': 1},
        'OPTIONS': {
            'LOCAL_UCS': {'TYPE': 'Local'},
            'AVERAGE_NODAL': {'TYPE': 'Avg.Nodal'},
            'SURFACE': 'Top'
        },
        'COMPONENTS': {'COMP': 'Sig-xx'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {
                'OPT_CHECK': True,
                'NUM_OF_COLOR': 6,
                'COLOR_TYPE': 'rgb',
                'GRADIENT_FILL': False,
                'CONTOUR_FILL': False
            }
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 19. Axisymmetric Stresses (Result Display)（軸對稱應力（結果顯示））<a id="axisymmetric-stresses-result-display"></a>

> **Source**: [Axisymmetric Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36003190685209)
>
> **`CURRENT_MODE`**: `"AxisymmetricStresses"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`、`TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`、`TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`、`TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Axisymmetric Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板內力選項 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 座標系選項 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 座標系 · 使用者座標系: "UCS" · 局部座標系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 使用者座標系名稱 <strong>· </strong>當 "TYPE" 為 UCS 時 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 顯示 UCS 軸 <strong>· </strong>當 "TYPE" 為 UCS 時 / 顯示 UCS 軸：true / 隱藏 UCS 軸：false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 結果類型選項 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均計算方法 · 單元內力: "Element" · 節點平均內力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 僅限啟用單元的節點平均 · 當 "TYPE" 為 Avg.Nodal 時 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量選項 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量顯示主內力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量顯示主內力的負值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量圖比例係數 長度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量圖比例係數 粗細 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 顯示選項詳細 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |

### Request JSON

**Stress Options (Local)**

```json
{
  "Argument": {
    "CURRENT_MODE": "AxisymmetricStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 1},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Avg.Nodal"}, "SURFACE": "Top"},
    "COMPONENTS": {"COMP": "Sig-xx"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 6,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**Stress Options (Local - Vector)**

```json
{
  "Argument": {
    "CURRENT_MODE": "AxisymmetricStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element"}},
    "COMPONENTS": {
      "COMP": "Vector",
      "VECTOR_OPTION": {"OPT_POSITIVE": true, "OPT_NEGATIVE": true, "SCALE_FACTOR_LENGTH": 1.0, "SCALE_FACTOR_THICKNESS": 2}
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**Stress Options (UCS)**

```json
{
  "Argument": {
    "CURRENT_MODE": "AxisymmetricStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "UCS", "UCS_NAME": "CurrentUCS"}, "AVERAGE_NODAL": {"TYPE": "Avg.Nodal"}},
    "COMPONENTS": {"COMP": "Sig-eff"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'AxisymmetricStresses',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'DeadLoad', 'STEP_INDEX': 1},
        'OPTIONS': {
            'LOCAL_UCS': {'TYPE': 'Local'},
            'AVERAGE_NODAL': {'TYPE': 'Avg.Nodal'},
            'SURFACE': 'Top'
        },
        'COMPONENTS': {'COMP': 'Sig-xx'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {
                'OPT_CHECK': True,
                'NUM_OF_COLOR': 6,
                'COLOR_TYPE': 'rgb',
                'GRADIENT_FILL': False,
                'CONTOUR_FILL': False
            }
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 20. Solid Stresses (Result Display)（實體應力（結果顯示））<a id="solid-stresses-result-display"></a>

> **Source**: [Solid Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36004183629209)
>
> **`CURRENT_MODE`**: `"SolidStresses"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`、`TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`、`TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`、`TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Solid Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 靜力載重: "ST" · 施工階段: "CS" · 反應譜: "RS" · 時程: "TH" · 移動載重: "MV" · 沉陷: "SM" · 載重組合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 載重狀況步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板內力選項 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 座標系選項 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 座標系 · 使用者座標系："UCS" · 局部座標系："Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 使用者座標系名稱 <strong>· </strong>當 "TYPE" 為 UCS 時 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 顯示 UCS 軸 <strong>· </strong>當 "TYPE" 為 UCS 時 / 顯示 UCS 軸：true / 隱藏 UCS 軸：false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 結果類型選項 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均計算方法 · 單元內力: "Element" · 節點平均內力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 僅限啟用單元的節點平均 · 當 "TYPE" 為 Avg.Nodal 時 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量選項 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量顯示主內力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量顯示主內力的負值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量圖比例係數 長度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量圖比例係數 粗細 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 變形詳細 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 對稱模型鏡像詳細 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 顯示選項詳細 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 降伏點 | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ 剖切面詳細對話方塊 | `"CUTTING_PLANE"` | Object | - | Optional |

### Request JSON

**Stress Options (Local)**

```json
{
  "Argument": {
    "CURRENT_MODE": "SolidStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 1},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Avg.Nodal"}, "SURFACE": "Top"},
    "COMPONENTS": {"COMP": "Sig-xx"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 6,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**Stress Options (Local - Vector)**

```json
{
  "Argument": {
    "CURRENT_MODE": "SolidStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "Local"}, "AVERAGE_NODAL": {"TYPE": "Element"}},
    "COMPONENTS": {
      "COMP": "Vector",
      "VECTOR_OPTION": {"OPT_POSITIVE": true, "OPT_NEGATIVE": true, "SCALE_FACTOR_LENGTH": 1.0, "SCALE_FACTOR_THICKNESS": 2}
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**Stress Options (UCS)**

```json
{
  "Argument": {
    "CURRENT_MODE": "SolidStresses",
    "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DeadLoad", "STEP_INDEX": 10},
    "OPTIONS": {"LOCAL_UCS": {"TYPE": "UCS", "UCS_NAME": "CurrentUCS"}, "AVERAGE_NODAL": {"TYPE": "Avg.Nodal"}},
    "COMPONENTS": {"COMP": "Sig-eff"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'SolidStresses',
        'LOAD_CASE_COMB': {'TYPE': 'ST', 'NAME': 'DeadLoad', 'STEP_INDEX': 1},
        'OPTIONS': {
            'LOCAL_UCS': {'TYPE': 'Local'},
            'AVERAGE_NODAL': {'TYPE': 'Avg.Nodal'},
            'SURFACE': 'Top'
        },
        'COMPONENTS': {'COMP': 'Sig-xx'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {
                'OPT_CHECK': True,
                'NUM_OF_COLOR': 6,
                'COLOR_TYPE': 'rgb',
                'GRADIENT_FILL': False,
                'CONTOUR_FILL': False
            }
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 21. Reactions (Moving Tracer Display)（反力（移動載重追蹤器顯示））<a id="reactions-moving-tracer-display"></a>

> **Source**: [Reactions - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004234384665)
>
> **`CURRENT_MODE`**: `"MVLTRC_Reactions"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "MVLTRC_Reactions" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 移動載重："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 選擇支承節點號 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "FX", "FY", "FZ" · "MX", "MY", "MZ" · "Mb" | `"COMP"` | String | "FX" | Optional |
| (2) | └ 節點局部軸 · 局部座標系：true · 整體座標系：false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的載重（移動載重追蹤器詳細） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含衝擊係數 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

### Request JSON

**Moving Tracer Reactions**

```json
{
  "Argument": {
    "CURRENT_MODE": "MVLTRC_Reactions",
    "LOAD_CASE_COMB": {"TYPE": "MV", "MINMAX": "Max", "NAME": "DB", "KEY_NODE_ELEM": 1},
    "COMPONENTS": {"COMP": "Fz", "OPT_LOCAL_CHECK": true},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "APPLIED_LOADS": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 1.0,
        "OPT_LOAD_VALUES": false,
        "VALUE_TYPE": "Exponential",
        "VALUE_DECIMAL_PT": 1
      },
      "OPT_INCLUDE_IMPACT_FACTOR": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'MVLTRC_Reactions',
        'LOAD_CASE_COMB': {'TYPE': 'MV', 'MINMAX': 'Max', 'NAME': 'DB', 'KEY_NODE_ELEM': 1},
        'COMPONENTS': {'COMP': 'Fz', 'OPT_LOCAL_CHECK': True},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'APPLIED_LOADS': {
                'OPT_CHECK': True,
                'SCALE_FACTOR': 1.0,
                'OPT_LOAD_VALUES': False,
                'VALUE_TYPE': 'Exponential',
                'VALUE_DECIMAL_PT': 1
            },
            'OPT_INCLUDE_IMPACT_FACTOR': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 22. Displacements (Moving Tracer Display)（位移（移動載重追蹤器顯示））<a id="displacements-moving-tracer-display"></a>

> **Source**: [Displacements - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004334029593)
>
> **`CURRENT_MODE`**: `"MVLTRC_Displacements"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "MVLTRC_Displacements" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 移動載重："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 選擇支承節點號 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "DX", "DY", "DZ" · "RX", "RY", "RZ" · "RW" | `"COMP"` | String | "DX" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的載重（移動載重追蹤器詳細） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含衝擊係數 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

### Request JSON

**Moving Tracer Displacements**

```json
{
  "Argument": {
    "CURRENT_MODE": "MVLTRC_Displacements",
    "LOAD_CASE_COMB": {"TYPE": "MV", "MINMAX": "Max", "NAME": "DB", "KEY_NODE_ELEM": 1},
    "COMPONENTS": {"COMP": "Dz"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "APPLIED_LOADS": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 1.0,
        "OPT_LOAD_VALUES": false,
        "VALUE_TYPE": "Exponential",
        "VALUE_DECIMAL_PT": 1
      },
      "OPT_INCLUDE_IMPACT_FACTOR": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'MVLTRC_Displacements',
        'LOAD_CASE_COMB': {'TYPE': 'MV', 'MINMAX': 'Max', 'NAME': 'DB', 'KEY_NODE_ELEM': 1},
        'COMPONENTS': {'COMP': 'Dz'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'APPLIED_LOADS': {
                'OPT_CHECK': True,
                'SCALE_FACTOR': 1.0,
                'OPT_LOAD_VALUES': False,
                'VALUE_TYPE': 'Exponential',
                'VALUE_DECIMAL_PT': 1
            },
            'OPT_INCLUDE_IMPACT_FACTOR': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 23. Truss Forces (Moving Tracer Display)（桁架內力（移動載重追蹤器顯示））<a id="truss-forces-moving-tracer-display"></a>

> **Source**: [Truss Forces - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004378825497)
>
> **`CURRENT_MODE`**: `"MVLTRC_TrussForces"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "MVLTRC_Truss Forces" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 移動載重："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 選擇支承節點號 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的載重（移動載重追蹤器詳細） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含衝擊係數 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

### Request JSON

**Moving Tracer Truss Forces**

```json
{
  "Argument": {
    "CURRENT_MODE": "MVLTRC_TrussForces",
    "LOAD_CASE_COMB": {"TYPE": "MV", "MINMAX": "Max", "NAME": "DB", "KEY_NODE_ELEM": 1},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "APPLIED_LOADS": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 1.0,
        "OPT_LOAD_VALUES": false,
        "VALUE_TYPE": "Exponential",
        "VALUE_DECIMAL_PT": 1
      },
      "OPT_INCLUDE_IMPACT_FACTOR": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'MVLTRC_TrussForces',
        'LOAD_CASE_COMB': {'TYPE': 'MV', 'MINMAX': 'Max', 'NAME': 'DB', 'KEY_NODE_ELEM': 1},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'APPLIED_LOADS': {
                'OPT_CHECK': True,
                'SCALE_FACTOR': 1.0,
                'OPT_LOAD_VALUES': False,
                'VALUE_TYPE': 'Exponential',
                'VALUE_DECIMAL_PT': 1
            },
            'OPT_INCLUDE_IMPACT_FACTOR': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 24. Beam Forces/Moments (Moving Tracer Display)（梁內力/彎矩（移動載重追蹤器顯示））<a id="beam-forces-moments-moving-tracer-display"></a>

> **Source**: [Beam Forces/Moments - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004453575193)
>
> **`CURRENT_MODE`**: `"MVLTRC_BeamForces/Moments"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "MVLTRC_Beam Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 移動載重："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 選擇支承節點號 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "FX", "FY", "FZ" · "MX", "MY", "MZ" · "Mb", "Mt", "Mw" | `"COMP"` | String | "FX" | Optional |
| (2) | └ 位置 · "i" · "1/4" · "1/2" · "3/4" · "j" | `"PART"` | String | "i" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的載重（移動載重追蹤器詳細） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含衝擊係數 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

### Request JSON

**Moving Tracer Beam Forces/Moments**

```json
{
  "Argument": {
    "CURRENT_MODE": "MVLTRC_BeamForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "MV", "MINMAX": "Max", "NAME": "DB", "KEY_NODE_ELEM": 1},
    "COMPONENTS": {"PART": "1/4", "COMP": "My"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "APPLIED_LOADS": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 1.0,
        "OPT_LOAD_VALUES": false,
        "VALUE_TYPE": "Exponential",
        "VALUE_DECIMAL_PT": 1
      },
      "OPT_INCLUDE_IMPACT_FACTOR": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'MVLTRC_BeamForces/Moments',
        'LOAD_CASE_COMB': {'TYPE': 'MV', 'MINMAX': 'Max', 'NAME': 'DB', 'KEY_NODE_ELEM': 1},
        'COMPONENTS': {'PART': '1/4', 'COMP': 'My'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'APPLIED_LOADS': {
                'OPT_CHECK': True,
                'SCALE_FACTOR': 1.0,
                'OPT_LOAD_VALUES': False,
                'VALUE_TYPE': 'Exponential',
                'VALUE_DECIMAL_PT': 1
            },
            'OPT_INCLUDE_IMPACT_FACTOR': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 25. Plate Forces/Moments (Moving Tracer Display)（板內力/彎矩（移動載重追蹤器顯示））<a id="plate-forces-moments-moving-tracer-display"></a>

> **Source**: [Plate Forces/Moments - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004497508505)
>
> **`CURRENT_MODE`**: `"MVLTRC_PlateForces/Moments"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "MVLTRC_Plate Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 移動載重："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 選擇支承節點號 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "Fxx", "Fyy", "Fxy" · "Mxx", "Myy", "Mxy" · "Vxx", "Vyy" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 位置 · "cent." · "i" · "j" · "k" · "l" | `"PART"` | String | "i" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的載重（移動載重追蹤器詳細） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含衝擊係數 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

### Request JSON

**Moving Tracer Plate Forces/Moments**

```json
{
  "Argument": {
    "CURRENT_MODE": "MVLTRC_PlateForces/Moments",
    "LOAD_CASE_COMB": {"TYPE": "MV", "MINMAX": "Max", "NAME": "DB", "KEY_NODE_ELEM": 1},
    "COMPONENTS": {"PART": "cent.", "COMP": "Mxx"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "APPLIED_LOADS": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 1.0,
        "OPT_LOAD_VALUES": false,
        "VALUE_TYPE": "Exponential",
        "VALUE_DECIMAL_PT": 1
      },
      "OPT_INCLUDE_IMPACT_FACTOR": true
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'MVLTRC_PlateForces/Moments',
        'LOAD_CASE_COMB': {'TYPE': 'MV', 'MINMAX': 'Max', 'NAME': 'DB', 'KEY_NODE_ELEM': 1},
        'COMPONENTS': {'PART': 'cent.', 'COMP': 'Mxx'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'APPLIED_LOADS': {
                'OPT_CHECK': True,
                'SCALE_FACTOR': 1.0,
                'OPT_LOAD_VALUES': False,
                'VALUE_TYPE': 'Exponential',
                'VALUE_DECIMAL_PT': 1
            },
            'OPT_INCLUDE_IMPACT_FACTOR': True
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 26. Beam Stresses (Moving Tracer Display)（梁應力（移動載重追蹤器顯示））<a id="beam-stresses-moving-tracer-display"></a>

> **Source**: [Beam Stresses - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36005757391385)
>
> **`CURRENT_MODE`**: `"MVLTRC_BeamStresses"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "MVLTRC_Beam Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 載重狀況 · 移動載重："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 載重類型 · 包絡最大: "Max" · 包絡最小: "Min" · 包絡絕對值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 載重名稱 | `"NAME"` | String | - | **Required** |
| (4) | └ 選擇支承節點號 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| (5) | └ 比例係數 | `"SCALE_FACTOR"` | Number | 1 | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP"` | String | "1 (-y, +z)" | Optional |
| (2) | └ 位置 · "i" · "1/4" · "1/2" · "3/4" · "j" | `"PART"` | String | "i" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的載重（移動載重追蹤器詳細） | `"APPLIED_LOADS"` | Object | - | Optional |

### Request JSON

**Moving Tracer Beam Stresses**

```json
{
  "Argument": {
    "CURRENT_MODE": "MVLTRC_BeamStresses",
    "LOAD_CASE_COMB": {"TYPE": "MV", "MINMAX": "Max", "NAME": "MVL", "KEY_NODE_ELEM": 1, "SCALE_FACTOR": 1.0},
    "COMPONENTS": {"PART": "1/4", "COMP": "1(-y,+z)"},
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {"OPT_CHECK": true},
      "APPLIED_LOADS": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 1.0,
        "OPT_LOAD_VALUES": false,
        "VALUE_TYPE": "Exponential",
        "VALUE_DECIMAL_PT": 1
      }
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'MVLTRC_BeamStresses',
        'LOAD_CASE_COMB': {'TYPE': 'MV', 'MINMAX': 'Max', 'NAME': 'MVL', 'KEY_NODE_ELEM': 1, 'SCALE_FACTOR': 1.0},
        'COMPONENTS': {'PART': '1/4', 'COMP': '1(-y,+z)'},
        'TYPE_OF_DISPLAY': {
            'CONTOUR': {'OPT_CHECK': True},
            'APPLIED_LOADS': {
                'OPT_CHECK': True,
                'SCALE_FACTOR': 1.0,
                'OPT_LOAD_VALUES': False,
                'VALUE_TYPE': 'Exponential',
                'VALUE_DECIMAL_PT': 1
            }
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 27. Vibration Mode Shapes (Mode Shapes Display)（振動振型（振型顯示））<a id="vibration-mode-shapes-mode-shapes-display"></a>

> **Source**: [Vibration Mode Shapes - Mode Shapes Display ↗](https://support.midasuser.com/hc/en-us/articles/36005864558617)
>
> **`CURRENT_MODE`**: `"VibrationModeShapes"`
>
> ⚠️ 範例中有但 Specifications 表中沒有的 Key：`TYPE_OF_DISPLAY.VALUES.DECIMAL_PT`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Vibration Mode Shapes" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 振型號 | `"NAME"` | String | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "Md-X", "Md-Y", "Md-Z" · "Md-XY", "Md-YZ", "Md-XZ" · "Md-XYZ" | `"COMP"` | String | "Md-XYZ" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 振型形狀 | `"MODE_SHAPE"` | Object |  | Optional |
| (2) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |

### Request JSON

**Vibration Mode Shapes**

```json
{
  "Argument": {
    "CURRENT_MODE": "VibrationModeShapes",
    "LOAD_CASE_COMB": {"NAME": "Mode6"},
    "COMPONENTS": {"COMP": "Md-XZ"},
    "TYPE_OF_DISPLAY": {"VALUES": {"OPT_CHECK": true, "DECIMAL_PT": 5}}
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'VibrationModeShapes',
        'LOAD_CASE_COMB': {'NAME': 'Mode6'},
        'COMPONENTS': {'COMP': 'Md-XZ'},
        'TYPE_OF_DISPLAY': {'VALUES': {'OPT_CHECK': True, 'DECIMAL_PT': 5}}
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 28. Buckling Mode Shapes (Mode Shapes Display)（挫屈振型（振型顯示））<a id="buckling-mode-shapes-mode-shapes-display"></a>

> **Source**: [Buckling Mode Shapes - Mode Shapes Display ↗](https://support.midasuser.com/hc/en-us/articles/36005908557465)
>
> **`CURRENT_MODE`**: `"Buckling Mode Shapes"`
>
> ⚠️ 官方範例中的 `"COUNTOUR"` 判斷為 `"CONTOUR"` 的筆誤，已在範例中更正。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 結果圖形模式 · "Buckling Mode Shapes" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 載重狀況及組合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 振型號 | `"NAME"` | String | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名稱 · "Md-X", "Md-Y", "Md-Z" · "Md-XY", "Md-YZ", "Md-XZ" · "Md-XYZ" | `"COMP"` | String | "Fxx" | Optional |
| 4 | 顯示類型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 振型形狀 | `"MODE_SHAPE"` | Boolean | false | Optional |
| (2) | └ 顯示未變形形狀 | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ 數值輸出詳細 | `"VALUES"` | Object | - | Optional |
| (4) | └ 圖例詳細 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 等值線詳細 | `"CONTOUR"` | Object | - | Optional |

### Request JSON

**Buckling Mode Shapes**

```json
{
  "Argument": {
    "CURRENT_MODE": "Buckling Mode Shapes",
    "LOAD_CASE_COMB": {"NAME": "Mode 2"},
    "COMPONENTS": {"COMP": "Md-XYZ"},
    "TYPE_OF_DISPLAY": {
      "MODE_SHAPE": {"OPT_CHECK": true},
      "UNDEFORMED": {"OPT_CHECK": true},
      "VALUES": {"OPT_CHECK": true},
      "LEGEND": {"OPT_CHECK": true},
      "CONTOUR": {"OPT_CHECK": true}
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'CURRENT_MODE': 'Buckling Mode Shapes',
        'LOAD_CASE_COMB': {'NAME': 'Mode 2'},
        'COMPONENTS': {'COMP': 'Md-XYZ'},
        'TYPE_OF_DISPLAY': {
            'MODE_SHAPE': {'OPT_CHECK': True},
            'UNDEFORMED': {'OPT_CHECK': True},
            'VALUES': {'OPT_CHECK': True},
            'LEGEND': {'OPT_CHECK': True},
            'CONTOUR': {'OPT_CHECK': True}
        }
    }
}

resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(resp.status_code, resp.json())
```

---

## 水化熱結果模式通用事項（第 29~33 節）<a id="hydration-result-common"></a>

水化熱（Heat of Hydration）分析結果不是以表格形式，而是以**模型窗口中的圖形（等值線等）** 顯示。第 29~33 節的水化熱結果模式與其他結果模式一樣通過 `view/RESULTGRAPHIC` 端點請求，請求結構直接沿用 **第 301 章的 RESULTGRAPHIC 結構**。水化熱結果**表格**（`post/TABLE`）見 [第 405 章 E 組](.././405_POST_TH_HY_Pushover.md#group-e)。

### Input URI

```
{base url}/view/RESULTGRAPHIC
```

### Active Methods

`POST`

### 通用 Request 結構

| No. | 說明 | Key | 值類型 | 備註 |
|-----|------|-----|-----------|------|
| 1 | 結果圖形模式（各端點的值，參見各節） | `"CURRENT_MODE"` | String | **Required** |
| 2 | 載重狀況/組合 | `"LOAD_CASE_COMB"` | Object | — |
| 2-1 | └ 水化熱步驟索引 | `LOAD_CASE_COMB.STEP_INDEX` | Integer | 水化熱分析步驟 |
| 3 | 選項（部分模式） | `"OPTIONS"` | Object | 用于 Stress 模式 |
| 3-1 | └ 座標系（`"UCS"` / `"Local"`） | `OPTIONS.LOCAL_UCS.TYPE` | String | — |
| 3-2 | └ 應力計算方法（`"Element"` / `"Avg.Nodal"`） | `OPTIONS.AVERAGE_NODAL.TYPE` | String | — |
| 4 | 分量（部分模式） | `"COMPONENTS"` | Object | Stress·Displacements 模式 |
| 4-1 | └ 分量名稱 | `COMPONENTS.COMP` | String | 各模式的 enum |
| 5 | 矢量選項（`COMP` 為 `"Vector"` 時） | `"VECTOR_OPTION"` | Object | — |
| 5-1 | └ 矢量圖比例 | `VECTOR_OPTION.SCALE_FACTOR_LENGTH` | Number | — |
| 6 | 顯示類型（等值線/變形/圖例等，參見第 301 章） | `"TYPE_OF_DISPLAY"` | Object | — |

> **參考：** `TYPE_OF_DISPLAY` 的詳細下級鍵（`CONTOUR`·`VALUES`·`LEGEND`·`DEFORM`·`MIRRORED`·`CUTTING_PLANE`·`ISO_SURFACE` 等）請參閱 **第 301 章 `/view/RESULTGRAPHIC`** 手冊。以下範例使用等值線（`CONTOUR`）預設設置。

### 通用 Response 結構

RESULTGRAPHIC 是更新圖形顯示的命令，因此回應不是結果資料，而是更新消息（與第 301 章相同）。

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

---

## 29. Stress (Heat of Hydration Display)（應力（水化熱顯示））<a id="stress-heat-of-hydration-display"></a>

> **功能：** 在指定步驟以等值線/矢量顯示水化熱分析的**應力（Stress）**結果。

- `CURRENT_MODE`: `"HY_STRESS"`
- `COMPONENTS.COMP` enum：`"Sig-XX"`、`"Sig-YY"`、`"Sig-ZZ"`、`"Sig-XY"`、`"Sig-YZ"`、`"Sig-XZ"`、`"Sig-P1"`、`"Sig-P2"`、`"Sig-P3"`、`"Tresca"`、`"Sig-EFF"`、`"Sig-Pmax"`、`"Sig-xx"`、`"Sig-yy"`、`"Sig-zz"`、`"Sig-xy"`、`"Sig-yz"`、`"Sig-xz"`、`"Vector"`

### Request / Response JSON

**POST Request Body — 應力等值線（Sig-XX）**

```json
{
  "Argument": {
    "CURRENT_MODE": "HY_STRESS",
    "LOAD_CASE_COMB": { "STEP_INDEX": 1 },
    "OPTIONS": {
      "LOCAL_UCS": { "TYPE": "UCS" },
      "AVERAGE_NODAL": { "TYPE": "Element" }
    },
    "COMPONENTS": { "COMP": "Sig-XX" },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**POST Request Body — 應力矢量（Vector）**

```json
{
  "Argument": {
    "CURRENT_MODE": "HY_STRESS",
    "LOAD_CASE_COMB": { "STEP_INDEX": 3 },
    "OPTIONS": {
      "LOCAL_UCS": { "TYPE": "Local" },
      "AVERAGE_NODAL": { "TYPE": "Element" }
    },
    "COMPONENTS": {
      "COMP": "Vector",
      "VECTOR_OPTION": { "SCALE_FACTOR_LENGTH": 1.0 }
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 수화열 스텝 1의 Sig-XX 응력을 컨투어로 표시 ───────────────────
payload = {
    "Argument": {
        "CURRENT_MODE": "HY_STRESS",
        "LOAD_CASE_COMB": {"STEP_INDEX": 1},     # 수화열 해석 스텝 번호
        "OPTIONS": {
            "LOCAL_UCS": {"TYPE": "UCS"},
            "AVERAGE_NODAL": {"TYPE": "Element"},
        },
        "COMPONENTS": {"COMP": "Sig-XX"},
        "TYPE_OF_DISPLAY": {
            "CONTOUR": {"OPT_CHECK": True, "NUM_OF_COLOR": 12, "COLOR_TYPE": "rgb"}
        },
    }
}
res = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(res.json())   # {"RESULTGRAPHIC": "Result graphic display updated."}
```

---

## 30. Temperature (Heat of Hydration Display)（溫度（水化熱顯示））<a id="temperature-heat-of-hydration-display"></a>

> **功能：** 在指定步驟以等值線顯示水化熱分析的**溫度（Temperature）**分佈。

- `CURRENT_MODE`: `"HY_TEMPERATURE"`
- 不指定分量（`COMPONENTS`），只指定步驟（`STEP_INDEX`）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "CURRENT_MODE": "HY_TEMPERATURE",
    "LOAD_CASE_COMB": { "STEP_INDEX": 1 },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 수화열 스텝별 온도 분포를 순차적으로 표시 ────────────────────
for step in range(1, 6):
    payload = {
        "Argument": {
            "CURRENT_MODE": "HY_TEMPERATURE",
            "LOAD_CASE_COMB": {"STEP_INDEX": step},
            "TYPE_OF_DISPLAY": {
                "CONTOUR": {"OPT_CHECK": True, "NUM_OF_COLOR": 12, "COLOR_TYPE": "rgb"}
            },
        }
    }
    res = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
    print(f"step {step}:", res.json())
```

---

## 31. Displacements (Heat of Hydration Display)（位移（水化熱顯示））<a id="displacements-heat-of-hydration-display"></a>

> **功能：** 在指定步驟按分量顯示水化熱分析的**位移（Displacements）** 。

- `CURRENT_MODE`: `"HY_DISPLACEMENTS"`
- `COMPONENTS.COMP` enum：`"DX"`、`"DY"`、`"DZ"`、`"RX"`、`"RY"`、`"RZ"`、`"DXY"`、`"DYZ"`、`"DXZ"`、`"DXYZ"`

### Request / Response JSON

**POST Request Body — DX**

```json
{
  "Argument": {
    "CURRENT_MODE": "HY_DISPLACEMENTS",
    "LOAD_CASE_COMB": { "STEP_INDEX": 1 },
    "COMPONENTS": { "COMP": "DX" },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 수화열 변위 합(DXYZ)을 컨투어로 표시 ─────────────────────────
payload = {
    "Argument": {
        "CURRENT_MODE": "HY_DISPLACEMENTS",
        "LOAD_CASE_COMB": {"STEP_INDEX": 1},
        "COMPONENTS": {"COMP": "DXYZ"},          # 합변위
        "TYPE_OF_DISPLAY": {
            "CONTOUR": {"OPT_CHECK": True, "NUM_OF_COLOR": 12, "COLOR_TYPE": "rgb"}
        },
    }
}
res = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(res.json())
```

---

## 32. Allowable Tensile Stress (Heat of Hydration Display)（容許拉應力（水化熱顯示））<a id="allowable-tensile-stress-heat-of-hydration-display"></a>

> **功能：** 在指定步驟以等值線顯示水化熱分析的**容許拉應力（Allowable Tensile Stress）** 。

- `CURRENT_MODE`: `"HY_ALLOWABLETENSILESTRESS"`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "CURRENT_MODE": "HY_ALLOWABLETENSILESTRESS",
    "LOAD_CASE_COMB": { "STEP_INDEX": 1 },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 수화열 허용 인장응력 컨투어 표시 ─────────────────────────────
payload = {
    "Argument": {
        "CURRENT_MODE": "HY_ALLOWABLETENSILESTRESS",
        "LOAD_CASE_COMB": {"STEP_INDEX": 1},
        "TYPE_OF_DISPLAY": {
            "CONTOUR": {"OPT_CHECK": True, "NUM_OF_COLOR": 12, "COLOR_TYPE": "rgb"}
        },
    }
}
res = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(res.json())
```

<!-- om-fields:36006326138521 -->
**OM 原文補充字段 — Allowable Tensile Stress - Heat of Hydration Display ([36006326138521](https://support.midasuser.com/hc/en-us/articles/36006326138521))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 33. Crack Ratio (Heat of Hydration Display)（開裂指數（水化熱顯示））<a id="crack-ratio-heat-of-hydration-display"></a>

> **功能：** 在指定步驟以等值線顯示水化熱分析的**開裂指數（Crack Ratio）** 。用于評估溫度應力引起的開裂風險。

- `CURRENT_MODE`: `"HY_CRACKRATIO"`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "CURRENT_MODE": "HY_CRACKRATIO",
    "LOAD_CASE_COMB": { "STEP_INDEX": 1 },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 12,
        "COLOR_TYPE": "rgb",
        "GRADIENT_FILL": false,
        "CONTOUR_FILL": false
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 최종 스텝의 균열지수를 컨투어로 표시 ─────────────────────────
payload = {
    "Argument": {
        "CURRENT_MODE": "HY_CRACKRATIO",
        "LOAD_CASE_COMB": {"STEP_INDEX": 10},
        "TYPE_OF_DISPLAY": {
            "CONTOUR": {"OPT_CHECK": True, "NUM_OF_COLOR": 12, "COLOR_TYPE": "rgb"}
        },
    }
}
res = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
print(res.json())
```

<!-- om-fields:36006358418713 -->
**OM 原文補充字段 — Crack Ratio - Heat of Hydration Display ([36006358418713](https://support.midasuser.com/hc/en-us/articles/36006358418713))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

