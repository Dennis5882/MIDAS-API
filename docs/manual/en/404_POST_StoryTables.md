# 404. POST – Analysis Story Tables (Story Result Tables)

> **Unofficial reference translation** of [404_POST_StoryTables.md](../404_POST_StoryTables.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Products:** MIDAS Gen NX (primary) · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/49511531295257)

This part covers **17 story-level result tables** for building analysis. It includes the story results needed for seismic design: Story Drift, story drift ratio, Story Displacement, story shear (response spectrum), shear force coefficient, mode shape, shear force ratio, Eccentricity, Overturning Moment, story axial force sum, Stability Coefficient, Torsional Irregularity, torsional amplification factor, stiffness irregularity (soft story), strength irregularity (weak story), plan regularity criteria, design story shear check, and weight irregularity check. All endpoints use the **common URI `{base url}/post/TABLE`** and support only the `POST` method. The `TABLE_TYPE` value in the request body's `"Argument"` object determines the table type.

---

## Common Items<a id="common"></a>

### Input URI (common to story result tables)

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### Common Request Structure and Parameters

The same extended structure as the analysis result tables (chapter 402), supporting `UNIT`, `STYLES`, `COMPONENTS`, `NODE_ELEMS`, `LOAD_CASE_NAMES`, `OPT_CS`, and `STAGE_STEP`. **The parameter table below applies to all 17 tables**; each section describes only its `TABLE_TYPE` enum, response `HEAD` columns, and a representative example.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Table Name | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | Result Table Type | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | Result Table Save Path | `"EXPORT_PATH"` | String | — | Optional |
| 4 | Response Unit Setting | `"UNIT"` | Object | System | Optional |
| 4-1 | └ Force | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ Length | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ Heat | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ Temperature | `UNIT.TEMP` | String | — | Optional |
| 5 | Response Number Format | `"STYLES"` | Object | System | Optional |
| 5-1 | └ Number format · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ Decimal places (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | Components of Result Table | `"COMPONENTS"` | Array [String] | All | Optional |
| 7 | Node / Element No. Input | `"NODE_ELEMS"` | Object | All | Optional |
| 7-1 | Method 1: specify each ID (e.g. `[101, 102, 103]`) | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 7-2 | Method 2: specify an ID range (e.g. `"101 to 105"`) | `NODE_ELEMS.TO` | String | — | Optional |
| 7-3 | Method 3: specify a structure group name (e.g. `"SG1"`) | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |
| 8 | Load Name & Type | `"LOAD_CASE_NAMES"` | Array [String] | All | Optional |
| 9 | Activation - Construction Stage Step | `"OPT_CS"` | Boolean | `false` (as listed) | Optional |
| 10 | Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |

> ⚠️ **`OPT_CS` has 3 states — omitting it and `false` behave differently (confirmed 2026-09-15).** `true` switches to Construction Stage (first stage) and returns CS results, `false` switches to PostCS (final stage) and returns Post results, and **omitting the field keeps the current view mode** and returns the matching results. In other words, sending `false` explicitly is not the same as not sending it. For the source basis and the Default column mismatch, see the note on the same item in the [chapter 402 common parameter table](.././402_POST_AnalysisResult_1.md#common-request).

**`LOAD_CASE_NAMES` Suffix Rules**

| Load type | Notation |
|-----------|------|
| Static load case | `NAME(ST)` |
| General combination | `NAME(CB)` / `NAME(CB:all)` / `NAME(CB:max)` / `NAME(CB:min)` |
| Construction stage | `NAME(CS)` |
| Response spectrum | `NAME(RS)` |
| Moving load | `NAME(MV:all)` / `NAME(MV:max)` / `NAME(MV:min)` |
| Settlement load | `NAME(SM:all)` / `NAME(SM:max)` / `NAME(SM:min)` |

> **Note:** `OPT_CS` and `STAGE_STEP` are used to query Construction Stage results. `STAGE_STEP` items take the form `"CS1:001(first)"` or `"CS1:002(last)"`.

> **Load notes for story result tables:** story result tables generally use `LOAD_CASE_NAMES` of static seismic load `(ST)`, response spectrum `(RS)`, and Load Combination `(CB)` types. In particular, **response-spectrum-based tables (Story Shear Force (R.S.), Story Shear Force Coefficient (R.S.), Story Mode Shape)** require an `(RS)` Load Case to be defined and analyzed; without it, `DATA` is returned empty.

### Common Response Structure

```json
{
  "<TABLE_NAME>": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

---

## Table List<a id="tables"></a>

| No. | Table | `TABLE_TYPE` |
|-----|--------|--------------|
| 1 | [Story Drift](#story-drift) | `STORY_DRIFT_X` / `STORY_DRIFT_Y` / `STORY_DRIFT_COMB` |
| 2 | [Story Displacement](#story-displacement) | `STORY_DISPLACEMENT_X` / `STORY_DISPLACEMENT_Y` / `STORY_DISPLACEMENT_COMB` |
| 3 | [Story Shear Force (R.S. Analysis)](#story-shear-force-r-s-analysis) | `STORY_SHEAR_FOR_RS` |
| 4 | [Story Shear Force Coefficient (R.S. Analysis)](#story-shear-force-coefficient-r-s-analysis) | `STORY_SHEAR_FORCE_COEFFICIENT` |
| 5 | [Story Mode Shape](#story-mode-shape) | `STORY_MODE_SHAPE` |
| 6 | [Story Shear Force Ratio](#story-shear-force-ratio) | `STORY_SHEAR_FORCE_RATIO` |
| 7 | [Story Eccentricity](#story-eccentricity) | `STORY_ECNTRICITY` |
| 8 | [Overturning Moment](#overturning-moment) | `OVERTURNING_MOMENT` |
| 9 | [Story Axial Force Sum](#story-axial-force-sum) | `STORY_AXIAL_FORCE_SUM` |
| 10 | [Story Stability Coefficient](#story-stability-coefficient) | `STORY_STABILITY_COEFFICIENT_X` / `STORY_STABILITY_COEFFICIENT_Y` |
| 11 | [Torsional Irregularity Check](#torsional-irregularity-check) | `TORSIONAL_IRREGULARITY_X` / `TORSIONAL_IRREGULARITY_Y` |
| 12 | [Torsional Amplification Factor](#torsional-amplification-factor) | `TORSIONAL_AMPLIFICATION_FACTOR_X` / `TORSIONAL_AMPLIFICATION_FACTOR_Y` |
| 13 | [Stiffness Irregularity Check (Soft Story)](#stiffness-irregularity-check-soft-story) | `STIFFNESS_IRREGULARITY_X` / `STIFFNESS_IRREGULARITY_Y` |
| 14 | [Capacity Irregularity Check (Weak Story)](#capacity-irregularity-check-weak-story) | `CAPACITY_IRREGULARITY` |
| 15 | [Criteria for Regularity in Plan](#criteria-for-regularity-in-plan) | `CRITERIA_FOR_REGULARITY_IN_PLAN` |
| 16 | [Ultimate Story Shear For Check](#ultimate-story-shear-for-check) | `ULTIMATE_STORY_SHEAR_FORCE_CHECK` |
| 17 | [Weight Irregularity Check](#weight-irregularity-check) | `WEIGHT_IRREGULARITY_X` / `WEIGHT_IRREGULARITY_Y` |

---

## 1. Story Drift<a id="story-drift"></a>

> **Function:** Extracts the Story Drift and Story Drift Ratio of each story. For the X/Y directions and the combination (Combined), it also reports whether the allowable story drift ratio is exceeded (OK/NG), for story drift checks in seismic design.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_DRIFT_X"` | X-direction story drift |
| `"STORY_DRIFT_Y"` | Y-direction story drift |
| `"STORY_DRIFT_COMB"` | Combined story drift (detailed, including all directions/selected nodes) |

### Response HEAD

**`STORY_DRIFT_X`**

```json
["Index", "Load Case", "Story", "Story Height", "P-Delta Incremental Factor", "Allowable Story Drift Ratio", "Maximum Drift of All Vertical Elements/Node", "Maximum Drift of All Vertical Elements/Story Drift", "Maximum Drift of All Vertical Elements/Modified Drift", "Maximum Drift of All Vertical Elements/Story Drift Ratio", "Maximum Drift of All Vertical Elements/Remark", "Drift at the Center of Mass/Story Drift", "Drift at the Center of Mass/Modified Drift", "Drift at the Center of Mass/Drift Factor", "Drift at the Center of Mass/Story Drift Ratio", "Drift at the Center of Mass/Remark"]
```

**`STORY_DRIFT_Y`**

```json
["Index", "LoadCase", "Story", "StoryHeight", "P-DeltaIncrementalFactor", "AllowableStoryDriftRatio", "MaximumDriftofAllVerticalElements/Node", "MaximumDriftofAllVerticalElements/StoryDrift", "MaximumDriftofAllVerticalElements/ModifiedDrift", "MaximumDriftofAllVerticalElements/StoryDriftRatio", "MaximumDriftofAllVerticalElements/Remark", "DriftattheCenterofMass/StoryDrift", "DriftattheCenterofMass/ModifiedDrift", "DriftattheCenterofMass/DriftFactor", "DriftattheCenterofMass/StoryDriftRatio", "DriftattheCenterofMass/Remark"]
```

**`STORY_DRIFT_COMB`**

> ⚠️ Confirmed 2026-08-26 (article id `49511531295257`): in the previous version, the HEAD below was missing the entire "Shear-Weighted Average Drift of Vertical Elements" block (5 columns), and some `Remark`/`Node` columns were placed in the wrong block (an authoring error in this repository, not a typo in the official text). Corrected based on the official Response example (37 columns).

```json
["Index", "Load Case", "Story", "Story Height", "P-Delta Incremental Factor", "Allowable Story Drift Ratio", "Maximum Drift of All Vertical Elements/Node", "Maximum Drift of All Vertical Elements/Story Drift", "Maximum Drift of All Vertical Elements/Modified Drift", "Maximum Drift of All Vertical Elements/Story Drift Ratio", "Maximum Drift of All Vertical Elements/Remark", "Drift at the Center of Mass/Story Drift", "Drift at the Center of Mass/Modified Drift", "Drift at the Center of Mass/Drift Factor", "Drift at the Center of Mass/Story Drift Ratio", "Drift at the Center of Mass/Remark", "Average Drift of Vertical Elements/Story Drift", "Average Drift of Vertical Elements/Modified Drift", "Average Drift of Vertical Elements/Drift Factor", "Average Drift of Vertical Elements/Story Drift Ratio", "Average Drift of Vertical Elements/Remark", "Drift of a Vertical Line on Selected Node/Node", "Drift of a Vertical Line on Selected Node/Story Drift", "Drift of a Vertical Line on Selected Node/Modified Drift", "Drift of a Vertical Line on Selected Node/Drift Factor", "Drift of a Vertical Line on Selected Node/Story Drift Ratio", "Drift of a Vertical Line on Selected Node/Remark", "Average Drift of Vertical Lines on Selected Nodes/Story Drift", "Average Drift of Vertical Lines on Selected Nodes/Modified Drift", "Average Drift of Vertical Lines on Selected Nodes/Drift Factor", "Average Drift of Vertical Lines on Selected Nodes/Story Drift Ratio", "Average Drift of Vertical Lines on Selected Nodes/Remark", "Shear-Weighted Average Drift of Vertical Elements/Story Drift", "Shear-Weighted Average Drift of Vertical Elements/Modified Drift", "Shear-Weighted Average Drift of Vertical Elements/Drift Factor", "Shear-Weighted Average Drift of Vertical Elements/Story Drift Ratio", "Shear-Weighted Average Drift of Vertical Elements/Remark"]
```

### `ADDITIONAL` — Story Drift Detail Settings (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. It controls the allowable story drift ratio check method (Method 1/2) and the additional calculation methods for the combination (Comb) table.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ Story drift ratio check parameters | `ADDITIONAL.SET_STORY_DRIFT_PARAMS` | Object | — | Optional |
| 1-1-1 | 　　└ Check method: `true`=Method 1 (response modification factor), `false`=Method 2 (deflection amplification factor) | `SET_STORY_DRIFT_PARAMS.RESPONSE_MOD_FACTOR_CHECK` | Boolean | `false` | Optional |
| 1-1-2 | 　　└ (Method 1) Response modification factor value — only when `RESPONSE_MOD_FACTOR_CHECK: true` | `SET_STORY_DRIFT_PARAMS.RESPONSE_MOD_FACTOR_VALUE` | Number | `1` | Optional |
| 1-1-3 | 　　└ (Method 2) Deflection amplification factor (Cd) — only when `RESPONSE_MOD_FACTOR_CHECK: false` | `SET_STORY_DRIFT_PARAMS.DEFLECTION_AMPL_FACTOR_VALUE` | Number | `1` | Optional |
| 1-1-4 | 　　└ (Method 2) Importance factor | `SET_STORY_DRIFT_PARAMS.IMPORTANCE_FACTOR_VALUE` | Number | `1.5` | Optional |
| 1-1-5 | 　　└ Scale factor | `SET_STORY_DRIFT_PARAMS.SCALE_FACTOR_VALUE` | Number | `1` | Optional |
| 1-1-6 | 　　└ Allowable story drift ratio | `SET_STORY_DRIFT_PARAMS.ALLOWABLE_RATIO` | Number | `0.015` | Optional |
| 1-1-7 | 　　└ List of vertical load combinations for the P-Delta check | `SET_STORY_DRIFT_PARAMS.LCOMS` | Array [Object] | — | Optional |
| 1-1-7-1 | 　　　　└ Load Case name / factor | `LCOMS[].NAME` / `LCOMS[].FACTOR` | String / Number | — | Optional |
| 1-1-8 | 　　└ Beta value settings | `SET_STORY_DRIFT_PARAMS.BETA` | Object | — | Optional |
| 1-1-8-1 | 　　　　└ Method: `"FIXED"` (fixed at 1.0) / `"USER"` (user input per story) | `BETA.FIX_USER_CHECK` | String | `"FIXED"` | Optional |
| 1-1-8-2 | 　　　　└ Start/end story of application — only when `FIX_USER_CHECK: "USER"` | `BETA.NAME_FROM` / `BETA.NAME_TO` | String | — | Optional |
| 1-1-8-3 | 　　　　└ User-defined Beta values — only when `FIX_USER_CHECK: "USER"` | `BETA.VALUE` | Number | `0` | Optional |
| 1-2 | └ (`STORY_DRIFT_COMB` only) Additional calculation method selection | `ADDITIONAL.SET_STORY_DRIFT_CALCULATION_METHOD` | Object [String] | `DRIFT_AT_THE_CENTER_OF_MASS` | Optional |
| 1-2-1 | 　　└ Center of mass displacement | `SET_STORY_DRIFT_CALCULATION_METHOD.DRIFT_AT_THE_CENTER_OF_MASS` | Boolean | `true` | Optional |
| 1-2-2 | 　　└ Average displacement of vertical elements | `SET_STORY_DRIFT_CALCULATION_METHOD.AVERAGE_DRIFT_OF_VERTICAL_ELEMENTS` | Boolean | `false` | Optional |
| 1-2-3 | 　　└ Vertical line displacement based on a selected node (X_DIR/Y_DIR/COMBINED **Required**) | `SET_STORY_DRIFT_CALCULATION_METHOD.DRIFT_OF_A_VERTICAL_LINE_ON_SELECTED_NODE` | Object | — | Optional |
| 1-2-4 | 　　└ Average vertical line displacement based on selected nodes (multiple) (X_DIR/Y_DIR/COMBINED arrays, **Required**) | `SET_STORY_DRIFT_CALCULATION_METHOD.AVERAGE_DRIFT_OF_VERTICAL_LINES_ON_SELECTED_NODES` | Object | — | Optional |
| 1-2-5 | 　　└ Shear-weighted average displacement | `SET_STORY_DRIFT_CALCULATION_METHOD.SHEAR_WEIGHTED_AVERAGE_DRIFT_OF_VERTICAL_ELEMENTS` | Boolean | `false` | Optional |

> ℹ️ **Reflects the 2026-07-29 official correction:** previously the direction Key was inconsistent between the Specifications table (`X_DIR`) and the request example (`X-DIR`), and the Value type of `AVERAGE_DRIFT_OF_VERTICAL_LINES_ON_SELECTED_NODES` was wrongly listed as `Array [Object]`. The official document corrected both items (unified to `X_DIR`, type changed to `Object`), and the example below was updated accordingly.

**Request example — with `ADDITIONAL` (Comb)**

```json
{
  "Argument": {
    "TABLE_TYPE": "STORY_DRIFT_COMB",
    "LOAD_CASE_NAMES": ["RX(RS)", "RY(RS)"],
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "ADDITIONAL": {
      "SET_STORY_DRIFT_PARAMS": {
        "RESPONSE_MOD_FACTOR_CHECK": true,
        "RESPONSE_MOD_FACTOR_VALUE": 3,
        "SCALE_FACTOR_VALUE": 4.0,
        "ALLOWABLE_RATIO": 0.03
      },
      "SET_STORY_DRIFT_CALCULATION_METHOD": {
        "DRIFT_AT_THE_CENTER_OF_MASS": true,
        "AVERAGE_DRIFT_OF_VERTICAL_ELEMENTS": true,
        "DRIFT_OF_A_VERTICAL_LINE_ON_SELECTED_NODE": { "X_DIR": 109 },
        "AVERAGE_DRIFT_OF_VERTICAL_LINES_ON_SELECTED_NODES": { "X_DIR": [262, 260] },
        "SHEAR_WEIGHTED_AVERAGE_DRIFT_OF_VERTICAL_ELEMENTS": true
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body — X-direction story drift**

```json
{
  "Argument": {
    "TABLE_NAME": "Story Drift(X)",
    "TABLE_TYPE": "STORY_DRIFT_X",
    "UNIT": { "FORCE": "kN", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["RX(RS)"]
  }
}
```

**POST Response Body — X-direction story drift**

```json
{
  "Story Drift(X)": {
    "FORCE": "kN",
    "DIST": "mm",
    "HEAD": ["Index", "Load Case", "Story", "Story Height", "P-Delta Incremental Factor", "Allowable Story Drift Ratio", "Maximum Drift of All Vertical Elements/Node", "Maximum Drift of All Vertical Elements/Story Drift", "Maximum Drift of All Vertical Elements/Modified Drift", "Maximum Drift of All Vertical Elements/Story Drift Ratio", "Maximum Drift of All Vertical Elements/Remark", "Drift at the Center of Mass/Story Drift", "Drift at the Center of Mass/Modified Drift", "Drift at the Center of Mass/Drift Factor", "Drift at the Center of Mass/Story Drift Ratio", "Drift at the Center of Mass/Remark"],
    "DATA": [
      ["1", "RX(RS)", "3F", "4000.000000", "1.000000", "0.020000", "21", "1.998633", "4.996583", "0.001249", "OK", "1.998633", "4.996583", "1.000000", "0.001249", "OK"]
    ]
  }
}
```

**POST Request Body — Combined story drift**

```json
{
  "Argument": {
    "TABLE_NAME": "Story Drift(Comb)",
    "TABLE_TYPE": "STORY_DRIFT_COMB",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["gLCB1(CB)"]
  }
}
```

**POST Response Body — Combined story drift**

> ⚠️ Confirmed 2026-08-26 (article id `49511531295257`): the previous example's HEAD column order and count differed from the actual ones and did not match the DATA values (37 columns). Replaced with the actual values from the official Response example.

```json
{
  "Story Drift(Comb)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Story Height", "P-Delta Incremental Factor", "Allowable Story Drift Ratio", "Maximum Drift of All Vertical Elements/Node", "Maximum Drift of All Vertical Elements/Story Drift", "Maximum Drift of All Vertical Elements/Modified Drift", "Maximum Drift of All Vertical Elements/Story Drift Ratio", "Maximum Drift of All Vertical Elements/Remark", "Drift at the Center of Mass/Story Drift", "Drift at the Center of Mass/Modified Drift", "Drift at the Center of Mass/Drift Factor", "Drift at the Center of Mass/Story Drift Ratio", "Drift at the Center of Mass/Remark", "Average Drift of Vertical Elements/Story Drift", "Average Drift of Vertical Elements/Modified Drift", "Average Drift of Vertical Elements/Drift Factor", "Average Drift of Vertical Elements/Story Drift Ratio", "Average Drift of Vertical Elements/Remark", "Drift of a Vertical Line on Selected Node/Node", "Drift of a Vertical Line on Selected Node/Story Drift", "Drift of a Vertical Line on Selected Node/Modified Drift", "Drift of a Vertical Line on Selected Node/Drift Factor", "Drift of a Vertical Line on Selected Node/Story Drift Ratio", "Drift of a Vertical Line on Selected Node/Remark", "Average Drift of Vertical Lines on Selected Nodes/Story Drift", "Average Drift of Vertical Lines on Selected Nodes/Modified Drift", "Average Drift of Vertical Lines on Selected Nodes/Drift Factor", "Average Drift of Vertical Lines on Selected Nodes/Story Drift Ratio", "Average Drift of Vertical Lines on Selected Nodes/Remark", "Shear-Weighted Average Drift of Vertical Elements/Story Drift", "Shear-Weighted Average Drift of Vertical Elements/Modified Drift", "Shear-Weighted Average Drift of Vertical Elements/Drift Factor", "Shear-Weighted Average Drift of Vertical Elements/Story Drift Ratio", "Shear-Weighted Average Drift of Vertical Elements/Remark"],
    "DATA": [
      ["1", "RX(RS)", "10F", "4.0000", "1.0000", "0.0300", "404", "0.0012", "0.0142", "0.0035", "OK", "0.0011", "0.0129", "1.0996", "0.0032", "OK", "0.0011", "0.0130", "1.0916", "0.0032", "OK", "397", "0.0011", "0.0131", "1.0787", "0.0033", "OK", "0.0011", "0.0136", "1.0428", "0.0034", "OK", "0.0049", "0.0587", "0.2411", "0.0147", "OK"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# 층간변위(X방향) 테이블 조회 — 허용 변위비 초과 여부(OK/NG) 확인
payload = {
    "Argument": {
        "TABLE_NAME": "Story Drift(X)",
        "TABLE_TYPE": "STORY_DRIFT_X",
        "UNIT": {"FORCE": "kN", "DIST": "mm"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["RX(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Story Drift(X)", {})
head = table.get("HEAD", [])

# 각 층의 최대 층간변위비와 판정(Remark) 출력
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    story = d["Story"]
    ratio = d["Maximum Drift of All Vertical Elements/Story Drift Ratio"]
    remark = d["Maximum Drift of All Vertical Elements/Remark"]
    print(f"{story}: 층간변위비={ratio}, 판정={remark}")
```

---

## 2. Story Displacement<a id="story-displacement"></a>

> **Function:** Extracts the maximum displacement, average displacement, and their ratio (Maximum/Average) of the nodes on each story. Used to check torsional behavior and story displacement distribution.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_DISPLACEMENT_X"` | X-direction story displacement |
| `"STORY_DISPLACEMENT_Y"` | Y-direction story displacement |
| `"STORY_DISPLACEMENT_COMB"` | Combined story displacement |

### Response HEAD

```json
["Index", "LoadCase", "Node", "Story", "Level", "StoryHeight", "MaximumDisplacement", "AverageDisplacement", "Maximum/Average"]
```

### Request / Response JSON

**POST Request Body — X-direction story displacement**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_DISPLACEMENT_X",
    "TABLE_TYPE": "STORY_DISPLACEMENT_X",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["RX(RS)"]
  }
}
```

**POST Response Body — X-direction story displacement**

```json
{
  "STORY_DISPLACEMENT_X": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "LoadCase", "Node", "Story", "Level", "StoryHeight", "MaximumDisplacement", "AverageDisplacement", "Maximum/Average"],
    "DATA": [
      ["1", "RX(RS)", "5004", "2F", "11.5000", "0.0000", "0.0070", "0.0070", "1.0000"],
      ["2", "RX(RS)", "47", "1F", "5.5000", "6.0000", "0.0031", "0.0030", "1.0283"]
    ]
  }
}
```

**POST Request Body — Combined story displacement**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_DISPLACEMENT_COMB",
    "TABLE_TYPE": "STORY_DISPLACEMENT_COMB",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["gLCB1(CB)"]
  }
}
```

**POST Response Body — Combined story displacement**

> ⚠️ Confirmed 2026-08-26 (article id `49511597474713`): the Response example was missing from the previous version, so the official example was added as is.

```json
{
  "STORY_DISPLACEMENT_COMB": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "LoadCase", "Node", "Story", "Level", "StoryHeight", "MaximumDisplacement", "AverageDisplacement", "Maximum/Average"],
    "DATA": [
      ["1", "gLCB1", "5004", "2F", "11.5000", "0.0000", "0.0076", "0.0073", "1.0442"],
      ["2", "gLCB1", "48", "1F", "5.5000", "6.0000", "0.0034", "0.0031", "1.1066"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 층 변위(Y방향) — 최대/평균 변위비로 비틀림 거동 확인
payload = {
    "Argument": {
        "TABLE_NAME": "STORY_DISPLACEMENT_Y",
        "TABLE_TYPE": "STORY_DISPLACEMENT_Y",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "LOAD_CASE_NAMES": ["RY(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_DISPLACEMENT_Y", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']} (Node {d['Node']}): Max/Avg={d['Maximum/Average']}")
```

---

## 3. Story Shear Force (R.S. Analysis)<a id="story-shear-force-r-s-analysis"></a>

> **Function:** From response spectrum (R.S.) analysis results, extracts each story's Inertia Force, shear force with/without spring reactions, Eccentricity, Story Force, and eccentric moment. **Requires an `(RS)` Load Case.**

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_SHEAR_FOR_RS"` | Response spectrum analysis story shear |

### Response HEAD

```json
["Index", "Story", "Level", "Spectrum", "Inertia Force/X", "Inertia Force/Y", "Shear Force/Spring Reactions/X", "Shear Force/Spring Reactions/Y", "Shear Force/Without Spring/X", "Shear Force/Without Spring/Y", "Shear Force/With Spring/X", "Shear Force/With Spring/Y", "Eccentricity", "Story Force", "Eccentric Moment"]
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_SHEAR_FOR_RS",
    "TABLE_TYPE": "STORY_SHEAR_FOR_RS",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["Rx(RS)"]
  }
}
```

**POST Response Body**

```json
{
  "STORY_SHEAR_FOR_RS": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "Spectrum", "Inertia Force/X", "Inertia Force/Y", "Shear Force/Spring Reactions/X", "Shear Force/Spring Reactions/Y", "Shear Force/Without Spring/X", "Shear Force/Without Spring/Y", "Shear Force/With Spring/X", "Shear Force/With Spring/Y", "Eccentricity", "Story Force", "Eccentric Moment"],
    "DATA": [
      ["1", "2F", "11.500000000000", "RX(RS)", "5.942538531202", "-1.613724870840", "0.000000000000", "0.000000000000", "94.786719429559", "19.670201963351", "94.786719429559", "19.670201963351", "0.000000000000", "5.942538531202", "0.000000000000"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 응답스펙트럼 층전단력 — (RS) 하중이 반드시 필요
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_SHEAR_FOR_RS",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["Rx(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_SHEAR_FOR_RS", {})
head = table.get("HEAD", [])
if not table.get("DATA"):
    print("결과 없음 — (RS) 하중케이스 정의/해석 여부를 확인하세요.")
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: Vx(With Spring)={d['Shear Force/With Spring/X']}")
```

---

## 4. Story Shear Force Coefficient (R.S. Analysis)<a id="story-shear-force-coefficient-r-s-analysis"></a>

> **Function:** Computes the Story Shear Force Coefficient in the X/Y directions from the story shear and cumulative Weight Sum of response spectrum analysis. **Requires an `(RS)` Load Case.**

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_SHEAR_FORCE_COEFFICIENT"` | Response spectrum analysis story shear force coefficient |

### Response HEAD

```json
["Index", "Story", "Spectrum", "Shear Force/X", "Shear Force/Y", "Weight Sum/X", "Weight Sum/Y", "Story Shear Force Coefficient/X", "Story Shear Force Coefficient/Y"]
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_SHEAR_FORCE_COEFFICIENT",
    "TABLE_TYPE": "STORY_SHEAR_FORCE_COEFFICIENT",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["Rx(RS)"]
  }
}
```

**POST Response Body**

```json
{
  "STORY_SHEAR_FORCE_COEFFICIENT": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Spectrum", "Shear Force/X", "Shear Force/Y", "Weight Sum/X", "Weight Sum/Y", "Story Shear Force Coefficient/X", "Story Shear Force Coefficient/Y"],
    "DATA": [
      ["1", "1F", "RX(RS)", "732.983113710330", "140.189527295489", "8235.050199781430", "8235.050199781430", "0.089007728663", "0.017023518241"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 층전단력계수(V/W) 조회
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_SHEAR_FORCE_COEFFICIENT",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["Rx(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_SHEAR_FORCE_COEFFICIENT", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: Cs,x={d['Story Shear Force Coefficient/X']}, Cs,y={d['Story Shear Force Coefficient/Y']}")
```

---

## 5. Story Mode Shape<a id="story-mode-shape"></a>

> **Function:** Extracts the displacement shape per mode (UX, UY, UZ, RX, RY, RZ) at the representative node of each story. Used to check story-level mode shapes and evaluate dynamic behavior. **Requires modal analysis (R.S.) results.**

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_MODE_SHAPE"` | Story mode shape |

### Response HEAD

```json
["Index", "Story", "Level", "X", "Y", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"]
```

### Dedicated Parameters — Mode Filter (2026-07-24 official update)

> ℹ️ The official manual documents a `"MODES"` request array that optionally filters the modes to query, which is reflected here. If not specified, all modes are returned.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Mode Number · "Mode + "#" " | `"MODES"` | Array [String] | All | Optional |

**Request example — with `MODES`**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_MODE_SHAPE",
    "TABLE_TYPE": "STORY_MODE_SHAPE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "MODES": ["Mode1", "Mode2"]
  }
}
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_MODE_SHAPE",
    "TABLE_TYPE": "STORY_MODE_SHAPE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 }
  }
}
```

**POST Response Body**

```json
{
  "STORY_MODE_SHAPE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "X", "Y", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "2F", "11.500000000000", "13.793310881566", "0.000000000000", "1", "-0.000000001120", "0.000000005610", "0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000135"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 층 모드 형상 — 1차 모드의 층별 UX/UY 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_MODE_SHAPE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 6}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_MODE_SHAPE", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    if d["Mode"] == "1":
        print(f"Mode1 {d['Story']}: UX={d['UX']}, UY={d['UY']}")
```

---

## 6. Story Shear Force Ratio<a id="story-shear-force-ratio"></a>

> **Function:** For each story, extracts the shear force per member type (Frame/Wall, etc.) and its share (Ratio) of the total story shear in two directions (Angle1/Angle2). Used to check shear force distribution by member.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_SHEAR_FORCE_RATIO"` | Story shear force ratio |

### Response HEAD

The `HEAD` array of the official response example starts with `Index`.

**HEAD (including Index)**

```json
["Index", "Story", "Level", "Load", "Type", "No", "Angle1", "Force1", "Ratio1", "Angle2", "Force2", "Ratio2"]
```

In addition to the `DATA` above, the response body includes a `"SUB_TABLES"` array summarizing story shear totals per member type. See the `SUB_TABLES` item below for details.

### `ADDITIONAL` — Angle and Target Story Settings (2026-07-24 official update)

> ℹ️ The official manual additionally documents a `"STORY_NAMES"` request array specifying target stories and an `"ADDITIONAL"` request object, which are reflected here. `ADDITIONAL.SET_ANGLE.ANGLE` is the reference angle for computing Angle1/Angle2 and is a **mandatory input (Required)** for this table.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Story Names | `"STORY_NAMES"` | Array [String] | All | Optional |
| 2 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 2-1 | └ Angle settings | `ADDITIONAL.SET_ANGLE` | Object | — | **Required** |
| 2-1-1 | 　　└ Angle1 input value (Angle2 = Angle1 + 90°) | `SET_ANGLE.ANGLE` | Number | — | **Required** |

**Request example — with `STORY_NAMES` / `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "STORY_SHEAR_FORCE_RATIO",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "LOAD_CASE_NAMES": ["EX(ST)"],
    "STORY_NAMES": ["2F"],
    "ADDITIONAL": {
      "SET_ANGLE": { "ANGLE": 33.5 }
    }
  }
}
```

### `SUB_TABLES` — Story Shear Total Sub-tables (2026-07-24 official update)

> ℹ️ The official manual additionally documents a `"SUB_TABLES"` array at the top level of the response body summarizing story shear totals per member type, which is reflected here. Each array element is an object keyed by the sub-table name, and each sub-table has its own `HEAD`/`DATA` structure.

| No. | Description | Key | Value Type | Remarks |
| --- | --- | --- | --- | --- |
| 1 | Sub-table list | `"SUB_TABLES"` | Array [Object] | Response only (Read Only) |
| 1-1 | └ Linearly summed story shear | `"LINEAR SUMMATION OF STORY SHEAR FORCE"` | Object | `HEAD`/`DATA` structure |
| 1-2 | └ Numerically summed story shear | `"NUMERICAL SUMMATION OF STORY SHEAR FORCE"` | Object | `HEAD`/`DATA` structure |

**`SUB_TABLES` sub-table HEAD** (rows with Type = `"Sum"` are member-type totals, and `Ratio1`/`Ratio2` are returned as empty strings)

```json
["Story", "Level", "Load", "Type", "No", "Angle1", "Force1", "Ratio1", "Angle2", "Force2", "Ratio2"]
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_SHEAR_FORCE_RATIO",
    "TABLE_TYPE": "STORY_SHEAR_FORCE_RATIO",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["EX(ST)"]
  }
}
```

**POST Response Body**

> ⚠️ Confirmed 2026-08-26 (article id `49512411760665`): the 2nd DATA row in the previous version was actually the Frame(Beam) total from the `SUB_TABLES` below, wrongly copied as if it were an individual row (`No`) (not a typo in the official text). Replaced with the actual 2nd row of the official example (No `135`).

```json
{
  "STORY_SHEAR_FORCE_RATIO": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "Load", "Type", "No", "Angle1", "Force1", "Ratio1", "Angle2", "Force2", "Ratio2"],
    "DATA": [
      ["1", "2F", "5.000000000000", "EX", "Frame(Beam)", "129", "33.500000000000", "28.665741744457", "0.007935020134", "123.500000000000", "-22.438153697157", "0.009384022933"],
      ["2", "2F", "5.000000000000", "EX", "Frame(Beam)", "135", "33.500000000000", "17.983888493963", "0.004978155408", "123.500000000000", "-14.838673083899", "0.006205789050"]
    ],
    "SUB_TABLES": [
      {
        "LINEAR SUMMATION OF STORY SHEAR FORCE": {
          "HEAD": ["Story", "Level", "Load", "Type", "No", "Angle1", "Force1", "Ratio1", "Angle2", "Force2", "Ratio2"],
          "DATA": [
            ["2F", "", "EX", "Frame(Beam)", "", "33.500000000000", "797.380554817400", "0.220724473589", "123.500000000000", "-544.234513929400", "0.227608261730"],
            ["2F", "", "EX", "Wall", "", "33.500000000000", "2815.180127076000", "0.779275526411", "123.500000000000", "-1846.867240428000", "0.772391738270"],
            ["2F", "", "EX", "Sum", "", "33.500000000000", "3612.560681894000", "", "123.500000000000", "-2391.101754358000", ""]
          ]
        }
      },
      {
        "NUMERICAL SUMMATION OF STORY SHEAR FORCE": {
          "HEAD": ["Story", "Level", "Load", "Type", "No", "Angle1", "Force1", "Ratio1", "Angle2", "Force2", "Ratio2"],
          "DATA": [
            ["2F", "", "EX", "Frame(Beam)", "", "33.500000000000", "797.380554817400", "0.220724473589", "123.500000000000", "-544.234513929400", "0.227608261730"],
            ["2F", "", "EX", "Wall", "", "33.500000000000", "2815.180127076000", "0.779275526411", "123.500000000000", "-1846.867240428000", "0.772391738270"],
            ["2F", "", "EX", "Sum", "", "33.500000000000", "3612.560681894000", "", "123.500000000000", "-2391.101754358000", ""]
          ]
        }
      }
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 층전단력 분담비 — 부재 유형별 분담률 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_SHEAR_FORCE_RATIO",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["EX(ST)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_SHEAR_FORCE_RATIO", {})
head = table.get("HEAD", [])  # 응답의 HEAD 기준으로 매핑
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d.get('Story')} {d.get('Type')}: Ratio1={d.get('Ratio1')}, Ratio2={d.get('Ratio2')}")
```

---

## 7. Story Eccentricity<a id="story-eccentricity"></a>

> **Function:** Extracts each story's Weight Center and Stiffness Center coordinates, eccentric distance (Ecc. Dist.), torsional stiffness, elastic radius (El. Radius), and eccentricity ratio (Ecc. Ratio). Used for torsion checks due to eccentricity.

> **Spelling note:** per the API specification, the `TABLE_TYPE` value of this table is `"STORY_ECNTRICITY"`, with **letters intentionally dropped (Ec**c**ent → Ecnt)**. Even though it looks like a typo, you must use exactly the string the API requires, `"STORY_ECNTRICITY"`.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_ECNTRICITY"` | Story eccentricity (use the spelling as is, per API specification) |

### Response HEAD

```json
["Index", "Story", "Level", "Weight Center/X", "Weight Center/Y", "Stiffness Center/X", "Stiffness Center/Y", "Ecc. Dist./X", "Ecc. Dist./Y", "Torsional Stiffness", "El. Radius/X", "El. Radius/Y", "Ecc. Ratio/X", "Ecc. Ratio/Y"]
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_ECNTRICITY",
    "TABLE_TYPE": "STORY_ECNTRICITY",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 }
  }
}
```

**POST Response Body**

```json
{
  "STORY_ECNTRICITY": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "Weight Center/X", "Weight Center/Y", "Stiffness Center/X", "Stiffness Center/Y", "Ecc. Dist./X", "Ecc. Dist./Y", "Torsional Stiffness", "El. Radius/X", "El. Radius/Y", "Ecc. Ratio/X", "Ecc. Ratio/Y"],
    "DATA": [
      ["1", "Roof", "8.500000000000", "-3.615980663971", "-2.556113113542", "-5.744037990008", "0.437974763722", "2.128057326037", "2.994087877264", "10819091.305889900774", "2.299549236852", "2.770672579299", "1.302032515452", "0.768065249549"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 층 편심 — 철자 주의: "STORY_ECNTRICITY" (API 규격 그대로)
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_ECNTRICITY",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_ECNTRICITY", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: 편심비 X={d['Ecc. Ratio/X']}, Y={d['Ecc. Ratio/Y']}")
```

---

## 8. Overturning Moment<a id="overturning-moment"></a>

> **Function:** Extracts each story's Overturning Moment together with the share and share ratio per member type (Frame/Wall) in two directions (Angle1/Angle2). Used for overturning stability and wall/frame share checks.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"OVERTURNING_MOMENT"` | Overturning moment |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Reduction Factor", "Angle1", "Overturning Moment by Vertical Member Types/Frame/Value", "Overturning Moment by Vertical Member Types/Frame/Ratio", "Overturning Moment by Vertical Member Types/Wall/Value", "Overturning Moment by Vertical Member Types/Wall/Ratio", "Sum of Story Force1 * Distance", "Overturning Moment1", "Angle2", "Overturning Moment by Vertical Member Types/Frame/Value", "Overturning Moment by Vertical Member Types/Frame/Ratio", "Overturning Moment by Vertical Member Types/Wall/Value", "Overturning Moment by Vertical Member Types/Wall/Ratio", "Sum of Story Force2 * Distance", "Overturning Moment2"]
```

### `ADDITIONAL` — Overturning Moment Calculation Conditions (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. It controls the reference angle (Angle1/Angle2) for computing overturning moment, the response spectrum scale factor, and the Reduction Factor calculation method.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ Angle settings | `ADDITIONAL.SET_ANGLE` | Object | — | Optional |
| 1-1-1 | 　　└ Angle1 input value (Angle2 = Angle1 + 90°) | `SET_ANGLE.ANGLE` | Number | `0` | Optional |
| 1-2 | └ Overturning moment calculation parameters | `ADDITIONAL.SET_OVERTURNING_MOMENT_PARAMS` | Object | — | Optional |
| 1-2-1 | 　　└ Response spectrum scale factor | `SET_OVERTURNING_MOMENT_PARAMS.SF_FOR_RS` | Number | `1` | Optional |
| 1-2-2 | 　　└ Reduction Factor calculation method: `"FIXED"` (fixed at 1.0) / `"AUTO"` (automatic) | `SET_OVERTURNING_MOMENT_PARAMS.DEFINE_RF` | String | `"FIXED"` | Optional |

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_NAME": "Example",
    "TABLE_TYPE": "OVERTURNING_MOMENT",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "LOAD_CASE_NAMES": ["Rx(RS)", "Ry(RS)"],
    "ADDITIONAL": {
      "SET_ANGLE": { "ANGLE": 33.5 },
      "SET_OVERTURNING_MOMENT_PARAMS": {
        "SF_FOR_RS": 0,
        "DEFINE_RF": "AUTO"
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "OVERTURNING_MOMENT",
    "TABLE_TYPE": "OVERTURNING_MOMENT",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["Rx(RS)"]
  }
}
```

**POST Response Body**

```json
{
  "OVERTURNING_MOMENT": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Level", "Story Height", "Reduction Factor", "Angle1", "Overturning Moment by Vertical Member Types/Frame/Value", "Overturning Moment by Vertical Member Types/Frame/Ratio", "Overturning Moment by Vertical Member Types/Wall/Value", "Overturning Moment by Vertical Member Types/Wall/Ratio", "Sum of Story Force1 * Distance", "Overturning Moment1", "Angle2", "Overturning Moment by Vertical Member Types/Frame/Value", "Overturning Moment by Vertical Member Types/Frame/Ratio", "Overturning Moment by Vertical Member Types/Wall/Value", "Overturning Moment by Vertical Member Types/Wall/Ratio", "Sum of Story Force2 * Distance", "Overturning Moment2"],
    "DATA": [
      ["1", "RX(RS)", "12F", "46.000000000000", "4.000000000000", "1.000000000000", "0.000000000000", "2295.801974529160", "0.585868242113", "1622.829911454460", "0.414131757887", "3918.631885983620", "3918.631885983620", "90.000000000000", "569.013713175881", "0.581454548541", "409.590228617339", "0.418545451459", "978.603941793220", "978.603941793220"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 전도모멘트 — 방향1 전도모멘트와 벽체 분담비 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "OVERTURNING_MOMENT",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["Rx(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("OVERTURNING_MOMENT", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: OTM1={d['Overturning Moment1']}, "
          f"Wall분담비={d['Overturning Moment by Vertical Member Types/Wall/Ratio']}")
```

---

## 9. Story Axial Force Sum<a id="story-axial-force-sum"></a>

> **Function:** Extracts the Axial Force Sum and Center of Axial Forces coordinates of vertical members (columns, walls) on each story. Used to check the distribution of story vertical loads and the center of axial forces.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_AXIAL_FORCE_SUM"` | Story axial force sum |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Axial Force Sum of Vertical Elements", "Center of Axial Forces/X Coordinate", "Center of Axial Forces/Y Coordinate"]
```

### Request / Response JSON

> ⚠️ Confirmed 2026-08-26 (article id `49512116327065`): the `DATA` values in the example below were taken as is from the official example (unit `FORCE: "LBF"`), but the previous version wrongly showed `UNIT.FORCE` as `"kN"` (the same numbers cannot be valid in both unit systems — an authoring error in this repository, not a typo in the official text). Corrected to `lbf`.

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_AXIAL_FORCE_SUM",
    "TABLE_TYPE": "STORY_AXIAL_FORCE_SUM",
    "UNIT": { "FORCE": "lbf", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "STORY_AXIAL_FORCE_SUM": {
    "FORCE": "lbf",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Level", "Story Height", "Axial Force Sum of Vertical Elements", "Center of Axial Forces/X Coordinate", "Center of Axial Forces/Y Coordinate"],
    "DATA": [
      ["1", "DL", "12F", "46.000000000000", "4.000000000000", "-2243898.534310730174", "18.015185337274", "14.191484061342"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 층 축력 합 — 고정하중(DL) 기준
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_AXIAL_FORCE_SUM",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_AXIAL_FORCE_SUM", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: ΣN={d['Axial Force Sum of Vertical Elements']}")
```

