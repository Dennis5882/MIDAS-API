# 302. VIEW – Result Graphic 各结果模式的请求

> **非官方参考译文**，原文为 [302_VIEW_ResultGraphic.md](../302_VIEW_ResultGraphic.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **Source**: [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937) **编写日期**：2026-11-26（以 33 篇官方单篇文章为准。2026-12-17 将 5 个水化热结果模式从 405 章移入）

这是 [301 章第 7 节 `/view/RESULTGRAPHIC`](.././301_VIEW.md#view-resultgraphic) 中各结果模式（`CURRENT_MODE`）的参数及请求示例。`TYPE_OF_DISPLAY` 下级项的通用详细说明请见 301 章第 7 节。水化热结果模式见 [第 29~33 节](#hydration-result-common)。

## 通用事项<a id="common"></a>

- **Input URI**: `{base url}/view/RESULTGRAPHIC`
- **Active Methods**: `POST`
- 请求体为 `"Argument"` 对象。

> ⚠️ **`CURRENT_MODE` 写法：** 官方 Specifications 表写成 `"Plate Forces/Moments"` 这样带空格的形式，而请求示例和 JSON Schema 大多写成 `"PlateForces/Moments"` 这样不带空格的形式。本文采用**示例写法**。参数说明按官方原文（英文）照录。

<!-- om-fields:35997813329177 -->
**OM 原文补充字段 — Plate Forces/Moments - Result Display ([35997813329177](https://support.midasuser.com/hc/en-us/articles/35997813329177))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_CUR_STEP_FORCE`, `OPT_MAXMIN_DIAGRAM`

<!-- /om-fields -->


## 结果模式列表（33 个）<a id="result-modes"></a>

| No. | 结果 | `CURRENT_MODE` | 示例数 |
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
**OM 原文补充字段 — Type of Display ([35996812786841](https://support.midasuser.com/hc/en-us/articles/35996812786841))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Contour Line Color | `"CONTOUR_LINE_COLOR"` | Object | - | Optional |
| (5) | Element Edge Color | `"ELEMENT_EDGE_COLOR"` | Object | - | Optional |

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_INCLUDE_IMPFACT_FACTOR`

<!-- /om-fields -->

<!-- om-fields:35997661413785 -->
**OM 原文补充字段 — Truss Forces - Result Display ([35997661413785](https://support.midasuser.com/hc/en-us/articles/35997661413785))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_IJ_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:35997711810969 -->
**OM 原文补充字段 — Beam Forces/Moments - Result Display ([35997711810969](https://support.midasuser.com/hc/en-us/articles/35997711810969))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36001119330969 -->
**OM 原文补充字段 — Beam Stresses - Result Display ([36001119330969](https://support.midasuser.com/hc/en-us/articles/36001119330969))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36001679829785 -->
**OM 原文补充字段 — Beam Stresses Diagram - Result Display ([36001679829785](https://support.midasuser.com/hc/en-us/articles/36001679829785))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002326176665 -->
**OM 原文补充字段 — Beam Stresses (Equivalent) - Result Display ([36002326176665](https://support.midasuser.com/hc/en-us/articles/36002326176665))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002496760217 -->
**OM 原文补充字段 — Beam Stresses Diagram (Equivalent) - Result Display ([36002496760217](https://support.midasuser.com/hc/en-us/articles/36002496760217))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002716977817 -->
**OM 原文补充字段 — Beam Stresses (PSC) - Result Display ([36002716977817](https://support.midasuser.com/hc/en-us/articles/36002716977817))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36006059687449 -->
**OM 原文补充字段 — Stress - Heat of Hydration Display ([36006059687449](https://support.midasuser.com/hc/en-us/articles/36006059687449))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| ii. | Avg.Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Object | - | **Required** |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

<!-- om-fields:36006173505433 -->
**OM 原文补充字段 — Temperature - Heat of Hydration Display ([36006173505433](https://support.midasuser.com/hc/en-us/articles/36006173505433))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

<!-- om-fields:36006239859225 -->
**OM 原文补充字段 — Displacements - Heat of Hydration Display ([36006239859225](https://support.midasuser.com/hc/en-us/articles/36006239859225))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 1. Reaction Forces/Moments (Result Display)（反力/反力矩（结果显示））<a id="reaction-forces-moments-result-display"></a>

> **Source**: [Reaction Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997222326937)
>
> **`CURRENT_MODE`**: `"ReactionForces/Moments"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Reaction Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "FX", "FY", "FZ", "FXYZ" · "MX", "MY", "MZ", "MXYZ" · "Mb" | `"COMP"` | String | "FX" | Optional |
| (2) | └ 节点局部轴（若已定义）· 局部坐标系: true · 整体坐标系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 箭头比例系数 | `"ARROW_SCALE_FACTOR"` | Number | 1 | Optional |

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

### Python 示例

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

## 2. Soil Pressure (Result Display)（地基反力（结果显示））<a id="soil-pressure-result-display"></a>

> **Source**: [Soil Pressure - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997247818393)
>
> **`CURRENT_MODE`**: `"SoilPressure"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Soil Pressure" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "PX", "PY", "PZ" | `"COMP"` | String | "PX" | Optional |
| (2) | └ 节点局部轴（若已定义）· 局部坐标系: true · 整体坐标系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |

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

### Python 示例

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

## 3. Deformed Shape (Result Display)（变形形状（结果显示））<a id="deformed-shape-result-display"></a>

> **Source**: [Deformed Shape - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997589496089)
>
> **`CURRENT_MODE`**: `"DeformedShape"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Deformed Shape" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 时程函数类型 · 位移: "Displacement" · 速度: "Velocity" · 加速度: "Acceleration" · 绝对加速度: "Absolute Acceleration" | `"TH_OPTION"` | String | "Displacement" | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "DX", "DY", "DZ" · "DXY", "DYZ", "DXZ" · "DXYZ" | `"COMP"` | String | "DX" | Optional |
| (2) | └ 节点局部轴（若已定义）· 局部坐标系: true · 整体坐标系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (2) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (6) | └ 当前步位移 | `"OPT_CUR_STEP_DISPLACEMENT"` | Boolean | false | Optional |
| (7) | └ 阶段/步实际位移 | `"OPT_STAGE_STEP_REAL_DISPLACEMENT"` | Boolean | false | Optional |
| (8) | └ 包含预拱度位移 | `"OPT_INCLUDING_CAMBER_DISPLACEMENT"` | Boolean | false | Optional |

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

### Python 示例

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

## 4. Displacement Contour (Result Display)（位移等值线（结果显示））<a id="displacement-contour-result-display"></a>

> **Source**: [Displacement Contour - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997611572505)
>
> **`CURRENT_MODE`**: `"DisplacementContour"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Displacement Contour" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 时程函数类型 · 位移: "Displacement" · 速度: "Velocity" · 加速度: "Acceleration" · 绝对加速度: "Absolute Acceleration" | `"TH_OPTION"` | String | "Displacement" | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "DX", "DY", "DZ" · "RX", "RY", "RZ", "RW" · "DXY", "DYZ", "DXZ", "DXYZ" | `"COMP"` | String | "DX" | Optional |
| (2) | └ 节点局部轴（若已定义）· 局部坐标系: true · 整体坐标系: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 剖切图形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |
| (8) | └ 当前步位移（未开放功能） | `"OPT_CUR_STEP_DISPLACEMENT"` | Boolean | false | Optional |
| (9) | └ 阶段/步实际位移（未开放功能） | `"OPT_STAGE_STEP_REAL_DISPLACEMENT"` | Boolean | false | Optional |
| (10) | └ 包含预拱度位移（未开放功能） | `"OPT_INCLUDING_CAMBER_DISPLACEMENT"` | Boolean | false | Optional |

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

### Python 示例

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

## 5. Truss Forces (Result Display)（桁架内力（结果显示））<a id="truss-forces-result-display"></a>

> **Source**: [Truss Forces - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997661413785)
>
> **`CURRENT_MODE`**: `"TrussForces"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Truss Forces" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · 绝对值最大: "All" · 拉力: "Tens." · 压力: "Comp." | `"COMP"` | String | "All" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 当前步力 | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| 5 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 可用选项 · 内侧: "I" · 外侧: "J" · 绝对值最大: "Max" · 两者: "All" | `"OPT_I_J_MAX_ALL"` | String | "I" | Optional |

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

### Python 示例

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

## 6. Beam Forces/Moments (Result Display)（梁内力/弯矩（结果显示））<a id="beam-forces-moments-result-display"></a>

> **Source**: [Beam Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997711810969)
>
> **`CURRENT_MODE`**: `"BeamForces/Moments"`
>
> ⚠️ 官方示例中的 `"OPE_J"` 判断为表·JSON Schema 中 `"OPT_J"`（Output End Location）的笔误，已在示例中更正为 `"OPT_J"`。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工阶段联合截面中定义的部分名称 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名称 · "Fx", "Fy", "Fz" · "Mx, "My", "Mz" · "Mb", "Mt, "Mw" | `"COMP"` | String | "Fx" | Optional |
| (3) | └ 显示桁架内力 | `"OPT_SHOW_TRUSS_FORCES"` | Boolean | false | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 当前步力 | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| (8) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |
| 5 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 按构件 | `"OPT_BY_MEMBER"` | Boolean | false | Optional |
| (2) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (3) | └ 输出中心/中间位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (4) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (2) | └ [按单元值输出] 输出截面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 7. Beam Diagrams (Result Display)（梁图形（结果显示））<a id="beam-diagrams-result-display"></a>

> **Source**: [Beam Diagrams - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997754209817)
>
> **`CURRENT_MODE`**: `"BeamDiagrams"`
>
> ⚠️ 官方示例中的 `"OPE_J"` 判断为表·JSON Schema 中 `"OPT_J"`（Output End Location）的笔误，已在示例中更正为 `"OPT_J"`。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Diagrams" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 显示包络绝对最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工阶段联合截面中定义的部分名称 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名称 · "Fx", "Mx" · "Fy", "Fz", "Fyz" · "My, "Mz", "Myz" · "Mb", "Mt, "Mw" | `"COMP"` | String | "Fx" | Optional |
| (3) | └ 显示桁架内力 | `"OPT_SHOW_TRUSS_FORCES"` | Boolean | false | Optional |
| (4) | └ 仅桁架内力 | `"OPT_ONLY_TRUSS_FORCES"` | Boolean | false | Optional |
| 4 | 显示选项 | `"DISPLAY_OPTIONS"` | Object | - | **Required** |
| (1) | └ 图形精度 · "Exact" · "5 Points" | `"FIDELITY"` | String | "5 Points" | Optional |
| (2) | └ 图形填充 · 不填充: "No" · 线填充: "Line" · 实体填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (3) | └ 图形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 当前步力 | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| (8) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |
| 6 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 按构件 | `"OPT_BY_MEMBER"` | Boolean | false | Optional |
| (2) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (3) | └ 输出中心/中间位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (4) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (2) | └ [按单元值输出] 输出截面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 8. Plate Forces/Moments (Result Display)（板内力/弯矩（结果显示））<a id="plate-forces-moments-result-display"></a>

> **Source**: [Plate Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997813329177)
>
> **`CURRENT_MODE`**: `"PlateForces/Moments"`
>
> ⚠️ Wood Armer Moment 选项的位置 Key 在表·Schema 中为 `"TYPE"`，示例中为 `"POSITION"`。示例保留原文。
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`COMPONENTS.WOOD_ARMER_MOMENT_OPTION.POSITION`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Plate Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板内力选项 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 坐标系选项 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 坐标系 · 用户坐标系: "UCS" · 局部坐标系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 用户坐标系名称 · 当 "TYPE" 为 UCS 时 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 显示 UCS 轴 · 当 "TYPE" 为 UCS 时 / 显示 UCS 轴: true / 隐藏 UCS 轴: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 结果类型选项 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均计算方法 · 单元内力: "Element" · 节点平均内力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 仅限激活单元的节点平均 · 当 "TYPE" 为 Avg.Nodal 时 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · Local/UCS / "Fxx", "Fyy", "Fxy" / "Fmax", "Fmin", "FMax" / "Mxx, "Myy", "Mxy" / "Mmax", "Mmin, "MMax" / "Vxx", "Vyy", "VMax" / "Wood Armer Moment" / "Fvector", "Mvector" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Wood Armer Moment 选项 | `"WOOD_ARMER_MOMENT_OPTION"` | Object | - | Optional |
| i. | 　　└ 位置 · "TOP", "Bottom", "Both" | `"TYPE"` | String | "TOP" | Optional |
| ii. | 　　└ 方向 · "Dir1", "Dir2" | `"DIRECTION"` | String | "Dir1" | Optional |
| iii. | 　　└ 应用对象 · 激活: true · 未激活: false | `"OPT_APPLY_UPON_OK"` | String | true | Optional |
| (3) | └ 矢量选项 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量显示主内力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量显示主内力的负值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量图比例系数 长度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量图比例系数 粗细 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 显示选项详细 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 剖切图形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |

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

### Python 示例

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

## 9. Plate Cutting Line Diagram (Result Display)（板剖切线图形（结果显示））<a id="plate-cutting-line-diagram-result-display"></a>

> **Source**: [Plate Cutting Line Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36000934415257)
>
> **`CURRENT_MODE`**: `"PlateCuttingLineDiagram"`
>
> ⚠️ 表中为 `"NORMAL_TO_PLATE"`，示例中为 `"NORMAL_TO_PLANE"`（说明为 "Normal: true / In Plane: false"）。示例保留原文。
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`OPTIONS.PLATE_DIAGRAM.NORMAL_TO_PLANE`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Plate Cutting Line Diagram" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 剖切线 ¹⁾ | `"CUTTING_NAME"` | Array [String] | - | **Required** |
| 4 | 选项 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 板内力选项 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均计算方法 · 单元内力: "Element" · 节点平均内力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 仅限激活单元的节点平均 · 当 "TYPE" 为 Avg.Nodal 时 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| (2) | └ 结果类型选项 | `"PLATE_DIAGRAM"` | Object | - | Optional |
| i. | 　　└ 选项 · 法向: true · 面内: false | `"NORMAL_TO_PLATE"` | Boolean | - | **Required** |
| ii. | 　　└ 比例系数 | `"SCALE_FACTOR"` | Number | 1 | Optional |
| iii. | 　　└ 反向 | `"REVERSE"` | Boolean | false | Optional |
| iv. | 　　└ 数值输出 | `"VALUE_OUTPUT"` | Boolean | false | Optional |
| v. | 　　└ 仅显示最大最小值 | `"MINMAX_ONLY"` | Boolean | false | Optional |
| 5 | 选择剖切线 | `"CUTTING_NAME"` | Array [String] | - | **Required** |
| 6 | 分量 | `"COMPONENTS"` | Object | - | **Required** |
| (1) | └ 分量名称 · "Fxx", "Fyy", "Fxy" · "Mxx", "Myy", "Mxy" · "Vxx", "Vyy" | `"COMP"` | String | "Fxx" | Optional |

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

### Python 示例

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

## 10. Resultant Force Diagram (Result Display)（合力图形（结果显示））<a id="resultant-force-diagram-result-display"></a>

> **Source**: [Resultant Force Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/50694881913241)
>
> **`CURRENT_MODE`**: `"Resultant Force Diagram"`
>
> ⚠️ Specifications 表将 `CURRENT_MODE` 写为 `"Beam Diagrams"`，但示例为 `"Resultant Force Diagram"`。以示例为准。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Diagrams" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · ST, CS, RS, TH, MV, SM, CB | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · Max, Min, All | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · Fx, Fy, Fz, Mx, My, Mz | `"COMP"` | String | "Fx" | Optional |
| 4 | 选项 | `"OPTIONS"` | Object | - | **Required** |
| (1) | └ 比例系数 | `"SCALE_FACTOR"` | Number | 1 | Optional |
| (2) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (3) | └ 反向 | `"OPT_REVERSE"` | Boolean | false | Optional |
| (4) | └ 顶部对齐 | `"OPT_TOP_ALIGNMENT"` | Boolean | false | Optional |
| 5 | 输出截面位置 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 可用选项 · I, J, All | `"OPT_I_J_ALL"` | String | "I" | Optional |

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

### Python 示例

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

## 11. Truss Stresses (Result Display)（桁架应力（结果显示））<a id="truss-stresses-result-display"></a>

> **Source**: [Truss Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001099992985)
>
> **`CURRENT_MODE`**: `"TrussStresses"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Truss Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · 绝对值最大: "All" · 拉应力: "Tens." · 压应力: "Comp." | `"COMP"` | String | "All" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |
| 5 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ 可用选项 · 内侧: "I" · 外侧: "J" · 绝对值最大: "Max" · 两者: "All" | `"OPT_I_J_MAX_ALL"` | String | "I" | Optional |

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

### Python 示例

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

## 12. Beam Stresses (Result Display)（梁应力（结果显示））<a id="beam-stresses-result-display"></a>

> **Source**: [Beam Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001119330969)
>
> **`CURRENT_MODE`**: `"BeamStresses"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工阶段联合截面中定义的部分名称 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名称 · "Sax", "Ssy", "Ssz" · "Sby","Sbz", "Combined" · "7th DOF" | `"COMP"` | String | "Sax" | Optional |
| (3) | └ 当 "COMP" 为 7th DOF 时 · "Sax(Warping)" · "Ssy(Mt)" · "Ssy(Mw)" · "Ssz(Mw)" · "Combined(Ssy)" · "Combined(Ssz)" | `"COMP_7TH_DOF"` | String | "Sax(Warping)" | Optional |
| (4) | └ 当 "COMP" 为 7th DOF 或 Combined 时 · "Maximum" · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| 5 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 输出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按单元值输出] 输出截面位置 · "Max" · "All" | `"OPT_MAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 13. Beam Stresses Diagram (Result Display)（梁应力图形（结果显示））<a id="beam-stresses-diagram-result-display"></a>

> **Source**: [Beam Stresses Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001679829785)
>
> **`CURRENT_MODE`**: `"BeamStressesDiagram"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Stresses Diagram" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 显示包络绝对最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 施工阶段联合截面中定义的部分名称 | `"PART"` | String | "Total" | Optional |
| (2) | └ 分量名称 · "Sax", "Ssy", "Ssz" · "Sby","Sbz", "Combined" · "7th DOF" | `"COMP"` | String | "Sax" | Optional |
| (3) | └ 当 "COMP" 为 7th DOF 时 · "Sax(Warping)" · "Ssy(Mt)" · "Ssy(Mw)" · "Ssz(Mw)" · "Combined(Ssy)" · "Combined(Ssz)" | `"COMP_7TH_DOF"` | String | "Sax(Warping)" | Optional |
| (4) | └ 当 "COMP" 为 7th DOF 或 Combined 时 · "Maximum" · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 显示选项 | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ 图形填充 · 不填充: "No" · 线填充: "Line" · 实体填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ 图形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| 6 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 输出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按单元值输出] 输出截面位置 · "Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 14. Beam Stresses (Equivalent) (Result Display)（梁等效应力（结果显示））<a id="beam-stresses-equivalent-result-display"></a>

> **Source**: [Beam Stresses (Equivalent) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002326176665)
>
> **`CURRENT_MODE`**: `"BeamStresses(Equivalent)"`
>
> ⚠️ 截面输出位置 Key 在表中为 `"OPT_MAX_MINMAX_ALL"`，示例中为 `"OPT_MAX_ALL"`。示例保留原文。
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`OUTPUT_SECT_LOCATION.OPT_MAX_ALL`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Stresses(Equivalent)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "Normal", · "Tau_xy" · "Tau_xz" · "Von-Mises" · "Max-Shear" · "Princ.(max)" · "Princ.(min)" | `"COMP"` | String | "Normal" | Optional |
| (2) | └ 应力显示位置 · "Maximum" · "1(-y, +z)" · "2(+y, +z)" · "3(+y, -z)" · "4(-y, -z)" · "5(N.A. -y)" · "6(N.A. +y)" · "7(N.A. -z)" · "8(N.A. +z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| 5 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 输出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按单元值输出] 输出截面位置 · "Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 15. Beam Stresses Diagram (Equivalent) (Result Display)（梁等效应力图形（结果显示））<a id="beam-stresses-diagram-equivalent-result-display"></a>

> **Source**: [Beam Stresses Diagram (Equivalent) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002496760217)
>
> **`CURRENT_MODE`**: `"BeamStressesDiagram(Equivalent)"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Stresses Diagram (Equivalent)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 显示包络绝对最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "Normal" · "Tau_xy" · "Tau_xz" · "Von-Mises" · "Max-Shear" · "Princ.(max)" · "Princ.(min)" | `"COMP"` | String | "Normal" | Optional |
| (2) | └ 应力显示位置。 · "Maximum" · "1(-y, +z)" · "2(+y, +z)" · "3(+y, -z)" · "4(-y, -z)" · "5(N.A. -y)" · "6(N.A. +y)" · "7(N.A. -z)" · "8(N.A. +z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | 显示选项 | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ 图形填充 · 不填充: "No" · 线填充: "Line" · 实体填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ 图形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| 6 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 输出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按单元值输出] 输出截面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 16. Beam Stresses (PSC) (Result Display)（梁应力（PSC）（结果显示））<a id="beam-stresses-psc-result-display"></a>

> **Source**: [Beam Stresses (PSC) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002716977817)
>
> **`CURRENT_MODE`**: `"BeamStresses(PSC)"`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Beam Stresses (PSC)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ 显示包络绝对最大值 | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "Sig-xx(Axial)" · "Sig-xx(Moment-y)" · "Sig-xx(Moment-z)" · "Sig-xx(Bar)" · "Sig-xx(Summation)" · "Sig-zz" · "Sig-xz(Shear)" · "Sig-xz(torsion)" · "Sig-xz(bar)" · "Sig-Is(shear)" · "Sig-Is(shear+torsion)" | `"COMP"` | String | "Sig-xx(Axial)" | Optional |
| (2) | └ 应力显示位置 · "Position 1" 至 "Position 16" · "Max", "Min" · "Max/Min", "Abs Max" | `"COMP_SUB"` | String | "Position 1" | Optional |
| 4 | 显示选项 | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ 图形填充 · 不填充: "No" · 线填充: "Line" · 实体填充: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ 图形比例 | `"SCALE"` | Number | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| 6 | 输出截面位置 · 当 "VALUES" 为 True 时 | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [按单元位置输出] 输出起点位置 | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ 输出中心位置 | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ 输出终点位置 | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [按单元值输出] 输出截面位置 · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python 示例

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

## 17. Plane-Stress/Plate Stresses (Result Display)（平面应力/板应力（结果显示））<a id="plane-stress-plate-stresses-result-display"></a>

> **Source**: [Plane-Stress/Plate Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002978639641)
>
> **`CURRENT_MODE`**: `"Plane-Stress/PlateStresses"`
>
> ⚠️ 本文的首个示例 "Stress Options (Local)" 的 `CURRENT_MODE` 为 `"BeamStresses(PSC)"`，似乎混入了 Beam Stresses (PSC) 的示例。Plane-Stress/Plate 请求请使用其余示例。
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.VALUES.DECIMAL_PT`、`TYPE_OF_DISPLAY.VALUES.VALUE_EXP`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Plane-Stress/Plate Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板内力选项 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 坐标系选项 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 坐标系 · 用户坐标系: "UCS" · 局部坐标系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 用户坐标系名称 · 当 "TYPE" 为 UCS 时 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 显示 UCS 轴 · 当 "TYPE" 为 UCS 时 / 显示 UCS 轴: true / 隐藏 UCS 轴: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 结果类型选项 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均计算方法 · 单元内力: "Element" · 节点平均内力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 仅限激活单元的节点平均 · 当 "TYPE" 为 Avg.Nodal 时 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-max" / "Sig-min" / "Sig-eff" / "Max-Shear" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量选项 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量显示主内力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量显示主内力的负值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量图比例系数 长度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量图比例系数 粗细 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 显示选项详细 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ 剖切图形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |

### Request JSON

**Stress Options (Local)（原文错误：其他结果模式的示例）**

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

### Python 示例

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

## 18. Plane Strain Stresses (Result Display)（平面应变应力（结果显示））<a id="plane-strain-stresses-result-display"></a>

> **Source**: [Plane Strain Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36003113196441)
>
> **`CURRENT_MODE`**: `"PlaneStrainStresses"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`、`TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`、`TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`、`TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Plane Strain Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板内力选项 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 坐标系选项 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 坐标系 · 用户坐标系: "UCS" · 局部坐标系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 用户坐标系名称 <strong>· </strong>当 "TYPE" 为 UCS 时 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 显示 UCS 轴 <strong>· </strong>当 "TYPE" 为 UCS 时 / 显示 UCS 轴：true / 隐藏 UCS 轴：false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 结果类型选项 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均计算方法 · 单元内力: "Element" · 节点平均内力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 仅限激活单元的节点平均 · 当 "TYPE" 为 Avg.Nodal 时 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量选项 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量显示主内力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量显示主内力的负值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量图比例系数 长度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量图比例系数 粗细 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 显示选项详细 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ 剖切图形 | `"CUTTING_DIAGRAM"` | Object | - | Optional |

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

### Python 示例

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

## 19. Axisymmetric Stresses (Result Display)（轴对称应力（结果显示））<a id="axisymmetric-stresses-result-display"></a>

> **Source**: [Axisymmetric Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36003190685209)
>
> **`CURRENT_MODE`**: `"AxisymmetricStresses"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`、`TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`、`TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`、`TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Axisymmetric Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板内力选项 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 坐标系选项 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 坐标系 · 用户坐标系: "UCS" · 局部坐标系: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 用户坐标系名称 <strong>· </strong>当 "TYPE" 为 UCS 时 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 显示 UCS 轴 <strong>· </strong>当 "TYPE" 为 UCS 时 / 显示 UCS 轴：true / 隐藏 UCS 轴：false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 结果类型选项 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均计算方法 · 单元内力: "Element" · 节点平均内力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 仅限激活单元的节点平均 · 当 "TYPE" 为 Avg.Nodal 时 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量选项 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量显示主内力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量显示主内力的负值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量图比例系数 长度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量图比例系数 粗细 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 显示选项详细 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |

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

### Python 示例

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

## 20. Solid Stresses (Result Display)（实体应力（结果显示））<a id="solid-stresses-result-display"></a>

> **Source**: [Solid Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36004183629209)
>
> **`CURRENT_MODE`**: `"SolidStresses"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`OPTIONS.SURFACE`、`TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`、`TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`、`TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`、`TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Solid Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 静力荷载: "ST" · 施工阶段: "CS" · 反应谱: "RS" · 时程: "TH" · 移动荷载: "MV" · 沉降: "SM" · 荷载组合: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 荷载工况步 | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | 板内力选项 | `"OPTIONS"` | Object | - | Optional |
| (1) | └ 坐标系选项 | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ 坐标系 · 用户坐标系："UCS" · 局部坐标系："Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ 用户坐标系名称 <strong>· </strong>当 "TYPE" 为 UCS 时 / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ 显示 UCS 轴 <strong>· </strong>当 "TYPE" 为 UCS 时 / 显示 UCS 轴：true / 隐藏 UCS 轴：false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ 结果类型选项 | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ 平均计算方法 · 单元内力: "Element" · 节点平均内力: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ 仅限激活单元的节点平均 · 当 "TYPE" 为 Avg.Nodal 时 | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 矢量选项 | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ 以矢量显示主内力的正值 | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ 以矢量显示主内力的负值 | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ 矢量图比例系数 长度 | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ 矢量图比例系数 粗细 | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 变形详细 | `"DEFORM"` | Object | - | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ 对称模型镜像详细 | `"MIRRORED"` | Object | - | Optional |
| (7) | └ 显示选项详细 | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ 屈服点 | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ 剖切面详细对话框 | `"CUTTING_PLANE"` | Object | - | Optional |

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

### Python 示例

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

## 21. Reactions (Moving Tracer Display)（反力（移动荷载追踪器显示））<a id="reactions-moving-tracer-display"></a>

> **Source**: [Reactions - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004234384665)
>
> **`CURRENT_MODE`**: `"MVLTRC_Reactions"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "MVLTRC_Reactions" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 移动荷载："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 选择支座节点号 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "FX", "FY", "FZ" · "MX", "MY", "MZ" · "Mb" | `"COMP"` | String | "FX" | Optional |
| (2) | └ 节点局部轴 · 局部坐标系：true · 整体坐标系：false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的荷载（移动荷载追踪器详细） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含冲击系数 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python 示例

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

## 22. Displacements (Moving Tracer Display)（位移（移动荷载追踪器显示））<a id="displacements-moving-tracer-display"></a>

> **Source**: [Displacements - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004334029593)
>
> **`CURRENT_MODE`**: `"MVLTRC_Displacements"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "MVLTRC_Displacements" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 移动荷载："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 选择支座节点号 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "DX", "DY", "DZ" · "RX", "RY", "RZ" · "RW" | `"COMP"` | String | "DX" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的荷载（移动荷载追踪器详细） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含冲击系数 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python 示例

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

## 23. Truss Forces (Moving Tracer Display)（桁架内力（移动荷载追踪器显示））<a id="truss-forces-moving-tracer-display"></a>

> **Source**: [Truss Forces - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004378825497)
>
> **`CURRENT_MODE`**: `"MVLTRC_TrussForces"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "MVLTRC_Truss Forces" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 移动荷载："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 选择支座节点号 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的荷载（移动荷载追踪器详细） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含冲击系数 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python 示例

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

## 24. Beam Forces/Moments (Moving Tracer Display)（梁内力/弯矩（移动荷载追踪器显示））<a id="beam-forces-moments-moving-tracer-display"></a>

> **Source**: [Beam Forces/Moments - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004453575193)
>
> **`CURRENT_MODE`**: `"MVLTRC_BeamForces/Moments"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "MVLTRC_Beam Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 移动荷载："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 选择支座节点号 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "FX", "FY", "FZ" · "MX", "MY", "MZ" · "Mb", "Mt", "Mw" | `"COMP"` | String | "FX" | Optional |
| (2) | └ 位置 · "i" · "1/4" · "1/2" · "3/4" · "j" | `"PART"` | String | "i" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的荷载（移动荷载追踪器详细） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含冲击系数 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python 示例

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

## 25. Plate Forces/Moments (Moving Tracer Display)（板内力/弯矩（移动荷载追踪器显示））<a id="plate-forces-moments-moving-tracer-display"></a>

> **Source**: [Plate Forces/Moments - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004497508505)
>
> **`CURRENT_MODE`**: `"MVLTRC_PlateForces/Moments"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`、`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "MVLTRC_Plate Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 移动荷载："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 选择支座节点号 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "Fxx", "Fyy", "Fxy" · "Mxx", "Myy", "Mxy" · "Vxx", "Vyy" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ 位置 · "cent." · "i" · "j" · "k" · "l" | `"PART"` | String | "i" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的荷载（移动荷载追踪器详细） | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ 包含冲击系数 | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python 示例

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

## 26. Beam Stresses (Moving Tracer Display)（梁应力（移动荷载追踪器显示））<a id="beam-stresses-moving-tracer-display"></a>

> **Source**: [Beam Stresses - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36005757391385)
>
> **`CURRENT_MODE`**: `"MVLTRC_BeamStresses"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`、`TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "MVLTRC_Beam Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 荷载工况 · 移动荷载："MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ 荷载类型 · 包络最大: "Max" · 包络最小: "Min" · 包络绝对值最大: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ 荷载名称 | `"NAME"` | String | - | **Required** |
| (4) | └ 选择支座节点号 | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| (5) | └ 比例系数 | `"SCALE_FACTOR"` | Number | 1 | Optional |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP"` | String | "1 (-y, +z)" | Optional |
| (2) | └ 位置 · "i" · "1/4" · "1/2" · "3/4" · "j" | `"PART"` | String | "i" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |
| (2) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (3) | └ 施加的荷载（移动荷载追踪器详细） | `"APPLIED_LOADS"` | Object | - | Optional |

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

### Python 示例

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

## 27. Vibration Mode Shapes (Mode Shapes Display)（振动振型（振型显示））<a id="vibration-mode-shapes-mode-shapes-display"></a>

> **Source**: [Vibration Mode Shapes - Mode Shapes Display ↗](https://support.midasuser.com/hc/en-us/articles/36005864558617)
>
> **`CURRENT_MODE`**: `"VibrationModeShapes"`
>
> ⚠️ 示例中有但 Specifications 表中没有的 Key：`TYPE_OF_DISPLAY.VALUES.DECIMAL_PT`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Vibration Mode Shapes" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 振型号 | `"NAME"` | String | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "Md-X", "Md-Y", "Md-Z" · "Md-XY", "Md-YZ", "Md-XZ" · "Md-XYZ" | `"COMP"` | String | "Md-XYZ" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 振型形状 | `"MODE_SHAPE"` | Object |  | Optional |
| (2) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |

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

### Python 示例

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

## 28. Buckling Mode Shapes (Mode Shapes Display)（屈曲振型（振型显示））<a id="buckling-mode-shapes-mode-shapes-display"></a>

> **Source**: [Buckling Mode Shapes - Mode Shapes Display ↗](https://support.midasuser.com/hc/en-us/articles/36005908557465)
>
> **`CURRENT_MODE`**: `"Buckling Mode Shapes"`
>
> ⚠️ 官方示例中的 `"COUNTOUR"` 判断为 `"CONTOUR"` 的笔误，已在示例中更正。

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 结果图形模式 · "Buckling Mode Shapes" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | 荷载工况及组合 | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ 振型号 | `"NAME"` | String | - | **Required** |
| 3 | 分量 | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ 分量名称 · "Md-X", "Md-Y", "Md-Z" · "Md-XY", "Md-YZ", "Md-XZ" · "Md-XYZ" | `"COMP"` | String | "Fxx" | Optional |
| 4 | 显示类型 ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ 振型形状 | `"MODE_SHAPE"` | Boolean | false | Optional |
| (2) | └ 显示未变形形状 | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ 数值输出详细 | `"VALUES"` | Object | - | Optional |
| (4) | └ 图例详细 | `"LEGEND"` | Object | - | Optional |
| (5) | └ 等值线详细 | `"CONTOUR"` | Object | - | Optional |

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

### Python 示例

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

## 水化热结果模式通用事项（第 29~33 节）<a id="hydration-result-common"></a>

水化热（Heat of Hydration）分析结果不是以表格形式，而是以**模型窗口中的图形（等值线等）** 显示。第 29~33 节的水化热结果模式与其他结果模式一样通过 `view/RESULTGRAPHIC` 端点请求，请求结构直接沿用 **第 301 章的 RESULTGRAPHIC 结构**。水化热结果**表格**（`post/TABLE`）见 [第 405 章 E 组](.././405_POST_TH_HY_Pushover.md#group-e)。

### Input URI

```
{base url}/view/RESULTGRAPHIC
```

### Active Methods

`POST`

### 通用 Request 结构

| No. | 说明 | Key | 值类型 | 备注 |
|-----|------|-----|-----------|------|
| 1 | 结果图形模式（各端点的值，参见各节） | `"CURRENT_MODE"` | String | **Required** |
| 2 | 荷载工况/组合 | `"LOAD_CASE_COMB"` | Object | — |
| 2-1 | └ 水化热步骤索引 | `LOAD_CASE_COMB.STEP_INDEX` | Integer | 水化热分析步骤 |
| 3 | 选项（部分模式） | `"OPTIONS"` | Object | 用于 Stress 模式 |
| 3-1 | └ 坐标系（`"UCS"` / `"Local"`） | `OPTIONS.LOCAL_UCS.TYPE` | String | — |
| 3-2 | └ 应力计算方法（`"Element"` / `"Avg.Nodal"`） | `OPTIONS.AVERAGE_NODAL.TYPE` | String | — |
| 4 | 分量（部分模式） | `"COMPONENTS"` | Object | Stress·Displacements 模式 |
| 4-1 | └ 分量名称 | `COMPONENTS.COMP` | String | 各模式的 enum |
| 5 | 矢量选项（`COMP` 为 `"Vector"` 时） | `"VECTOR_OPTION"` | Object | — |
| 5-1 | └ 矢量图比例 | `VECTOR_OPTION.SCALE_FACTOR_LENGTH` | Number | — |
| 6 | 显示类型（等值线/变形/图例等，参见第 301 章） | `"TYPE_OF_DISPLAY"` | Object | — |

> **参考：** `TYPE_OF_DISPLAY` 的详细下级键（`CONTOUR`·`VALUES`·`LEGEND`·`DEFORM`·`MIRRORED`·`CUTTING_PLANE`·`ISO_SURFACE` 等）请参阅 **第 301 章 `/view/RESULTGRAPHIC`** 手册。以下示例使用等值线（`CONTOUR`）默认设置。

### 通用 Response 结构

RESULTGRAPHIC 是更新图形显示的命令，因此响应不是结果数据，而是更新消息（与第 301 章相同）。

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

---

## 29. Stress (Heat of Hydration Display)（应力（水化热显示））<a id="stress-heat-of-hydration-display"></a>

> **功能：** 在指定步骤以等值线/矢量显示水化热分析的**应力（Stress）**结果。

- `CURRENT_MODE`: `"HY_STRESS"`
- `COMPONENTS.COMP` enum：`"Sig-XX"`、`"Sig-YY"`、`"Sig-ZZ"`、`"Sig-XY"`、`"Sig-YZ"`、`"Sig-XZ"`、`"Sig-P1"`、`"Sig-P2"`、`"Sig-P3"`、`"Tresca"`、`"Sig-EFF"`、`"Sig-Pmax"`、`"Sig-xx"`、`"Sig-yy"`、`"Sig-zz"`、`"Sig-xy"`、`"Sig-yz"`、`"Sig-xz"`、`"Vector"`

### Request / Response JSON

**POST Request Body — 应力等值线（Sig-XX）**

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

**POST Request Body — 应力矢量（Vector）**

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

### Python 示例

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

## 30. Temperature (Heat of Hydration Display)（温度（水化热显示））<a id="temperature-heat-of-hydration-display"></a>

> **功能：** 在指定步骤以等值线显示水化热分析的**温度（Temperature）**分布。

- `CURRENT_MODE`: `"HY_TEMPERATURE"`
- 不指定分量（`COMPONENTS`），只指定步骤（`STEP_INDEX`）。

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

### Python 示例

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

## 31. Displacements (Heat of Hydration Display)（位移（水化热显示））<a id="displacements-heat-of-hydration-display"></a>

> **功能：** 在指定步骤按分量显示水化热分析的**位移（Displacements）** 。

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

### Python 示例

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

## 32. Allowable Tensile Stress (Heat of Hydration Display)（容许拉应力（水化热显示））<a id="allowable-tensile-stress-heat-of-hydration-display"></a>

> **功能：** 在指定步骤以等值线显示水化热分析的**容许拉应力（Allowable Tensile Stress）** 。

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

### Python 示例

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
**OM 原文补充字段 — Allowable Tensile Stress - Heat of Hydration Display ([36006326138521](https://support.midasuser.com/hc/en-us/articles/36006326138521))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 33. Crack Ratio (Heat of Hydration Display)（开裂指数（水化热显示））<a id="crack-ratio-heat-of-hydration-display"></a>

> **功能：** 在指定步骤以等值线显示水化热分析的**开裂指数（Crack Ratio）** 。用于评估温度应力引起的开裂风险。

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

### Python 示例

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
**OM 原文补充字段 — Crack Ratio - Heat of Hydration Display ([36006358418713](https://support.midasuser.com/hc/en-us/articles/36006358418713))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

