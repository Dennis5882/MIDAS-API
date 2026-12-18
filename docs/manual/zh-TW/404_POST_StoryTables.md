# 404. POST – Analysis Story Tables（樓層結果表格）

> **非官方參考譯文**，原文為 [404_POST_StoryTables.md](../404_POST_StoryTables.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Gen NX（主）· MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/49511531295257)

本部分涵蓋建築結構分析的 **17 種樓層結果表格**。包括層間位移（Story Drift）·層間位移比·樓層位移（Story Displacement）·樓層剪力（反應譜）·剪力係數·振型·剪力比·偏心（Eccentricity）·傾覆彎矩（Overturning Moment）·樓層軸力合計·穩定係數（Stability Coefficient）·扭轉不規則（Torsional Irregularity）·扭轉放大係數·勁度不規則（軟弱層）·承載力不規則（薄弱層）·平面規則性標准·設計樓層剪力檢核·重量不規則檢核等耐震設計所需的樓層結果。所有端點均使用**通用 URI `{base url}/post/TABLE`**，僅支持 `POST` 方法。通過請求本文 `"Argument"` 物件中的 `TABLE_TYPE` 值決定表格類型。

---

## 通用事項<a id="common"></a>

### Input URI（樓層結果表格通用）

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 結構及參數

其結構與分析結果表格（第 402 章）相同，為擴展結構，支持 `UNIT`·`STYLES`·`COMPONENTS`·`NODE_ELEMS`·`LOAD_CASE_NAMES`·`OPT_CS`·`STAGE_STEP`。**下方參數表適用于全部 17 個表格**，各節僅另行說明 `TABLE_TYPE` enum、回應 `HEAD` 列及代表性範例。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 回應單位設置 | `"UNIT"` | Object | System | Optional |
| 4-1 | └ 力(Force) | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ 長度(Length) | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ 熱量(Heat) | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ 溫度(Temperature) | `UNIT.TEMP` | String | — | Optional |
| 5 | 回應數字格式 | `"STYLES"` | Object | System | Optional |
| 5-1 | └ 數字格式 · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ 小數位數 (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | 結果表格成分 | `"COMPONENTS"` | Array [String] | All | Optional |
| 7 | 節點/單元號輸入 | `"NODE_ELEMS"` | Object | All | Optional |
| 7-1 | 方式 1：逐個指定 ID（例：`[101, 102, 103]`） | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 7-2 | 方式 2：指定 ID 範圍（例：`"101 to 105"`） | `NODE_ELEMS.TO` | String | — | Optional |
| 7-3 | 方式 3：指定結構群組名稱（例：`"SG1"`） | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |
| 8 | 載重名稱與類型 | `"LOAD_CASE_NAMES"` | Array [String] | All | Optional |
| 9 | 啟用 - 施工階段步驟 | `"OPT_CS"` | Boolean | `false`（按表格寫法） | Optional |
| 10 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array [String] | All | Optional |

> ⚠️ **`OPT_CS` 有 3 種狀態 — 省略與 `false` 的行為不同（2026-09-15 確認）。** `true` 切換到 Construction Stage（第一個階段）並返回 CS 結果，`false` 切換到 PostCS（最終階段）並返回 Post 結果；**省略該字段時保持目前視圖模式**並返回相應結果。也就是說，顯式指定 `false` 與完全不發送並不相同。原文依據及與 Default 列不一致的詳情，請參見 [第 402 章通用參數表](.././402_POST_AnalysisResult_1.md#common-request) 中同一項目的註釋。

**`LOAD_CASE_NAMES` 後綴規則**

| 載重類型 | 標記 |
|-----------|------|
| 靜力載重狀況 | `NAME(ST)` |
| 一般組合 | `NAME(CB)` / `NAME(CB:all)` / `NAME(CB:max)` / `NAME(CB:min)` |
| 施工階段 | `NAME(CS)` |
| 反應譜 | `NAME(RS)` |
| 移動載重 | `NAME(MV:all)` / `NAME(MV:max)` / `NAME(MV:min)` |
| 沉陷載重 | `NAME(SM:all)` / `NAME(SM:max)` / `NAME(SM:min)` |

> **注意：** `OPT_CS`·`STAGE_STEP` 用于查詢施工階段結果。`STAGE_STEP` 項的格式為 `"CS1:001(first)"`、`"CS1:002(last)"`。

> **樓層結果表格的載重注意事項：** 樓層結果表格通常使用靜力地震載重 `(ST)`、反應譜 `(RS)`、載重組合 `(CB)` 類型的 `LOAD_CASE_NAMES`。尤其是**基于反應譜的表格（Story Shear Force (R.S.)、Story Shear Force Coefficient (R.S.)、Story Mode Shape）**必須已定義並分析 `(RS)` 載重狀況，否則返回的 `DATA` 為空。

### 通用 Response 結構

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

## 表格列表<a id="tables"></a>

| No. | 表格 | `TABLE_TYPE` |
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

## 1. Story Drift（層間位移）<a id="story-drift"></a>

> **功能：** 提取各樓層的層間位移（Story Drift）和層間位移比（Story Drift Ratio）。對 X/Y 各方向及組合（Combined）同時提供是否超過允許層間位移比的結果（OK/NG），用于耐震設計的層間位移檢核。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_DRIFT_X"` | X 方向層間位移 |
| `"STORY_DRIFT_Y"` | Y 方向層間位移 |
| `"STORY_DRIFT_COMB"` | 組合(Combined)層間位移（全方向/含選定節點的詳細） |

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

> ⚠️ 2026-08-26 確認（article id `49511531295257`）：下方 HEAD 在舊版中整體缺失了 "Shear-Weighted Average Drift of Vertical Elements" 塊（5 列），且部分 `Remark`/`Node` 列被錯誤放置在其他塊中（不是官方原文的筆誤，而是本倉庫編寫時的失誤）。已按官方 Response 範例（37 列）更正。

```json
["Index", "Load Case", "Story", "Story Height", "P-Delta Incremental Factor", "Allowable Story Drift Ratio", "Maximum Drift of All Vertical Elements/Node", "Maximum Drift of All Vertical Elements/Story Drift", "Maximum Drift of All Vertical Elements/Modified Drift", "Maximum Drift of All Vertical Elements/Story Drift Ratio", "Maximum Drift of All Vertical Elements/Remark", "Drift at the Center of Mass/Story Drift", "Drift at the Center of Mass/Modified Drift", "Drift at the Center of Mass/Drift Factor", "Drift at the Center of Mass/Story Drift Ratio", "Drift at the Center of Mass/Remark", "Average Drift of Vertical Elements/Story Drift", "Average Drift of Vertical Elements/Modified Drift", "Average Drift of Vertical Elements/Drift Factor", "Average Drift of Vertical Elements/Story Drift Ratio", "Average Drift of Vertical Elements/Remark", "Drift of a Vertical Line on Selected Node/Node", "Drift of a Vertical Line on Selected Node/Story Drift", "Drift of a Vertical Line on Selected Node/Modified Drift", "Drift of a Vertical Line on Selected Node/Drift Factor", "Drift of a Vertical Line on Selected Node/Story Drift Ratio", "Drift of a Vertical Line on Selected Node/Remark", "Average Drift of Vertical Lines on Selected Nodes/Story Drift", "Average Drift of Vertical Lines on Selected Nodes/Modified Drift", "Average Drift of Vertical Lines on Selected Nodes/Drift Factor", "Average Drift of Vertical Lines on Selected Nodes/Story Drift Ratio", "Average Drift of Vertical Lines on Selected Nodes/Remark", "Shear-Weighted Average Drift of Vertical Elements/Story Drift", "Shear-Weighted Average Drift of Vertical Elements/Modified Drift", "Shear-Weighted Average Drift of Vertical Elements/Drift Factor", "Shear-Weighted Average Drift of Vertical Elements/Story Drift Ratio", "Shear-Weighted Average Drift of Vertical Elements/Remark"]
```

### `ADDITIONAL` — 層間位移詳細設置（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。用于細緻控制層間位移允許比的判定方式（Method 1/2）以及組合(Comb)表格的附加計算方式。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ 層間位移比判定參數 | `ADDITIONAL.SET_STORY_DRIFT_PARAMS` | Object | — | Optional |
| 1-1-1 | 　　└ 判定方式: `true`=Method 1(反應修正係數)，`false`=Method 2(位移放大係數) | `SET_STORY_DRIFT_PARAMS.RESPONSE_MOD_FACTOR_CHECK` | Boolean | `false` | Optional |
| 1-1-2 | 　　└ (Method 1) 反應修正係數值 — 僅當 `RESPONSE_MOD_FACTOR_CHECK: true` 時 | `SET_STORY_DRIFT_PARAMS.RESPONSE_MOD_FACTOR_VALUE` | Number | `1` | Optional |
| 1-1-3 | 　　└ (Method 2) 位移放大係數(Cd) — 僅當 `RESPONSE_MOD_FACTOR_CHECK: false` 時 | `SET_STORY_DRIFT_PARAMS.DEFLECTION_AMPL_FACTOR_VALUE` | Number | `1` | Optional |
| 1-1-4 | 　　└ (Method 2) 用途係數 | `SET_STORY_DRIFT_PARAMS.IMPORTANCE_FACTOR_VALUE` | Number | `1.5` | Optional |
| 1-1-5 | 　　└ 比例係數 | `SET_STORY_DRIFT_PARAMS.SCALE_FACTOR_VALUE` | Number | `1` | Optional |
| 1-1-6 | 　　└ 允許層間位移比 | `SET_STORY_DRIFT_PARAMS.ALLOWABLE_RATIO` | Number | `0.015` | Optional |
| 1-1-7 | 　　└ P-Delta 檢核用豎向載重組合列表 | `SET_STORY_DRIFT_PARAMS.LCOMS` | Array [Object] | — | Optional |
| 1-1-7-1 | 　　　　└ 載重狀況名 / 係數 | `LCOMS[].NAME` / `LCOMS[].FACTOR` | String / Number | — | Optional |
| 1-1-8 | 　　└ Beta 值設置 | `SET_STORY_DRIFT_PARAMS.BETA` | Object | — | Optional |
| 1-1-8-1 | 　　　　└ 方式: `"FIXED"`(固定為 1.0) / `"USER"`(按樓層直接輸入) | `BETA.FIX_USER_CHECK` | String | `"FIXED"` | Optional |
| 1-1-8-2 | 　　　　└ 應用起始/終止樓層 — 僅當 `FIX_USER_CHECK: "USER"` 時 | `BETA.NAME_FROM` / `BETA.NAME_TO` | String | — | Optional |
| 1-1-8-3 | 　　　　└ 使用者指定 Beta 值 — 僅當 `FIX_USER_CHECK: "USER"` 時 | `BETA.VALUE` | Number | `0` | Optional |
| 1-2 | └ (僅限 `STORY_DRIFT_COMB`) 附加計算方式選擇 | `ADDITIONAL.SET_STORY_DRIFT_CALCULATION_METHOD` | Object [String] | `DRIFT_AT_THE_CENTER_OF_MASS` | Optional |
| 1-2-1 | 　　└ 質心位移 | `SET_STORY_DRIFT_CALCULATION_METHOD.DRIFT_AT_THE_CENTER_OF_MASS` | Boolean | `true` | Optional |
| 1-2-2 | 　　└ 豎向單元平均位移 | `SET_STORY_DRIFT_CALCULATION_METHOD.AVERAGE_DRIFT_OF_VERTICAL_ELEMENTS` | Boolean | `false` | Optional |
| 1-2-3 | 　　└ 基于選定節點的豎直線位移 (X_DIR/Y_DIR/COMBINED **Required**) | `SET_STORY_DRIFT_CALCULATION_METHOD.DRIFT_OF_A_VERTICAL_LINE_ON_SELECTED_NODE` | Object | — | Optional |
| 1-2-4 | 　　└ 基于選定節點(多個)的豎直線平均位移 (X_DIR/Y_DIR/COMBINED 陣列，**Required**) | `SET_STORY_DRIFT_CALCULATION_METHOD.AVERAGE_DRIFT_OF_VERTICAL_LINES_ON_SELECTED_NODES` | Object | — | Optional |
| 1-2-5 | 　　└ 剪力加權平均位移 | `SET_STORY_DRIFT_CALCULATION_METHOD.SHEAR_WEIGHTED_AVERAGE_DRIFT_OF_VERTICAL_ELEMENTS` | Boolean | `false` | Optional |

> ℹ️ **2026-07-29 官方更正已收錄：** 此前方向 Key 在 Specifications 表（`X_DIR`）與請求範例（`X-DIR`）之間不一致，且 `AVERAGE_DRIFT_OF_VERTICAL_LINES_ON_SELECTED_NODES` 的 Value 類型也被錯誤記為 `Array [Object]`。官方文檔已更正這兩項（統一為 `X_DIR`，類型改為 `Object`），下方範例也已相應更新。

**請求範例 — 含 `ADDITIONAL`(Comb)**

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

**POST Request Body — X 方向層間位移**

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

**POST Response Body — X 方向層間位移**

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

**POST Request Body — 組合(Combined)層間位移**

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

**POST Response Body — 組合(Combined)層間位移**

> ⚠️ 2026-08-26 確認（article id `49511531295257`）：舊範例的 HEAD 列順序·數量與實際不符，與 DATA 值不匹配（37 列）。已替換為官方 Response 範例的實際值。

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

## 2. Story Displacement（樓層位移）<a id="story-displacement"></a>

> **功能：** 提取各樓層節點的最大位移·平均位移及其比值（Maximum/Average）。用于確認扭轉行為及樓層位移分佈。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_DISPLACEMENT_X"` | X 方向樓層位移 |
| `"STORY_DISPLACEMENT_Y"` | Y 方向樓層位移 |
| `"STORY_DISPLACEMENT_COMB"` | 組合(Combined)樓層位移 |

### Response HEAD

```json
["Index", "LoadCase", "Node", "Story", "Level", "StoryHeight", "MaximumDisplacement", "AverageDisplacement", "Maximum/Average"]
```

### Request / Response JSON

**POST Request Body — X 方向樓層位移**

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

**POST Response Body — X 方向樓層位移**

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

**POST Request Body — 組合(Combined)樓層位移**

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

**POST Response Body — 組合(Combined)樓層位移**

> ⚠️ 2026-08-26 確認（article id `49511597474713`）：舊版缺失 Response 範例，已原樣補充官方範例。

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

## 3. Story Shear Force (R.S. Analysis)（樓層剪力（反應譜分析））<a id="story-shear-force-r-s-analysis"></a>

> **功能：** 根據反應譜(R.S.)分析結果，提取各樓層的慣性力（Inertia Force）、含/不含彈簧反力的剪力、偏心（Eccentricity）、樓層力（Story Force）及偏心彎矩。**需要 `(RS)` 載重狀況。**

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_SHEAR_FOR_RS"` | 反應譜分析樓層剪力 |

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

## 4. Story Shear Force Coefficient (R.S. Analysis)（樓層剪力係數（反應譜分析））<a id="story-shear-force-coefficient-r-s-analysis"></a>

> **功能：** 根據反應譜分析的各樓層剪力和累計重量和（Weight Sum），按 X/Y 方向計算樓層剪力係數（Story Shear Force Coefficient）。**需要 `(RS)` 載重狀況。**

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_SHEAR_FORCE_COEFFICIENT"` | 反應譜分析樓層剪力係數 |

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

## 5. Story Mode Shape（樓層振型）<a id="story-mode-shape"></a>

> **功能：** 提取各樓層代表節點的各振型位移形狀（UX, UY, UZ, RX, RY, RZ）。用于樓層振型確認及動力行為評估。**需要振型分析(R.S.)結果。**

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_MODE_SHAPE"` | 樓層振型 |

### Response HEAD

```json
["Index", "Story", "Level", "X", "Y", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"]
```

### 專用參數 — 振型篩選（2026-07-24 官方收錄）

> ℹ️ 官方手冊中記載了用于選擇性篩選待查詢振型的 `"MODES"` 請求陣列，現予以收錄。未指定時返回全部振型。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 振型編號 · "Mode + "#" " | `"MODES"` | Array [String] | All | Optional |

**請求範例 — 含 `MODES`**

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

## 6. Story Shear Force Ratio（樓層剪力比）<a id="story-shear-force-ratio"></a>

> **功能：** 對每個樓層，按構件類型（Frame/Wall 等）沿兩個方向（Angle1/Angle2）提取剪力及其佔總樓層剪力的分擔率（Ratio）。用于構件剪力分擔檢核。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_SHEAR_FORCE_RATIO"` | 樓層剪力分擔比 |

### Response HEAD

官方回應範例的 `HEAD` 陣列以 `Index` 開頭。

**HEAD（含 Index）**

```json
["Index", "Story", "Level", "Load", "Type", "No", "Angle1", "Force1", "Ratio1", "Angle2", "Force2", "Ratio2"]
```

回應主體中，除上述 `DATA` 外，還包含按構件類型彙總樓層剪力的 `"SUB_TABLES"` 陣列。詳情請參見下方 `SUB_TABLES` 項。

### `ADDITIONAL` — 角度及目標樓層設置（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了用于指定目標樓層的 `"STORY_NAMES"` 請求陣列和 `"ADDITIONAL"` 請求物件，現予以收錄。`ADDITIONAL.SET_ANGLE.ANGLE` 是計算 Angle1/Angle2 的基准角，在該表格中為**必填(Required)**。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 樓層名稱 | `"STORY_NAMES"` | Array [String] | All | Optional |
| 2 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 2-1 | └ 角度設置 | `ADDITIONAL.SET_ANGLE` | Object | — | **Required** |
| 2-1-1 | 　　└ Angle1 輸入值 (Angle2 = Angle1 + 90°) | `SET_ANGLE.ANGLE` | Number | — | **Required** |

**請求範例 — 含 `STORY_NAMES` / `ADDITIONAL`**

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

### `SUB_TABLES` — 樓層剪力合計子表（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了在回應主體最上層按構件類型彙總樓層剪力的 `"SUB_TABLES"` 陣列，現予以收錄。陣列的每個元素是以子表名稱為 Key 的物件，每個子表都有自己的 `HEAD`/`DATA` 結構。

| No. | 說明 | Key | 值類型 | 備註 |
| --- | --- | --- | --- | --- |
| 1 | 子表列表 | `"SUB_TABLES"` | Array [Object] | 僅回應 (Read Only) |
| 1-1 | └ 線性求和樓層剪力 | `"LINEAR SUMMATION OF STORY SHEAR FORCE"` | Object | `HEAD`/`DATA` 結構 |
| 1-2 | └ 數值求和樓層剪力 | `"NUMERICAL SUMMATION OF STORY SHEAR FORCE"` | Object | `HEAD`/`DATA` 結構 |

**`SUB_TABLES` 子表 HEAD**（Type = `"Sum"` 的行為構件類型合計，`Ratio1`/`Ratio2` 返回空字符串）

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

> ⚠️ 2026-08-26 確認（article id `49512411760665`）：舊版的第 2 個 DATA 行，實際上是把下方 `SUB_TABLES` 中 Frame(Beam) 的合計值誤抄成了單獨的行（`No`）（並非原文筆誤）。已替換為官方範例的實際第 2 行（No `135`）。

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

## 7. Story Eccentricity（樓層偏心）<a id="story-eccentricity"></a>

> **功能：** 提取各樓層的重心（Weight Center）·剛心（Stiffness Center）座標、偏心距（Ecc. Dist.）、扭轉勁度、彈性半徑（El. Radius）、偏心率（Ecc. Ratio）。用于偏心引起的扭轉檢核。

> **拼寫注意：** 該表格的 `TABLE_TYPE` 值按 API 規格為 `"STORY_ECNTRICITY"`，**拼寫有意缺字（Ec**c**ent → Ecnt）**。即使看起來像筆誤，也必須原樣使用 API 要求的字符串 `"STORY_ECNTRICITY"`。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_ECNTRICITY"` | 樓層偏心（保留原文拼寫，API 規格） |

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

## 8. Overturning Moment（傾覆彎矩）<a id="overturning-moment"></a>

> **功能：** 沿兩個方向（Angle1/Angle2）提取各樓層的傾覆彎矩（Overturning Moment）及按構件類型（Frame/Wall）的分擔值·分擔比。用于傾覆穩定性及牆/框架分擔檢核。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"OVERTURNING_MOMENT"` | 傾覆彎矩 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Reduction Factor", "Angle1", "Overturning Moment by Vertical Member Types/Frame/Value", "Overturning Moment by Vertical Member Types/Frame/Ratio", "Overturning Moment by Vertical Member Types/Wall/Value", "Overturning Moment by Vertical Member Types/Wall/Ratio", "Sum of Story Force1 * Distance", "Overturning Moment1", "Angle2", "Overturning Moment by Vertical Member Types/Frame/Value", "Overturning Moment by Vertical Member Types/Frame/Ratio", "Overturning Moment by Vertical Member Types/Wall/Value", "Overturning Moment by Vertical Member Types/Wall/Ratio", "Sum of Story Force2 * Distance", "Overturning Moment2"]
```

### `ADDITIONAL` — 傾覆彎矩計算條件（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。用于細緻控制傾覆彎矩計算基准角（Angle1/Angle2）、反應譜比例係數及折減係數（Reduction Factor）的計算方式。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ 角度設置 | `ADDITIONAL.SET_ANGLE` | Object | — | Optional |
| 1-1-1 | 　　└ Angle1 輸入值 (Angle2 = Angle1 + 90°) | `SET_ANGLE.ANGLE` | Number | `0` | Optional |
| 1-2 | └ 傾覆彎矩計算參數 | `ADDITIONAL.SET_OVERTURNING_MOMENT_PARAMS` | Object | — | Optional |
| 1-2-1 | 　　└ 反應譜比例係數 | `SET_OVERTURNING_MOMENT_PARAMS.SF_FOR_RS` | Number | `1` | Optional |
| 1-2-2 | 　　└ 折減係數(Reduction Factor)計算方式: `"FIXED"`(固定為 1.0) / `"AUTO"`(自動計算) | `SET_OVERTURNING_MOMENT_PARAMS.DEFINE_RF` | String | `"FIXED"` | Optional |

**請求範例 — 含 `ADDITIONAL`**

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

## 9. Story Axial Force Sum（樓層軸力合計）<a id="story-axial-force-sum"></a>

> **功能：** 提取各樓層豎向構件（柱·牆）的軸力合計（Axial Force Sum）和軸力中心（Center of Axial Forces）座標。用于確認樓層豎向載重分佈及軸力中心。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_AXIAL_FORCE_SUM"` | 樓層軸力合計 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Axial Force Sum of Vertical Elements", "Center of Axial Forces/X Coordinate", "Center of Axial Forces/Y Coordinate"]
```

### Request / Response JSON

> ⚠️ 2026-08-26 確認（article id `49512116327065`）：下方範例的 `DATA` 值直接取自官方範例（單位 `FORCE: "LBF"`），而舊版中 `UNIT.FORCE` 被錯誤寫為 `"kN"`（同一數值不可能在兩個單位制中都成立 — 不是原文筆誤，而是本倉庫編寫時的失誤）。已更正為 `lbf`。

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

## 10. Story Stability Coefficient（樓層穩定係數）<a id="story-stability-coefficient"></a>

> **功能：** 根據豎向載重·樓層剪力·修正層間位移計算各樓層的穩定係數（Stability Coefficient, θ），同時提供是否超過允許限值（Allowable Limit）的結果（OK/NG）及 P-Delta 放大係數。按 X/Y 各方向檢核 P-Δ 效應。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STORY_STABILITY_COEFFICIENT_X"` | X 方向穩定係數 |
| `"STORY_STABILITY_COEFFICIENT_Y"` | Y 方向穩定係數 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Story Height", "Vertical Load", "Story Shear Force", "Modified Story Drift", "Beta", "Stability Coefficient", "Allowable Limit", "Remark", "P-Delta Incremental Factor"]
```

### `ADDITIONAL` — 穩定係數計算參數（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。用于細緻控制穩定係數（θ）計算所用的位移放大係數·用途係數等參數、Beta 值及層間位移計算方式。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ 穩定係數計算參數 | `ADDITIONAL.SET_STABILITY_COEFFICIENT_PARAMS` | Object | — | Optional |
| 1-1-1 | 　　└ 位移放大係數(Cd) | `SET_STABILITY_COEFFICIENT_PARAMS.DEFLECTION_AMPL_FACTOR_VALUE` | Number | System | Optional |
| 1-1-2 | 　　└ 用途係數 | `SET_STABILITY_COEFFICIENT_PARAMS.IMPORTANCE_FACTOR_VALUE` | Integer | System | Optional |
| 1-1-3 | 　　└ 比例係數 | `SET_STABILITY_COEFFICIENT_PARAMS.SCALE_FACTOR_VALUE` | Integer | System | Optional |
| 1-1-4 | 　　└ P-Delta 檢核用豎向載重組合列表 | `SET_STABILITY_COEFFICIENT_PARAMS.LCOMS` | Array [Object] | System | Optional |
| 1-1-4-1 | 　　　　└ 載重狀況名 / 係數 | `LCOMS[].NAME` / `LCOMS[].FACTOR` | String / Number | — | Optional |
| 1-1-5 | 　　└ Beta 值設置 | `SET_STABILITY_COEFFICIENT_PARAMS.BETA` | Object | — | Optional |
| 1-1-5-1 | 　　　　└ 方式: `"FIXED"`(固定為 1.0) / `"USER"`(按樓層直接輸入) | `BETA.FIX_USER_CHECK` | String | System | Optional |
| 1-1-5-2 | 　　　　└ 應用起始/終止樓層 — 僅當 `FIX_USER_CHECK: "USER"` 時 | `BETA.NAME_FROM` / `BETA.NAME_TO` | String | — | Optional |
| 1-1-5-3 | 　　　　└ 使用者指定 Beta 值 — 僅當 `FIX_USER_CHECK: "USER"` 時 | `BETA.VALUE` | Number | — | Optional |
| 1-2 | └ 層間位移計算方式選擇 | `ADDITIONAL.SET_CALCULATION_METHOD` | Object | — | Optional |
| 1-2-1 | 　　└ 方式: `"Drift at the Center of Mass"`(質心位移) / `"Max. Drift of Outer Extreme Points"`(外圍最大位移) / `"Max. Drift of All Vertical Elements"`(全部豎向單元最大位移) | `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` | String | — | Optional |

> ℹ️ **2026-08-20 官方收錄 — `STORY_DRIFT_METHOD` 值最終統一為 `"Drift at the Center of Mass"`。** 該值的寫法此前為 `"Drift on the Center of Mass"`，官方文章在 2026-08-20 更新為 `"Drift at the Center of Mass"`，與 [13. Stiffness Irregularity Check](#stiffness-irregularity-check-soft-story)·[17. Weight Irregularity Check](#weight-irregularity-check) 一致。請勿改回 "on" 寫法。

**請求範例 — 含 `ADDITIONAL`**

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

**POST Request Body — X 方向**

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

**POST Response Body — X 方向**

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

## 11. Torsional Irregularity Check（扭轉不規則檢核）<a id="torsional-irregularity-check"></a>

> **功能：** 扭轉不規則（Torsional Irregularity）檢核表格。將極端點層間位移的平均值及其 1.2 倍值與最大值（Maximum Value）比較，按 X/Y 方向判定是否扭轉不規則（Regular/Irregular）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TORSIONAL_IRREGULARITY_X"` | X 方向扭轉不規則檢核 |
| `"TORSIONAL_IRREGULARITY_Y"` | Y 方向扭轉不規則檢核 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Average Value of Extreme Points/Story Drift", "Average Value of Extreme Points/1.2*Story Drift", "Maximum Value/Node", "Maximum Value/Story Drift", "Remark"]
```

### `ADDITIONAL` — 扭轉不規則檢核目標極端點選擇（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。扭轉不規則檢核所用的極端點（Extreme Points）節點，可由使用者直接指定，而不是自動計算。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ 扭轉不規則檢核目標極端點選擇 | `ADDITIONAL.SELECT_IRREGULAR_ENDS` | Object | — | Required |
| 1-1-1 | 　　└ 節點選擇方式: `false`=自動計算 / `true`=使用者指定 | `SELECT_IRREGULAR_ENDS.USER_DEFINE` | Boolean | — | Required |
| 1-1-2 | 　　└ 指定 2 個極端點節點編號 — 僅當 `USER_DEFINE: true` 時 | `SELECT_IRREGULAR_ENDS.SELECT_NODES` | Array [Integer] | — | Required |

**請求範例 — 含 `ADDITIONAL`**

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

**POST Request Body — X 方向**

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

**POST Response Body — X 方向**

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

## 12. Torsional Amplification Factor（扭轉放大係數）<a id="torsional-amplification-factor"></a>

> **功能：** 計算扭轉放大係數（Torsional Amplification Factor, Ax）。利用極端點平均位移與最大位移（Maximum Displacement）之比，按 X/Y 方向計算偶然扭矩的放大係數。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TORSIONAL_AMPLIFICATION_FACTOR_X"` | X 方向扭轉放大係數 |
| `"TORSIONAL_AMPLIFICATION_FACTOR_Y"` | Y 方向扭轉放大係數 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Average Displacement of Extreme Points", "Maximum Displacement/Node", "Maximum Displacement/Displacement", "Torsional Amplification Factor", "Note"]
```

### `ADDITIONAL` — 扭轉放大係數計算目標極端點選擇（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。扭轉放大係數（Ax）計算所用的極端點（Extreme Points）節點，可由使用者直接指定，而不是自動計算。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Array [String] | — | Optional |
| 1-1 | └ 扭轉放大係數計算目標極端點選擇 | `ADDITIONAL.SELECT_IRREGULAR_ENDS` | Object | — | Required |
| 1-1-1 | 　　└ 節點選擇方式: `false`=自動計算 / `true`=使用者指定 | `SELECT_IRREGULAR_ENDS.USER_DEFINE` | Boolean | — | Required |
| 1-1-2 | 　　└ 指定 2 個極端點節點編號 — 僅當 `USER_DEFINE: true` 時 | `SELECT_IRREGULAR_ENDS.SELECT_NODES` | Array [Integer] | — | Required |

**請求範例 — 含 `ADDITIONAL`**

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

**POST Request Body — X 方向**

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

**POST Response Body — X 方向**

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

## 13. Stiffness Irregularity Check (Soft Story)（勁度不規則檢核（軟弱層））<a id="stiffness-irregularity-check-soft-story"></a>

> **功能：** 勁度不規則（軟弱層，Soft Story）檢核表格。將各樓層勁度（Story Stiffness）與上層勁度的 0.7 倍（0.7Ku1）·0.8 倍平均值（0.8Ku123）比較，並通過樓層勁度比·層間位移角比，按 X/Y 方向判定是否軟弱層（Regular/Irregular）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"STIFFNESS_IRREGULARITY_X"` | X 方向勁度不規則（軟弱層）檢核 |
| `"STIFFNESS_IRREGULARITY_Y"` | Y 方向勁度不規則（軟弱層）檢核 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Story Drift", "Story Shear Force", "Story Stiffness", "Upper Story Stiffness/0.7Ku1", "Upper Story Stiffness/0.8Ku123", "Story Stiffness Ratio", "Story Drift Angle Ratio", "Remark"]
```

### `ADDITIONAL` — 樓層勁度計算方式設置（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。指定軟弱層（Soft Story）判定所用的層間位移計算方式和樓層勁度計算方式。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | System | Optional |
| 1-1 | └ 計算方式設置 | `ADDITIONAL.SET_CALCULATION_METHOD` | Object | — | Required |
| 1-1-1 | 　　└ 層間位移計算方式: `"Drift at the Center of Mass"`(質心位移) / `"Max. Drift of Outer Extreme Points"`(外圍最大位移) / `"Max. Drift of All Vertical Elements"`(全部豎向單元最大位移) | `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` | String | `System` | Optional |
| 1-1-2 | 　　└ 樓層勁度計算方式: `"1 / Story Drift Ratio"`(層間位移比的倒數) / `"Story Shear / Story Drift"`(樓層剪力/層間位移) | `SET_CALCULATION_METHOD.STORY_STIFFNESS_METHOD` | String | `System` | Optional |

> ⚠️ 2026-08-26 確認（article id `49513107644057`）：舊版中有一條註釋，指出官方 Specifications 表的 `"Max. Drfit of All Vertical Elements"` 筆誤（`Drfit`→`Drift`），但複核發現官方原文已更正為 `"Drift"`（不再是筆誤 — 應是上次同步之後官方自行修改的）。另外，這兩項的 `기본값` 在舊版中分别被錯誤寫為 `"Drift at the Center of Mass"`/`"1 / Story Drift Ratio"`，而官方表對兩者都明確為 `Default: System`，因此已更正。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` 預設值（文檔 `System`，官方表 `"Drift at the Center of Mass"`）— en-us 表寫為 `"Drift at the Center of Mass"`，ko 表寫為 `System`。
> - `SET_CALCULATION_METHOD.STORY_STIFFNESS_METHOD` 預設值（文檔 `System`，官方表 `"1 / Story Drift Ratio"`）— en-us 表寫為 `"1 / Story Drift Ratio"`，ko 表寫為 `System`。

**請求範例 — 含 `ADDITIONAL`**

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

**POST Request Body — X 方向**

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

**POST Response Body — X 方向**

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

## 14. Capacity Irregularity Check (Weak Story)（承載力不規則檢核（薄弱層））<a id="capacity-irregularity-check-weak-story"></a>

> **功能：** 承載力不規則（薄弱層，Weak Story）檢核表格。將各樓層的受剪承載力（Story Shear Strength）與上層受剪承載力比較，沿兩個方向（Angle1/Angle2）判定受剪承載力比（Story Shear Strength Ratio）和是否薄弱層（Remark）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"CAPACITY_IRREGULARITY"` | 承載力不規則（薄弱層）檢核 |

### Response HEAD

```json
["Index", "Story", "Level", "Story Height", "Angle1", "Story Shear Strength1", "Upper Story Shear Strength1", "Story Shear Strength Ratio1", "Remark1", "Angle2", "Story Shear Strength2", "Upper Story Shear Strength2", "Story Shear Strength Ratio2", "Remark2"]
```

### `ADDITIONAL` — 承載力計算角度設置（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。指定計算受剪承載力（Story Shear Strength）的基准角度（Angle1），Angle2 自動按 Angle1 + 90° 計算。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ 角度設置 | `ADDITIONAL.SET_ANGLE` | Object | — | Required |
| 1-1-1 | 　　└ Angle1 輸入角度(°) — Angle2 = Angle1 + 90° | `SET_ANGLE.ANGLE` | Number | — | Required |

**請求範例 — 含 `ADDITIONAL`**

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

## 15. Criteria for Regularity in Plan（平面規則性判定標准）<a id="criteria-for-regularity-in-plan"></a>

> **功能：** 平面規則性（Regularity in Plan）判定標准表格。計算平動質量（Translational Mass）·轉動質量（Rotational Mass）、回轉半徑比（Rx）、r²/Is² 值，檢核 X/Y 方向是否平面規則（Regular/Irregular）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"CRITERIA_FOR_REGULARITY_IN_PLAN"` | 平面規則性判定標准 |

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

## 16. Ultimate Story Shear For Check（設計樓層剪力檢核）<a id="ultimate-story-shear-for-check"></a>

> **功能：** 設計樓層剪力檢核（Ultimate Story Shear Force Check）表格。按柱·牆比較作用剪力（Applied Shear Force, Ve）與順時針/逆時針極限剪力（Ultimate Shear Force, Vp），判定是否具備足夠的受剪承載力（OK/NG）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"ULTIMATE_STORY_SHEAR_FORCE_CHECK"` | 設計樓層剪力檢核 |

### Response HEAD

```json
["Index", "Story", "Load Case", "Angle", "Applied Shear Force (Ve)", "Clockwise/Ultimate Shear Force1 (Vp)/Column", "Clockwise/Ultimate Shear Force1 (Vp)/Wall", "Clockwise/Ultimate Shear Force1 (Vp)/SUM", "Clockwise/Ratio1", "Clockwise/Beta1", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/Column", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/Wall", "Counter-Clockwise/Ultimate Shear Force2 (Vp)/SUM", "Counter-Clockwise/Ratio2", "Counter-Clockwise/Beta2", "MIN", "Remark"]
```

### `ADDITIONAL` — 剪力計算角度設置（2026-07-30 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"ADDITIONAL"` 請求物件，現予以收錄。與 [14. Capacity Irregularity Check](#capacity-irregularity-check-weak-story) 字段構成相同（指定計算剪力的基准角度(Angle)），但按官方 Specifications 表，**此處 `SET_ANGLE`/`ANGLE` 均為 Optional** — 第 14 節為 Required，因此兩者的必填與否不同。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Setting | `"ADDITIONAL"` | Object | — | Optional |
| 1-1 | └ 角度設置 | `ADDITIONAL.SET_ANGLE` | Object | — | Optional |
| 1-1-1 | 　　└ 計算角度(°) | `SET_ANGLE.ANGLE` | Number | — | Optional |

**請求範例 — 含 `ADDITIONAL`**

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

## 17. Weight Irregularity Check（重量不規則檢核）<a id="weight-irregularity-check"></a>

> **功能：** 重量不規則（Weight Irregularity）檢核表格。將各樓層重量（Story Weight）與相鄰（下部）樓層重量的 1.25 倍·0.75 倍比較，通過重量比（Story Weight Ratio），按 X/Y 方向判定是否重量不規則（Regular/Irregular）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"WEIGHT_IRREGULARITY_X"` | X 方向重量不規則檢核 |
| `"WEIGHT_IRREGULARITY_Y"` | Y 方向重量不規則檢核 |

### Response HEAD

```json
["Index", "Load Case", "Story", "Level", "Story Height", "Story Weight", "Adjacent Story Weight/1.25M(Lower)", "Adjacent Story Weight/0.75M(Lower)", "Story Weight Ratio", "Story Drift Angle Ratio", "Remark"]
```

### `SET_CALCULATION_METHOD` — 層間位移計算方式設置（2026-07-24 官方收錄）

> ℹ️ 官方手冊中另外記載了 `"SET_CALCULATION_METHOD"` 請求字段，現予以收錄。與其他表格不同，它不被 `"ADDITIONAL"` 物件包裹，而是直接位于 `"Argument"` 之下（= 與 `"TABLE_TYPE"`、`"UNIT"` 等同級）。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Calculation Method | `"SET_CALCULATION_METHOD"` | Object | — | Optional |
| 1-1 | └ 層間位移計算方式: `"Drift at the Center of Mass"`(質心位移) / `"Max. Drift of Outer Extreme Points"`(外圍最大位移) / `"Max. Drift of All Vertical Elements"`(全部豎向單元最大位移) | `SET_CALCULATION_METHOD.STORY_DRIFT_METHOD` | String | `""` | Optional |

**請求範例 — 含 `SET_CALCULATION_METHOD`**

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

**POST Request Body — X 方向**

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

**POST Response Body — X 方向**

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

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下是在執行反應譜分析後，依次提取主要樓層結果表格（層間位移 → 樓層位移 → 樓層剪力(RS) → 扭轉不規則 → 重量不規則）並輸出摘要的工作流。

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