---

## 10. Story Stability Coefficient<a id="story-stability-coefficient"></a>

> **Function:** Computes each story's Stability Coefficient (θ) from vertical load, story shear, and modified story drift, and reports whether the Allowable Limit is exceeded (OK/NG) along with the P-Delta amplification factor. Checks the P-Δ effect in each of the X/Y directions.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STORY_STABILITY_COEFFICIENT_X"` | X-direction stability coefficient |
| `"STORY_STABILITY_COEFFICIENT_Y"` | Y-direction stability coefficient |

### Response HEAD

```json
["Index", "Load Case", "Story", "Story Height", "Vertical Load", "Story Shear Force", "Modified Story Drift", "Beta", "Stability Coefficient", "Allowable Limit", "Remark", "P-Delta Incremental Factor"]
```

### `ADDITIONAL` — Stability Coefficient Calculation Parameters (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. It controls parameters used to compute the stability coefficient (θ), such as the deflection amplification factor and importance factor, as well as Beta values and the story drift calculation method.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ Stability coefficient calculation parameters | `ADDITIONAL.SET_STABILITY_COEFFICIENT_PARAMS` | Object | — | Optional |
| 1-1-1 | 　　└ Deflection amplification factor (Cd) | `SET_STABILITY_COEFFICIENT_PARAMS.DEFLECTION_AMPL_FACTOR_VALUE` | Number | System | Optional |
| 1-1-2 | 　　└ Importance factor | `SET_STABILITY_COEFFICIENT_PARAMS.IMPORTANCE_FACTOR_VALUE` | Integer | System | Optional |
| 1-1-3 | 　　└ Scale factor | `SET_STABILITY_COEFFICIENT_PARAMS.SCALE_FACTOR_VALUE` | Integer | System | Optional |
| 1-1-4 | 　　└ List of vertical load combinations for the P-Delta check | `SET_STABILITY_COEFFICIENT_PARAMS.LCOMS` | Array [Object] | System | Optional |
| 1-1-4-1 | 　　　　└ Load Case name / factor | `LCOMS[].NAME` / `LCOMS[].FACTOR` | String / Number | — | Optional |
| 1-1-5 | 　　└ Beta value settings | `SET_STABILITY_COEFFICIENT_PARAMS.BETA` | Object | — | Optional |
| 1-1-5-1 | 　　　　└ Method: `"FIXED"` (fixed at 1.0) / `"USER"` (user input per story) | `BETA.FIX_USER_CHECK` | String | System | Optional |
| 1-1-5-2 | 　　　　└ Start/end story of application — only when `FIX_USER_CHECK: "USER"` | `BETA.NAME_FROM` / `BETA.NAME_TO` | String | — | Optional |
| 1-1-5-3 | 　　　　└ User-defined Beta values — only when `FIX_USER_CHECK: "USER"` | `BETA.VALUE` | Number | — | Optional |
| 1-2 | └ Story drift calculation method selection | `ADDITIONAL.SET_CALCULATION_METHOD` | Object | — | Optional |
| 1-2-1 | 　　└ Method: `"Drift at the Center of Mass"` (center of mass drift) / `"Max. Drift of Outer Extreme Points"` (maximum drift of outer extreme points) / `"Max. Drift of All Vertical Elements"` (maximum drift of all vertical elements) | `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` | String | — | Optional |

