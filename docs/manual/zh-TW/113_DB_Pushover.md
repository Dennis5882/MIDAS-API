# 113. DB – Pushover（推覆）

> **非官方參考譯文**，原文為 [113_DB_Pushover.md](../113_DB_Pushover.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## Endpoint 列表<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/POGD`](#db-pogd) | Pushover 分析控制資料 | POST, GET, PUT, DELETE |
| 2 | [`/db/POGD-M1`](#db-pogd-m1) | Pushover 全局控制 (Hyper-S) | GET, PUT, DELETE |
| 3 | [`/db/IEPI`](#db-iepi) | Pushover 初始載重忽略單元 | POST, GET, PUT, DELETE |
| 4 | [`/db/PHGE`](#db-phge) | Pushover 鉸特性分配 | POST, GET, PUT, DELETE |
| 5 | [`/db/POLC`](#db-polc) | Pushover 載重狀況 | POST, GET, PUT, DELETE |
| 6 | [`/db/POLC-M1`](#db-polc-m1) | Pushover 載重狀況 (Hyper-S) | GET, PUT, DELETE |

> **參考：** Hyper-S 求解器專用端點（`-M1`）**不支援 POST。** 資料的創建、修改使用 `PUT`，查詢使用 `GET`，刪除使用 `DELETE`。

---

## 1. `/db/POGD` — Pushover Analysis Control Data（Pushover 分析控制資料）<a id="db-pogd"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `SHEAR_R` 類型（文檔 `Number`，官方表 `Integer`）— 官方文章 35992664632601 的請求範例「Pushover Analysis Control Data」中，`Assign.1.PHOP_OPT.SHEAR_R` 使用 `0.4`（number）。

> **功能：** 定義 Pushover（靜力非線性）分析的全局控制資料。包括幾何非線性選項、初始載重方法、非線性分析選項（收斂條件、分析停止條件）、纖維模型選項和鉸資料選項。

### Input URI

```
{base url}/db/POGD
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "POGD": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "GEOMNONLINEAR_TYPE": { "description": "GeometricNonlinearityType", "type": "string" },
      "INITLOADMETHOD": { "description": "InitialLoadAnalysisMethod", "type": "string" },
      "INITLOAD": {
        "description": "InitialLoadCaseList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "LC_NAME": { "description": "LoadCaseName", "type": "string" },
            "LC_TYPE": { "description": "LoadCaseType", "type": "string" },
            "SF": { "description": "ScaleFactor", "type": "number" }
          }
        }
      },
      "bCONSIGNOREELEM": { "description": "ConsiderIgnoreElementsforNL.AnalysisInitialLoad", "type": "boolean" },
      "NONL_OPT": {
        "description": "NonlinearAnalysisOption",
        "type": "object",
        "properties": {
          "bPERMITFAIL": { "description": "NonlinearAnalysisPermitConvergenceFailure", "type": "boolean" },
          "SUBSTEP": { "description": "NonlinearAnalysisMaxNum.ofSubsteps", "type": "integer" },
          "MAXITER": { "description": "MaximumIteration", "type": "integer" },
          "bDISPLNORM": { "description": "UseConvergenceCriteriaDisplacementNorm", "type": "boolean" },
          "bFORCENORM": { "description": "UseConvergenceCriteriaForceNorm", "type": "boolean" },
          "bENERGYNORM": { "description": "UseConvergenceCriteriaEnergyNorm", "type": "boolean" },
          "DISPLNORM": { "description": "DisplacementNorm", "type": "number" },
          "FORCENORM": { "description": "ForceNorm", "type": "number" },
          "ENERGYNORM": { "description": "EnergyNorm", "type": "number" },
          "bSHEARYIELDSTOP": { "description": "UseAnalysisStop-ShearComp.Yield", "type": "boolean" },
          "BSHEARYIELDSTOPBEAM": { "description": "UseAnalysisStop-ShearComp.Yield-Beam/Column", "type": "boolean" },
          "bSHEARYIELDSTOPWALL": { "description": "UseAnalysisStop-ShearComp.Yield-Wall", "type": "boolean" },
          "bAXIALYIELDSTOP": { "description": "UseAnalysisStop-AxialComp.Collapse/Buckling", "type": "boolean" },
          "bAXIALYIELDSTOPBEAM": { "description": "UseAnalysisStop-AxialComp.Collapse/Buckling-Beam/Column", "type": "boolean" },
          "bAXIALYIELDSTOPWALL": { "description": "UseAnalysisStop-AxialComp.Collapse/Buckling-Wall", "type": "boolean" },
          "bAXIALYIELDSTOPTRUSS": { "description": "UseAnalysisStop-AxialComp.Collapse/Buckling-Truss", "type": "boolean" },
          "bSUPPORTDZDIRSTOP": { "description": "UseAnalysisStop-SupportUplifting/Collapse:Dz-Direction", "type": "boolean" },
          "bSUPPORTSTOPUPLIFTING": { "description": "UseAnalysisStop-Uplifting:Dz-Direction", "type": "boolean" },
          "bSUPPORTSTOPCOLLAPSE": { "description": "UseAnalysisStop-Collapse:Dz-Direction", "type": "boolean" }
        }
      },
      "PHOP_OPT": {
        "description": "NonlinearAnalysisOption",
        "type": "object",
        "properties": {
          "bCONSREBARAREA1D": { "description": "FiberModelOption-ConsiderBeam/ColumnReinforcementArea", "type": "boolean" },
          "BEAM_CORE_SIZE": { "description": "FiberModelOption-Beam-ColumnCoreAreasSizeType", "type": "string" },
          "BEAM_CORE_DIV_Y": { "description": "FiberModelOption-Beam-ColumnCoreDivision(y-dir)", "type": "integer" },
          "BEAM_CORE_DIV_Z": { "description": "FiberModelOption-Beam-ColumnCoreDivision(z-dir)", "type": "integer" },
          "BEAM_COVER_SIZE": { "description": "FiberModelOption-Beam-ColumnCoverAreasSizeType", "type": "string" },
          "BEAM_COVER_DIV_Y": { "description": "FiberModelOption-Beam-ColumnCoverDivision(y-dir)", "type": "integer" },
          "BEAM_COVER_DIV_Z": { "description": "FiberModelOption-Beam-ColumnCoverDivision(z-dir)", "type": "integer" },
          "bCONSREBARAREAWALL": { "description": "FiberModelOption-ConsiderWallReinforcementArea", "type": "boolean" },
          "bWALLCONSOUT": { "description": "FiberModelOption-WallConsiderOut-of-planeNonlinearityofPlateType", "type": "boolean" },
          "WALL_CORE_SIZE": { "description": "FiberModelOption-WallCoreFiberAreasSizeType", "type": "string" },
          "WALL_CORE_DIV_Z": { "description": "FiberModelOption-WallCoreDivision(z-dir)", "type": "integer" },
          "WALL_CORE_DIV_Y": { "description": "FiberModelOption-WallCoreDivision(y-dir)", "type": "integer" },
          "WALL_COVER_SIZE": { "description": "FiberModelOption-WallCoverAreasSizeType", "type": "string" },
          "WALL_COVER_DIV_Z": { "description": "FiberModelOption-WallCoverDivision(z-dir)", "type": "integer" },
          "WALL_COVER_DIV_Y": { "description": "FiberModelOption-WallCoverDivision(y-dir)", "type": "integer" },
          "SHEAR_R": { "description": "FiberModelOption-SpringShear", "type": "number" },
          "bASSIGNBYMEMBER": { "description": "AssignHingePropertiestoMemberonlyforMoment-RotationBeam/Column", "type": "boolean" },
          "bTRI_SYM": { "description": "UseTrilinearDefaultStiffnessReductionSymmetrical", "type": "boolean" },
          "TRI_TENS_A1": { "description": "TrilinearDefaultStiffnessReduction-Tens.a1", "type": "number" },
          "TRI_TENS_A2": { "description": "TrilinearDefaultStiffnessReduction-Tens.a2", "type": "number" },
          "TRI_COMP_A1": { "description": "TrilinearDefaultStiffnessReduction-Comp.a1", "type": "number" },
          "TRI_COMP_A2": { "description": "TrilinearDefaultStiffnessReduction-Comp.a2", "type": "number" },
          "bBI_SYM": { "description": "UseBilinearDefaultStiffnessReductionSymmetrical", "type": "boolean" },
          "BI_TENS_A1": { "description": "BilinearDefaultStiffnessReduction-Tens.a1", "type": "number" },
          "BI_COMP_A1": { "description": "BilinearDefaultStiffnessReduction-Comp.a1", "type": "number" },
          "PSPR_APPLY_TYPE": { "description": "PointSpringSupportApplyType", "type": "string" },
          "ELNK_APPLY_TYPE": { "description": "ElasticLinkApplyType", "type": "string" },
          "bUSEAUTOCALCREFERENCE": { "description": "ReferenceCode/ManualforAuto-Calculation", "type": "boolean" },
          "RCDGNCODE": { "description": "RCReferenceDesignCode", "type": "string" },
          "LOC_BEAM": { "description": "ReferenceLocationofBeam/DistributedHinges", "type": "string" },
          "LOC_COLUMN": { "description": "ReferenceLocationofColumn", "type": "string" },
          "SF_WALL": { "description": "ScaleFactorforUltimateRotation-WallScaleFactor", "type": "number" },
          "bSF_BRITTLE": { "description": "ScaleFactorforUltimateRotation-UseBrittleScaleFactor", "type": "boolean" },
          "SF_BRITTLE": { "description": "ScaleFactorforUltimateRotation-BrittleScaleFactor", "type": "number" },
          "bSF_EARTHQUAKE": { "description": "ScaleFactorforUltimateRotation-UseEarthquakeScaleFactor", "type": "boolean" },
          "SF_EARTHQUAKE": { "description": "ScaleFactorforUltimateRotation-EarthquakeScaleFactor", "type": "number" },
          "bSF_SMOOTH_BAR": { "description": "ScaleFactorforUltimateRotation-UseSmoothbarScaleFactor", "type": "boolean" },
          "SF_SMOOTH_BAR": { "description": "ScaleFactorforUltimateRotation-SmoothbarScaleFactor", "type": "number" },
          "SND_SEIS_GRUP": { "description": "SecondarySeismicElementsGroupName", "type": "string" },
          "CONFIDENCE": { "description": "ConfidenceFactor", "type": "number" },
          "bBUCKLING": { "description": "CalcYieldSurfaceofBeamconsideringBuckling", "type": "boolean" },
          "bCALCAXIALFORCE": { "description": "CalcMcConsideringAxialForce(AIJ)", "type": "boolean" }
        }
      },
      "NODECONNECTIVITY": { "description": "WallNodeConnectivity", "type": "string" },
      "bSHOWGRAPHAFTER": { "description": "Misc...-ShowPushoverCurveResultAfterAnalysis", "type": "boolean" },
      "bSHOWGRAPGHDURING": { "description": "Misc...-ShowPushoverCurveduringAnalysis", "type": "boolean" }
    }
  }
}
```

### 參數

**頂層項目**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 幾何非線性類型 · 無："NONE" · 大位移："LARGE_DISP" | `"GEOMNONLINEAR_TYPE"` | String | `"NONE"` | Optional |
| 2 | 初始載重 · 執行非線性靜力分析："PERFORM_ANAL" · 導入靜力/施工階段分析結果："IMPORT_RESULT" | `"INITLOADMETHOD"` | String | `"PERFORM_ANAL"` | Optional |
| 3 | 初始載重狀況列表 · 以物件形式輸入資料 | `"INITLOAD"` | Array [Object] | — | Optional |
| — | [初始載重] 施工階段載重狀況時的載重狀況名稱 (LC_TYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + 數字 (例："Erection Load 1") | `"LC_NAME"` | String | — | **Required** |
| — | [初始載重] 載重狀況類型 · 靜力載重狀況："ST" · 施工階段載重狀況："CS" | `"LC_TYPE"` | String | — | **Required** |
| — | [初始載重] 比例係數 | `"SF"` | Number | — | **Required** |
| 4 | 考慮非線性分析初始載重的忽略單元 · 初始載重為執行非線性靜力分析時 | `"bCONSIGNOREELEM"` | Boolean | `false` | Optional |
| 5 | 非線性分析選項 | `"NONL_OPT"` | Object | — | **Required** |
| 6 | Pushover 鉸資料選項 | `"PHOP_OPT"` | Object | — | Optional |
| 7 | 牆節點連接 · 鉸接："PINNED" · 固接："FIXED" | `"NODECONNECTIVITY"` | String | — | **Required** |
| 8 | [其他] 分析後顯示 Pushover 曲線結果 · 啟用/未啟用 | `"bSHOWGRAPHAFTER"` | Boolean | — | **Required** |
| 9 | [其他] 分析過程中顯示 Pushover 曲線 · 啟用/未啟用 | `"bSHOWGRAPGHDURING"` | Boolean | — | **Required** |

**`NONL_OPT`（非線性分析選項）詳情**

| 組 | Key | 說明 | 類型 | 預設值 |
|------|-----|------|------|--------|
| 一般 | `bPERMITFAIL` | 允許不收斂 | Boolean | `false` |
| 一般 | `SUBSTEP` | 子步最大數 | Integer | — |
| 一般 | `MAXITER` | 最大疊代次數 | Integer | — |
| 收斂條件 | `bDISPLNORM` / `DISPLNORM` | 是否使用位移範數/值 | Boolean/Number | `false` / `0` |
| 收斂條件 | `bFORCENORM` / `FORCENORM` | 是否使用載重範數/值 | Boolean/Number | `false` / `0` |
| 收斂條件 | `bENERGYNORM` / `ENERGYNORM` | 是否使用能量範數/值 | Boolean/Number | `false` / `0` |
| 分析停止 | `bSHEARYIELDSTOP` | 剪切分量降伏時停止 | Boolean | `false` |
| 分析停止 | `BSHEARYIELDSTOPBEAM` | 〃 – 梁/柱 | Boolean | `false` |
| 分析停止 | `bSHEARYIELDSTOPWALL` | 〃 – 牆 | Boolean | `false` |
| 分析停止 | `bAXIALYIELDSTOP` | 軸力分量破壞/挫屈時停止 | Boolean | `false` |
| 分析停止 | `bAXIALYIELDSTOPBEAM` | 〃 – 梁/柱 | Boolean | `false` |
| 分析停止 | `bAXIALYIELDSTOPWALL` | 〃 – 牆 | Boolean | `false` |
| 分析停止 | `bAXIALYIELDSTOPTRUSS` | 〃 – 桁架 | Boolean | `false` |
| 分析停止 | `bSUPPORTDZDIRSTOP` | 支承抬起/破壞（Dz 方向）時停止 | Boolean | `false` |
| 分析停止 | `bSUPPORTSTOPUPLIFTING` | 〃 – 抬起（Uplifting） | Boolean | `false` |
| 分析停止 | `bSUPPORTSTOPCOLLAPSE` | 〃 – 破壞（Collapse） | Boolean | `false` |

**`PHOP_OPT`（Pushover 鉸資料選項）詳情**

| 組 | Key | 說明 | 類型 |
|------|-----|------|------|
| 纖維（梁-柱） | `bCONSREBARAREA1D` | 考慮配筋量 | Boolean |
| 纖維（梁-柱） | `BEAM_CORE_SIZE` | 核心區域尺寸類型 · Auto: `"AUTO"` / Equal: `"EQUAL"` | String |
| 纖維（梁-柱） | `BEAM_CORE_DIV_Y` / `BEAM_CORE_DIV_Z` | 核心區域劃分數 (y/z) | Integer |
| 纖維（梁-柱） | `BEAM_COVER_SIZE` | 保護層區域尺寸類型 | String |
| 纖維（梁-柱） | `BEAM_COVER_DIV_Y` / `BEAM_COVER_DIV_Z` | 保護層區域劃分數 (y/z) | Integer |
| 纖維（牆） | `bCONSREBARAREAWALL` | 考慮配筋量 | Boolean |
| 纖維（牆） | `bWALLCONSOUT` | 考慮板類型的面外非線性 | Boolean |
| 纖維（牆） | `WALL_CORE_SIZE` / `WALL_COVER_SIZE` | 核心/保護層尺寸類型 | String |
| 纖維（牆） | `WALL_CORE_DIV_Z` / `WALL_CORE_DIV_Y` | 核心區域劃分數 (z/y) | Integer |
| 纖維（牆） | `WALL_COVER_DIV_Z` / `WALL_COVER_DIV_Y` | 保護層區域劃分數 (z/y) | Integer |
| 纖維（牆） | `SHEAR_R` | 彈簧剪切係數 | Number |
| 鉸選項 | `bASSIGNBYMEMBER` | 彎矩-轉角梁/柱鉸特性僅按構件分配 | Boolean |
| 勁度折減（3 折線） | `bTRI_SYM` | 是否對稱 | Boolean |
| 勁度折減（3 折線） | `TRI_TENS_A1` / `TRI_TENS_A2` | 受拉 α1/α2 | Number |
| 勁度折減（3 折線） | `TRI_COMP_A1` / `TRI_COMP_A2` | 受壓 α1/α2 | Number |
| 勁度折減（2 折線） | `bBI_SYM` | 是否對稱 | Boolean |
| 勁度折減（2 折線） | `BI_TENS_A1` / `BI_COMP_A1` | 受拉/受壓 α1 | Number |
| 彈簧/連接非線性 | `PSPR_APPLY_TYPE` · `"APPLY"` / `"ASSUME"` | 點彈簧支承應用類型 | String |
| 彈簧/連接非線性 | `ELNK_APPLY_TYPE` · `"APPLY"` / `"ASSUME"` | 彈性連結應用類型 | String |
| 強度自動計算 | `bUSEAUTOCALCREFERENCE` | 使用參考規範/手冊 | Boolean |
| 強度自動計算 | `RCDGNCODE` · `"KISTEC2019"` / `"KISTEC2013"` / `"MOE2019"` / `"MOE2018"` / `"AIK-G-001-2021"` | RC 參考設計規範 | String |
| 強度自動計算 | `LOC_BEAM` · I 端: `"I"` / J 端: `"J"` / 中間: `"M"` | 梁/分佈鉸基准位置 | String |
| 強度自動計算 | `LOC_COLUMN` | 柱基准位置 | String |
| 極限轉角比例係數 | `SF_WALL` | 牆比例係數 | Number |
| 極限轉角比例係數 | `bSF_BRITTLE` / `SF_BRITTLE` | 脆性比例係數 使用/值 | Boolean/Number |
| 極限轉角比例係數 | `bSF_EARTHQUAKE` / `SF_EARTHQUAKE` | 地震比例係數 使用/值 | Boolean/Number |
| 極限轉角比例係數 | `bSF_SMOOTH_BAR` / `SF_SMOOTH_BAR` | 圓形鋼筋比例係數 使用/值 | Boolean/Number |
| 其他 | `SND_SEIS_GRUP` | 2 次耐震單元組名稱 | String |
| 其他 | `CONFIDENCE` | 可靠度係數 | Number |
| 其他 | `bBUCKLING` | 考慮挫屈的降伏面計算 | Boolean |
| 其他 | `bCALCAXIALFORCE` | 考慮軸力的 Mc 計算 (AIJ) | Boolean |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "GEOMNONLINEAR_TYPE": "NONE",
      "INITLOADMETHOD": "PERFORM_ANAL",
      "INITLOAD": [],
      "bCONSIGNOREELEM": true,
      "NONL_OPT": {
        "bPERMITFAIL": true,
        "SUBSTEP": 10,
        "MAXITER": 10,
        "bDISPLNORM": true,
        "bFORCENORM": false,
        "bENERGYNORM": false,
        "DISPLNORM": 0.001,
        "FORCENORM": 0.001,
        "ENERGYNORM": 0.001,
        "bSHEARYIELDSTOP": false,
        "BSHEARYIELDSTOPBEAM": true,
        "bSHEARYIELDSTOPWALL": false,
        "bAXIALYIELDSTOP": false,
        "bAXIALYIELDSTOPBEAM": true,
        "bAXIALYIELDSTOPWALL": false,
        "bAXIALYIELDSTOPTRUSS": false,
        "bSUPPORTDZDIRSTOP": false,
        "bSUPPORTSTOPUPLIFTING": false,
        "bSUPPORTSTOPCOLLAPSE": false
      },
      "PHOP_OPT": {
        "bCONSREBARAREA1D": false,
        "BEAM_CORE_SIZE": "AUTO",
        "BEAM_CORE_DIV_Y": 15,
        "BEAM_CORE_DIV_Z": 15,
        "BEAM_COVER_SIZE": "EQUAL",
        "BEAM_COVER_DIV_Y": 15,
        "BEAM_COVER_DIV_Z": 15,
        "bCONSREBARAREAWALL": false,
        "bWALLCONSOUT": true,
        "WALL_CORE_SIZE": "AUTO",
        "WALL_CORE_DIV_Z": 8,
        "WALL_CORE_DIV_Y": 8,
        "WALL_COVER_SIZE": "AUTO",
        "WALL_COVER_DIV_Z": 8,
        "WALL_COVER_DIV_Y": 1,
        "SHEAR_R": 0.4,
        "bASSIGNBYMEMBER": true,
        "bTRI_SYM": true,
        "TRI_TENS_A1": 0.1,
        "TRI_TENS_A2": 0.05,
        "TRI_COMP_A1": 0.1,
        "TRI_COMP_A2": 0.05,
        "bBI_SYM": true,
        "BI_TENS_A1": 0.05,
        "BI_COMP_A1": 0.05,
        "PSPR_APPLY_TYPE": "ASSUME",
        "ELNK_APPLY_TYPE": "APPLY",
        "bUSEAUTOCALCREFERENCE": true,
        "RCDGNCODE": "KISTEC2019",
        "LOC_BEAM": "M",
        "LOC_COLUMN": "I",
        "SF_WALL": 1.6,
        "bSF_BRITTLE": false,
        "SF_BRITTLE": 1.6,
        "bSF_EARTHQUAKE": false,
        "SF_EARTHQUAKE": 0.85,
        "bSF_SMOOTH_BAR": false,
        "SF_SMOOTH_BAR": 0.575,
        "CONFIDENCE": 1,
        "bBUCKLING": true,
        "bCALCAXIALFORCE": true
      },
      "NODECONNECTIVITY": "PINNED",
      "bSHOWGRAPHAFTER": true,
      "bSHOWGRAPGHDURING": false
    }
  }
}
```

**GET Response Body**

```json
{
  "POGD": {
    "1": {
      "GEOMNONLINEAR_TYPE": "NONE",
      "INITLOADMETHOD": "PERFORM_ANAL",
      "INITLOAD": [],
      "bCONSIGNOREELEM": true,
      "NONL_OPT": { "SUBSTEP": 10, "MAXITER": 10 },
      "PHOP_OPT": { "BEAM_CORE_SIZE": "AUTO" },
      "NODECONNECTIVITY": "PINNED",
      "bSHOWGRAPHAFTER": true,
      "bSHOWGRAPGHDURING": false
    }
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

# ── POST: 푸시오버 해석 제어 데이터 생성 ──────────────────────────
payload = {
    "Assign": {
        "1": {
            "GEOMNONLINEAR_TYPE": "NONE",
            "INITLOADMETHOD": "PERFORM_ANAL",
            "INITLOAD": [],
            "bCONSIGNOREELEM": True,
            "NONL_OPT": {
                "bPERMITFAIL": True,
                "SUBSTEP": 10,
                "MAXITER": 10,
                "bDISPLNORM": True,
                "bFORCENORM": False,
                "bENERGYNORM": False,
                "DISPLNORM": 0.001,
                "FORCENORM": 0.001,
                "ENERGYNORM": 0.001,
                "bSHEARYIELDSTOP": False,
                "BSHEARYIELDSTOPBEAM": True,
                "bSHEARYIELDSTOPWALL": False,
                "bAXIALYIELDSTOP": False,
                "bAXIALYIELDSTOPBEAM": True,
                "bAXIALYIELDSTOPWALL": False,
                "bAXIALYIELDSTOPTRUSS": False,
                "bSUPPORTDZDIRSTOP": False,
                "bSUPPORTSTOPUPLIFTING": False,
                "bSUPPORTSTOPCOLLAPSE": False
            },
            "PHOP_OPT": {
                "bCONSREBARAREA1D": False,
                "BEAM_CORE_SIZE": "AUTO",
                "BEAM_CORE_DIV_Y": 15,
                "BEAM_CORE_DIV_Z": 15,
                "BEAM_COVER_SIZE": "EQUAL",
                "BEAM_COVER_DIV_Y": 15,
                "BEAM_COVER_DIV_Z": 15,
                "bCONSREBARAREAWALL": False,
                "bWALLCONSOUT": True,
                "WALL_CORE_SIZE": "AUTO",
                "WALL_CORE_DIV_Z": 8,
                "WALL_CORE_DIV_Y": 8,
                "WALL_COVER_SIZE": "AUTO",
                "WALL_COVER_DIV_Z": 8,
                "WALL_COVER_DIV_Y": 1,
                "SHEAR_R": 0.4,
                "bASSIGNBYMEMBER": True,
                "bTRI_SYM": True,
                "TRI_TENS_A1": 0.1,
                "TRI_TENS_A2": 0.05,
                "TRI_COMP_A1": 0.1,
                "TRI_COMP_A2": 0.05,
                "bBI_SYM": True,
                "BI_TENS_A1": 0.05,
                "BI_COMP_A1": 0.05,
                "PSPR_APPLY_TYPE": "ASSUME",
                "ELNK_APPLY_TYPE": "APPLY",
                "bUSEAUTOCALCREFERENCE": True,
                "RCDGNCODE": "KISTEC2019",
                "LOC_BEAM": "M",
                "LOC_COLUMN": "I",
                "SF_WALL": 1.6,
                "bSF_BRITTLE": False,
                "SF_BRITTLE": 1.6,
                "bSF_EARTHQUAKE": False,
                "SF_EARTHQUAKE": 0.85,
                "bSF_SMOOTH_BAR": False,
                "SF_SMOOTH_BAR": 0.575,
                "CONFIDENCE": 1,
                "bBUCKLING": True,
                "bCALCAXIALFORCE": True
            },
            "NODECONNECTIVITY": "PINNED",
            "bSHOWGRAPHAFTER": True,
            "bSHOWGRAPGHDURING": False
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/POGD", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 푸시오버 제어 데이터 조회 ────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/POGD", headers=HEADERS)
print("GET:", resp.json())
```

---

## 2. `/db/POGD-M1` — Pushover Global Control (Hyper-S)（Pushover 全局控制 (Hyper-S)）<a id="db-pogd-m1"></a>

> **功能：** 定義 Hyper-S (MEC) 求解器專用 Pushover（靜力非線性耐震性能評估）分析的全局控制選項。可設置幾何非線性類型、初始載重處理、分析中斷條件、疊代（Iteration）控制、鉸（Hinge）選項、圖形顯示選項等。

### Input URI

```
{base url}/db/POGD-M1
```

### Active Methods

`GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "additionalProperties": false,
  "required": [
    "Assign"
  ],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keys are string indices (e.g. \"1\"); each value is a Pushover Global Control settings object.",
      "minProperties": 1,
      "additionalProperties": {
        "type": "object",
        "unevaluatedProperties": false,
        "required": [
          "GEO_NONL_TYPE",
          "INIT_LOAD_TYPE",
          "ITER_CTRL"
        ],
        "allOf": [
          {
            "type": "object",
            "properties": {
              "GEO_NONL_TYPE": {
                "type": "integer",
                "enum": [0, 1, 2],
                "description": "None / P-Delta / Large Displacements"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "INIT_LOAD_TYPE": {
                "type": "integer",
                "enum": [0, 1],
                "description": "Perform Nonlinear Static Analysis for Initial Load / Import Static Analysis / Construction Stage Analysis Results"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "INIT_LOAD_LIST": {
                "type": "array",
                "items": {
                  "type": "object",
                  "additionalProperties": false,
                  "required": ["LC_NAME", "LC_TYPE", "SF"],
                  "properties": {
                    "LC_NAME": {
                      "type": "string",
                      "minLength": 1,
                      "description": "Load Case / Scale Factor / 목록"
                    },
                    "LC_TYPE": {
                      "type": "string",
                      "enum": ["STATIC", "STAGE"],
                      "description": "Load Case / Scale Factor / 목록"
                    },
                    "SF": {
                      "type": "number",
                      "not": { "const": 0 },
                      "description": "Load Case / Scale Factor / 목록"
                    }
                  }
                },
                "description": "Load Case / Scale Factor / 목록 (각 엔트리 {LC_NAME, LC_TYPE, SF}. LC_TYPE='STATIC' 또는 'STAGE')"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "IGNORE_ELEM": {
                "type": "boolean",
                "description": "Consider 'Ignore Elements for Initial Load'"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "ANALYSIS_STOP": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "SHEAR_YIELD": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["OPT_USE"],
                    "properties": {
                      "OPT_USE": {
                        "type": "boolean",
                        "description": "Shear Component Yield / Axial Component Collapse / Support Uplifting-Collapse"
                      },
                      "BEAM_COLUMN": { "type": "boolean", "description": "Beam/Column" },
                      "WALL": { "type": "boolean", "description": "Wall" }
                    },
                    "allOf": [
                      {
                        "description": "If OPT_USE is true, at least one of BEAM_COLUMN or WALL must be true.",
                        "if": {
                          "properties": { "OPT_USE": { "const": true } },
                          "required": ["OPT_USE"]
                        },
                        "then": {
                          "anyOf": [
                            { "properties": { "BEAM_COLUMN": { "const": true } }, "required": ["BEAM_COLUMN"] },
                            { "properties": { "WALL": { "const": true } }, "required": ["WALL"] }
                          ]
                        }
                      },
                      {
                        "description": "If OPT_USE is false, BEAM_COLUMN and WALL must not be provided.",
                        "if": {
                          "properties": { "OPT_USE": { "const": false } },
                          "required": ["OPT_USE"]
                        },
                        "then": {
                          "not": {
                            "anyOf": [
                              { "required": ["BEAM_COLUMN"] },
                              { "required": ["WALL"] }
                            ]
                          }
                        }
                      }
                    ]
                  },
                  "AXIAL_YIELD": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["OPT_USE"],
                    "properties": {
                      "OPT_USE": {
                        "type": "boolean",
                        "description": "Shear Component Yield / Axial Component Collapse / Support Uplifting-Collapse"
                      },
                      "BEAM": { "type": "boolean", "description": "Beam" },
                      "WALL": { "type": "boolean", "description": "Wall" },
                      "TRUSS": { "type": "boolean", "description": "Truss" }
                    },
                    "allOf": [
                      {
                        "description": "If OPT_USE is true, at least one of BEAM, WALL, or TRUSS must be true.",
                        "if": {
                          "properties": { "OPT_USE": { "const": true } },
                          "required": ["OPT_USE"]
                        },
                        "then": {
                          "anyOf": [
                            { "properties": { "BEAM": { "const": true } }, "required": ["BEAM"] },
                            { "properties": { "WALL": { "const": true } }, "required": ["WALL"] },
                            { "properties": { "TRUSS": { "const": true } }, "required": ["TRUSS"] }
                          ]
                        }
                      },
                      {
                        "description": "If OPT_USE is false, BEAM, WALL, and TRUSS must not be provided.",
                        "if": {
                          "properties": { "OPT_USE": { "const": false } },
                          "required": ["OPT_USE"]
                        },
                        "then": {
                          "not": {
                            "anyOf": [
                              { "required": ["BEAM"] },
                              { "required": ["WALL"] },
                              { "required": ["TRUSS"] }
                            ]
                          }
                        }
                      }
                    ]
                  },
                  "SUPPORT_DZ_DIR": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["OPT_USE"],
                    "properties": {
                      "OPT_USE": {
                        "type": "boolean",
                        "description": "Shear Component Yield / Axial Component Collapse / Support Uplifting-Collapse"
                      },
                      "UPLIFT": { "type": "boolean", "description": "Uplift" },
                      "COLLAPSE": { "type": "boolean", "description": "Collapse" }
                    },
                    "allOf": [
                      {
                        "description": "If OPT_USE is true, at least one of UPLIFT or COLLAPSE must be true.",
                        "if": {
                          "properties": { "OPT_USE": { "const": true } },
                          "required": ["OPT_USE"]
                        },
                        "then": {
                          "anyOf": [
                            { "properties": { "UPLIFT": { "const": true } }, "required": ["UPLIFT"] },
                            { "properties": { "COLLAPSE": { "const": true } }, "required": ["COLLAPSE"] }
                          ]
                        }
                      },
                      {
                        "description": "If OPT_USE is false, UPLIFT and COLLAPSE must not be provided.",
                        "if": {
                          "properties": { "OPT_USE": { "const": false } },
                          "required": ["OPT_USE"]
                        },
                        "then": {
                          "not": {
                            "anyOf": [
                              { "required": ["UPLIFT"] },
                              { "required": ["COLLAPSE"] }
                            ]
                          }
                        }
                      }
                    ]
                  }
                },
                "description": "Shear Component Yield / Axial Component Collapse / Support Uplifting-Collapse"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "ITER_CTRL": {
                "type": "object",
                "additionalProperties": false,
                "required": ["MAX_ITER", "NORM_CTRL", "STIFF_UPD_SCHEME"],
                "properties": {
                  "PERMIT_FAIL": {
                    "type": "boolean",
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "MAX_ITER": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "NORM_CTRL": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["DISP", "FORCE", "ENERGY"],
                    "properties": {
                      "DISP": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": ["OPT_USE"],
                        "properties": {
                          "OPT_USE": { "type": "boolean", "description": "Norm option on/off" },
                          "VALUE": { "type": "number", "exclusiveMinimum": 0, "description": "Norm tolerance value" }
                        },
                        "allOf": [
                          {
                            "description": "If OPT_USE is true, VALUE is required.",
                            "if": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] },
                            "then": { "required": ["VALUE"] }
                          },
                          {
                            "description": "If OPT_USE is false, VALUE must not be provided.",
                            "if": { "properties": { "OPT_USE": { "const": false } }, "required": ["OPT_USE"] },
                            "then": { "not": { "required": ["VALUE"] } }
                          }
                        ],
                        "description": "Displacement norm"
                      },
                      "FORCE": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": ["OPT_USE"],
                        "properties": {
                          "OPT_USE": { "type": "boolean", "description": "Norm option on/off" },
                          "VALUE": { "type": "number", "exclusiveMinimum": 0, "description": "Norm tolerance value" }
                        },
                        "allOf": [
                          {
                            "description": "If OPT_USE is true, VALUE is required.",
                            "if": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] },
                            "then": { "required": ["VALUE"] }
                          },
                          {
                            "description": "If OPT_USE is false, VALUE must not be provided.",
                            "if": { "properties": { "OPT_USE": { "const": false } }, "required": ["OPT_USE"] },
                            "then": { "not": { "required": ["VALUE"] } }
                          }
                        ],
                        "description": "Force norm"
                      },
                      "ENERGY": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": ["OPT_USE"],
                        "properties": {
                          "OPT_USE": { "type": "boolean", "description": "Norm option on/off" },
                          "VALUE": { "type": "number", "exclusiveMinimum": 0, "description": "Norm tolerance value" }
                        },
                        "allOf": [
                          {
                            "description": "If OPT_USE is true, VALUE is required.",
                            "if": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] },
                            "then": { "required": ["VALUE"] }
                          },
                          {
                            "description": "If OPT_USE is false, VALUE must not be provided.",
                            "if": { "properties": { "OPT_USE": { "const": false } }, "required": ["OPT_USE"] },
                            "then": { "not": { "required": ["VALUE"] } }
                          }
                        ],
                        "description": "Energy norm"
                      }
                    },
                    "anyOf": [
                      { "properties": { "DISP": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] } } },
                      { "properties": { "FORCE": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] } } },
                      { "properties": { "ENERGY": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] } } }
                    ],
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "STIFF_UPD_SCHEME": {
                    "type": "integer",
                    "enum": [0, 1, 2],
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "ITER_BEF_UPDATE": {
                    "type": "integer",
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "MAX_BISECT_LEVEL": {
                    "type": "integer",
                    "default": 5,
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "SMART_BISECT": {
                    "type": "boolean",
                    "default": false,
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "DIVERGENCE_THRESHOLD": {
                    "type": "number",
                    "default": 3,
                    "description": "Permit Convergence Failure / Maximum Iteration / Norm 3종 / Stiffness Update / Bisection / Divergence"
                  },
                  "LINE_SEARCH": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["OPT_USE"],
                    "properties": {
                      "OPT_USE": {
                        "type": "boolean",
                        "description": "Enable Line Search / Auto·User / Max Line Search Iter / Tol"
                      },
                      "LINE_SEARCH_OPT": {
                        "type": "string",
                        "enum": ["AUTO", "USER"],
                        "description": "Enable Line Search / Auto·User / Max Line Search Iter / Tol"
                      },
                      "START_ITER_NO": {
                        "type": "integer",
                        "description": "Enable Line Search / Auto·User / Max Line Search Iter / Tol"
                      },
                      "MAX_LINE_SEARCH_ITER": {
                        "type": "integer",
                        "description": "Enable Line Search / Auto·User / Max Line Search Iter / Tol"
                      },
                      "LINE_SEARCH_TOL": {
                        "type": "number",
                        "description": "Enable Line Search / Auto·User / Max Line Search Iter / Tol"
                      }
                    },
                    "allOf": [
                      {
                        "description": "If OPT_USE is false, LINE_SEARCH detail fields must not be provided.",
                        "if": { "properties": { "OPT_USE": { "const": false } }, "required": ["OPT_USE"] },
                        "then": {
                          "not": {
                            "anyOf": [
                              { "required": ["LINE_SEARCH_OPT"] },
                              { "required": ["START_ITER_NO"] },
                              { "required": ["MAX_LINE_SEARCH_ITER"] },
                              { "required": ["LINE_SEARCH_TOL"] }
                            ]
                          }
                        }
                      },
                      {
                        "description": "If OPT_USE is true, LINE_SEARCH_OPT is required.",
                        "if": { "properties": { "OPT_USE": { "const": true } }, "required": ["OPT_USE"] },
                        "then": { "required": ["LINE_SEARCH_OPT"] }
                      },
                      {
                        "description": "If LINE_SEARCH_OPT is AUTO, START_ITER_NO, MAX_LINE_SEARCH_ITER, and LINE_SEARCH_TOL must not be provided.",
                        "if": { "properties": { "LINE_SEARCH_OPT": { "const": "AUTO" } }, "required": ["LINE_SEARCH_OPT"] },
                        "then": {
                          "not": {
                            "anyOf": [
                              { "required": ["START_ITER_NO"] },
                              { "required": ["MAX_LINE_SEARCH_ITER"] },
                              { "required": ["LINE_SEARCH_TOL"] }
                            ]
                          }
                        }
                      },
                      {
                        "description": "If LINE_SEARCH_OPT is USER, START_ITER_NO, MAX_LINE_SEARCH_ITER, and LINE_SEARCH_TOL are required.",
                        "if": { "properties": { "LINE_SEARCH_OPT": { "const": "USER" } }, "required": ["LINE_SEARCH_OPT"] },
                        "then": { "required": ["START_ITER_NO", "MAX_LINE_SEARCH_ITER", "LINE_SEARCH_TOL"] }
                      }
                    ],
                    "description": "Enable Line Search / Auto·User / Max Line Search Iter / Tol"
                  }
                },
                "allOf": [
                  {
                    "description": "If STIFF_UPD_SCHEME is 0, ITER_BEF_UPDATE is required.",
                    "if": { "properties": { "STIFF_UPD_SCHEME": { "const": 0 } }, "required": ["STIFF_UPD_SCHEME"] },
                    "then": { "required": ["ITER_BEF_UPDATE"] }
                  },
                  {
                    "description": "If STIFF_UPD_SCHEME is 1 or 2, ITER_BEF_UPDATE must not be provided.",
                    "if": { "properties": { "STIFF_UPD_SCHEME": { "enum": [1, 2] } }, "required": ["STIFF_UPD_SCHEME"] },
                    "then": { "not": { "required": ["ITER_BEF_UPDATE"] } }
                  }
                ],
                "description": "(복합) (세부 필드는 서브 §4 Iteration Control 과 중복 — 메인 대화상자에서 접근 가능)"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "PO_HINGE_OPT": {
                "type": "object",
                "additionalProperties": false,
                "required": ["ASSIGN_BY_MEMBER", "NONL_TYPE", "TRILINEAR", "BILINEAR", "LOC_BEAM", "CALC_YIELDS"],
                "properties": {
                  "ASSIGN_BY_MEMBER": {
                    "type": "boolean",
                    "description": "Hinge Property 옵션 그룹 (TRILINEAR/BILINEAR 강성 저감, LOC_BEAM (I/Mid/J), CALC_YIELDS (Buckling))"
                  },
                  "NONL_TYPE": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["PSPRING_SUP", "EL"],
                    "properties": {
                      "PSPRING_SUP": { "type": "integer", "enum": [0, 1], "description": "Apply nonlinear / Linear" },
                      "EL": { "type": "integer", "enum": [0, 1], "description": "Apply nonlinear / Linear" }
                    },
                    "description": "Apply nonlinear / Linear"
                  },
                  "TRILINEAR": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["TENS_A1", "TENS_A2", "COMP_A1", "COMP_A2", "SYMMETRIC"],
                    "properties": {
                      "TENS_A1": { "type": "number", "description": "Trilinear default stiffness reduction" },
                      "TENS_A2": { "type": "number", "description": "Trilinear default stiffness reduction" },
                      "COMP_A1": { "type": "number", "description": "Trilinear default stiffness reduction" },
                      "COMP_A2": { "type": "number", "description": "Trilinear default stiffness reduction" },
                      "SYMMETRIC": { "type": "boolean", "description": "Trilinear default stiffness reduction" }
                    },
                    "description": "Hinge Property 옵션 그룹 (TRILINEAR/BILINEAR 강성 저감, LOC_BEAM (I/Mid/J), CALC_YIELDS (Buckling))"
                  },
                  "BILINEAR": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": ["TENS_A1", "COMP_A1", "SYMMETRIC"],
                    "properties": {
                      "TENS_A1": { "type": "number", "description": "Bilinear default stiffness reduction" },
                      "COMP_A1": { "type": "number", "description": "Bilinear default stiffness reduction" },
                      "SYMMETRIC": { "type": "boolean", "description": "Bilinear default stiffness reduction" }
                    },
                    "description": "Hinge Property 옵션 그룹 (TRILINEAR/BILINEAR 강성 저감, LOC_BEAM (I/Mid/J), CALC_YIELDS (Buckling))"
                  },
                  "LOC_BEAM": {
                    "type": "integer",
                    "enum": [0, 1, 2],
                    "description": "Hinge Property 옵션 그룹 (TRILINEAR/BILINEAR 강성 저감, LOC_BEAM (I/Mid/J), CALC_YIELDS (Buckling))"
                  },
                  "CALC_YIELDS": {
                    "type": "boolean",
                    "description": "Hinge Property 옵션 그룹 (TRILINEAR/BILINEAR 강성 저감, LOC_BEAM (I/Mid/J), CALC_YIELDS (Buckling))"
                  }
                },
                "description": "Hinge Property 옵션 그룹 (TRILINEAR/BILINEAR 강성 저감, LOC_BEAM (I/Mid/J), CALC_YIELDS (Buckling))"
              }
            }
          },
          {
            "type": "object",
            "properties": {
              "MISC": {
                "type": "object",
                "additionalProperties": false,
                "required": ["SHOW_GRAPH_AFTER", "SHOW_GRAPH_DURING"],
                "properties": {
                  "SHOW_GRAPH_AFTER": { "type": "boolean", "description": "Show Pushover Curve Result After Analysis" },
                  "SHOW_GRAPH_DURING": { "type": "boolean", "description": "Show Pushover Curve during Analyzing" }
                },
                "description": "Pushover Misc Options"
              }
            }
          },
          {
            "description": "If GEO_NONL_TYPE is Large Displacements or P-Delta, INIT_LOAD_TYPE must be 0.",
            "if": {
              "properties": { "GEO_NONL_TYPE": { "enum": [1, 2] } },
              "required": ["GEO_NONL_TYPE"]
            },
            "then": { "properties": { "INIT_LOAD_TYPE": { "const": 0 } } }
          },
          {
            "description": "If INIT_LOAD_TYPE is 1, IGNORE_ELEM must not be provided.",
            "if": {
              "properties": { "INIT_LOAD_TYPE": { "const": 1 } },
              "required": ["INIT_LOAD_TYPE"]
            },
            "then": { "not": { "required": ["IGNORE_ELEM"] } }
          }
        ]
      }
    }
  }
}
```

### 參數

在 `Assign` 物件下，以 `"1"`、`"2"` 等字符串索引為鍵，定義各項目的 Pushover Global Control 設置。

| No. | 說明 | Key | 值類型 | 預設值/enum | 必填 |
|-----|------|-----|-----------|-------------|------|
| 1 | 幾何非線性類型 (None: 0 / Large Displacements: 1 / P-Delta: 2)。GEO_NONL_TYPE 為 1 或 2 時，INIT_LOAD_TYPE 必須為 0 | `GEO_NONL_TYPE` | integer (enum) | - | **Required** |
| 2 | 初始載重類型 (執行非線性靜力分析: 0 / 導入靜力·施工階段分析結果: 1) | `INIT_LOAD_TYPE` | integer (enum) | - | **Required** |
| 3 | 初始載重載重狀況列表 (INIT_LOAD_TYPE=1 時不可指定 IGNORE_ELEM) | `INIT_LOAD_LIST` | array [object] | - | Optional |
| 3-1 | └ 施工階段載重狀況時的載重狀況名稱 (LC_TYPE: "STAGE") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + 數字 (例："Erection Load 1") | `INIT_LOAD_LIST[].LC_NAME` | string | - | 必填（使用陣列時） |
| 3-2 | └ 載重狀況類型 (Static: STATIC / Stage: STAGE) | `INIT_LOAD_LIST[].LC_TYPE` | string (enum) | - | 必填（使用陣列時） |
| 3-3 | └ 比例係數（Scale Factor），不可為 0 | `INIT_LOAD_LIST[].SF` | number | - | 必填（使用陣列時） |
| 4 | 計算初始載重時的單元忽略選項（Ignore Elements for Initial Load）。INIT_LOAD_TYPE=1 時不可提供 | `IGNORE_ELEM` | boolean | - | Optional |
| 5 | 分析中斷（Analysis Stop）條件組 | `ANALYSIS_STOP` | object | - | Optional |
| 5-1 | └ 剪切分量降伏（Shear Component Yield） | `ANALYSIS_STOP.SHEAR_YIELD` | object | - | Optional |
| 5-1-a | 　　└ 是否使用 | `ANALYSIS_STOP.SHEAR_YIELD.OPT_USE` | boolean | - | 必填。為 true 時 BEAM_COLUMN/WALL 中至少 1 個為 true，為 false 時兩者均不填寫 |
| 5-1-b | 　　└ Beam/Column | `ANALYSIS_STOP.SHEAR_YIELD.BEAM_COLUMN` | boolean | - | Optional |
| 5-1-c | 　　└ Wall | `ANALYSIS_STOP.SHEAR_YIELD.WALL` | boolean | - | 選填 |
| 5-2 | └ 軸向分量破壞/挫屈（Axial Component Collapse） | `ANALYSIS_STOP.AXIAL_YIELD` | object | - | Optional |
| 5-2-a | 　　└ 是否使用 | `ANALYSIS_STOP.AXIAL_YIELD.OPT_USE` | boolean | - | 必填。為 true 時 BEAM/WALL/TRUSS 中至少 1 個為 true，為 false 時均不填寫 |
| 5-2-b | 　　└ Beam | `ANALYSIS_STOP.AXIAL_YIELD.BEAM` | boolean | - | Optional |
| 5-2-c | 　　└ Wall | `ANALYSIS_STOP.AXIAL_YIELD.WALL` | boolean | - | 選填 |
| 5-2-d | 　　└ Truss | `ANALYSIS_STOP.AXIAL_YIELD.TRUSS` | boolean | - | Optional |
| 5-3 | └ 支承抬起/破壞：Dz 方向（Support Uplifting/Collapse） | `ANALYSIS_STOP.SUPPORT_DZ_DIR` | object | - | Optional |
| 5-3-a | 　　└ 是否使用 | `ANALYSIS_STOP.SUPPORT_DZ_DIR.OPT_USE` | boolean | - | 必填。為 true 時 UPLIFT/COLLAPSE 中至少 1 個為 true，為 false 時兩者均不填寫 |
| 5-3-b | 　　└ Uplift | `ANALYSIS_STOP.SUPPORT_DZ_DIR.UPLIFT` | boolean | - | Optional |
| 5-3-c | 　　└ Collapse | `ANALYSIS_STOP.SUPPORT_DZ_DIR.COLLAPSE` | boolean | - | Optional |
| 6 | 疊代控制（Iteration Controls） | `ITER_CTRL` | object | - | **Required** |
| 6-1 | └ 允許收斂失敗（Permit Convergence Failure） | `ITER_CTRL.PERMIT_FAIL` | boolean | - | Optional |
| 6-2 | └ 最大疊代次數（Maximum Iteration），≥1 | `ITER_CTRL.MAX_ITER` | integer | - | **Required** |
| 6-3 | └ 收斂准則（Convergence Criteria） | `ITER_CTRL.NORM_CTRL` | object | - | **Required** |
| 6-3-a | 　　└ 位移範數（Displacement norm） | `ITER_CTRL.NORM_CTRL.DISP` | object | - | **Required** |
| 6-3-a-i | 　　　　└ 是否使用 | `ITER_CTRL.NORM_CTRL.DISP.OPT_USE` | boolean | - | **Required** |
| 6-3-a-ii | 　　　　└ 容差值 (>0)。DISP.OPT_USE=true 時必填，false 時不可提供 | `ITER_CTRL.NORM_CTRL.DISP.VALUE` | number | - | **Required** |
| 6-3-b | 　　└ 載重範數（Force norm） | `ITER_CTRL.NORM_CTRL.FORCE` | object | - | **Required** |
| 6-3-b-i | 　　　　└ 是否使用 | `ITER_CTRL.NORM_CTRL.FORCE.OPT_USE` | boolean | - | **Required** |
| 6-3-b-ii | 　　　　└ 容差值 (>0)。FORCE.OPT_USE=true 時必填，false 時不可提供 | `ITER_CTRL.NORM_CTRL.FORCE.VALUE` | number | - | **Required** |
| 6-3-c | 　　└ 能量範數（Energy norm） | `ITER_CTRL.NORM_CTRL.ENERGY` | object | - | **Required** |
| 6-3-c-i | 　　　　└ 是否使用 | `ITER_CTRL.NORM_CTRL.ENERGY.OPT_USE` | boolean | - | **Required** |
| 6-3-c-ii | 　　　　└ 容差值 (>0)。ENERGY.OPT_USE=true 時必填，false 時不可提供 | `ITER_CTRL.NORM_CTRL.ENERGY.VALUE` | number | - | **Required** |
| 6-4 | └ 勁度更新方式 (Custom: 0 / Full Newton-Raphson: 1 / Initial Stiffness: 2) | `ITER_CTRL.STIFF_UPD_SCHEME` | integer (enum) | - | **Required** |
| 6-5 | └ 勁度更新前的疊代次數。STIFF_UPD_SCHEME=0 時必填，為 1、2 時不可提供 | `ITER_CTRL.ITER_BEF_UPDATE` | integer | - | **Required** |
| 6-6 | └ 最大二分（Bisection）層級 | `ITER_CTRL.MAX_BISECT_LEVEL` | integer | 5 | Optional |
| 6-7 | └ 使用 Smart Bisection | `ITER_CTRL.SMART_BISECT` | boolean | false | Optional |
| 6-8 | └ 發散閾值（Divergence Threshold） | `ITER_CTRL.DIVERGENCE_THRESHOLD` | number | 3 | Optional |
| 6-9 | └ 使用 Line Search | `ITER_CTRL.LINE_SEARCH` | object | - | Optional |
| 6-9-a | 　　└ 是否使用。false 時所有詳細字段均不可提供，true 時 LINE_SEARCH_OPT 必填 | `ITER_CTRL.LINE_SEARCH.OPT_USE` | boolean | - | **Required** |
| 6-9-b | 　　└ Line Search 選項 (Auto: AUTO / User: USER)。AUTO 時不可提供詳細值，USER 時詳細值均必填 | `ITER_CTRL.LINE_SEARCH.LINE_SEARCH_OPT` | string (enum) | - | 條件必填 |
| 6-9-c | 　　└ Line Search 起始疊代次數（USER 時必填） | `ITER_CTRL.LINE_SEARCH.START_ITER_NO` | integer | - | **Required** |
| 6-9-d | 　　└ 每次疊代最大 Line Search 次數（USER 時必填） | `ITER_CTRL.LINE_SEARCH.MAX_LINE_SEARCH_ITER` | integer | - | **Required** |
| 6-9-e | 　　└ Line Search 容差（USER 時必填） | `ITER_CTRL.LINE_SEARCH.LINE_SEARCH_TOL` | number | - | **Required** |
| 7 | Pushover 鉸資料選項 | `PO_HINGE_OPT` | object | - | Optional |
| 7-1 | └ 僅對構件指定鉸特性 | `PO_HINGE_OPT.ASSIGN_BY_MEMBER` | boolean | - | **Required** |
| 7-2 | └ Skeleton Curve 基本勁度折減比 (Trilinear) | `PO_HINGE_OPT.TRILINEAR` | object | - | **Required** |
| 7-2-a | 　　└ α1 (+) | `PO_HINGE_OPT.TRILINEAR.TENS_A1` | number | - | **Required** |
| 7-2-b | 　　└ α2 (+) | `PO_HINGE_OPT.TRILINEAR.TENS_A2` | number | - | **Required** |
| 7-2-c | 　　└ α1 (-) | `PO_HINGE_OPT.TRILINEAR.COMP_A1` | number | - | **Required** |
| 7-2-d | 　　└ α2 (-) | `PO_HINGE_OPT.TRILINEAR.COMP_A2` | number | - | **Required** |
| 7-2-e | 　　└ 是否對稱（SYMMETRIC） | `PO_HINGE_OPT.TRILINEAR.SYMMETRIC` | boolean | - | **Required** |
| 7-3 | └ 鉸特性基本勁度折減比 (Bilinear) | `PO_HINGE_OPT.BILINEAR` | object | - | **Required** |
| 7-3-a | 　　└ α1 (+) | `PO_HINGE_OPT.BILINEAR.TENS_A1` | number | - | **Required** |
| 7-3-b | 　　└ α1 (-) | `PO_HINGE_OPT.BILINEAR.COMP_A1` | number | - | **Required** |
| 7-3-c | 　　└ 是否對稱（SYMMETRIC） | `PO_HINGE_OPT.BILINEAR.SYMMETRIC` | boolean | - | **Required** |
| 7-4 | └ 點彈簧支承及彈性連結非線性類型 | `PO_HINGE_OPT.NONL_TYPE` | object | - | **Required** |
| 7-4-a | 　　└ 點彈簧支承應用方式 (Apply Nonlinear: 0 / Linear: 1) | `PO_HINGE_OPT.NONL_TYPE.PSPRING_SUP` | integer (enum) | - | **Required** |
| 7-4-b | 　　└ 彈性連結應用方式 (Apply Nonlinear: 0 / Linear: 1) | `PO_HINGE_OPT.NONL_TYPE.EL` | integer (enum) | - | **Required** |
| 7-5 | └ 分佈鉸基准位置 (I-End: 0 / Mid-span: 1 / J-End: 2) | `PO_HINGE_OPT.LOC_BEAM` | integer (enum) | - | **Required** |
| 7-6 | └ 考慮挫屈的 Beam 降伏面計算 | `PO_HINGE_OPT.CALC_YIELDS` | boolean | - | **Required** |
| 8 | Pushover 其他（Misc）選項 | `MISC` | object | - | Optional |
| 8-1 | └ 分析後顯示 Pushover 曲線結果 | `MISC.SHOW_GRAPH_AFTER` | boolean | - | **Required** |
| 8-2 | └ 分析過程中顯示 Pushover 曲線 | `MISC.SHOW_GRAPH_DURING` | boolean | - | **Required** |

> ⚠️ **2026-08-26 確認：** `GEO_NONL_TYPE` 的 enum 順序此前誤記為 None:0/P-Delta:1/Large Displacements:2。原文 JSON Schema 的 description 中單詞羅列順序為 "None / P-Delta / Large Displacements"，推測是照此記錄所致，但原文 Specifications 表明確按 None:0/**Large Displacements:1**/**P-Delta:2** 編號（Schema 說明文字與表互相矛盾 — 以表為准）。108 章 `/db/THGC-M1` 的同名字段 `GEO_NONL_TYPE` 同樣為 0=None/1=Large Disp/2=P-Delta 順序，已交叉確認（文章 id `56511008007705`）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `ANALYSIS_STOP.SHEAR_YIELD.OPT_USE` 必填（文檔 `필수. true이면 BEAM_COLUMN/WALL 중 최소 1개는 true, false이면 둘 다 미기재`，官方表 `Required`）— 說明中保留的官方適用條件不足以去掉必填欄的條件。
> - `ANALYSIS_STOP.AXIAL_YIELD.OPT_USE` 必填（文檔 `필수. true이면 BEAM/WALL/TRUSS 중 최소 1개는 true, false이면 모두 미기재`，官方表 `Required`）— 說明中保留的官方適用條件不足以去掉必填欄的條件。
> - `ANALYSIS_STOP.SUPPORT_DZ_DIR.OPT_USE` 必填（文檔 `필수. true이면 UPLIFT/COLLAPSE 중 최소 1개는 true, false이면 둘 다 미기재`，官方表 `Required`）— 說明中保留的官方適用條件不足以去掉必填欄的條件。
> - `ITER_CTRL.LINE_SEARCH.LINE_SEARCH_OPT` 必填（文檔 `조건부 필수`，官方表 `Required`）— 說明中保留的官方適用條件不足以去掉必填欄的條件。

### Request / Response JSON

**PUT 請求本文**
```json
{
  "Assign": {
    "1": {
      "GEO_NONL_TYPE": 0,
      "INIT_LOAD_TYPE": 0,
      "INIT_LOAD_LIST": [
        { "LC_NAME": "DL", "LC_TYPE": "STATIC", "SF": 1 },
        { "LC_NAME": "LL", "LC_TYPE": "STATIC", "SF": 0.25 },
        { "LC_NAME": "EQX", "LC_TYPE": "STATIC", "SF": 1 },
        { "LC_NAME": "EQY", "LC_TYPE": "STATIC", "SF": 1 },
        { "LC_NAME": "STAGE_FINAL", "LC_TYPE": "STAGE", "SF": 1 }
      ],
      "IGNORE_ELEM": true,
      "ANALYSIS_STOP": {
        "SHEAR_YIELD": { "OPT_USE": true, "BEAM_COLUMN": true, "WALL": true },
        "AXIAL_YIELD": { "OPT_USE": true, "BEAM": true, "WALL": true, "TRUSS": true },
        "SUPPORT_DZ_DIR": { "OPT_USE": true, "UPLIFT": true, "COLLAPSE": true }
      },
      "ITER_CTRL": {
        "PERMIT_FAIL": false,
        "MAX_ITER": 30,
        "NORM_CTRL": {
          "DISP": { "OPT_USE": true, "VALUE": 0.001 },
          "FORCE": { "OPT_USE": true, "VALUE": 0.001 },
          "ENERGY": { "OPT_USE": true, "VALUE": 0.0001 }
        },
        "STIFF_UPD_SCHEME": 0,
        "ITER_BEF_UPDATE": 5,
        "MAX_BISECT_LEVEL": 8,
        "SMART_BISECT": true,
        "DIVERGENCE_THRESHOLD": 3,
        "LINE_SEARCH": {
          "OPT_USE": true,
          "LINE_SEARCH_OPT": "USER",
          "START_ITER_NO": 3,
          "MAX_LINE_SEARCH_ITER": 10,
          "LINE_SEARCH_TOL": 0.8
        }
      },
      "PO_HINGE_OPT": {
        "ASSIGN_BY_MEMBER": true,
        "NONL_TYPE": { "PSPRING_SUP": 1, "EL": 1 },
        "TRILINEAR": { "TENS_A1": 0.1, "TENS_A2": 0.05, "COMP_A1": 0.1, "COMP_A2": 0.05, "SYMMETRIC": true },
        "BILINEAR": { "TENS_A1": 0.1, "COMP_A1": 0.1, "SYMMETRIC": true },
        "LOC_BEAM": 0,
        "CALC_YIELDS": true
      },
      "MISC": {
        "SHOW_GRAPH_AFTER": true,
        "SHOW_GRAPH_DURING": true
      }
    }
  }
}
```

**GET Response Body**
```json
{
  "POGD-M1": {
    "1": {
      "GEO_NONL_TYPE": 0,
      "INIT_LOAD_TYPE": 0,
      "INIT_LOAD_LIST": [
        { "LC_NAME": "DL", "LC_TYPE": "STATIC", "SF": 1 },
        { "LC_NAME": "LL", "LC_TYPE": "STATIC", "SF": 0.25 },
        { "LC_NAME": "EQX", "LC_TYPE": "STATIC", "SF": 1 },
        { "LC_NAME": "EQY", "LC_TYPE": "STATIC", "SF": 1 },
        { "LC_NAME": "STAGE_FINAL", "LC_TYPE": "STAGE", "SF": 1 }
      ],
      "IGNORE_ELEM": true,
      "ANALYSIS_STOP": {
        "SHEAR_YIELD": { "OPT_USE": true, "BEAM_COLUMN": true, "WALL": true },
        "AXIAL_YIELD": { "OPT_USE": true, "BEAM": true, "WALL": true, "TRUSS": true },
        "SUPPORT_DZ_DIR": { "OPT_USE": true, "UPLIFT": true, "COLLAPSE": true }
      },
      "ITER_CTRL": {
        "PERMIT_FAIL": false,
        "MAX_ITER": 30,
        "NORM_CTRL": {
          "DISP": { "OPT_USE": true, "VALUE": 0.001 },
          "FORCE": { "OPT_USE": true, "VALUE": 0.001 },
          "ENERGY": { "OPT_USE": true, "VALUE": 0.0001 }
        },
        "STIFF_UPD_SCHEME": 0,
        "ITER_BEF_UPDATE": 5,
        "MAX_BISECT_LEVEL": 8,
        "SMART_BISECT": true,
        "DIVERGENCE_THRESHOLD": 3,
        "LINE_SEARCH": {
          "OPT_USE": true,
          "LINE_SEARCH_OPT": "USER",
          "START_ITER_NO": 3,
          "MAX_LINE_SEARCH_ITER": 10,
          "LINE_SEARCH_TOL": 0.8
        }
      },
      "PO_HINGE_OPT": {
        "ASSIGN_BY_MEMBER": true,
        "NONL_TYPE": { "PSPRING_SUP": 1, "EL": 1 },
        "TRILINEAR": { "TENS_A1": 0.1, "TENS_A2": 0.05, "COMP_A1": 0.1, "COMP_A2": 0.05, "SYMMETRIC": true },
        "BILINEAR": { "TENS_A1": 0.1, "COMP_A1": 0.1, "SYMMETRIC": true },
        "LOC_BEAM": 0,
        "CALC_YIELDS": true
      },
      "MISC": {
        "SHOW_GRAPH_AFTER": true,
        "SHOW_GRAPH_DURING": true
      }
    }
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

# ── PUT: Pushover Global Control(Hyper-S) 등록/수정 ───────────────
def put_pushover_global_control():
    payload = {
        "Assign": {
            "1": {
                "GEO_NONL_TYPE": 0,       # None
                "INIT_LOAD_TYPE": 0,      # 비선형 정적해석으로 초기하중 산정
                "INIT_LOAD_LIST": [
                    {"LC_NAME": "DL", "LC_TYPE": "STATIC", "SF": 1},
                    {"LC_NAME": "LL", "LC_TYPE": "STATIC", "SF": 0.25},
                    {"LC_NAME": "EQX", "LC_TYPE": "STATIC", "SF": 1},
                    {"LC_NAME": "EQY", "LC_TYPE": "STATIC", "SF": 1},
                    {"LC_NAME": "STAGE_FINAL", "LC_TYPE": "STAGE", "SF": 1}
                ],
                "IGNORE_ELEM": True,
                "ANALYSIS_STOP": {
                    "SHEAR_YIELD": {"OPT_USE": True, "BEAM_COLUMN": True, "WALL": True},
                    "AXIAL_YIELD": {"OPT_USE": True, "BEAM": True, "WALL": True, "TRUSS": True},
                    "SUPPORT_DZ_DIR": {"OPT_USE": True, "UPLIFT": True, "COLLAPSE": True}
                },
                "ITER_CTRL": {
                    "PERMIT_FAIL": False,
                    "MAX_ITER": 30,
                    "NORM_CTRL": {
                        "DISP": {"OPT_USE": True, "VALUE": 0.001},
                        "FORCE": {"OPT_USE": True, "VALUE": 0.001},
                        "ENERGY": {"OPT_USE": True, "VALUE": 0.0001}
                    },
                    "STIFF_UPD_SCHEME": 0,       # Custom -> ITER_BEF_UPDATE 필수
                    "ITER_BEF_UPDATE": 5,
                    "MAX_BISECT_LEVEL": 8,
                    "SMART_BISECT": True,
                    "DIVERGENCE_THRESHOLD": 3,
                    "LINE_SEARCH": {
                        "OPT_USE": True,
                        "LINE_SEARCH_OPT": "USER",   # USER -> 세부값 필수
                        "START_ITER_NO": 3,
                        "MAX_LINE_SEARCH_ITER": 10,
                        "LINE_SEARCH_TOL": 0.8
                    }
                },
                "PO_HINGE_OPT": {
                    "ASSIGN_BY_MEMBER": True,
                    "NONL_TYPE": {"PSPRING_SUP": 1, "EL": 1},
                    "TRILINEAR": {"TENS_A1": 0.1, "TENS_A2": 0.05, "COMP_A1": 0.1, "COMP_A2": 0.05, "SYMMETRIC": True},
                    "BILINEAR": {"TENS_A1": 0.1, "COMP_A1": 0.1, "SYMMETRIC": True},
                    "LOC_BEAM": 0,
                    "CALC_YIELDS": True
                },
                "MISC": {
                    "SHOW_GRAPH_AFTER": True,
                    "SHOW_GRAPH_DURING": True
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/POGD-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("PUT:", resp.status_code, resp.json())

# ── GET: Pushover Global Control(Hyper-S) 조회 ────────────────────
def get_pushover_global_control():
    resp = requests.get(f"{BASE_URL}/db/POGD-M1", headers=HEADERS)
    resp.raise_for_status()
    print("GET:", resp.json())

put_pushover_global_control()
get_pushover_global_control()
```

---

## 3. `/db/IEPI` — Ignore Elements for Pushover Initial Load（Pushover 初始載重忽略單元）<a id="db-iepi"></a>

> **功能：** 指定計算非線性（Pushover）分析初始載重時要忽略的單元。Assign Key 為單元 ID。

### Input URI

```
{base url}/db/IEPI
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "IEPI": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "B_IGNORE": { "description": "IgnoreElementsforNL.AnalysisInitialLoad", "type": "boolean" }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 考慮非線性分析初始載重的忽略單元 | `"B_IGNORE"` | Boolean | `false` | Optional |

> **參考：** Assign Key 為**單元 ID**（不是序號）。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "59": { "B_IGNORE": true },
    "60": { "B_IGNORE": true },
    "61": { "B_IGNORE": true },
    "62": { "B_IGNORE": true },
    "63": { "B_IGNORE": true },
    "64": { "B_IGNORE": true },
    "65": { "B_IGNORE": true },
    "66": { "B_IGNORE": true },
    "67": { "B_IGNORE": true },
    "68": { "B_IGNORE": true },
    "69": { "B_IGNORE": true },
    "70": { "B_IGNORE": true }
  }
}
```

**GET Response Body**

```json
{
  "IEPI": {
    "59": { "B_IGNORE": true },
    "60": { "B_IGNORE": true }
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

# ── POST: 초기하중 계산에서 특정 요소들 무시 지정 ─────────────────
ignore_elements = [59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70]
payload = {
    "Assign": {
        str(elem_id): {"B_IGNORE": True} for elem_id in ignore_elements
    }
}
resp = requests.post(f"{BASE_URL}/db/IEPI", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 무시 요소 목록 조회 ───────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/IEPI", headers=HEADERS)
ignored = resp.json().get("IEPI", {})
print(f"무시된 요소 수: {len(ignored)}")
print(f"요소 ID 목록: {list(ignored.keys())}")

# ── DELETE: 특정 요소를 무시 목록에서 제거 ─────────────────────────
resp = requests.delete(f"{BASE_URL}/db/IEPI/59", headers=HEADERS)
print("DELETE:", resp.status_code)
```

---

## 4. `/db/PHGE` — Assign Pushover Hinge Properties（Pushover 鉸特性分配）<a id="db-phge"></a>

> **功能：** 為單元分配 Pushover 鉸特性。Assign Key 為分配序號，單元 ID（`ID`）和單元類型（`TYPE`）作為獨立字段指定。

### Input URI

```
{base url}/db/PHGE
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "PHGE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "ID": { "description": "ID", "type": "integer" },
      "TYPE": { "description": "ElementType", "type": "string" },
      "HINGE_TYPE": { "description": "PushoverHingeType", "type": "string" },
      "FIBER_KEY": { "description": "FiberKey", "type": "integer" }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | ID | `"ID"` | Integer | — | **Required** |
| 2 | 單元類型 | `"TYPE"` | String | — | **Required** |
| 3 | Pushover 鉸類型 | `"HINGE_TYPE"` | String | — | **Required** |
| 4 | 纖維 Key | `"FIBER_KEY"` | Integer | — | **Required** |

> ⚠️ **2026-08-26 確認：** `TYPE` 在原文中是限定為 `"BEAM"`/`"WALL"`/`"TRUSS"`/`"G-LINK"` 4 個值的 enum，且 `"WALL"` 在原文中帶有 "MIDAS GEN NX only" 圖標 — 此前文檔以「例：」的形式非限定地羅列，並遺漏了 `"G-LINK"`（文章 id `35992838417049`）。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "15": {
      "ID": 1,
      "TYPE": "BEAM",
      "HINGE_TYPE": "Myz_15",
      "FIBER_KEY": 0
    }
  }
}
```

**GET Response Body**

```json
{
  "PHGE": {
    "15": {
      "ID": 1,
      "TYPE": "BEAM",
      "HINGE_TYPE": "Myz_15",
      "FIBER_KEY": 0
    }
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

# ── POST: 요소에 푸시오버 힌지 속성 배정 ──────────────────────────
payload = {
    "Assign": {
        "15": {
            "ID": 1,
            "TYPE": "BEAM",
            "HINGE_TYPE": "Myz_15",
            "FIBER_KEY": 0
        },
        "16": {
            "ID": 2,
            "TYPE": "BEAM",
            "HINGE_TYPE": "Myz_15",
            "FIBER_KEY": 0
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/PHGE", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 배정된 힌지 속성 조회 ─────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/PHGE", headers=HEADERS)
hinges = resp.json().get("PHGE", {})
for key, val in hinges.items():
    print(f"  [{key}] Element ID={val['ID']} ({val['TYPE']}) → {val['HINGE_TYPE']}")
```

---

## 5. `/db/POLC` — Pushover Load Cases（Pushover 載重狀況）<a id="db-polc"></a>

> **功能：** 定義 Pushover（靜力非線性）載重狀況。設置增量方法（載重控制/位移控制）、分析停止條件、載重模式（靜力載重/均勻加速度/振型/歸一化振型）。

### Input URI

```
{base url}/db/POLC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "POLC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "LCNAME": { "description": "LoadCaseName", "type": "string" },
      "DESC": { "description": "Description", "type": "string" },
      "INCRE_STEP": { "description": "IncrementSteps", "type": "integer" },
      "bCONS_PDELTA": { "description": "ConsiderP-DeltaEffect", "type": "boolean" },
      "bUSEINITIAL": { "description": "UseInitialLoad", "type": "boolean" },
      "bREACOUTPUT": { "description": "CumulativeReaction/StoryShearbyInitialLoad", "type": "boolean" },
      "INCRE_METHOD": { "description": "IncrementMethod", "type": "string" },
      "STEPCTRLOPTION": { "description": "SteppingControlOption", "type": "string" },
      "INCFUNC_KEY": { "description": "IncrementalControlFunctionKey", "type": "integer" },
      "STIFF_RATIO": { "description": "AnalysisStoppingConditionCurrentStiffnessRatio", "type": "number" },
      "bLIMITDEFORMANGLE": { "description": "UseLimitInter-StoryDeformationAngle", "type": "boolean" },
      "LIMITDEFORMANGLE": { "description": "LimitInter-StoryDeformationAngle(1/[rad])", "type": "number" },
      "bDRIFTMAX": { "description": "MaximumDriftofAllVerticalElements", "type": "boolean" },
      "bDRIFTCENTER": { "description": "DriftattheCenterofFloorDiaphragm(StoryCenter)", "type": "boolean" },
      "bDRIFTAVER": { "description": "DriftcalculatedbyAverageDisplacementofStory", "type": "boolean" },
      "DISPCTRLOPTION": { "description": "DisplacementControlOption", "type": "string" },
      "GLOBAL_MAX_DISP": { "description": "GlobalMaxTranslationalDisplacement", "type": "number" },
      "MASTERNODE": { "description": "MasterNodeKey", "type": "integer" },
      "MASTERDIRECTION": { "description": "MasterNodeDirection", "type": "string" },
      "MASTERMAXDISP": { "description": "MasterNodeDisplacement", "type": "number" },
      "LOADPATTERNTYPE": { "description": "LoadPatternType", "type": "string" },
      "LOADPATTERN": {
        "description": "LoadPatternDataList",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "LCNAME": { "description": "LoadCaseName(ifUsedLoadPattern=LOAD)", "type": "string" },
            "DIR": { "description": "Direction(ifUsedLoadPattern=ACC)", "type": "string" },
            "MODE": { "description": "ModeNumber(ifUsedLoadPattern=MODE,NOR_MODE)", "type": "integer" },
            "SF": { "description": "ScaleFactor", "type": "number" }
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
| 1 | 載重狀況名稱 | `"LCNAME"` | String | — | **Required** |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 增量步數 | `"INCRE_STEP"` | Integer | — | **Required** |
| 4 | 考慮 P-Delta 效應 | `"bCONS_PDELTA"` | Boolean | `false` | **Required** |
| 5 | 使用初始載重 | `"bUSEINITIAL"` | Boolean | `false` | Optional |
| 6 | 初始載重的累計反力/層剪力 | `"bREACOUTPUT"` | Boolean | `false` | Optional |
| 7 | 增量方法 · 載重控制："LOAD" · 位移控制："DISP" | `"INCRE_METHOD"` | String | — | **Required** |
| 8 | [增量方法為 "LOAD" 時的步長控制選項] 步長控制選項 · 自動步長控制："AUTO" · 等步長 (1/nstep)："EQUAL" · 增量控制函數："INC_FUNC" | `"STEPCTRLOPTION"` | String | — | **Required** |
| 9 | [增量方法為 "LOAD" 時的步長控制選項] 增量控制函數 Key · "STEPCTRLOPTION" 為 "INC_FUNC" 時 | `"INCFUNC_KEY"` | Integer | — | **Required** |
| 10 | [增量方法為 "LOAD" 時的步長控制選項] 分析停止條件 · 目前勁度比 (Cs) | `"STIFF_RATIO"` | Number | — | **Required** |
| 11 | [增量方法為 "DISP" 時的步長控制選項] 位移控制選項 · 全局："GLOBAL" · 主節點："NODE" | `"DISPCTRLOPTION"` | String | — | **Required** |
| 12 | [- 全局控制] 最大平動位移 | `"GLOBAL_MAX_DISP"` | Number | — | **Required** |
| 13 | [- 主節點] 節點編號 | `"MASTERNODE"` | Integer | — | **Required** |
| 14 | [- 主節點] 節點方向 · "DX" · "DY" · "DZ" | `"MASTERDIRECTION"` | String | — | **Required** |
| 15 | [- 主節點] 最大位移 | `"MASTERMAXDISP"` | Number | — | **Required** |
| 16 | [分析停止條件] 使用層間變形角限值 | `"bLIMITDEFORMANGLE"` | Boolean | `false` | Optional |
| 17 | [分析停止條件] 層間變形角限值 (1/[rad]) | `"LIMITDEFORMANGLE"` | Number | — | **Required** |
| 18 | [分析停止條件] 所有豎向單元的最大位移角 | `"bDRIFTMAX"` | Boolean | `false` | Optional |
| 19 | [分析停止條件] 樓板隔板中心（樓層中心）的位移角 | `"bDRIFTCENTER"` | Boolean | `false` | Optional |
| 20 | [分析停止條件] 按樓層平均位移計算的位移角 | `"bDRIFTAVER"` | Boolean | `false` | Optional |
| 21 | 載重模式類型 · 靜力載重狀況："LOAD" · 均勻加速度："ACC" · 振型："MODE" · 歸一化振型 * 質量："NOR_MODE" | `"LOADPATTERNTYPE"` | String | — | **Required** |
| 22 | 載重模式資料列表 · 以物件形式輸入資料 | `"LOADPATTERN"` | Array [Object] | — | **Required** |

**`LOADPATTERN` 陣列項 – 按 `LOADPATTERNTYPE` 區分的字段**

| `LOADPATTERNTYPE` | 字段 | 說明 | 類型 |
|--------------------|------|------|------|
| `"LOAD"`（靜力載重狀況） | `LCNAME` | 載重狀況名稱 | String |
| `"LOAD"` | `SF` | 比例係數 | Number |
| `"ACC"`（均勻加速度） | `DIR` · `"DX"`/`"DY"`/`"DZ"` | 方向 | String |
| `"ACC"` | `SF` | 比例係數 | Number |
| `"MODE"` / `"NOR_MODE"`（振型） | `MODE` | 振型編號 | Integer |
| `"MODE"` / `"NOR_MODE"` | `SF` | 比例係數 | Number |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "Mode_X",
      "DESC": "",
      "INCRE_STEP": 10,
      "bCONS_PDELTA": true,
      "bUSEINITIAL": false,
      "bREACOUTPUT": false,
      "INCRE_METHOD": "DISP",
      "STEPCTRLOPTION": "AUTO",
      "INCFUNC_KEY": 0,
      "STIFF_RATIO": 0,
      "bLIMITDEFORMANGLE": true,
      "LIMITDEFORMANGLE": 10,
      "bDRIFTMAX": true,
      "bDRIFTCENTER": false,
      "bDRIFTAVER": false,
      "DISPCTRLOPTION": "NODE",
      "GLOBAL_MAX_DISP": 0,
      "MASTERNODE": 134,
      "MASTERDIRECTION": "DX",
      "MASTERMAXDISP": 1,
      "LOADPATTERNTYPE": "MODE",
      "LOADPATTERN": [
        { "MODE": 1, "SF": 1 }
      ]
    },
    "2": {
      "LCNAME": "Uni_X",
      "DESC": "",
      "INCRE_STEP": 10,
      "bCONS_PDELTA": false,
      "bUSEINITIAL": false,
      "bREACOUTPUT": false,
      "INCRE_METHOD": "LOAD",
      "STEPCTRLOPTION": "EQUAL",
      "INCFUNC_KEY": 0,
      "STIFF_RATIO": 0,
      "bLIMITDEFORMANGLE": true,
      "LIMITDEFORMANGLE": 10,
      "bDRIFTMAX": true,
      "bDRIFTCENTER": false,
      "bDRIFTAVER": false,
      "DISPCTRLOPTION": "GLOBAL",
      "GLOBAL_MAX_DISP": 0,
      "MASTERNODE": 0,
      "MASTERDIRECTION": "",
      "MASTERMAXDISP": 0,
      "LOADPATTERNTYPE": "ACC",
      "LOADPATTERN": [
        { "DIR": "DX", "SF": 1 }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "POLC": {
    "1": {
      "LCNAME": "Mode_X",
      "INCRE_STEP": 10,
      "INCRE_METHOD": "DISP",
      "DISPCTRLOPTION": "NODE",
      "MASTERNODE": 134,
      "MASTERDIRECTION": "DX",
      "MASTERMAXDISP": 1,
      "LOADPATTERNTYPE": "MODE",
      "LOADPATTERN": [ { "MODE": 1, "SF": 1 } ]
    }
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

# ── POST: 푸시오버 하중케이스 4종 생성 (모드형상 X/Y, 균등하중 X/Y) ──
payload = {
    "Assign": {
        "1": {
            "LCNAME": "Mode_X", "DESC": "", "INCRE_STEP": 10,
            "bCONS_PDELTA": True, "bUSEINITIAL": False, "bREACOUTPUT": False,
            "INCRE_METHOD": "DISP", "STEPCTRLOPTION": "AUTO", "INCFUNC_KEY": 0,
            "STIFF_RATIO": 0,
            "bLIMITDEFORMANGLE": True, "LIMITDEFORMANGLE": 10,
            "bDRIFTMAX": True, "bDRIFTCENTER": False, "bDRIFTAVER": False,
            "DISPCTRLOPTION": "NODE", "GLOBAL_MAX_DISP": 0,
            "MASTERNODE": 134, "MASTERDIRECTION": "DX", "MASTERMAXDISP": 1,
            "LOADPATTERNTYPE": "MODE",
            "LOADPATTERN": [{"MODE": 1, "SF": 1}]
        },
        "2": {
            "LCNAME": "Mode_Y", "DESC": "", "INCRE_STEP": 10,
            "bCONS_PDELTA": True, "bUSEINITIAL": False, "bREACOUTPUT": False,
            "INCRE_METHOD": "DISP", "STEPCTRLOPTION": "AUTO", "INCFUNC_KEY": 0,
            "STIFF_RATIO": 0,
            "bLIMITDEFORMANGLE": True, "LIMITDEFORMANGLE": 10,
            "bDRIFTMAX": True, "bDRIFTCENTER": False, "bDRIFTAVER": False,
            "DISPCTRLOPTION": "NODE", "GLOBAL_MAX_DISP": 0,
            "MASTERNODE": 134, "MASTERDIRECTION": "DY", "MASTERMAXDISP": 1,
            "LOADPATTERNTYPE": "MODE",
            "LOADPATTERN": [{"MODE": 2, "SF": 1}]
        },
        "3": {
            "LCNAME": "Uni_X", "DESC": "", "INCRE_STEP": 10,
            "bCONS_PDELTA": False, "bUSEINITIAL": False, "bREACOUTPUT": False,
            "INCRE_METHOD": "LOAD", "STEPCTRLOPTION": "EQUAL", "INCFUNC_KEY": 0,
            "STIFF_RATIO": 0,
            "bLIMITDEFORMANGLE": True, "LIMITDEFORMANGLE": 10,
            "bDRIFTMAX": True, "bDRIFTCENTER": False, "bDRIFTAVER": False,
            "DISPCTRLOPTION": "GLOBAL", "GLOBAL_MAX_DISP": 0,
            "MASTERNODE": 0, "MASTERDIRECTION": "", "MASTERMAXDISP": 0,
            "LOADPATTERNTYPE": "ACC",
            "LOADPATTERN": [{"DIR": "DX", "SF": 1}]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/POLC", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 하중케이스 조회 ──────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/POLC", headers=HEADERS)
cases = resp.json().get("POLC", {})
for key, val in cases.items():
    print(f"  [{key}] {val['LCNAME']} | {val['INCRE_METHOD']} 제어 | 패턴={val['LOADPATTERNTYPE']}")
```

---

## 6. `/db/POLC-M1` — Pushover Load Case (Hyper-S)（Pushover 載重狀況 (Hyper-S)）<a id="db-polc-m1"></a>

> **功能：** 定義 Hyper-S (MEC) 求解器專用 Pushover（靜力非線性）分析所使用的載重狀況（控制方式、增量步、載重模式等）。

### Input URI

```
{base url}/db/POLC-M1
```

### Active Methods

`GET` · `PUT` · `DELETE`

> ⚠️ **2026-08-26 確認：** 原文文章的 Active Methods 表標註為 `POST, GET, PUT, DELETE`（文章 id `56506753403673`），但本章其他所有 Hyper-S（`-M1`）端點以及本章開頭的說明（"Hyper-S 求解器專用端點不支援 POST"）一致以不支援 POST 為前提。無法僅憑原文判斷是原文複製其他端點的模板後未作刪減，還是隻有該端點實際支持 POST，因此在實機確認之前保持為 `GET`/`PUT`/`DELETE`。

### JSON Schema

```json
{
  "type": "object",
  "additionalProperties": false,
  "required": [
    "Assign"
  ],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keys are string indices; each value is a Pushover Load Case (Add/Modify) request item.",
      "minProperties": 1,
      "additionalProperties": {
        "type": "object",
        "unevaluatedProperties": false,
        "allOf": [
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "LCNAME",
              "INCRE_STEP",
              "NLTYPE",
              "bUSEINITIAL",
              "INCRE_METHOD",
              "CTRL_OPT",
              "LOADPATTERNTYPE",
              "LOADPATTERN"
            ],
            "properties": {
              "LCNAME": {
                "type": "string",
                "description": "Name (길이 1~20, 중복 불가)"
              },
              "DESC": {
                "type": "string",
                "default": "",
                "description": "Description (길이 ≤80)"
              },
              "INCRE_STEP": {
                "type": "integer",
                "minimum": 1,
                "description": "Increment Steps (nstep) (값 > 0. UI 기본 20)"
              },
              "NLTYPE": {
                "type": "string",
                "enum": ["NONE", "PDELTA", "LARGE"],
                "description": "None / P-Delta / Large Displacements (UI 3개 라디오가 단일 enum으로 병합)"
              },
              "bUSEINITIAL": {
                "type": "boolean",
                "description": "Use Initial Load (true일 때 bREACOUTPUT 필수)"
              },
              "bREACOUTPUT": {
                "type": "boolean",
                "description": "Cumulative Reaction / Story Shear (bUSEINITIAL == false 일 때 제공 시 오류)"
              },
              "INCRE_METHOD": {
                "type": "string",
                "enum": ["LOAD", "DISP"],
                "description": "Load Control / Displacement Control (UI 2개 라디오가 단일 enum으로 병합)"
              },
              "CTRL_OPT": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "STEPCTRLOPTION": {
                    "type": "string",
                    "enum": ["AUTO", "EQUAL", "INC_FUNC"],
                    "description": "Auto-Stepping Control (LOAD 분기)"
                  },
                  "INCFUNC_NAME": {
                    "type": "string",
                    "description": "Increment Function Name (POFC 이름 참조)"
                  },
                  "DISPCTRLOPTION": {
                    "type": "string",
                    "enum": ["GLOBAL", "NODE"],
                    "description": "Global / Master Node (DISP 분기)"
                  },
                  "GLOBAL_MAX_DISP": {
                    "type": "number",
                    "exclusiveMinimum": 0,
                    "description": "Max. Translational Displacement (값 > 0 필수)"
                  },
                  "MASTERNODE": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "Node (ExistNode 통과 필요)"
                  },
                  "MASTERDIRECTION": {
                    "type": "string",
                    "enum": ["DX", "DY", "DZ"],
                    "description": "Direction"
                  },
                  "MASTERMAXDISP": {
                    "type": "number",
                    "not": { "const": 0 },
                    "description": "Max. Displacement (값 != 0.0 필수)"
                  },
                  "STIFF_RATIO": {
                    "type": "number",
                    "minimum": 0,
                    "maximum": 100,
                    "description": "Current Stiffness Ratio (Cs) ([0, 100] 범위)"
                  }
                },
                "allOf": [
                  {
                    "description": "When STEPCTRLOPTION = INC_FUNC, INCFUNC_NAME is required",
                    "if": { "properties": { "STEPCTRLOPTION": { "const": "INC_FUNC" } }, "required": ["STEPCTRLOPTION"] },
                    "then": { "required": ["INCFUNC_NAME"] }
                  },
                  {
                    "description": "When STEPCTRLOPTION = AUTO or EQUAL, INCFUNC_NAME must not be provided",
                    "if": { "properties": { "STEPCTRLOPTION": { "enum": ["AUTO", "EQUAL"] } }, "required": ["STEPCTRLOPTION"] },
                    "then": { "not": { "required": ["INCFUNC_NAME"] } }
                  },
                  {
                    "description": "When DISPCTRLOPTION = GLOBAL, GLOBAL_MAX_DISP is required and node-control fields must not be provided",
                    "if": { "properties": { "DISPCTRLOPTION": { "const": "GLOBAL" } }, "required": ["DISPCTRLOPTION"] },
                    "then": {
                      "required": ["GLOBAL_MAX_DISP"],
                      "not": {
                        "anyOf": [
                          { "required": ["MASTERNODE"] },
                          { "required": ["MASTERDIRECTION"] },
                          { "required": ["MASTERMAXDISP"] }
                        ]
                      }
                    }
                  },
                  {
                    "description": "When DISPCTRLOPTION = NODE, MASTERNODE, MASTERDIRECTION, and MASTERMAXDISP are required and GLOBAL_MAX_DISP must not be provided",
                    "if": { "properties": { "DISPCTRLOPTION": { "const": "NODE" } }, "required": ["DISPCTRLOPTION"] },
                    "then": {
                      "required": ["MASTERNODE", "MASTERDIRECTION", "MASTERMAXDISP"],
                      "not": { "required": ["GLOBAL_MAX_DISP"] }
                    }
                  }
                ],
                "description": "Control Option (INCRE_METHOD 분기 컨테이너)"
              },
              "LOADPATTERNTYPE": {
                "type": "string",
                "enum": ["LOAD", "ACC", "MODE", "NOR_MODE"],
                "description": "Load Type (배열 크기 제약: ACC/MODE/NOR_MODE는 배열 원소 1개만 허용)"
              },
              "LOADPATTERN": {
                "type": "array",
                "minItems": 1,
                "description": "Load Pattern 배열 (크기 ≥ 1)",
                "items": {
                  "type": "object",
                  "additionalProperties": false,
                  "properties": {
                    "LCNAME": {
                      "type": "string",
                      "description": "Load Case (ExistStld 통과 필요, Static Load Case 이름)"
                    },
                    "DIR": {
                      "type": "string",
                      "enum": ["DX", "DY", "DZ"],
                      "description": "Direction (Uniform Acceleration용)"
                    },
                    "MODE": {
                      "type": "integer",
                      "minimum": 1,
                      "description": "Mode (값 > 0. 1개 항목만 허용)"
                    },
                    "SF": {
                      "type": "number",
                      "not": { "const": 0 },
                      "description": "Scale Factor (값 != 0.0. UI 기본 1.0)"
                    }
                  }
                }
              }
            },
            "allOf": [
              {
                "description": "When bUSEINITIAL = true, bREACOUTPUT is required",
                "if": { "properties": { "bUSEINITIAL": { "const": true } }, "required": ["bUSEINITIAL"] },
                "then": { "required": ["bREACOUTPUT"] }
              },
              {
                "description": "When bUSEINITIAL = false, bREACOUTPUT must not be provided",
                "if": { "properties": { "bUSEINITIAL": { "const": false } }, "required": ["bUSEINITIAL"] },
                "then": { "not": { "required": ["bREACOUTPUT"] } }
              },
              {
                "description": "When INCRE_METHOD = LOAD, CTRL_OPT requires STEPCTRLOPTION and STIFF_RATIO and must not contain displacement-control fields",
                "if": { "properties": { "INCRE_METHOD": { "const": "LOAD" } }, "required": ["INCRE_METHOD"] },
                "then": {
                  "properties": {
                    "CTRL_OPT": {
                      "required": ["STEPCTRLOPTION", "STIFF_RATIO"],
                      "not": {
                        "anyOf": [
                          { "required": ["DISPCTRLOPTION"] },
                          { "required": ["GLOBAL_MAX_DISP"] },
                          { "required": ["MASTERNODE"] },
                          { "required": ["MASTERDIRECTION"] },
                          { "required": ["MASTERMAXDISP"] }
                        ]
                      }
                    }
                  }
                }
              },
              {
                "description": "When INCRE_METHOD = DISP, CTRL_OPT requires DISPCTRLOPTION and must not contain load-control fields",
                "if": { "properties": { "INCRE_METHOD": { "const": "DISP" } }, "required": ["INCRE_METHOD"] },
                "then": {
                  "properties": {
                    "CTRL_OPT": {
                      "required": ["DISPCTRLOPTION"],
                      "not": {
                        "anyOf": [
                          { "required": ["STEPCTRLOPTION"] },
                          { "required": ["INCFUNC_NAME"] },
                          { "required": ["STIFF_RATIO"] }
                        ]
                      }
                    }
                  }
                }
              },
              {
                "description": "When LOADPATTERNTYPE = LOAD, LOADPATTERN items must be load-case items (LCNAME + SF required; DIR, MODE forbidden)",
                "if": { "properties": { "LOADPATTERNTYPE": { "const": "LOAD" } }, "required": ["LOADPATTERNTYPE"] },
                "then": {
                  "properties": {
                    "LOADPATTERN": {
                      "items": {
                        "required": ["LCNAME", "SF"],
                        "not": { "anyOf": [ { "required": ["DIR"] }, { "required": ["MODE"] } ] }
                      }
                    }
                  }
                }
              },
              {
                "description": "When LOADPATTERNTYPE = ACC, LOADPATTERN must contain exactly one acceleration item (DIR + SF required; LCNAME, MODE forbidden)",
                "if": { "properties": { "LOADPATTERNTYPE": { "const": "ACC" } }, "required": ["LOADPATTERNTYPE"] },
                "then": {
                  "properties": {
                    "LOADPATTERN": {
                      "maxItems": 1,
                      "items": {
                        "required": ["DIR", "SF"],
                        "not": { "anyOf": [ { "required": ["LCNAME"] }, { "required": ["MODE"] } ] }
                      }
                    }
                  }
                }
              },
              {
                "description": "When LOADPATTERNTYPE = MODE or NOR_MODE, LOADPATTERN must contain exactly one mode item (MODE + SF required; LCNAME, DIR forbidden)",
                "if": { "properties": { "LOADPATTERNTYPE": { "enum": ["MODE", "NOR_MODE"] } }, "required": ["LOADPATTERNTYPE"] },
                "then": {
                  "properties": {
                    "LOADPATTERN": {
                      "maxItems": 1,
                      "items": {
                        "required": ["MODE", "SF"],
                        "not": { "anyOf": [ { "required": ["LCNAME"] }, { "required": ["DIR"] } ] }
                      }
                    }
                  }
                }
              }
            ]
          }
        ]
      }
    }
  }
}
```

> 參考：原始 Schema 在 `allOf` 之下，以 `unevaluatedProperties: false` 並在各分支（LOAD/DISP、LOAD/ACC/MODE/NOR_MODE）中重新聲明全部字段的方式，表達 `CTRL_OPT`/`LOADPATTERN` 的條件（`if`/`then`）規則。上述 Schema 省略了重複的字段定義，僅顯示條件 `required`/`not` 規則，實際字段列表、類型、enum 與上方 `CTRL_OPT`/`LOADPATTERN.items` 定義相同。
>
> ⚠️ **2026-08-26 確認：** 原文 JSON Schema 將 `LOADPATTERN.items` 的 `DIR`、`MODE` 字段 description 都誤寫為 `"Load Case (...)"`（推測是複製了 `LCNAME` 的說明）。上述 Schema 中已更正為實際含義（`DIR`="Direction（用于 Uniform Acceleration）"，`MODE`="Mode（值 > 0。僅允許 1 個項目）"），下次同步時請勿因與原文不同而改回去（文章 id `56506753403673`）。同理，`NLTYPE`/`INCRE_METHOD`/ `DISPCTRLOPTION` 的 schema description 在原文中也被截斷（例如 `NLTYPE` 只剩 "None"，缺少 "/ P-Delta / Large Displacements"），下表按 Specifications 表補全為完整 enum。

### 參數

在 `Assign` 物件下，以 `"1"`、`"2"` 等字符串索引為鍵，定義各項目的 Pushover Load Case。

| No. | 說明 | Key | 值類型 | 預設值/enum | 必填 |
|-----|------|-----|-----------|-------------|------|
| 1 | 名稱（長度 1~20，不可重複） | `LCNAME` | string | - | **Required** |
| 2 | 說明（長度 ≤80） | `DESC` | string | `""` | Optional |
| 3 | 增量步數 (nstep)，值 > 0（UI 預設 20） | `INCRE_STEP` | integer | - | **Required** |
| 4 | 幾何非線性類型 (None: NONE / P-Delta: PDELTA / Large Displacements: LARGE) | `NLTYPE` | string (enum) | - | **Required** |
| 5 | 是否使用初始載重。true 時 bREACOUTPUT 必填，false 時不可提供 | `bUSEINITIAL` | boolean | - | **Required** |
| 6 | 初始載重的累計反力/層剪力 (bUSEINITIAL=true 時必填) | `bREACOUTPUT` | boolean | - | **Required** |
| 7 | 增量方法 (Load Control: LOAD / Displacement Control: DISP) | `INCRE_METHOD` | string (enum) | - | **Required** |
| 8 | 控制選項容器 | `CTRL_OPT` | object | - | **Required** |
| **INCRE_METHOD = "LOAD" 時**（CTRL_OPT 內不可提供 DISP 系列字段） |
| 8-1 | └ 自動增量控制 (Auto-Stepping: AUTO / Equal Step: EQUAL / Incremental Control Function: INC_FUNC) | `CTRL_OPT.STEPCTRLOPTION` | string (enum) | - | **Required** |
| 8-2 | └ 增量函數名稱 (STEPCTRLOPTION="INC_FUNC" 時必填，其他情況不可提供) | `CTRL_OPT.INCFUNC_NAME` | string | - | **Required** |
| 8-3 | └ 目前勁度比 (Cs)，範圍 [0, 100] | `CTRL_OPT.STIFF_RATIO` | number | - | **Required** |
| **INCRE_METHOD = "DISP" 時**（CTRL_OPT 內不可提供 LOAD 系列字段） |
| 9-1 | └ 位移控制選項 (Global: GLOBAL / Master Node: NODE) | `CTRL_OPT.DISPCTRLOPTION` | string (enum) | - | **Required** |
| 9-2 | └ 最大平動位移 (GLOBAL 時必填，值 > 0) | `CTRL_OPT.GLOBAL_MAX_DISP` | number | - | **Required** |
| 9-3 | └ 節點編號 (NODE 時必填，需通過 ExistNode 檢查) | `CTRL_OPT.MASTERNODE` | integer | - | **Required** |
| 9-4 | └ 方向 (DX: DX / DY: DY / DZ: DZ) (NODE 時必填) | `CTRL_OPT.MASTERDIRECTION` | string (enum) | - | **Required** |
| 9-5 | └ 最大位移 (NODE 時必填，值 != 0.0) | `CTRL_OPT.MASTERMAXDISP` | number | - | **Required** |
| 10 | 載重模式類型 (靜力載重狀況: LOAD / 均勻加速度: ACC / 振型: MODE / 歸一化振型: NOR_MODE) | `LOADPATTERNTYPE` | string (enum) | - | **Required** |
| 11 | 載重模式陣列（大小 ≥ 1；ACC/MODE/NOR_MODE 限制為 1 個元素） | `LOADPATTERN` | array [object] | - | **Required** |
| **LOADPATTERNTYPE = "LOAD" 時**（不可提供 DIR、MODE） |
| 11-1 | └ 載重狀況名稱（需通過 ExistStld 檢查，Static Load Case 名稱） | `LOADPATTERN[].LCNAME` | string | - | 必填 |
| 11-2 | └ 比例係數（Scale Factor），值 != 0.0（UI 預設 1.0） | `LOADPATTERN[].SF` | number | - | 必填 |
| **LOADPATTERNTYPE = "ACC" 時**（陣列元素恰好 1 個；不可提供 LCNAME、MODE） |
| 12-1 | └ 方向 (DX: DX / DY: DY / DZ: DZ) | `LOADPATTERN[].DIR` | string (enum) | - | 必填 |
| 12-2 | └ 比例係數（Scale Factor），值 != 0.0 | `LOADPATTERN[].SF` | number | - | 必填 |
| **LOADPATTERNTYPE = "MODE" 或 "NOR_MODE" 時**（陣列元素恰好 1 個；不可提供 LCNAME、DIR） |
| 13-1 | └ 振型編號，值 > 0 | `LOADPATTERN[].MODE` | integer | - | 必填 |
| 13-2 | └ 比例係數（Scale Factor），值 != 0.0 | `LOADPATTERN[].SF` | number | - | 必填 |

### Request / Response JSON

**PUT 請求本文 — Increment Method: Load Control**
```json
{
  "Assign": {
    "1": {
      "LCNAME": "PUSH_LOAD_X",
      "DESC": "Pushover load control case in X direction",
      "INCRE_STEP": 20,
      "NLTYPE": "PDELTA",
      "bUSEINITIAL": true,
      "bREACOUTPUT": true,
      "INCRE_METHOD": "LOAD",
      "CTRL_OPT": {
        "STEPCTRLOPTION": "INC_FUNC",
        "INCFUNC_NAME": "POFC_01",
        "STIFF_RATIO": 80
      },
      "LOADPATTERNTYPE": "LOAD",
      "LOADPATTERN": [
        { "LCNAME": "DEAD", "SF": 1 },
        { "LCNAME": "LIVE", "SF": 0.5 }
      ]
    }
  }
}
```

**PUT 請求本文 — Increment Method: Displacement Control**
```json
{
  "Assign": {
    "1": {
      "LCNAME": "PUSH_DISP_X",
      "DESC": "Pushover displacement control case using master node",
      "INCRE_STEP": 20,
      "NLTYPE": "PDELTA",
      "bUSEINITIAL": true,
      "bREACOUTPUT": true,
      "INCRE_METHOD": "DISP",
      "CTRL_OPT": {
        "DISPCTRLOPTION": "NODE",
        "MASTERNODE": 1001,
        "MASTERDIRECTION": "DX",
        "MASTERMAXDISP": 0.25
      },
      "LOADPATTERNTYPE": "LOAD",
      "LOADPATTERN": [
        { "LCNAME": "DEAD", "SF": 1 },
        { "LCNAME": "LIVE", "SF": 0.5 }
      ]
    }
  }
}
```

**GET Response Body**
```json
{
  "POLC-M1": {
    "1": {
      "LCNAME": "PUSH_LOAD_X",
      "DESC": "Pushover load control case in X direction",
      "INCRE_STEP": 20,
      "NLTYPE": "PDELTA",
      "bUSEINITIAL": true,
      "bREACOUTPUT": true,
      "INCRE_METHOD": "LOAD",
      "CTRL_OPT": {
        "STEPCTRLOPTION": "INC_FUNC",
        "INCFUNC_NAME": "POFC_01",
        "STIFF_RATIO": 80
      },
      "LOADPATTERNTYPE": "LOAD",
      "LOADPATTERN": [
        { "LCNAME": "DEAD", "SF": 1 },
        { "LCNAME": "LIVE", "SF": 0.5 }
      ]
    },
    "2": {
      "LCNAME": "PUSH_DISP_X",
      "DESC": "Pushover displacement control case using master node",
      "INCRE_STEP": 20,
      "NLTYPE": "PDELTA",
      "bUSEINITIAL": true,
      "bREACOUTPUT": true,
      "INCRE_METHOD": "DISP",
      "CTRL_OPT": {
        "DISPCTRLOPTION": "NODE",
        "MASTERNODE": 1001,
        "MASTERDIRECTION": "DX",
        "MASTERMAXDISP": 0.25
      },
      "LOADPATTERNTYPE": "LOAD",
      "LOADPATTERN": [
        { "LCNAME": "DEAD", "SF": 1 },
        { "LCNAME": "LIVE", "SF": 0.5 }
      ]
    }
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

# ── PUT: Pushover Load Case(Hyper-S) - Load Control 방식 ─────────
def put_pushover_load_case_load_control():
    payload = {
        "Assign": {
            "1": {
                "LCNAME": "PUSH_LOAD_X",
                "DESC": "Pushover load control case in X direction",
                "INCRE_STEP": 20,
                "NLTYPE": "PDELTA",
                "bUSEINITIAL": True,
                "bREACOUTPUT": True,          # bUSEINITIAL=True이므로 필수
                "INCRE_METHOD": "LOAD",
                "CTRL_OPT": {
                    "STEPCTRLOPTION": "INC_FUNC",   # INC_FUNC -> INCFUNC_NAME 필수
                    "INCFUNC_NAME": "POFC_01",
                    "STIFF_RATIO": 80
                },
                "LOADPATTERNTYPE": "LOAD",
                "LOADPATTERN": [
                    {"LCNAME": "DEAD", "SF": 1},
                    {"LCNAME": "LIVE", "SF": 0.5}
                ]
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/POLC-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("PUT (Load Control):", resp.status_code, resp.json())

# ── PUT: Pushover Load Case(Hyper-S) - Displacement Control 방식 ─
def put_pushover_load_case_disp_control():
    payload = {
        "Assign": {
            "2": {
                "LCNAME": "PUSH_DISP_X",
                "DESC": "Pushover displacement control case using master node",
                "INCRE_STEP": 20,
                "NLTYPE": "PDELTA",
                "bUSEINITIAL": True,
                "bREACOUTPUT": True,
                "INCRE_METHOD": "DISP",
                "CTRL_OPT": {
                    "DISPCTRLOPTION": "NODE",     # NODE -> MASTERNODE/DIRECTION/MAXDISP 필수
                    "MASTERNODE": 1001,
                    "MASTERDIRECTION": "DX",
                    "MASTERMAXDISP": 0.25
                },
                "LOADPATTERNTYPE": "LOAD",
                "LOADPATTERN": [
                    {"LCNAME": "DEAD", "SF": 1},
                    {"LCNAME": "LIVE", "SF": 0.5}
                ]
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/POLC-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("PUT (Displacement Control):", resp.status_code, resp.json())

# ── GET: Pushover Load Case(Hyper-S) 전체 조회 ────────────────────
def get_pushover_load_case():
    resp = requests.get(f"{BASE_URL}/db/POLC-M1", headers=HEADERS)
    resp.raise_for_status()
    print("GET:", resp.json())

put_pushover_load_case_load_control()
put_pushover_load_case_disp_control()
get_pushover_load_case()
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下是用于耐震性能評估的 Pushover 分析的完整設置流程。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── STEP 1: 초기하중 무시 요소 설정 (IEPI) ────────────────────────
# 시공단계 임시 부재 등 초기하중 계산에서 제외할 요소 지정
iepi_payload = {
    "Assign": {
        str(eid): {"B_IGNORE": True} for eid in [101, 102, 103]
    }
}
r1 = requests.post(f"{BASE_URL}/db/IEPI", json=iepi_payload, headers=HEADERS)
print(f"STEP1 IEPI: {r1.status_code}")

# ── STEP 2: 푸시오버 힌지 속성 배정 (PHGE) ────────────────────────
phge_payload = {
    "Assign": {
        "1": {"ID": 1, "TYPE": "BEAM", "HINGE_TYPE": "Myz_15", "FIBER_KEY": 0},
        "2": {"ID": 2, "TYPE": "BEAM", "HINGE_TYPE": "Myz_15", "FIBER_KEY": 0}
    }
}
r2 = requests.post(f"{BASE_URL}/db/PHGE", json=phge_payload, headers=HEADERS)
print(f"STEP2 PHGE: {r2.status_code}")

# ── STEP 3: 푸시오버 해석 제어 데이터 설정 (POGD) ─────────────────
pogd_payload = {
    "Assign": {
        "1": {
            "GEOMNONLINEAR_TYPE": "NONE",
            "INITLOADMETHOD": "PERFORM_ANAL",
            "INITLOAD": [],
            "bCONSIGNOREELEM": True,
            "NONL_OPT": {
                "bPERMITFAIL": True, "SUBSTEP": 10, "MAXITER": 30,
                "bDISPLNORM": True, "bFORCENORM": False, "bENERGYNORM": False,
                "DISPLNORM": 0.001, "FORCENORM": 0.001, "ENERGYNORM": 0.001,
                "bSHEARYIELDSTOP": False, "BSHEARYIELDSTOPBEAM": True,
                "bSHEARYIELDSTOPWALL": False, "bAXIALYIELDSTOP": False,
                "bAXIALYIELDSTOPBEAM": True, "bAXIALYIELDSTOPWALL": False,
                "bAXIALYIELDSTOPTRUSS": False, "bSUPPORTDZDIRSTOP": False,
                "bSUPPORTSTOPUPLIFTING": False, "bSUPPORTSTOPCOLLAPSE": False
            },
            "PHOP_OPT": {
                "bCONSREBARAREA1D": True, "BEAM_CORE_SIZE": "AUTO",
                "BEAM_CORE_DIV_Y": 15, "BEAM_CORE_DIV_Z": 15,
                "BEAM_COVER_SIZE": "EQUAL", "BEAM_COVER_DIV_Y": 15, "BEAM_COVER_DIV_Z": 15,
                "bCONSREBARAREAWALL": True, "bWALLCONSOUT": True,
                "WALL_CORE_SIZE": "AUTO", "WALL_CORE_DIV_Z": 8, "WALL_CORE_DIV_Y": 8,
                "WALL_COVER_SIZE": "AUTO", "WALL_COVER_DIV_Z": 8, "WALL_COVER_DIV_Y": 1,
                "SHEAR_R": 0.4, "bASSIGNBYMEMBER": True,
                "bTRI_SYM": True, "TRI_TENS_A1": 0.1, "TRI_TENS_A2": 0.05,
                "TRI_COMP_A1": 0.1, "TRI_COMP_A2": 0.05,
                "bBI_SYM": True, "BI_TENS_A1": 0.05, "BI_COMP_A1": 0.05,
                "PSPR_APPLY_TYPE": "ASSUME", "ELNK_APPLY_TYPE": "APPLY",
                "bUSEAUTOCALCREFERENCE": True, "RCDGNCODE": "KISTEC2019",
                "LOC_BEAM": "M", "LOC_COLUMN": "I",
                "SF_WALL": 1.6, "bSF_BRITTLE": False, "SF_BRITTLE": 1.6,
                "bSF_EARTHQUAKE": False, "SF_EARTHQUAKE": 0.85,
                "bSF_SMOOTH_BAR": False, "SF_SMOOTH_BAR": 0.575,
                "CONFIDENCE": 1, "bBUCKLING": True, "bCALCAXIALFORCE": True
            },
            "NODECONNECTIVITY": "PINNED",
            "bSHOWGRAPHAFTER": True,
            "bSHOWGRAPGHDURING": False
        }
    }
}
r3 = requests.post(f"{BASE_URL}/db/POGD", json=pogd_payload, headers=HEADERS)
print(f"STEP3 POGD: {r3.status_code}")

# ── STEP 4: 푸시오버 하중케이스 정의 (POLC) ───────────────────────
polc_payload = {
    "Assign": {
        "1": {
            "LCNAME": "PUSH_MODE_X", "DESC": "1차 모드 X방향 가력",
            "INCRE_STEP": 20, "bCONS_PDELTA": True, "bUSEINITIAL": True,
            "bREACOUTPUT": True, "INCRE_METHOD": "DISP", "STEPCTRLOPTION": "AUTO",
            "INCFUNC_KEY": 0, "STIFF_RATIO": 0,
            "bLIMITDEFORMANGLE": True, "LIMITDEFORMANGLE": 25,
            "bDRIFTMAX": True, "bDRIFTCENTER": False, "bDRIFTAVER": False,
            "DISPCTRLOPTION": "NODE", "GLOBAL_MAX_DISP": 0,
            "MASTERNODE": 134, "MASTERDIRECTION": "DX", "MASTERMAXDISP": 1.5,
            "LOADPATTERNTYPE": "MODE",
            "LOADPATTERN": [{"MODE": 1, "SF": 1}]
        }
    }
}
r4 = requests.post(f"{BASE_URL}/db/POLC", json=polc_payload, headers=HEADERS)
print(f"STEP4 POLC: {r4.status_code}")

# ── STEP 5: 절단선 정의 후 해석 실행 ──────────────────────────────
r5 = requests.post(f"{BASE_URL}/doc/ANAL", json={"Argument": {}}, headers=HEADERS)
print(f"STEP5 ANAL: {r5.status_code}")

# ── 전체 설정 확인 ─────────────────────────────────────────────────
print("\n=== 푸시오버 설정 확인 ===")
for ep in ["IEPI", "PHGE", "POGD", "POLC"]:
    r = requests.get(f"{BASE_URL}/db/{ep}", headers=HEADERS)
    data = r.json().get(ep, {})
    print(f"  {ep}: {len(data)}개")
```

---

## POGD vs POGD-M1 / POLC vs POLC-M1 對比摘要<a id="pogd-polc-comparison"></a>

| 項目 | 一般（General） | Hyper-S (-M1) |
|------|:--------------:|:------------:|
| Active Methods | POST, GET, PUT, DELETE | GET, PUT, DELETE（不支援 POST） |
| 字段命名規則 | 縮寫型扁平結構 (`GEOMNONLINEAR_TYPE`) | 分組 Enum/嵌套結構 (`GEO_NONL_TYPE`: 0/1/2) |
| JSON Schema 風格 | 簡單羅列 `properties` | `allOf` / `if-then` 條件 Schema |
| 適用物件 | Civil NX / Gen NX 通用 | Hyper-S 求解器專用模型 |
