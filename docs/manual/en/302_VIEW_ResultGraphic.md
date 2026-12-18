# 302. VIEW – Requests by Result Graphic Result Mode

> **Unofficial reference translation** of [302_VIEW_ResultGraphic.md](../302_VIEW_ResultGraphic.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Source**: [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937) **Written**: 2026-11-26 (based on 33 individual official articles; the 5 heat of hydration result modes were moved here from chapter 405 on 2026-12-17)

Parameters and request examples for each result mode (`CURRENT_MODE`) of [chapter 301 section 7 `/view/RESULTGRAPHIC`](.././301_VIEW.md#view-resultgraphic). For the common details of the `TYPE_OF_DISPLAY` children, see chapter 301 section 7. The heat of hydration result modes are in [sections 29~33](#hydration-result-common).

## Common Items<a id="common"></a>

- **Input URI**: `{base url}/view/RESULTGRAPHIC`
- **Active Methods**: `POST`
- The request body is the `"Argument"` object.

> ⚠️ **`CURRENT_MODE` notation:** The official Specifications table writes values with spaces, such as `"Plate Forces/Moments"`, while the request examples and JSON Schema mostly write them without spaces, such as `"PlateForces/Moments"`. This document uses the **example notation**. Parameter descriptions are as in the official source (English).

<!-- om-fields:35997813329177 -->
**Additional fields from the OM source — Plate Forces/Moments - Result Display ([35997813329177](https://support.midasuser.com/hc/en-us/articles/35997813329177))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_CUR_STEP_FORCE`, `OPT_MAXMIN_DIAGRAM`

<!-- /om-fields -->


## Result Mode List (33)<a id="result-modes"></a>

| No. | Result | `CURRENT_MODE` | Examples |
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
**Additional fields from the OM source — Type of Display ([35996812786841](https://support.midasuser.com/hc/en-us/articles/35996812786841))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (4) | Contour Line Color | `"CONTOUR_LINE_COLOR"` | Object | - | Optional |
| (5) | Element Edge Color | `"ELEMENT_EDGE_COLOR"` | Object | - | Optional |

Keys present only in the Schema/request example (may include typos from the source): `OPT_INCLUDE_IMPFACT_FACTOR`

<!-- /om-fields -->

<!-- om-fields:35997661413785 -->
**Additional fields from the OM source — Truss Forces - Result Display ([35997661413785](https://support.midasuser.com/hc/en-us/articles/35997661413785))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_IJ_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:35997711810969 -->
**Additional fields from the OM source — Beam Forces/Moments - Result Display ([35997711810969](https://support.midasuser.com/hc/en-us/articles/35997711810969))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36001119330969 -->
**Additional fields from the OM source — Beam Stresses - Result Display ([36001119330969](https://support.midasuser.com/hc/en-us/articles/36001119330969))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36001679829785 -->
**Additional fields from the OM source — Beam Stresses Diagram - Result Display ([36001679829785](https://support.midasuser.com/hc/en-us/articles/36001679829785))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002326176665 -->
**Additional fields from the OM source — Beam Stresses (Equivalent) - Result Display ([36002326176665](https://support.midasuser.com/hc/en-us/articles/36002326176665))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002496760217 -->
**Additional fields from the OM source — Beam Stresses Diagram (Equivalent) - Result Display ([36002496760217](https://support.midasuser.com/hc/en-us/articles/36002496760217))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36002716977817 -->
**Additional fields from the OM source — Beam Stresses (PSC) - Result Display ([36002716977817](https://support.midasuser.com/hc/en-us/articles/36002716977817))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `OPT_MAX_MIN_MAX_ALL`

<!-- /om-fields -->

<!-- om-fields:36006059687449 -->
**Additional fields from the OM source — Stress - Heat of Hydration Display ([36006059687449](https://support.midasuser.com/hc/en-us/articles/36006059687449))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| ii. | Avg.Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Object | - | **Required** |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

<!-- om-fields:36006173505433 -->
**Additional fields from the OM source — Temperature - Heat of Hydration Display ([36006173505433](https://support.midasuser.com/hc/en-us/articles/36006173505433))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

<!-- om-fields:36006239859225 -->
**Additional fields from the OM source — Displacements - Heat of Hydration Display ([36006239859225](https://support.midasuser.com/hc/en-us/articles/36006239859225))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 1. Reaction Forces/Moments (Result Display)<a id="reaction-forces-moments-result-display"></a>

> **Source**: [Reaction Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997222326937)
>
> **`CURRENT_MODE`**: `"ReactionForces/Moments"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Reaction Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "FX", "FY", "FZ", "FXYZ" · "MX", "MY", "MZ", "MXYZ" · "Mb" | `"COMP"` | String | "FX" | Optional |
| (2) | └ Node Local Axis (if defined) · Local Coord System: true · Global Coord System: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Arrow Scale Factor | `"ARROW_SCALE_FACTOR"` | Number | 1 | Optional |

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

### Python Example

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

## 2. Soil Pressure (Result Display)<a id="soil-pressure-result-display"></a>

> **Source**: [Soil Pressure - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997247818393)
>
> **`CURRENT_MODE`**: `"SoilPressure"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Soil Pressure" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "PX", "PY", "PZ" | `"COMP"` | String | "PX" | Optional |
| (2) | └ Node Local Axis (if defined) · Local Coord System: true · Global Coord System: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |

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

### Python Example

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

## 3. Deformed Shape (Result Display)<a id="deformed-shape-result-display"></a>

> **Source**: [Deformed Shape - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997589496089)
>
> **`CURRENT_MODE`**: `"DeformedShape"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Deformed Shape" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ Time History Function Type · Displacement: "Displacement" · Velocity: "Velocity" · Acceleration: "Acceleration" · Absolute Acceleration: "Absolute Acceleration" | `"TH_OPTION"` | String | "Displacement" | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "DX", "DY", "DZ" · "DXY", "DYZ", "DXZ" · "DXYZ" | `"COMP"` | String | "DX" | Optional |
| (2) | └ Node Local Axis (if defined) · Local Coord System: true · Global Coord System: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (2) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (6) | └ Current Step Displacement | `"OPT_CUR_STEP_DISPLACEMENT"` | Boolean | false | Optional |
| (7) | └ Stage/Step Real Displacement | `"OPT_STAGE_STEP_REAL_DISPLACEMENT"` | Boolean | false | Optional |
| (8) | └ Including Camber Displacement | `"OPT_INCLUDING_CAMBER_DISPLACEMENT"` | Boolean | false | Optional |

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

### Python Example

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

## 4. Displacement Contour (Result Display)<a id="displacement-contour-result-display"></a>

> **Source**: [Displacement Contour - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997611572505)
>
> **`CURRENT_MODE`**: `"DisplacementContour"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Displacement Contour" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ Time History Function Type · Displacement: "Displacement" · Velocity: "Velocity" · Acceleration: "Acceleration" · Absolute Acceleration: "Absolute Acceleration" | `"TH_OPTION"` | String | "Displacement" | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "DX", "DY", "DZ" · "RX", "RY", "RZ", "RW" · "DXY", "DYZ", "DXZ", "DXYZ" | `"COMP"` | String | "DX" | Optional |
| (2) | └ Node Local Axis (if defined) · Local Coord System: true · Global Coord System: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Cutting Diagram | `"CUTTING_DIAGRAM"` | Object | - | Optional |
| (8) | └ Current Step Displacement (Not opened function) | `"OPT_CUR_STEP_DISPLACEMENT"` | Boolean | false | Optional |
| (9) | └ Stage/Step Real Displacement (Not opened function) | `"OPT_STAGE_STEP_REAL_DISPLACEMENT"` | Boolean | false | Optional |
| (10) | └ Including Camber Displacement (Not opened function) | `"OPT_INCLUDING_CAMBER_DISPLACEMENT"` | Boolean | false | Optional |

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

### Python Example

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

## 5. Truss Forces (Result Display)<a id="truss-forces-result-display"></a>

> **Source**: [Truss Forces - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997661413785)
>
> **`CURRENT_MODE`**: `"TrussForces"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Truss Forces" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · Abs Max: "All" · Tension Forces: "Tens." · Compression Forces: "Comp." | `"COMP"` | String | "All" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Current Step Force | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| 5 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ Available Options · Interior: "I" · Exterior: "J" · ABS Max: "Max" · Both: "All" | `"OPT_I_J_MAX_ALL"` | String | "I" | Optional |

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

### Python Example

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

## 6. Beam Forces/Moments (Result Display)<a id="beam-forces-moments-result-display"></a>

> **Source**: [Beam Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997711810969)
>
> **`CURRENT_MODE`**: `"BeamForces/Moments"`
>
> ⚠️ `"OPE_J"` in the official example was judged to be a typo of `"OPT_J"` (Output End Location) in the table and JSON Schema, and was corrected to `"OPT_J"` in the example.

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Parts Name defined in the Composite Section for Construction Stage | `"PART"` | String | "Total" | Optional |
| (2) | └ Components Name · "Fx", "Fy", "Fz" · "Mx, "My", "Mz" · "Mb", "Mt, "Mw" | `"COMP"` | String | "Fx" | Optional |
| (3) | └ Show Truss Forces | `"OPT_SHOW_TRUSS_FORCES"` | Boolean | false | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Current Step Force | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| (8) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |
| 5 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ By Member | `"OPT_BY_MEMBER"` | Boolean | false | Optional |
| (2) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (3) | └ Output Center/Mid Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (4) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (2) | └ [Output by Element Values] Output Section Location · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 7. Beam Diagrams (Result Display)<a id="beam-diagrams-result-display"></a>

> **Source**: [Beam Diagrams - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997754209817)
>
> **`CURRENT_MODE`**: `"BeamDiagrams"`
>
> ⚠️ `"OPE_J"` in the official example was judged to be a typo of `"OPT_J"` (Output End Location) in the table and JSON Schema, and was corrected to `"OPT_J"` in the example.

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Diagrams" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ Display Absolute Maximum Values of Envelope | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Parts Name defined in the Composite Section for Construction Stage | `"PART"` | String | "Total" | Optional |
| (2) | └ Components Name · "Fx", "Mx" · "Fy", "Fz", "Fyz" · "My, "Mz", "Myz" · "Mb", "Mt, "Mw" | `"COMP"` | String | "Fx" | Optional |
| (3) | └ Show Truss Forces | `"OPT_SHOW_TRUSS_FORCES"` | Boolean | false | Optional |
| (4) | └ Only Truss Forces | `"OPT_ONLY_TRUSS_FORCES"` | Boolean | false | Optional |
| 4 | Display Options | `"DISPLAY_OPTIONS"` | Object | - | **Required** |
| (1) | └ Fidelity of Diagram · "Exact" · "5 Points" | `"FIDELITY"` | String | "5 Points" | Optional |
| (2) | └ Fill of Diagram · No Fill: "No" · Line Fill: "Line" · Solid Fill: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (3) | └ Scale of Diagram | `"SCALE"` | Number | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Current Step Force | `"OPT_CUR_STEP_FORCE"` | Boolean | false | Optional |
| (8) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |
| 6 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ By Member | `"OPT_BY_MEMBER"` | Boolean | false | Optional |
| (2) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (3) | └ Output Center/Mid Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (4) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (2) | └ [Output by Element Values] Output Section Location · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 8. Plate Forces/Moments (Result Display)<a id="plate-forces-moments-result-display"></a>

> **Source**: [Plate Forces/Moments - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/35997813329177)
>
> **`CURRENT_MODE`**: `"PlateForces/Moments"`
>
> ⚠️ The position Key of the Wood Armer Moment option is `"TYPE"` in the table and Schema but `"POSITION"` in the example. The example is kept as in the source.
>
> ⚠️ Key present in the example but not in the Specifications table: `COMPONENTS.WOOD_ARMER_MOMENT_OPTION.POSITION`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Plate Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Plate Force Options | `"OPTIONS"` | Object | - | Optional |
| (1) | └ Coordinate System Options | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ Coordinate System · User Coord System: "UCS" · Local Coord System: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ User Coordinate System Name · When "TYPE" is UCS / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ Print UCS Axis · When "TYPE" is UCS / Show the UCS axis: true / Hide the UCS axis: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ Result Type Options | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ Average Calculation Method · Element Forces: "Element" · Average Nodal Forces: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ Average Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · Local/UCS / "Fxx", "Fyy", "Fxy" / "Fmax", "Fmin", "FMax" / "Mxx, "Myy", "Mxy" / "Mmax", "Mmin, "MMax" / "Vxx", "Vyy", "VMax" / "Wood Armer Moment" / "Fvector", "Mvector" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Wood Armer Moment Options | `"WOOD_ARMER_MOMENT_OPTION"` | Object | - | Optional |
| i. | 　　└ Position · "TOP", "Bottom", "Both" | `"TYPE"` | String | "TOP" | Optional |
| ii. | 　　└ Direction · "Dir1", "Dir2" | `"DIRECTION"` | String | "Dir1" | Optional |
| iii. | 　　└ Apply Upon · Active: true · Inactive: false | `"OPT_APPLY_UPON_OK"` | String | true | Optional |
| (3) | └ Vector Options | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ Display Positive Value of the Principal Forces in Vectors | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ Display Negative Value of the Principal Forces in Vectors | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ Vector Diagram Scale Factor Length | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ Vector Diagram Scale Factor Thickness | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Display Option Details | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ Cutting Diagram | `"CUTTING_DIAGRAM"` | Object | - | Optional |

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

### Python Example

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

## 9. Plate Cutting Line Diagram (Result Display)<a id="plate-cutting-line-diagram-result-display"></a>

> **Source**: [Plate Cutting Line Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36000934415257)
>
> **`CURRENT_MODE`**: `"PlateCuttingLineDiagram"`
>
> ⚠️ The table has `"NORMAL_TO_PLATE"` while the example has `"NORMAL_TO_PLANE"` (description: "Normal: true / In Plane: false"). The example is kept as in the source.
>
> ⚠️ Key present in the example but not in the Specifications table: `OPTIONS.PLATE_DIAGRAM.NORMAL_TO_PLANE`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Plate Cutting Line Diagram" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Cutting Line ¹⁾ | `"CUTTING_NAME"` | Array [String] | - | **Required** |
| 4 | Options | `"OPTIONS"` | Object | - | Optional |
| (1) | └ Plate Force Options | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ Average Calculation Method · Element Forces: "Element" · Average Nodal Forces: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ Average Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| (2) | └ Result Type Options | `"PLATE_DIAGRAM"` | Object | - | Optional |
| i. | 　　└ Options · Normal: true · In Plane: false | `"NORMAL_TO_PLATE"` | Boolean | - | **Required** |
| ii. | 　　└ Scale Factor | `"SCALE_FACTOR"` | Number | 1 | Optional |
| iii. | 　　└ Reverse | `"REVERSE"` | Boolean | false | Optional |
| iv. | 　　└ Value Output | `"VALUE_OUTPUT"` | Boolean | false | Optional |
| v. | 　　└ MinMax Only | `"MINMAX_ONLY"` | Boolean | false | Optional |
| 5 | Select Cutting Line | `"CUTTING_NAME"` | Array [String] | - | **Required** |
| 6 | Components | `"COMPONENTS"` | Object | - | **Required** |
| (1) | └ Components Name · "Fxx", "Fyy", "Fxy" · "Mxx", "Myy", "Mxy" · "Vxx", "Vyy" | `"COMP"` | String | "Fxx" | Optional |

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

### Python Example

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

## 10. Resultant Force Diagram (Result Display)<a id="resultant-force-diagram-result-display"></a>

> **Source**: [Resultant Force Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/50694881913241)
>
> **`CURRENT_MODE`**: `"Resultant Force Diagram"`
>
> ⚠️ The Specifications table writes `CURRENT_MODE` as `"Beam Diagrams"`, but the example uses `"Resultant Force Diagram"`. The example is followed.

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Diagrams" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · ST, CS, RS, TH, MV, SM, CB | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Max, Min, All | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · Fx, Fy, Fz, Mx, My, Mz | `"COMP"` | String | "Fx" | Optional |
| 4 | Options | `"OPTIONS"` | Object | - | **Required** |
| (1) | └ Scale Factor | `"SCALE_FACTOR"` | Number | 1 | Optional |
| (2) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (3) | └ Reverse | `"OPT_REVERSE"` | Boolean | false | Optional |
| (4) | └ Top Alignment | `"OPT_TOP_ALIGNMENT"` | Boolean | false | Optional |
| 5 | Output Section Location When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ Available Options · I, J, All | `"OPT_I_J_ALL"` | String | "I" | Optional |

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

### Python Example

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

## 11. Truss Stresses (Result Display)<a id="truss-stresses-result-display"></a>

> **Source**: [Truss Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001099992985)
>
> **`CURRENT_MODE`**: `"TrussStresses"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Truss Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · Abs Max: "All" · Tension Stresses: "Tens." · Compression Stresses: "Comp." | `"COMP"` | String | "All" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |
| 5 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ Available Options · Interior: "I" · Exterior: "J" · ABS Max: "Max" · Both: "All" | `"OPT_I_J_MAX_ALL"` | String | "I" | Optional |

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

### Python Example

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

## 12. Beam Stresses (Result Display)<a id="beam-stresses-result-display"></a>

> **Source**: [Beam Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001119330969)
>
> **`CURRENT_MODE`**: `"BeamStresses"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Parts Name defined in the Composite Section for Construction Stage | `"PART"` | String | "Total" | Optional |
| (2) | └ Components Name · "Sax", "Ssy", "Ssz" · "Sby","Sbz", "Combined" · "7th DOF" | `"COMP"` | String | "Sax" | Optional |
| (3) | └ When "COMP" is 7th DOF · "Sax(Warping)" · "Ssy(Mt)" · "Ssy(Mw)" · "Ssz(Mw)" · "Combined(Ssy)" · "Combined(Ssz)" | `"COMP_7TH_DOF"` | String | "Sax(Warping)" | Optional |
| (4) | └ When "COMP" is 7th DOF or Combined · "Maximum" · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| 5 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ Output Center Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [Output by Element Values] Output Section Location · "Max" · "All" | `"OPT_MAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 13. Beam Stresses Diagram (Result Display)<a id="beam-stresses-diagram-result-display"></a>

> **Source**: [Beam Stresses Diagram - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36001679829785)
>
> **`CURRENT_MODE`**: `"BeamStressesDiagram"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Stresses Diagram" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ Display Absolute Maximum Values of Envelope | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Parts Name defined in the Composite Section for Construction Stage | `"PART"` | String | "Total" | Optional |
| (2) | └ Components Name · "Sax", "Ssy", "Ssz" · "Sby","Sbz", "Combined" · "7th DOF" | `"COMP"` | String | "Sax" | Optional |
| (3) | └ When "COMP" is 7th DOF · "Sax(Warping)" · "Ssy(Mt)" · "Ssy(Mw)" · "Ssz(Mw)" · "Combined(Ssy)" · "Combined(Ssz)" | `"COMP_7TH_DOF"` | String | "Sax(Warping)" | Optional |
| (4) | └ When "COMP" is 7th DOF or Combined · "Maximum" · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | Display Options | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ Fill of Diagram · No Fill: "No" · Line Fill: "Line" · Solid Fill: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ Scale of Diagram | `"SCALE"` | Number | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| 6 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ Output Center Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [Output by Element Values] Output Section Location · "Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 14. Beam Stresses (Equivalent) (Result Display)<a id="beam-stresses-equivalent-result-display"></a>

> **Source**: [Beam Stresses (Equivalent) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002326176665)
>
> **`CURRENT_MODE`**: `"BeamStresses(Equivalent)"`
>
> ⚠️ The section output location Key is `"OPT_MAX_MINMAX_ALL"` in the table and `"OPT_MAX_ALL"` in the example. The example is kept as in the source.
>
> ⚠️ Key present in the example but not in the Specifications table: `OUTPUT_SECT_LOCATION.OPT_MAX_ALL`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Stresses(Equivalent)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "Normal", · "Tau_xy" · "Tau_xz" · "Von-Mises" · "Max-Shear" · "Princ.(max)" · "Princ.(min)" | `"COMP"` | String | "Normal" | Optional |
| (2) | └ Location for the Display of Stress · "Maximum" · "1(-y, +z)" · "2(+y, +z)" · "3(+y, -z)" · "4(-y, -z)" · "5(N.A. -y)" · "6(N.A. +y)" · "7(N.A. -z)" · "8(N.A. +z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| 5 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ Output Center Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [Output by Element Values] Output Section Location · "Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 15. Beam Stresses Diagram (Equivalent) (Result Display)<a id="beam-stresses-diagram-equivalent-result-display"></a>

> **Source**: [Beam Stresses Diagram (Equivalent) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002496760217)
>
> **`CURRENT_MODE`**: `"BeamStressesDiagram(Equivalent)"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Stresses Diagram (Equivalent)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ Display Absolute Maximum Values of Envelope | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "Normal" · "Tau_xy" · "Tau_xz" · "Von-Mises" · "Max-Shear" · "Princ.(max)" · "Princ.(min)" | `"COMP"` | String | "Normal" | Optional |
| (2) | └ Location for the Display of Stress. · "Maximum" · "1(-y, +z)" · "2(+y, +z)" · "3(+y, -z)" · "4(-y, -z)" · "5(N.A. -y)" · "6(N.A. +y)" · "7(N.A. -z)" · "8(N.A. +z)" | `"COMP_SUB"` | String | "Maximum" | Optional |
| 4 | Display Options | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ Fill of Diagram · No Fill: "No" · Line Fill: "Line" · Solid Fill: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ Scale of Diagram | `"SCALE"` | Number | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| 6 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ Output Center Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [Output by Element Values] Output Section Location · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 16. Beam Stresses (PSC) (Result Display)<a id="beam-stresses-psc-result-display"></a>

> **Source**: [Beam Stresses (PSC) - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002716977817)
>
> **`CURRENT_MODE`**: `"BeamStresses(PSC)"`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Beam Stresses (PSC)" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| (5) | └ Display Absolute Maximum Values of Envelope | `"OPT_MAXMIN_DIAGRAM"` | Boolean | true | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "Sig-xx(Axial)" · "Sig-xx(Moment-y)" · "Sig-xx(Moment-z)" · "Sig-xx(Bar)" · "Sig-xx(Summation)" · "Sig-zz" · "Sig-xz(Shear)" · "Sig-xz(torsion)" · "Sig-xz(bar)" · "Sig-Is(shear)" · "Sig-Is(shear+torsion)" | `"COMP"` | String | "Sig-xx(Axial)" | Optional |
| (2) | └ Location for the Display of Stress · "Position 1" to "Position 16" · "Max", "Min" · "Max/Min", "Abs Max" | `"COMP_SUB"` | String | "Position 1" | Optional |
| 4 | Display Options | `"DISPLAY_OPTIONS"` | Object | - | Optional |
| (1) | └ Fill of Diagram · No Fill: "No" · Line Fill: "Line" · Solid Fill: "Solid" | `"FILL"` | String | "Solid Fill" | Optional |
| (2) | └ Scale of Diagram | `"SCALE"` | Number | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| 6 | Output Section Location · When "VALUES" is True | `"OUTPUT_SECT_LOCATION"` | Object | - | Optional |
| (1) | └ [Output by Element Locations] Output Start Location | `"OPT_I"` | Boolean | false | Optional |
| (2) | └ Output Center Location | `"OPT_CENTER_MID"` | Boolean | false | Optional |
| (3) | └ Output End Location | `"OPT_J"` | Boolean | false | Optional |
| (1) | └ [Output by Element Values] Output Section Location · "Abs Max" · "Min/Max" · "All" | `"OPT_MAX_MINMAX_ALL"` | String | - | Optional |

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

### Python Example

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

## 17. Plane-Stress/Plate Stresses (Result Display)<a id="plane-stress-plate-stresses-result-display"></a>

> **Source**: [Plane-Stress/Plate Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36002978639641)
>
> **`CURRENT_MODE`**: `"Plane-Stress/PlateStresses"`
>
> ⚠️ The first example of this article, "Stress Options (Local)", has `CURRENT_MODE` set to `"BeamStresses(PSC)"` and appears to be a Beam Stresses (PSC) example mixed in. Use the remaining examples for Plane-Stress/Plate requests.
>
> ⚠️ Keys present in the example but not in the Specifications table: `OPTIONS.SURFACE`, `TYPE_OF_DISPLAY.VALUES.DECIMAL_PT`, `TYPE_OF_DISPLAY.VALUES.VALUE_EXP`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Plane-Stress/Plate Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Plate Force Options | `"OPTIONS"` | Object | - | Optional |
| (1) | └ Coordinate System Options | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ Coordinate System · User Coord System: "UCS" · Local Coord System: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ User Coordinate System Name · When "TYPE" is UCS / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ Print UCS Axis · When "TYPE" is UCS / Show the UCS axis: true / Hide the UCS axis: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ Result Type Options | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ Average Calculation Method · Element Forces: "Element" · Average Nodal Forces: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ Average Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-max" / "Sig-min" / "Sig-eff" / "Max-Shear" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Vector Options | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ Display Positive Value of the Principal Forces in Vectors | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ Display Negative Value of the Principal Forces in Vectors | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ Vector Diagram Scale Factor Length | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ Vector Diagram Scale Factor Thickness | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Display Option Details | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ Cutting Diagram | `"CUTTING_DIAGRAM"` | Object | - | Optional |

### Request JSON

**Stress Options (Local) (source error: example from a different result mode)**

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

### Python Example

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

## 18. Plane Strain Stresses (Result Display)<a id="plane-strain-stresses-result-display"></a>

> **Source**: [Plane Strain Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36003113196441)
>
> **`CURRENT_MODE`**: `"PlaneStrainStresses"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `OPTIONS.SURFACE`, `TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`, `TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`, `TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`, `TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Plane Strain Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Plate Force Options | `"OPTIONS"` | Object | - | Optional |
| (1) | └ Coordinate System Options | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ Coordinate System · User Coord System: "UCS" · Local Coord System: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ User Coordinate System Name <strong>· </strong>When "TYPE" is UCS / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ Print UCS Axis <strong>· </strong>When "TYPE" is UCS / Show the UCS axis: true / Hide the UCS axis: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ Result Type Options | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ Average Calculation Method · Element Forces: "Element" · Average Nodal Forces: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ Average Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Vector Options | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ Display Positive Value of the Principal Forces in Vectors | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ Display Negative Value of the Principal Forces in Vectors | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ Vector Diagram Scale Factor Length | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ Vector Diagram Scale Factor Thickness | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Display Option Details | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ Cutting Diagram | `"CUTTING_DIAGRAM"` | Object | - | Optional |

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

### Python Example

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

## 19. Axisymmetric Stresses (Result Display)<a id="axisymmetric-stresses-result-display"></a>

> **Source**: [Axisymmetric Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36003190685209)
>
> **`CURRENT_MODE`**: `"AxisymmetricStresses"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `OPTIONS.SURFACE`, `TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`, `TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`, `TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`, `TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Axisymmetric Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Plate Force Options | `"OPTIONS"` | Object | - | Optional |
| (1) | └ Coordinate System Options | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ Coordinate System · User Coord System: "UCS" · Local Coord System: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ User Coordinate System Name <strong>· </strong>When "TYPE" is UCS / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ Print UCS Axis <strong>· </strong>When "TYPE" is UCS / Show the UCS axis: true / Hide the UCS axis: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ Result Type Options | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ Average Calculation Method · Element Forces: "Element" · Average Nodal Forces: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ Average Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Vector Options | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ Display Positive Value of the Principal Forces in Vectors | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ Display Negative Value of the Principal Forces in Vectors | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ Vector Diagram Scale Factor Length | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ Vector Diagram Scale Factor Thickness | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Display Option Details | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |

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

### Python Example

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

## 20. Solid Stresses (Result Display)<a id="solid-stresses-result-display"></a>

> **Source**: [Solid Stresses - Result Display ↗](https://support.midasuser.com/hc/en-us/articles/36004183629209)
>
> **`CURRENT_MODE`**: `"SolidStresses"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `OPTIONS.SURFACE`, `TYPE_OF_DISPLAY.CONTOUR.NUM_OF_COLOR`, `TYPE_OF_DISPLAY.CONTOUR.COLOR_TYPE`, `TYPE_OF_DISPLAY.CONTOUR.GRADIENT_FILL`, `TYPE_OF_DISPLAY.CONTOUR.CONTOUR_FILL`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Solid Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Static Load: "ST" · Construction Stage: "CS" · Response Spectrum: "RS" · Time History: "TH" · Moving Load: "MV" · Settlement: "SM" · Load Combinations: "CB" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Step of Load Case | `"STEP_INDEX"` | Integer | - | **Required** |
| 3 | Plate Force Options | `"OPTIONS"` | Object | - | Optional |
| (1) | └ Coordinate System Options | `"LOCAL_UCS"` | Object | - | Optional |
| i. | 　　└ Coordinate System · User Coord. System: "UCS" · Local Coord. System: "Local" | `"TYPE"` | String | "UCS" | Optional |
| ii. | 　　└ User Coordinate System Name <strong>· </strong>When "TYPE" is UCS / "Current UCS" | `"UCS_NAME"` | String | "Current UCS" | Optional |
| iii. | 　　└ Print UCS Axis <strong>· </strong>When "TYPE" is UCS / Show the UCS axis: true / Hide the UCS axis: false | `"OPT_PRINT_UCS_AXIS"` | Boolean | true | Optional |
| (2) | └ Result Type Options | `"AVERAGE_NODAL"` | Object | - | Optional |
| i. | 　　└ Average Calculation Method · Element Forces: "Element" · Average Nodal Forces: "Avg.Nodal" | `"TYPE"` | String | "Element" | Optional |
| ii. | 　　└ Average Nodal Active Only · When "TYPE" is Avg.Nodal | `"OPT_ACTIVE_ONLY"` | Boolean | false | Optional |
| 4 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name <strong>· </strong>UCS / "Sig-xx", "Sig-yy", "Sig-zz" / "Sig-xy", "Sig-yz", "Sig-xz" / "Sig-p1" / "Sig-p2" / "Sig-p3" / "Max-Shear" / "Sig-eff" / "Sig-pmax" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Vector Options | `"VECTOR_OPTION"` | Object | - | Optional |
| i. | 　　└ Display Positive Value of the Principal Forces in Vectors | `"OPT_POSITIVE"` | Boolean | true | Optional |
| ii. | 　　└ Display Negative Value of the Principal Forces in Vectors | `"OPT_NEGATIVE"` | Boolean | false | Optional |
| iii. | 　　└ Vector Diagram Scale Factor Length | `"SCALE_FACTOR_LENGTH"` | Number | 1 | Optional |
| iv. | 　　└ Vector Diagram Scale Factor Thickness | `"SCALE_FACTOR_THICKNESS"` | Integer | 1 | Optional |
| 5 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Deformation Details | `"DEFORM"` | Object | - | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (6) | └ Symmetric Model Mirror Detail | `"MIRRORED"` | Object | - | Optional |
| (7) | └ Display Option Details | `"DISP_OPT"` | Object | - | Optional |
| (8) | └ Yield Point | `"YIELD_POINT"` | Object | - | Optional |
| (9) | └ Cutting Plane Detail Dialog | `"CUTTING_PLANE"` | Object | - | Optional |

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

### Python Example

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

## 21. Reactions (Moving Tracer Display)<a id="reactions-moving-tracer-display"></a>

> **Source**: [Reactions - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004234384665)
>
> **`CURRENT_MODE`**: `"MVLTRC_Reactions"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`, `TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "MVLTRC_Reactions" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Moving Load: "MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Select Support Node Number | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "FX", "FY", "FZ" · "MX", "MY", "MZ" · "Mb" | `"COMP"` | String | "FX" | Optional |
| (2) | └ Node Local Axis · Local Coord System: true · Global Coord System: false | `"OPT_LOCAL_CHECK"` | Boolean | false | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Applied Loads (Moving Load Tracer Detail) | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ Include Impact Factor | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python Example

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

## 22. Displacements (Moving Tracer Display)<a id="displacements-moving-tracer-display"></a>

> **Source**: [Displacements - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004334029593)
>
> **`CURRENT_MODE`**: `"MVLTRC_Displacements"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`, `TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "MVLTRC_Displacements" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Moving Load: "MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Select Support Node Number | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "DX", "DY", "DZ" · "RX", "RY", "RZ" · "RW" | `"COMP"` | String | "DX" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Applied Loads (Moving Load Tracer Detail) | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ Include Impact Factor | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python Example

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

## 23. Truss Forces (Moving Tracer Display)<a id="truss-forces-moving-tracer-display"></a>

> **Source**: [Truss Forces - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004378825497)
>
> **`CURRENT_MODE`**: `"MVLTRC_TrussForces"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`, `TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "MVLTRC_Truss Forces" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Moving Load: "MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Select Support Node Number | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Applied Loads (Moving Load Tracer Detail) | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ Include Impact Factor | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python Example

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

## 24. Beam Forces/Moments (Moving Tracer Display)<a id="beam-forces-moments-moving-tracer-display"></a>

> **Source**: [Beam Forces/Moments - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004453575193)
>
> **`CURRENT_MODE`**: `"MVLTRC_BeamForces/Moments"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`, `TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "MVLTRC_Beam Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Moving Load: "MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Select Support Node Number | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "FX", "FY", "FZ" · "MX", "MY", "MZ" · "Mb", "Mt", "Mw" | `"COMP"` | String | "FX" | Optional |
| (2) | └ Parts · "i" · "1/4" · "1/2" · "3/4" · "j" | `"PART"` | String | "i" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Applied Loads (Moving Load Tracer Detail) | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ Include Impact Factor | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python Example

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

## 25. Plate Forces/Moments (Moving Tracer Display)<a id="plate-forces-moments-moving-tracer-display"></a>

> **Source**: [Plate Forces/Moments - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36004497508505)
>
> **`CURRENT_MODE`**: `"MVLTRC_PlateForces/Moments"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.APPLIED_LOADS.SCALE_FACTOR`, `TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "MVLTRC_Plate Forces/Moments" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Moving Load: "MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Select Support Node Number | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "Fxx", "Fyy", "Fxy" · "Mxx", "Myy", "Mxy" · "Vxx", "Vyy" | `"COMP"` | String | "Fxx" | Optional |
| (2) | └ Parts · "cent." · "i" · "j" · "k" · "l" | `"PART"` | String | "i" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Applied Loads (Moving Load Tracer Detail) | `"APPLIED_LOADS"` | Object | - | Optional |
| (4) | └ Include Impact Factor | `"OPT_INCLUDE_IMPACT_FACTOR"` | Boolean | false | Optional |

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

### Python Example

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

## 26. Beam Stresses (Moving Tracer Display)<a id="beam-stresses-moving-tracer-display"></a>

> **Source**: [Beam Stresses - Moving Tracer Display ↗](https://support.midasuser.com/hc/en-us/articles/36005757391385)
>
> **`CURRENT_MODE`**: `"MVLTRC_BeamStresses"`
>
> ⚠️ Keys present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.APPLIED_LOADS.OPT_LOAD_VALUES`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_TYPE`, `TYPE_OF_DISPLAY.APPLIED_LOADS.VALUE_DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "MVLTRC_Beam Stresses" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Load Case · Moving Load: "MV" | `"TYPE"` | String | - | **Required** |
| (2) | └ Load Type · Envelop Max: "Max" · Envelop Min: "Min" · Envelop Abs Max: "All" | `"MINMAX"` | String | "Max" | Optional |
| (3) | └ Load Name | `"NAME"` | String | - | **Required** |
| (4) | └ Select Support Node Number | `"KEY_NODE_ELEM"` | Integer | - | **Required** |
| (5) | └ Scale factor | `"SCALE_FACTOR"` | Number | 1 | Optional |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "1 (-y, +z)" · "2 (+y, +z)" · "3 (+y, -z)" · "4 (-y, -z)" | `"COMP"` | String | "1 (-y, +z)" | Optional |
| (2) | └ Parts · "i" · "1/4" · "1/2" · "3/4" · "j" | `"PART"` | String | "i" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |
| (2) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (3) | └ Applied Loads (Moving Load Tracer Detail) | `"APPLIED_LOADS"` | Object | - | Optional |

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

### Python Example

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

## 27. Vibration Mode Shapes (Mode Shapes Display)<a id="vibration-mode-shapes-mode-shapes-display"></a>

> **Source**: [Vibration Mode Shapes - Mode Shapes Display ↗](https://support.midasuser.com/hc/en-us/articles/36005864558617)
>
> **`CURRENT_MODE`**: `"VibrationModeShapes"`
>
> ⚠️ Key present in the example but not in the Specifications table: `TYPE_OF_DISPLAY.VALUES.DECIMAL_PT`

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Vibration Mode Shapes" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Mode Number | `"NAME"` | String | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "Md-X", "Md-Y", "Md-Z" · "Md-XY", "Md-YZ", "Md-XZ" · "Md-XYZ" | `"COMP"` | String | "Md-XYZ" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Mode Shape | `"MODE_SHAPE"` | Object |  | Optional |
| (2) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |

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

### Python Example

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

## 28. Buckling Mode Shapes (Mode Shapes Display)<a id="buckling-mode-shapes-mode-shapes-display"></a>

> **Source**: [Buckling Mode Shapes - Mode Shapes Display ↗](https://support.midasuser.com/hc/en-us/articles/36005908557465)
>
> **`CURRENT_MODE`**: `"Buckling Mode Shapes"`
>
> ⚠️ `"COUNTOUR"` in the official example was judged to be a typo of `"CONTOUR"` and was corrected in the example.

### Specifications

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Result Graphic Mode · "Buckling Mode Shapes" | `"CURRENT_MODE"` | String | - | **Required** |
| 2 | Load Case and Combinations | `"LOAD_CASE_COMB"` | Object | - | **Required** |
| (1) | └ Mode Number | `"NAME"` | String | - | **Required** |
| 3 | Components | `"COMPONENTS"` | Object | - | Optional |
| (1) | └ Components Name · "Md-X", "Md-Y", "Md-Z" · "Md-XY", "Md-YZ", "Md-XZ" · "Md-XYZ" | `"COMP"` | String | "Fxx" | Optional |
| 4 | Type of Display ¹⁾ | `"TYPE_OF_DISPLAY"` | Object | - | Optional |
| (1) | └ Mode Shape | `"MODE_SHAPE"` | Boolean | false | Optional |
| (2) | └ Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |
| (3) | └ Values Output Details | `"VALUES"` | Object | - | Optional |
| (4) | └ Legend Details | `"LEGEND"` | Object | - | Optional |
| (5) | └ Contour Details | `"CONTOUR"` | Object | - | Optional |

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

### Python Example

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

## Common Items for Heat of Hydration Result Modes (Sections 29~33)<a id="hydration-result-common"></a>

Heat of hydration analysis results are displayed as **graphics in the model window (contours, etc.)**, not as tables. The heat of hydration result modes in sections 29~33 are requested through the same `view/RESULTGRAPHIC` endpoint as the other result modes, and the request structure reuses the **RESULTGRAPHIC structure of chapter 301** as-is. The heat of hydration result **tables** (`post/TABLE`) are in [chapter 405 group E](.././405_POST_TH_HY_Pushover.md#group-e).

### Input URI

```
{base url}/view/RESULTGRAPHIC
```

### Active Methods

`POST`

### Common Request Structure

| No. | Description | Key | Value Type | Remarks |
|-----|------|-----|-----------|------|
| 1 | Result graphic mode (value per endpoint, see each section) | `"CURRENT_MODE"` | String | **Required** |
| 2 | Load case/combination | `"LOAD_CASE_COMB"` | Object | — |
| 2-1 | └ Heat of hydration step index | `LOAD_CASE_COMB.STEP_INDEX` | Integer | Heat of hydration analysis step |
| 3 | Options (some modes) | `"OPTIONS"` | Object | Used in Stress mode |
| 3-1 | └ Coordinate system (`"UCS"` / `"Local"`) | `OPTIONS.LOCAL_UCS.TYPE` | String | — |
| 3-2 | └ Stress calculation method (`"Element"` / `"Avg.Nodal"`) | `OPTIONS.AVERAGE_NODAL.TYPE` | String | — |
| 4 | Components (some modes) | `"COMPONENTS"` | Object | Stress and Displacements modes |
| 4-1 | └ Component name | `COMPONENTS.COMP` | String | Enum per mode |
| 5 | Vector options (when `COMP` is `"Vector"`) | `"VECTOR_OPTION"` | Object | — |
| 5-1 | └ Vector diagram scale | `VECTOR_OPTION.SCALE_FACTOR_LENGTH` | Number | — |
| 6 | Type of display (contour/deform/legend, etc.; see chapter 301) | `"TYPE_OF_DISPLAY"` | Object | — |

> **Note:** For the detailed child keys of `TYPE_OF_DISPLAY` (`CONTOUR`, `VALUES`, `LEGEND`, `DEFORM`, `MIRRORED`, `CUTTING_PLANE`, `ISO_SURFACE`, etc.), see the **chapter 301 `/view/RESULTGRAPHIC`** manual. The examples below use the default contour (`CONTOUR`) settings.

### Common Response Structure

RESULTGRAPHIC is a command that refreshes the graphic display, so the response is a refresh message rather than result data (same as chapter 301).

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

---

## 29. Stress (Heat of Hydration Display)<a id="stress-heat-of-hydration-display"></a>

> **Function:** Displays the **Stress** results of a heat of hydration analysis at the specified step as contours/vectors.

- `CURRENT_MODE`: `"HY_STRESS"`
- `COMPONENTS.COMP` enum: `"Sig-XX"`, `"Sig-YY"`, `"Sig-ZZ"`, `"Sig-XY"`, `"Sig-YZ"`, `"Sig-XZ"`, `"Sig-P1"`, `"Sig-P2"`, `"Sig-P3"`, `"Tresca"`, `"Sig-EFF"`, `"Sig-Pmax"`, `"Sig-xx"`, `"Sig-yy"`, `"Sig-zz"`, `"Sig-xy"`, `"Sig-yz"`, `"Sig-xz"`, `"Vector"`

### Request / Response JSON

**POST Request Body — Stress Contour (Sig-XX)**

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

**POST Request Body — Stress Vector**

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

### Python Example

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

## 30. Temperature (Heat of Hydration Display)<a id="temperature-heat-of-hydration-display"></a>

> **Function:** Displays the **Temperature** distribution of a heat of hydration analysis at the specified step as contours.

- `CURRENT_MODE`: `"HY_TEMPERATURE"`
- Only the step (`STEP_INDEX`) is specified, without components (`COMPONENTS`).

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

### Python Example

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

## 31. Displacements (Heat of Hydration Display)<a id="displacements-heat-of-hydration-display"></a>

> **Function:** Displays the **Displacements** of a heat of hydration analysis by component at the specified step.

- `CURRENT_MODE`: `"HY_DISPLACEMENTS"`
- `COMPONENTS.COMP` enum: `"DX"`, `"DY"`, `"DZ"`, `"RX"`, `"RY"`, `"RZ"`, `"DXY"`, `"DYZ"`, `"DXZ"`, `"DXYZ"`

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

### Python Example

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

## 32. Allowable Tensile Stress (Heat of Hydration Display)<a id="allowable-tensile-stress-heat-of-hydration-display"></a>

> **Function:** Displays the **Allowable Tensile Stress** of a heat of hydration analysis at the specified step as contours.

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

### Python Example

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
**Additional fields from the OM source — Allowable Tensile Stress - Heat of Hydration Display ([36006326138521](https://support.midasuser.com/hc/en-us/articles/36006326138521))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 33. Crack Ratio (Heat of Hydration Display)<a id="crack-ratio-heat-of-hydration-display"></a>

> **Function:** Displays the **Crack Ratio** of a heat of hydration analysis at the specified step as contours. Used to evaluate the risk of cracking due to thermal stress.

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

### Python Example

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
**Additional fields from the OM source — Crack Ratio - Heat of Hydration Display ([36006358418713](https://support.midasuser.com/hc/en-us/articles/36006358418713))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | Display Undeformed Shape | `"UNDEFORMED"` | Boolean | false | Optional |

<!-- /om-fields -->