> ℹ️ **Reflects the 2026-08-20 official update — the `STORY_DRIFT_METHOD` value is finally unified as `"Drift at the Center of Mass"`.** This value was previously written `"Drift on the Center of Mass"`, but the official article was updated on 2026-08-20 to `"Drift at the Center of Mass"`, matching [13. Stiffness Irregularity Check](#stiffness-irregularity-check-soft-story) and [17. Weight Irregularity Check](#weight-irregularity-check). Do not revert it to "on".

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_TYPE": "STORY_STABILITY_COEFFICIENT_X",
    "LOAD_CASE_NAMES": ["RX(RS)"],
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "ADDITIONAL": {
      "SET_STABILITY_COEFFICIENT_PARAMS": {
        "DEFLECTION_AMPL_FACTOR_VALUE": 2,
        "IMPORTANCE_FACTOR_VALUE": 5,
        "SCALE_FACTOR_VALUE": 2,
        "LCOMS": [
          { "NAME": "DL", "FACTOR": 1 }
        ],
        "BETA": {
          "FIX_USER_CHECK": "USER",
          "NAME_FROM": "1F",
          "NAME_TO": "12F",
          "VALUE": 2
        }
      },
      "SET_CALCULATION_METHOD": {
        "STORY_DRIFT_METHOD": "Max. Drift of All Vertical Elements"
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body — X direction**

```json
{
  "Argument": {
    "TABLE_NAME": "STORY_STABILITY_COEFFICIENT_X",
    "TABLE_TYPE": "STORY_STABILITY_COEFFICIENT_X",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["RX(RS)"]
  }
}
```

**POST Response Body — X direction**

```json
{
  "STORY_STABILITY_COEFFICIENT_X": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Story Height", "Vertical Load", "Story Shear Force", "Modified Story Drift", "Beta", "Stability Coefficient", "Allowable Limit", "Remark", "P-Delta Incremental Factor"],
    "DATA": [
      ["1", "RX(RS)", "12F", "4.000000000000", "9981.361069987301", "979.657971495906", "0.001432662061", "1.000000000000", "0.000912302925", "0.250000000000", "OK", "1.000000000000"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 안정계수(Y방향) — 허용한계 초과 여부(OK/NG) 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "STORY_STABILITY_COEFFICIENT_Y",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["RY(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STORY_STABILITY_COEFFICIENT_Y", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: θ={d['Stability Coefficient']} (한계={d['Allowable Limit']}) → {d['Remark']}")
```

---

## 11. Torsional Irregularity Check<a id="torsional-irregularity-check"></a>

> **Function:** Torsional Irregularity check table. Compares the average of the extreme-point story drifts and 1.2 times that value with the Maximum Value, and determines torsional irregularity (Regular/Irregular) in the X/Y directions.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"TORSIONAL_IRREGULARITY_X"` | X-direction torsional irregularity check |
| `"TORSIONAL_IRREGULARITY_Y"` | Y-direction torsional irregularity check |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Average Value of Extreme Points/Story Drift", "Average Value of Extreme Points/1.2*Story Drift", "Maximum Value/Node", "Maximum Value/Story Drift", "Remark"]
```

### `ADDITIONAL` — Extreme Point Node Selection for Torsional Irregularity Check (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. The user can directly specify the extreme point (Extreme Points) nodes used for the torsional irregularity check instead of automatic calculation.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ Extreme point node selection for torsional irregularity check | `ADDITIONAL.SELECT_IRREGULAR_ENDS` | Object | — | Required |
| 1-1-1 | 　　└ Node selection method: `false`=automatic calculation / `true`=user-defined | `SELECT_IRREGULAR_ENDS.USER_DEFINE` | Boolean | — | Required |
| 1-1-2 | 　　└ Specify 2 extreme point node numbers — only when `USER_DEFINE: true` | `SELECT_IRREGULAR_ENDS.SELECT_NODES` | Array [Integer] | — | Required |

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_TYPE": "TORSIONAL_IRREGULARITY_X",
    "LOAD_CASE_NAMES": ["RX(RS)"],
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "ADDITIONAL": {
      "SELECT_IRREGULAR_ENDS": {
        "USER_DEFINE": true,
        "SELECT_NODES": [1, 37]
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body — X direction**

```json
{
  "Argument": {
    "TABLE_NAME": "TORSIONAL_IRREGULARITY_X",
    "TABLE_TYPE": "TORSIONAL_IRREGULARITY_X",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["RX(RS)"]
  }
}
```

**POST Response Body — X direction**

```json
{
  "TORSIONAL_IRREGULARITY_X": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Level", "Story Height", "Average Value of Extreme Points/Story Drift", "Average Value of Extreme Points/1.2*Story Drift", "Maximum Value/Node", "Maximum Value/Story Drift", "Remark"],
    "DATA": [
      ["1", "RX(RS)", "12F", "46.0000", "4.0000", "0.0016", "0.0019", "388", "0.0018", "Regular"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 비틀림 불규칙 검토(X방향) — 판정(Remark) 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "TORSIONAL_IRREGULARITY_X",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "LOAD_CASE_NAMES": ["RX(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TORSIONAL_IRREGULARITY_X", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: 최대변위={d['Maximum Value/Story Drift']} → {d['Remark']}")
```

---

## 12. Torsional Amplification Factor<a id="torsional-amplification-factor"></a>

> **Function:** Computes the Torsional Amplification Factor (Ax). Uses the ratio of the extreme-point average displacement to the Maximum Displacement to calculate the amplification factor for accidental torsional moment in the X/Y directions.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"TORSIONAL_AMPLIFICATION_FACTOR_X"` | X-direction torsional amplification factor |
| `"TORSIONAL_AMPLIFICATION_FACTOR_Y"` | Y-direction torsional amplification factor |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Average Displacement of Extreme Points", "Maximum Displacement/Node", "Maximum Displacement/Displacement", "Torsional Amplification Factor", "Note"]
```

### `ADDITIONAL` — Extreme Point Node Selection for Torsional Amplification Factor (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. The user can directly specify the extreme point (Extreme Points) nodes used to compute the torsional amplification factor (Ax) instead of automatic calculation.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Array [String] | — | Optional |
| 1-1 | └ Extreme point node selection for torsional amplification factor | `ADDITIONAL.SELECT_IRREGULAR_ENDS` | Object | — | Required |
| 1-1-1 | 　　└ Node selection method: `false`=automatic calculation / `true`=user-defined | `SELECT_IRREGULAR_ENDS.USER_DEFINE` | Boolean | — | Required |
| 1-1-2 | 　　└ Specify 2 extreme point node numbers — only when `USER_DEFINE: true` | `SELECT_IRREGULAR_ENDS.SELECT_NODES` | Array [Integer] | — | Required |

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_TYPE": "TORSIONAL_AMPLIFICATION_FACTOR_X",
    "LOAD_CASE_NAMES": ["RX(RS)"],
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "ADDITIONAL": {
      "SELECT_IRREGULAR_ENDS": {
        "USER_DEFINE": true,
        "SELECT_NODES": [424, 1]
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body — X direction**

```json
{
  "Argument": {
    "TABLE_NAME": "TORSIONAL_AMPLIFICATION_FACTOR_X",
    "TABLE_TYPE": "TORSIONAL_AMPLIFICATION_FACTOR_X",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["RX(RS)"]
  }
}
```

**POST Response Body — X direction**

```json
{
  "TORSIONAL_AMPLIFICATION_FACTOR_X": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Level", "Story Height", "Average Displacement of Extreme Points", "Maximum Displacement/Node", "Maximum Displacement/Displacement", "Torsional Amplification Factor", "Note"],
    "DATA": [
      ["1", "RX(RS)", "Roof", "50.0000", "0.0000", "0.0224", "424", "0.0269", "1.0063", ""]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 비틀림 증폭계수(Y방향) — Ax 값 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "TORSIONAL_AMPLIFICATION_FACTOR_Y",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "LOAD_CASE_NAMES": ["RY(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TORSIONAL_AMPLIFICATION_FACTOR_Y", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: Ax={d['Torsional Amplification Factor']}")
```

---

## 13. Stiffness Irregularity Check (Soft Story)<a id="stiffness-irregularity-check-soft-story"></a>

> **Function:** Stiffness irregularity (Soft Story) check table. Compares each Story Stiffness with 0.7 times the stiffness of the story above (0.7Ku1) and 0.8 times the average (0.8Ku123), and determines soft story (Regular/Irregular) in the X/Y directions using the story stiffness ratio and story drift angle ratio.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"STIFFNESS_IRREGULARITY_X"` | X-direction stiffness irregularity (soft story) check |
| `"STIFFNESS_IRREGULARITY_Y"` | Y-direction stiffness irregularity (soft story) check |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Story Drift", "Story Shear Force", "Story Stiffness", "Upper Story Stiffness/0.7Ku1", "Upper Story Stiffness/0.8Ku123", "Story Stiffness Ratio", "Story Drift Angle Ratio", "Remark"]
```

### `ADDITIONAL` — Story Stiffness Calculation Method Settings (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. It specifies the story drift calculation method and story stiffness calculation method used to determine a soft story (Soft Story).

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | System | Optional |
| 1-1 | └ Calculation method settings | `ADDITIONAL.SET_CALCULATION_METHOD` | Object | — | Required |
| 1-1-1 | 　　└ Story drift calculation method: `"Drift at the Center of Mass"` (center of mass drift) / `"Max. Drift of Outer Extreme Points"` (maximum drift of outer extreme points) / `"Max. Drift of All Vertical Elements"` (maximum drift of all vertical elements) | `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` | String | `System` | Optional |
| 1-1-2 | 　　└ Story stiffness calculation method: `"1 / Story Drift Ratio"` (inverse of story drift ratio) / `"Story Shear / Story Drift"` (story shear / story drift) | `SET_CALCULATION_METHOD.STORY_STIFFNESS_METHOD` | String | `System` | Optional |

> ⚠️ Confirmed 2026-08-26 (article id `49513107644057`): the previous version had a note pointing out the typo `"Max. Drfit of All Vertical Elements"` (`Drfit`→`Drift`) in the official Specifications table, but on recheck the official text has already been corrected to `"Drift"` (no longer a typo — apparently fixed by the official side since the last sync). Also, the default (`기본값`) of the two items was wrongly listed in the previous version as `"Drift at the Center of Mass"`/`"1 / Story Drift Ratio"` respectively, but the official table states `Default: System` for both, so it was corrected.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` default (document `System`, official table `"Drift at the Center of Mass"`) — the en-us table shows `"Drift at the Center of Mass"`, the ko table shows `System`.
> - `SET_CALCULATION_METHOD.STORY_STIFFNESS_METHOD` default (document `System`, official table `"1 / Story Drift Ratio"`) — the en-us table shows `"1 / Story Drift Ratio"`, the ko table shows `System`.

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_TYPE": "STIFFNESS_IRREGULARITY_X",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["RX(RS)"],
    "ADDITIONAL": {
      "SET_CALCULATION_METHOD": {
        "STORY_DRIFT_METHOD": "Drift at the Center of Mass",
        "STORY_STIFFNESS_METHOD": "1 / Story Drift Ratio"
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body — X direction**

```json
{
  "Argument": {
    "TABLE_NAME": "STIFFNESS_IRREGULARITY_X",
    "TABLE_TYPE": "STIFFNESS_IRREGULARITY_X",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["RX(RS)"]
  }
}
```

**POST Response Body — X direction**

```json
{
  "STIFFNESS_IRREGULARITY_X": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Load Case", "Story", "Level", "Story Height", "Story Drift", "Story Shear Force", "Story Stiffness", "Upper Story Stiffness/0.7Ku1", "Upper Story Stiffness/0.8Ku123", "Story Stiffness Ratio", "Story Drift Angle Ratio", "Remark"],
    "DATA": [
      ["1", "RX(RS)", "12F", "46.0000", "4.0000", "0.0016", "979.6580", "2536.9104", "0.0000", "0.0000", "0.0000", "0.0000", "Regular"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 강성 불규칙(연층) 검토(X방향) — 층강성비와 판정 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "STIFFNESS_IRREGULARITY_X",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "LOAD_CASE_NAMES": ["RX(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("STIFFNESS_IRREGULARITY_X", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: 층강성비={d['Story Stiffness Ratio']} → {d['Remark']}")
```

---

## 14. Capacity Irregularity Check (Weak Story)<a id="capacity-irregularity-check-weak-story"></a>

> **Function:** Strength irregularity (Weak Story) check table. Compares each Story Shear Strength with that of the story above and determines the Story Shear Strength Ratio and weak story status (Remark) in two directions (Angle1/Angle2).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"CAPACITY_IRREGULARITY"` | Strength irregularity (weak story) check |

### Response HEAD

```json
["Index", "Story", "Level", "Story Height", "Angle1", "Story Shear Strength1", "Upper Story Shear Strength1", "Story Shear Strength Ratio1", "Remark1", "Angle2", "Story Shear Strength2", "Upper Story Shear Strength2", "Story Shear Strength Ratio2", "Remark2"]
```

### `ADDITIONAL` — Strength Calculation Angle Settings (2026-07-24 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. It specifies the reference angle (Angle1) for computing the Story Shear Strength; Angle2 is computed automatically as Angle1 + 90°.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ Angle settings | `ADDITIONAL.SET_ANGLE` | Object | — | Required |
| 1-1-1 | 　　└ Angle1 input angle (°) — Angle2 = Angle1 + 90° | `SET_ANGLE.ANGLE` | Number | — | Required |

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_TYPE": "CAPACITY_IRREGULARITY",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "ADDITIONAL": {
      "SET_ANGLE": {
        "ANGLE": 33.5
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "CAPACITY_IRREGULARITY",
    "TABLE_TYPE": "CAPACITY_IRREGULARITY",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 }
  }
}
```

**POST Response Body**

```json
{
  "CAPACITY_IRREGULARITY": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "Story Height", "Angle1", "Story Shear Strength1", "Upper Story Shear Strength1", "Story Shear Strength Ratio1", "Remark1", "Angle2", "Story Shear Strength2", "Upper Story Shear Strength2", "Story Shear Strength Ratio2", "Remark2"],
    "DATA": [
      ["1", "12F", "46.0000", "4.0000", "33.5000", "12695.2055", "0.0000", "0.0000", "-", "123.5000", "12960.1189", "0.0000", "0.0000", "-"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 강도 불규칙(약층) 검토 — 방향별 전단강도비/판정 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "CAPACITY_IRREGULARITY",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CAPACITY_IRREGULARITY", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: 강도비1={d['Story Shear Strength Ratio1']}({d['Remark1']}), "
          f"강도비2={d['Story Shear Strength Ratio2']}({d['Remark2']})")
```

---

## 15. Criteria for Regularity in Plan<a id="criteria-for-regularity-in-plan"></a>

> **Function:** Regularity in Plan criteria table. Computes the Translational Mass, Rotational Mass, radius of gyration ratio (Rx), and r²/Is² value to check plan regularity (Regular/Irregular) in the X/Y directions.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"CRITERIA_FOR_REGULARITY_IN_PLAN"` | Plan regularity criteria |

### Response HEAD

```json
["Index", "Story", "Level", "Translational Mass/X-DIR", "Translational Mass/Y-DIR", "Rotational Mass", "Rx/X", "Rx/Y", "r²/Is²/X", "r²/Is²/Y", "Check/X", "Check/Y"]
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "CRITERIA_FOR_REGULARITY_IN_PLAN",
    "TABLE_TYPE": "CRITERIA_FOR_REGULARITY_IN_PLAN",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 }
  }
}
```

**POST Response Body**

```json
{
  "CRITERIA_FOR_REGULARITY_IN_PLAN": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "Translational Mass/X-DIR", "Translational Mass/Y-DIR", "Rotational Mass", "Rx/X", "Rx/Y", "r²/Is²/X", "r²/Is²/Y", "Check/X", "Check/Y"],
    "DATA": [
      ["1", "Roof", "50.0000", "943.5741", "943.5741", "196998.8801", "11.3386", "15.0598", "0.6158", "1.0863", "Irregular", "Regular"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 평면 정형성 판정 — 방향별 Check 결과 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "CRITERIA_FOR_REGULARITY_IN_PLAN",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CRITERIA_FOR_REGULARITY_IN_PLAN", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: Check X={d['Check/X']}, Y={d['Check/Y']}")
```

---

## 16. Ultimate Story Shear For Check<a id="ultimate-story-shear-for-check"></a>

> **Function:** Ultimate Story Shear Force Check table. Compares the Applied Shear Force (Ve) with the clockwise/counterclockwise Ultimate Shear Force (Vp) per column and wall to determine whether the shear strength is adequate (OK/NG).

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"ULTIMATE_STORY_SHEAR_FORCE_CHECK"` | Design story shear check |

### Response HEAD

```json
["Index", "Story", "Load Case", "Angle", "Applied Shear Force (Ve)", "Clockwise/Ultimate Shear Force1 (Vp)/Column", "Clockwise/Ultimate Shear Force1 (Vp)/Wall", "Clockwise/Ultimate Shear Force1 (Vp)/SUM", "Clockwise/Ratio1", "Clockwise/Beta1", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/Column", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/Wall", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/SUM", "Counter-Clockwise/Ratio2", "Counter-Clockwise/Beta2", "MIN", "Remark"]
```

### `ADDITIONAL` — Shear Force Calculation Angle Settings (2026-07-30 official update)

> ℹ️ The official manual additionally documents an `"ADDITIONAL"` request object, which is reflected here. The fields are the same as [14. Capacity Irregularity Check](#capacity-irregularity-check-weak-story) (specifying the reference angle (Angle) for computing shear force), but per the official Specifications table **both `SET_ANGLE`/`ANGLE` are Optional here** — they are Required in section 14, so the requirement differs.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ Angle settings | `ADDITIONAL.SET_ANGLE` | Object | — | Optional |
| 1-1-1 | 　　└ Calculation angle (°) | `SET_ANGLE.ANGLE` | Number | — | Optional |

**Request example — with `ADDITIONAL`**

```json
{
  "Argument": {
    "TABLE_TYPE": "ULTIMATE_STORY_SHEAR_FORCE_CHECK",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["Rx(RS)"],
    "ADDITIONAL": {
      "SET_ANGLE": {
        "ANGLE": 0
      }
    }
  }
}
```

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "ULTIMATE_STORY_SHEAR_FORCE_CHECK",
    "TABLE_TYPE": "ULTIMATE_STORY_SHEAR_FORCE_CHECK",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "LOAD_CASE_NAMES": ["Rx(RS)"]
  }
}
```

**POST Response Body**

```json
{
  "ULTIMATE_STORY_SHEAR_FORCE_CHECK": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Load Case", "Angle", "Applied Shear Force (Ve)", "Clockwise/Ultimate Shear Force1 (Vp)/Column", "Clockwise/Ultimate Shear Force1 (Vp)/Wall", "Clockwise/Ultimate Shear Force1 (Vp)/SUM", "Clockwise/Ratio1", "Clockwise/Beta1", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/Column", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/Wall", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/SUM", "Counter-Clockwise/Ratio2", "Counter-Clockwise/Beta2", "MIN", "Remark"],
    "DATA": [
      ["1", "PR", "Rx(RS)", "0.0000", "298.9810", "0.0000", "0.0000", "0.0000", "0.0000", "-", "0.0000", "0.0000", "0.0000", "0.0000", "-", "-", "OK"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 설계 층전단력 검토 — 작용전단력(Ve)과 최종 판정(Remark) 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "ULTIMATE_STORY_SHEAR_FORCE_CHECK",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "LOAD_CASE_NAMES": ["Rx(RS)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("ULTIMATE_STORY_SHEAR_FORCE_CHECK", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: Ve={d['Applied Shear Force (Ve)']} → {d['Remark']}")
```

---

## 17. Weight Irregularity Check<a id="weight-irregularity-check"></a>

> **Function:** Weight Irregularity check table. Compares each Story Weight with 1.25 times and 0.75 times the weight of the adjacent (lower) story and determines weight irregularity (Regular/Irregular) by the Story Weight Ratio in the X/Y directions.

### `TABLE_TYPE`

| Value | Description |
|----|------|
| `"WEIGHT_IRREGULARITY_X"` | X-direction weight irregularity check |
| `"WEIGHT_IRREGULARITY_Y"` | Y-direction weight irregularity check |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Story Weight", "Adjacent Story Weight/1.25M(Lower)", "Adjacent Story Weight/0.75M(Lower)", "Story Weight Ratio", "Story Drift Angle Ratio", "Remark"]
```

### `SET_CALCULATION_METHOD` — Story Drift Calculation Method Settings (2026-07-24 official update)

> ℹ️ The official manual additionally documents a `"SET_CALCULATION_METHOD"` request field, which is reflected here. Unlike other tables, it is not wrapped in an `"ADDITIONAL"` object but sits directly under `"Argument"` (= at the same level as `"TABLE_TYPE"`, `"UNIT"`, etc.).

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Calculation Method | `"SET_CALCULATION_METHOD"` | Object | — | Optional |
| 1-1 | └ Story drift calculation method: `"Drift at the Center of Mass"` (center of mass drift) / `"Max. Drift of Outer Extreme Points"` (maximum drift of outer extreme points) / `"Max. Drift of All Vertical Elements"` (maximum drift of all vertical elements) | `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` | String | `""` | Optional |

**Request example — with `SET_CALCULATION_METHOD`**

```json
{
  "Argument": {
    "TABLE_TYPE": "WEIGHT_IRREGULARITY_X",
    "UNIT": { "FORCE": "kgf", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["DL(ST)"],
    "SET_CALCULATION_METHOD": {
      "STORY_DRIFT_METHOD": "Drift at the Center of Mass"
    }
  }
}
```

### Request / Response JSON

**POST Request Body — X direction**

```json
{
  "Argument": {
    "TABLE_NAME": "WEIGHT_IRREGULARITY_X",
    "TABLE_TYPE": "WEIGHT_IRREGULARITY_X",
    "UNIT": { "FORCE": "kgf", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body — X direction**

```json
{
  "WEIGHT_IRREGULARITY_X": {
    "FORCE": "kgf",
    "DIST": "mm",
    "HEAD": ["Index", "Load Case", "Story", "Level", "Story Height", "Story Weight", "Adjacent Story Weight/1.25M(Lower)", "Adjacent Story Weight/0.75M(Lower)", "Story Weight Ratio", "Story Drift Angle Ratio", "Remark"],
    "DATA": [
      ["1", "DL", "Roof", "57700", "0", "750967.810373254", "800925.897425977", "480555.538455586", "0.172030728414953", "0", "Regular"]
    ]
  }
}
```

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# 중량 불규칙 검토(Y방향) — 중량비와 판정 확인
payload = {
    "Argument": {
        "TABLE_TYPE": "WEIGHT_IRREGULARITY_Y",
        "UNIT": {"FORCE": "kgf", "DIST": "mm"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("WEIGHT_IRREGULARITY_Y", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"{d['Story']}: 중량비={d['Story Weight Ratio']} → {d['Remark']}")
```

---

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following workflow runs response spectrum analysis, then extracts the main story result tables in sequence (story drift → story displacement → story shear (RS) → torsional irregularity → weight irregularity) and prints a summary.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

def get_story_table(table_type, name, load_cases=None, unit=None, place=6, extra=None):
    """층 결과 테이블 추출 공통 함수"""
    arg = {
        "TABLE_NAME": name,
        "TABLE_TYPE": table_type,
        "UNIT": unit or {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": place}
    }
    if load_cases:
        arg["LOAD_CASE_NAMES"] = load_cases
    if extra:
        arg.update(extra)
    resp = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    table = resp.json().get(name, {})
    return table.get("HEAD", []), table.get("DATA", [])

# ── STEP 1: 층간변위(X) — 허용 변위비 판정 ─────────────────────────
head, data = get_story_table("STORY_DRIFT_X", "Drift(X)", ["RX(RS)"],
                             unit={"FORCE": "kN", "DIST": "mm"})
ng = [dict(zip(head, r)) for r in data
      if dict(zip(head, r)).get("Maximum Drift of All Vertical Elements/Remark") == "NG"]
print(f"STEP1 층간변위: {len(data)}개 층, 초과(NG) {len(ng)}개 층")

# ── STEP 2: 층 변위(X) — 최대/평균 변위비 ──────────────────────────
head, data = get_story_table("STORY_DISPLACEMENT_X", "Disp(X)", ["RX(RS)"], place=4)
for r in data[:3]:
    d = dict(zip(head, r))
    print(f"  STEP2 {d['Story']}: Max/Avg={d['Maximum/Average']}")

# ── STEP 3: 층전단력(응답스펙트럼) ─────────────────────────────────
head, data = get_story_table("STORY_SHEAR_FOR_RS", "ShearRS", ["Rx(RS)"])
if data:
    d = dict(zip(head, data[0]))
    print(f"STEP3 층전단력(RS) 최상층: Vx={d['Shear Force/With Spring/X']}")
else:
    print("STEP3 층전단력(RS): 결과 없음 — (RS) 하중케이스 확인 필요")

# ── STEP 4: 비틀림 불규칙(X) ───────────────────────────────────────
head, data = get_story_table("TORSIONAL_IRREGULARITY_X", "TorIrr(X)", ["RX(RS)"], place=4)
irr = [dict(zip(head, r)) for r in data
       if dict(zip(head, r)).get("Remark") == "Irregular"]
print(f"STEP4 비틀림 불규칙: {len(data)}개 층 중 Irregular {len(irr)}개 층")

# ── STEP 5: 중량 불규칙(X) ─────────────────────────────────────────
head, data = get_story_table("WEIGHT_IRREGULARITY_X", "WtIrr(X)", ["DL(ST)"],
                             unit={"FORCE": "kgf", "DIST": "mm"})
for r in data[:3]:
    d = dict(zip(head, r))
    print(f"  STEP5 {d['Story']}: 중량비={d['Story Weight Ratio']} → {d['Remark']}")

print("층 결과 테이블 일괄 추출 완료")
```
