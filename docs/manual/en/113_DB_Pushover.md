# 113. DB – Pushover

> **Unofficial reference translation** of [113_DB_Pushover.md](../113_DB_Pushover.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## Endpoint List<a id="endpoints"></a>

| No. | Endpoint | Function | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/POGD`](#db-pogd) | Pushover analysis control data | POST, GET, PUT, DELETE |
| 2 | [`/db/POGD-M1`](#db-pogd-m1) | Pushover global control (Hyper-S) | GET, PUT, DELETE |
| 3 | [`/db/IEPI`](#db-iepi) | Pushover ignored elements for initial load | POST, GET, PUT, DELETE |
| 4 | [`/db/PHGE`](#db-phge) | Pushover hinge property assignment | POST, GET, PUT, DELETE |
| 5 | [`/db/POLC`](#db-polc) | Pushover load case | POST, GET, PUT, DELETE |
| 6 | [`/db/POLC-M1`](#db-polc-m1) | Pushover load case (Hyper-S) | GET, PUT, DELETE |

> **Note:** Hyper-S solver-only endpoints (`-M1`) **do not support POST.** Create/modify data with `PUT`, retrieve with `GET`, and delete with `DELETE`.

---

## 1. `/db/POGD` — Pushover Analysis Control Data<a id="db-pogd"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `SHEAR_R` type (document `Number`, official table `Integer`) — the request example “Pushover Analysis Control Data” in official article 35992664632601 uses `0.4` (number) for `Assign.1.PHOP_OPT.SHEAR_R`.

> **Function:** Defines global control data for pushover (static nonlinear) analysis. Includes geometric nonlinearity options, initial load method, nonlinear analysis options (convergence criteria, analysis stop conditions), fiber model options and hinge data options.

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

### Parameters

**Top-level items**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Geometric Nonlinearity Type · None: "NONE" · Large Displacements: "LARGE_DISP" | `"GEOMNONLINEAR_TYPE"` | String | `"NONE"` | Optional |
| 2 | Initial Load · Perform Nonlinear Static Analysis: "PERFORM_ANAL" · Import Static/Construction Stage Analysis: "IMPORT_RESULT" | `"INITLOADMETHOD"` | String | `"PERFORM_ANAL"` | Optional |
| 3 | Initial Load Case List · Insert the data as an object | `"INITLOAD"` | Array [Object] | — | Optional |
| — | [Initial Load] Load Case Name WHEN Construction stage load case (LC_TYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `"LC_NAME"` | String | — | **Required** |
| — | [Initial Load] Load Case Type · Static Load Case: "ST" · Construction Stage Load Case: "CS" | `"LC_TYPE"` | String | — | **Required** |
| — | [Initial Load] Scale Factor | `"SF"` | Number | — | **Required** |
| 4 | Consider Ignore Elements for NL. Analysis Initial Load · When Initial Load is Perform Nonlinear Static Analysis | `"bCONSIGNOREELEM"` | Boolean | `false` | Optional |
| 5 | Nonlinear Analysis Option | `"NONL_OPT"` | Object | — | **Required** |
| 6 | Pushover Hinge Data Option | `"PHOP_OPT"` | Object | — | Optional |
| 7 | Wall Node Connectivity · Pinned: "PINNED" · Fixed: "FIXED" | `"NODECONNECTIVITY"` | String | — | **Required** |
| 8 | [Miscellaneous] Show Pushover Curve Result After Analysis · Active/Inactive | `"bSHOWGRAPHAFTER"` | Boolean | — | **Required** |
| 9 | [Miscellaneous] Show Pushover Curve during Analysis · Active/Inactive | `"bSHOWGRAPGHDURING"` | Boolean | — | **Required** |

**`NONL_OPT` (nonlinear analysis options) details**

| Group | Key | Description | Type | Default |
|------|-----|------|------|--------|
| General | `bPERMITFAIL` | Allow convergence failure | Boolean | `false` |
| General | `SUBSTEP` | Maximum number of substeps | Integer | — |
| General | `MAXITER` | Maximum number of iterations | Integer | — |
| Convergence criteria | `bDISPLNORM` / `DISPLNORM` | Use/value of displacement norm | Boolean/Number | `false` / `0` |
| Convergence criteria | `bFORCENORM` / `FORCENORM` | Use/value of force norm | Boolean/Number | `false` / `0` |
| Convergence criteria | `bENERGYNORM` / `ENERGYNORM` | Use/value of energy norm | Boolean/Number | `false` / `0` |
| Analysis stop | `bSHEARYIELDSTOP` | Stop on shear component yield | Boolean | `false` |
| Analysis stop | `BSHEARYIELDSTOPBEAM` | 〃 – Beam/Column | Boolean | `false` |
| Analysis stop | `bSHEARYIELDSTOPWALL` | 〃 – Wall | Boolean | `false` |
| Analysis stop | `bAXIALYIELDSTOP` | Stop on axial component collapse/buckling | Boolean | `false` |
| Analysis stop | `bAXIALYIELDSTOPBEAM` | 〃 – Beam/Column | Boolean | `false` |
| Analysis stop | `bAXIALYIELDSTOPWALL` | 〃 – Wall | Boolean | `false` |
| Analysis stop | `bAXIALYIELDSTOPTRUSS` | 〃 – Truss | Boolean | `false` |
| Analysis stop | `bSUPPORTDZDIRSTOP` | Stop on support uplifting/collapse (Dz direction) | Boolean | `false` |
| Analysis stop | `bSUPPORTSTOPUPLIFTING` | 〃 – Uplifting | Boolean | `false` |
| Analysis stop | `bSUPPORTSTOPCOLLAPSE` | 〃 – Collapse | Boolean | `false` |

**`PHOP_OPT` (pushover hinge data options) details**

| Group | Key | Description | Type |
|------|-----|------|------|
| Fiber (beam-column) | `bCONSREBARAREA1D` | Consider rebar | Boolean |
| Fiber (beam-column) | `BEAM_CORE_SIZE` | Core region size type · Auto: `"AUTO"` / Equal: `"EQUAL"` | String |
| Fiber (beam-column) | `BEAM_CORE_DIV_Y` / `BEAM_CORE_DIV_Z` | Number of core divisions (y/z) | Integer |
| Fiber (beam-column) | `BEAM_COVER_SIZE` | Cover region size type | String |
| Fiber (beam-column) | `BEAM_COVER_DIV_Y` / `BEAM_COVER_DIV_Z` | Number of cover divisions (y/z) | Integer |
| Fiber (wall) | `bCONSREBARAREAWALL` | Consider rebar | Boolean |
| Fiber (wall) | `bWALLCONSOUT` | Consider out-of-plane nonlinearity for plate type | Boolean |
| Fiber (wall) | `WALL_CORE_SIZE` / `WALL_COVER_SIZE` | Core/cover size type | String |
| Fiber (wall) | `WALL_CORE_DIV_Z` / `WALL_CORE_DIV_Y` | Number of core divisions (z/y) | Integer |
| Fiber (wall) | `WALL_COVER_DIV_Z` / `WALL_COVER_DIV_Y` | Number of cover divisions (z/y) | Integer |
| Fiber (wall) | `SHEAR_R` | Spring shear factor | Number |
| Hinge options | `bASSIGNBYMEMBER` | Assign moment-rotation beam/column hinge properties per member only | Boolean |
| Stiffness reduction (3-linear) | `bTRI_SYM` | Symmetric | Boolean |
| Stiffness reduction (3-linear) | `TRI_TENS_A1` / `TRI_TENS_A2` | Tension α1/α2 | Number |
| Stiffness reduction (3-linear) | `TRI_COMP_A1` / `TRI_COMP_A2` | Compression α1/α2 | Number |
| Stiffness reduction (2-linear) | `bBI_SYM` | Symmetric | Boolean |
| Stiffness reduction (2-linear) | `BI_TENS_A1` / `BI_COMP_A1` | Tension/compression α1 | Number |
| Spring/link nonlinearity | `PSPR_APPLY_TYPE` · `"APPLY"` / `"ASSUME"` | Point spring support application type | String |
| Spring/link nonlinearity | `ELNK_APPLY_TYPE` · `"APPLY"` / `"ASSUME"` | Elastic link application type | String |
| Auto-calculate strength | `bUSEAUTOCALCREFERENCE` | Use reference code/manual | Boolean |
| Auto-calculate strength | `RCDGNCODE` · `"KISTEC2019"` / `"KISTEC2013"` / `"MOE2019"` / `"MOE2018"` / `"AIK-G-001-2021"` | RC reference design code | String |
| Auto-calculate strength | `LOC_BEAM` · I-end: `"I"` / J-end: `"J"` / Middle: `"M"` | Beam/distributed hinge reference location | String |
| Auto-calculate strength | `LOC_COLUMN` | Column reference location | String |
| Ultimate rotation scale factor | `SF_WALL` | Wall scale factor | Number |
| Ultimate rotation scale factor | `bSF_BRITTLE` / `SF_BRITTLE` | Use/value of brittle scale factor | Boolean/Number |
| Ultimate rotation scale factor | `bSF_EARTHQUAKE` / `SF_EARTHQUAKE` | Use/value of seismic scale factor | Boolean/Number |
| Ultimate rotation scale factor | `bSF_SMOOTH_BAR` / `SF_SMOOTH_BAR` | Use/value of round bar scale factor | Boolean/Number |
| Others | `SND_SEIS_GRUP` | 2nd (secondary) seismic element group name | String |
| Others | `CONFIDENCE` | Reliability factor | Number |
| Others | `bBUCKLING` | Calculate yield surface considering buckling | Boolean |
| Others | `bCALCAXIALFORCE` | Calculate Mc considering axial force (AIJ) | Boolean |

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

### Python Example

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

## 2. `/db/POGD-M1` — Pushover Global Control (Hyper-S)<a id="db-pogd-m1"></a>

> **Function:** Defines global control options for Pushover (static nonlinear seismic performance evaluation) analysis, exclusive to the Hyper-S (MEC) solver. Sets geometric nonlinearity type, initial load handling, analysis stop conditions, Iteration control, Hinge options, graph display options, etc.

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

### Parameters

Under the `Assign` object, string indices such as `"1"`, `"2"` are used as keys to define the Pushover Global Control settings of each item.

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Geometric nonlinearity type (None: 0 / Large Displacements: 1 / P-Delta: 2). If GEO_NONL_TYPE is 1 or 2, INIT_LOAD_TYPE must be 0 | `GEO_NONL_TYPE` | integer (enum) | - | **Required** |
| 2 | Initial load type (perform nonlinear static analysis: 0 / import static/construction stage analysis results: 1) | `INIT_LOAD_TYPE` | integer (enum) | - | **Required** |
| 3 | Initial load case list (IGNORE_ELEM cannot be specified when INIT_LOAD_TYPE=1) | `INIT_LOAD_LIST` | array [object] | - | Optional |
| 3-1 | └ Load Case Name WHEN Construction stage load case (LC_TYPE: "STAGE") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `INIT_LOAD_LIST[].LC_NAME` | string | - | Required (when the array is used) |
| 3-2 | └ Load case type (Static: STATIC / Stage: STAGE) | `INIT_LOAD_LIST[].LC_TYPE` | string (enum) | - | Required (when the array is used) |
| 3-3 | └ Scale Factor, cannot be 0 | `INIT_LOAD_LIST[].SF` | number | - | Required (when the array is used) |
| 4 | Option to ignore elements when computing the initial load (Ignore Elements for Initial Load). Cannot be provided if INIT_LOAD_TYPE=1 | `IGNORE_ELEM` | boolean | - | Optional |
| 5 | Analysis Stop condition group | `ANALYSIS_STOP` | object | - | Optional |
| 5-1 | └ Shear Component Yield | `ANALYSIS_STOP.SHEAR_YIELD` | object | - | Optional |
| 5-1-a | 　　└ Whether used | `ANALYSIS_STOP.SHEAR_YIELD.OPT_USE` | boolean | - | Required. If true, at least 1 of BEAM_COLUMN/WALL must be true; if false, omit both |
| 5-1-b | 　　└ Beam/Column | `ANALYSIS_STOP.SHEAR_YIELD.BEAM_COLUMN` | boolean | - | Optional |
| 5-1-c | 　　└ Wall | `ANALYSIS_STOP.SHEAR_YIELD.WALL` | boolean | - | Optional |
| 5-2 | └ Axial Component Collapse/Buckling | `ANALYSIS_STOP.AXIAL_YIELD` | object | - | Optional |
| 5-2-a | 　　└ Whether used | `ANALYSIS_STOP.AXIAL_YIELD.OPT_USE` | boolean | - | Required. If true, at least 1 of BEAM/WALL/TRUSS must be true; if false, omit all |
| 5-2-b | 　　└ Beam | `ANALYSIS_STOP.AXIAL_YIELD.BEAM` | boolean | - | Optional |
| 5-2-c | 　　└ Wall | `ANALYSIS_STOP.AXIAL_YIELD.WALL` | boolean | - | Optional |
| 5-2-d | 　　└ Truss | `ANALYSIS_STOP.AXIAL_YIELD.TRUSS` | boolean | - | Optional |
| 5-3 | └ Support Uplifting/Collapse : Dz direction | `ANALYSIS_STOP.SUPPORT_DZ_DIR` | object | - | Optional |
| 5-3-a | 　　└ Whether used | `ANALYSIS_STOP.SUPPORT_DZ_DIR.OPT_USE` | boolean | - | Required. If true, at least 1 of UPLIFT/COLLAPSE must be true; if false, omit both |
| 5-3-b | 　　└ Uplift | `ANALYSIS_STOP.SUPPORT_DZ_DIR.UPLIFT` | boolean | - | Optional |
| 5-3-c | 　　└ Collapse | `ANALYSIS_STOP.SUPPORT_DZ_DIR.COLLAPSE` | boolean | - | Optional |
| 6 | Iteration Controls | `ITER_CTRL` | object | - | **Required** |
| 6-1 | └ Permit Convergence Failure | `ITER_CTRL.PERMIT_FAIL` | boolean | - | Optional |
| 6-2 | └ Maximum Iteration, ≥1 | `ITER_CTRL.MAX_ITER` | integer | - | **Required** |
| 6-3 | └ Convergence Criteria | `ITER_CTRL.NORM_CTRL` | object | - | **Required** |
| 6-3-a | 　　└ Displacement norm | `ITER_CTRL.NORM_CTRL.DISP` | object | - | **Required** |
| 6-3-a-i | 　　　　└ Whether used | `ITER_CTRL.NORM_CTRL.DISP.OPT_USE` | boolean | - | **Required** |
| 6-3-a-ii | 　　　　└ Tolerance value (>0). Required when DISP.OPT_USE=true; cannot be provided when false | `ITER_CTRL.NORM_CTRL.DISP.VALUE` | number | - | **Required** |
| 6-3-b | 　　└ Force norm | `ITER_CTRL.NORM_CTRL.FORCE` | object | - | **Required** |
| 6-3-b-i | 　　　　└ Whether used | `ITER_CTRL.NORM_CTRL.FORCE.OPT_USE` | boolean | - | **Required** |
| 6-3-b-ii | 　　　　└ Tolerance value (>0). Required when FORCE.OPT_USE=true; cannot be provided when false | `ITER_CTRL.NORM_CTRL.FORCE.VALUE` | number | - | **Required** |
| 6-3-c | 　　└ Energy norm | `ITER_CTRL.NORM_CTRL.ENERGY` | object | - | **Required** |
| 6-3-c-i | 　　　　└ Whether used | `ITER_CTRL.NORM_CTRL.ENERGY.OPT_USE` | boolean | - | **Required** |
| 6-3-c-ii | 　　　　└ Tolerance value (>0). Required when ENERGY.OPT_USE=true; cannot be provided when false | `ITER_CTRL.NORM_CTRL.ENERGY.VALUE` | number | - | **Required** |
| 6-4 | └ Stiffness update scheme (Custom: 0 / Full Newton-Raphson: 1 / Initial Stiffness: 2) | `ITER_CTRL.STIFF_UPD_SCHEME` | integer (enum) | - | **Required** |
| 6-5 | └ Iterations before stiffness update. Required when STIFF_UPD_SCHEME=0; cannot be provided when 1 or 2 | `ITER_CTRL.ITER_BEF_UPDATE` | integer | - | **Required** |
| 6-6 | └ Maximum Bisection level | `ITER_CTRL.MAX_BISECT_LEVEL` | integer | 5 | Optional |
| 6-7 | └ Use Smart Bisection | `ITER_CTRL.SMART_BISECT` | boolean | false | Optional |
| 6-8 | └ Divergence Threshold | `ITER_CTRL.DIVERGENCE_THRESHOLD` | number | 3 | Optional |
| 6-9 | └ Use Line Search | `ITER_CTRL.LINE_SEARCH` | object | - | Optional |
| 6-9-a | 　　└ Whether used. If false, no detail fields may be provided; if true, LINE_SEARCH_OPT is required | `ITER_CTRL.LINE_SEARCH.OPT_USE` | boolean | - | **Required** |
| 6-9-b | 　　└ Line Search option (Auto: AUTO / User: USER). If AUTO, detail values cannot be provided; if USER, all detail values are required | `ITER_CTRL.LINE_SEARCH.LINE_SEARCH_OPT` | string (enum) | - | Conditionally required |
| 6-9-c | 　　└ Line Search start iteration (required when USER) | `ITER_CTRL.LINE_SEARCH.START_ITER_NO` | integer | - | **Required** |
| 6-9-d | 　　└ Maximum Line Search iterations per iteration (required when USER) | `ITER_CTRL.LINE_SEARCH.MAX_LINE_SEARCH_ITER` | integer | - | **Required** |
| 6-9-e | 　　└ Line Search tolerance (required when USER) | `ITER_CTRL.LINE_SEARCH.LINE_SEARCH_TOL` | number | - | **Required** |
| 7 | Pushover hinge data options | `PO_HINGE_OPT` | object | - | Optional |
| 7-1 | └ Assign hinge properties to members only | `PO_HINGE_OPT.ASSIGN_BY_MEMBER` | boolean | - | **Required** |
| 7-2 | └ Default stiffness reduction ratio of Skeleton Curve (Trilinear) | `PO_HINGE_OPT.TRILINEAR` | object | - | **Required** |
| 7-2-a | 　　└ α1 (+) | `PO_HINGE_OPT.TRILINEAR.TENS_A1` | number | - | **Required** |
| 7-2-b | 　　└ α2 (+) | `PO_HINGE_OPT.TRILINEAR.TENS_A2` | number | - | **Required** |
| 7-2-c | 　　└ α1 (-) | `PO_HINGE_OPT.TRILINEAR.COMP_A1` | number | - | **Required** |
| 7-2-d | 　　└ α2 (-) | `PO_HINGE_OPT.TRILINEAR.COMP_A2` | number | - | **Required** |
| 7-2-e | 　　└ Symmetric (SYMMETRIC) | `PO_HINGE_OPT.TRILINEAR.SYMMETRIC` | boolean | - | **Required** |
| 7-3 | └ Default stiffness reduction ratio of hinge properties (Bilinear) | `PO_HINGE_OPT.BILINEAR` | object | - | **Required** |
| 7-3-a | 　　└ α1 (+) | `PO_HINGE_OPT.BILINEAR.TENS_A1` | number | - | **Required** |
| 7-3-b | 　　└ α1 (-) | `PO_HINGE_OPT.BILINEAR.COMP_A1` | number | - | **Required** |
| 7-3-c | 　　└ Symmetric (SYMMETRIC) | `PO_HINGE_OPT.BILINEAR.SYMMETRIC` | boolean | - | **Required** |
| 7-4 | └ Nonlinear type of point spring supports & elastic links | `PO_HINGE_OPT.NONL_TYPE` | object | - | **Required** |
| 7-4-a | 　　└ Point spring support application (Apply Nonlinear: 0 / Linear: 1) | `PO_HINGE_OPT.NONL_TYPE.PSPRING_SUP` | integer (enum) | - | **Required** |
| 7-4-b | 　　└ Elastic link application (Apply Nonlinear: 0 / Linear: 1) | `PO_HINGE_OPT.NONL_TYPE.EL` | integer (enum) | - | **Required** |
| 7-5 | └ Distributed hinge reference location (I-End: 0 / Mid-span: 1 / J-End: 2) | `PO_HINGE_OPT.LOC_BEAM` | integer (enum) | - | **Required** |
| 7-6 | └ Calculate beam yield surface considering buckling | `PO_HINGE_OPT.CALC_YIELDS` | boolean | - | **Required** |
| 8 | Pushover Misc options | `MISC` | object | - | Optional |
| 8-1 | └ Display Pushover curve results after analysis | `MISC.SHOW_GRAPH_AFTER` | boolean | - | **Required** |
| 8-2 | └ Display Pushover curve during analysis | `MISC.SHOW_GRAPH_DURING` | boolean | - | **Required** |

> ⚠️ **Checked 2026-08-26:** The enum order of `GEO_NONL_TYPE` was previously given wrongly as None:0/P-Delta:1/Large Displacements:2. The likely cause is that the official JSON Schema description lists the words in the order "None / P-Delta / Large Displacements", but the official Specifications table explicitly numbers them None:0/**Large Displacements:1**/**P-Delta:2** (the schema description and the table contradict each other — the table takes precedence). Cross-checked against the same-named field `GEO_NONL_TYPE` of `/db/THGC-M1` in chapter 108, which uses the same order 0=None/1=Large Disp/2=P-Delta (article id `56511008007705`).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `ANALYSIS_STOP.SHEAR_YIELD.OPT_USE` required (document `필수. true이면 BEAM_COLUMN/WALL 중 최소 1개는 true, false이면 둘 다 미기재`, official table `Required`) — the official application condition remaining in the description is not sufficient to remove the condition from the Required cell.
> - `ANALYSIS_STOP.AXIAL_YIELD.OPT_USE` required (document `필수. true이면 BEAM/WALL/TRUSS 중 최소 1개는 true, false이면 모두 미기재`, official table `Required`) — the official application condition remaining in the description is not sufficient to remove the condition from the Required cell.
> - `ANALYSIS_STOP.SUPPORT_DZ_DIR.OPT_USE` required (document `필수. true이면 UPLIFT/COLLAPSE 중 최소 1개는 true, false이면 둘 다 미기재`, official table `Required`) — the official application condition remaining in the description is not sufficient to remove the condition from the Required cell.
> - `ITER_CTRL.LINE_SEARCH.LINE_SEARCH_OPT` required (document `조건부 필수`, official table `Required`) — the official application condition remaining in the description is not sufficient to remove the condition from the Required cell.

### Request / Response JSON

**PUT Request Body**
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

### Python Example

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

## 3. `/db/IEPI` — Ignore Elements for Pushover Initial Load<a id="db-iepi"></a>

> **Function:** Specifies the elements to ignore when computing the initial load for nonlinear (pushover) analysis. The Assign Key is the element ID.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Ignore Elements for NL. Analysis Initial Load | `"B_IGNORE"` | Boolean | `false` | Optional |

> **Note:** The Assign Key is the **element ID** (not a serial number).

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

### Python Example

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

## 4. `/db/PHGE` — Assign Pushover Hinge Properties<a id="db-phge"></a>

> **Function:** Assigns pushover hinge properties to elements. The Assign Key is the assignment sequence number, and the element ID (`ID`) and element type (`TYPE`) are given as separate fields.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | ID | `"ID"` | Integer | — | **Required** |
| 2 | Element Type | `"TYPE"` | String | — | **Required** |
| 3 | Pushover Hinge Type | `"HINGE_TYPE"` | String | — | **Required** |
| 4 | Fiber Key | `"FIBER_KEY"` | Integer | — | **Required** |

> ⚠️ **Checked 2026-08-26:** `TYPE` is an enum limited to 4 values in the source, `"BEAM"`/`"WALL"`/`"TRUSS"`/`"G-LINK"`, and `"WALL"` carries the "MIDAS GEN NX only" icon in the source — the previous document listed them non-exhaustively as "e.g." and omitted `"G-LINK"` (article id `35992838417049`).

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

### Python Example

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

## 5. `/db/POLC` — Pushover Load Cases<a id="db-polc"></a>

> **Function:** Defines pushover (static nonlinear) load cases. Sets the increment method (load control/displacement control), analysis stop conditions and load pattern (static load/uniform acceleration/mode shape/normalized mode shape).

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Load Case Name | `"LCNAME"` | String | — | **Required** |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Increment Steps | `"INCRE_STEP"` | Integer | — | **Required** |
| 4 | Consider P-Delta Effect | `"bCONS_PDELTA"` | Boolean | `false` | **Required** |
| 5 | Use Initial Load | `"bUSEINITIAL"` | Boolean | `false` | Optional |
| 6 | Cumulative Reaction / Story Shear by Initial Load | `"bREACOUTPUT"` | Boolean | `false` | Optional |
| 7 | Increment Method · Load Control: "LOAD" · Displacement Control: "DISP" | `"INCRE_METHOD"` | String | — | **Required** |
| 8 | [Stepping Control Option When Increment Method is "LOAD"] Stepping Control Option · Auto-Stepping Control: "AUTO" · Equal Step (1/nstep): "EQUAL" · Incremental Control Function: "INC_FUNC" | `"STEPCTRLOPTION"` | String | — | **Required** |
| 9 | [Stepping Control Option When Increment Method is "LOAD"] Incremental Control Function Key · When "STEPCTRLOPTION" is "INC_FUNC" | `"INCFUNC_KEY"` | Integer | — | **Required** |
| 10 | [Stepping Control Option When Increment Method is "LOAD"] Analysis Stopping Condition · Current Stiffness Ratio (Cs) | `"STIFF_RATIO"` | Number | — | **Required** |
| 11 | [Stepping Control Option When Increment Method is "DISP"] Displacement Control Option · Global: "GLOBAL" · Master Node: "NODE" | `"DISPCTRLOPTION"` | String | — | **Required** |
| 12 | [- Global Control] Max Translational Displacement | `"GLOBAL_MAX_DISP"` | Number | — | **Required** |
| 13 | [- Master Node] Node ID Number | `"MASTERNODE"` | Integer | — | **Required** |
| 14 | [- Master Node] Node Direction · "DX" · "DY" · "DZ" | `"MASTERDIRECTION"` | String | — | **Required** |
| 15 | [- Master Node] Maximum Displacement | `"MASTERMAXDISP"` | Number | — | **Required** |
| 16 | [Analysis Stopping Condition] Use Limit Inter-Story Deformation Angle | `"bLIMITDEFORMANGLE"` | Boolean | `false` | Optional |
| 17 | [Analysis Stopping Condition] Limit Inter-Story Deformation Angle (1/[rad]) | `"LIMITDEFORMANGLE"` | Number | — | **Required** |
| 18 | [Analysis Stopping Condition] Maximum Drift of All Vertical Elements | `"bDRIFTMAX"` | Boolean | `false` | Optional |
| 19 | [Analysis Stopping Condition] Drift at the Center of Floor Diaphragm (Story Center) | `"bDRIFTCENTER"` | Boolean | `false` | Optional |
| 20 | [Analysis Stopping Condition] Drift calculated by Average Displacement of Story | `"bDRIFTAVER"` | Boolean | `false` | Optional |
| 21 | Load Pattern Type · Static Load Cases: "LOAD" · Uniform Acceleration: "ACC" · Mode Shape: "MODE" · Normalized Mode Shape * Mass: "NOR_MODE" | `"LOADPATTERNTYPE"` | String | — | **Required** |
| 22 | Load Pattern Data List · Insert the data as an object | `"LOADPATTERN"` | Array [Object] | — | **Required** |

**`LOADPATTERN` array items – fields by `LOADPATTERNTYPE`**

| `LOADPATTERNTYPE` | Field | Description | Type |
|--------------------|------|------|------|
| `"LOAD"` (static load case) | `LCNAME` | Load case name | String |
| `"LOAD"` | `SF` | Scale factor | Number |
| `"ACC"` (uniform acceleration) | `DIR` · `"DX"`/`"DY"`/`"DZ"` | Direction | String |
| `"ACC"` | `SF` | Scale factor | Number |
| `"MODE"` / `"NOR_MODE"` (mode shape) | `MODE` | Mode number | Integer |
| `"MODE"` / `"NOR_MODE"` | `SF` | Scale factor | Number |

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

### Python Example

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

## 6. `/db/POLC-M1` — Pushover Load Case (Hyper-S)<a id="db-polc-m1"></a>

> **Function:** Defines load cases (control method, increment steps, load patterns, etc.) used in Pushover (static nonlinear) analysis, exclusive to the Hyper-S (MEC) solver.

### Input URI

```
{base url}/db/POLC-M1
```

### Active Methods

`GET` · `PUT` · `DELETE`

> ⚠️ **Checked 2026-08-26:** The Active Methods table of the official article lists `POST, GET, PUT, DELETE` (article id `56506753403673`), but all other Hyper-S (`-M1`) endpoints in this chapter and the chapter's introductory note ("Hyper-S solver-only endpoints do not support POST") consistently assume no POST support. The source alone cannot tell whether it copied another endpoint's template without trimming it or whether this endpoint really supports POST, so `GET`/`PUT`/`DELETE` is kept until verified in practice.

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

> Note: the original schema expresses the conditional (`if`/`then`) rules of `CTRL_OPT`/`LOADPATTERN` under `allOf`, together with `unevaluatedProperties: false`, by redeclaring all fields for each branch (LOAD/DISP, LOAD/ACC/MODE/NOR_MODE). The schema above omits the duplicated field definitions and shows only the conditional `required`/`not` rules; the actual field list, types and enums are the same as the `CTRL_OPT`/`LOADPATTERN.items` definitions at the top.
>
> ⚠️ **Checked 2026-08-26:** The official JSON Schema wrongly describes both the `DIR` and `MODE` fields of `LOADPATTERN.items` as `"Load Case (...)"` (presumably copy-pasted from the `LCNAME` description). The schema above corrects them to their actual meaning (`DIR`="Direction (for Uniform Acceleration)", `MODE`="Mode (value > 0. only 1 item allowed)"), so do not revert them at the next sync as differing from the source (article id `56506753403673`). For the same reason, the schema descriptions of `NLTYPE`/`INCRE_METHOD`/ `DISPCTRLOPTION` are truncated in the source (e.g. `NLTYPE` has only "None", missing "/ P-Delta / Large Displacements"), but the table below fills in the full enums from the Specifications table.

### Parameters

Under the `Assign` object, string indices such as `"1"`, `"2"` are used as keys to define each Pushover Load Case.

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Name (length 1~20, must be unique) | `LCNAME` | string | - | **Required** |
| 2 | Description (length ≤80) | `DESC` | string | `""` | Optional |
| 3 | Number of increment steps (nstep), value > 0 (UI default 20) | `INCRE_STEP` | integer | - | **Required** |
| 4 | Geometric nonlinearity type (None: NONE / P-Delta: PDELTA / Large Displacements: LARGE) | `NLTYPE` | string (enum) | - | **Required** |
| 5 | Whether to use initial load. If true, bREACOUTPUT is required; if false, it cannot be provided | `bUSEINITIAL` | boolean | - | **Required** |
| 6 | Cumulative reaction/story shear due to initial load (required when bUSEINITIAL=true) | `bREACOUTPUT` | boolean | - | **Required** |
| 7 | Increment method (Load Control: LOAD / Displacement Control: DISP) | `INCRE_METHOD` | string (enum) | - | **Required** |
| 8 | Control option container | `CTRL_OPT` | object | - | **Required** |
| **When INCRE_METHOD = "LOAD"** (DISP-related fields in CTRL_OPT cannot be provided) |
| 8-1 | └ Auto increment control (Auto-Stepping: AUTO / Equal Step: EQUAL / Incremental Control Function: INC_FUNC) | `CTRL_OPT.STEPCTRLOPTION` | string (enum) | - | **Required** |
| 8-2 | └ Increment function name (required when STEPCTRLOPTION="INC_FUNC", otherwise cannot be provided) | `CTRL_OPT.INCFUNC_NAME` | string | - | **Required** |
| 8-3 | └ Current stiffness ratio (Cs), range [0, 100] | `CTRL_OPT.STIFF_RATIO` | number | - | **Required** |
| **When INCRE_METHOD = "DISP"** (LOAD-related fields in CTRL_OPT cannot be provided) |
| 9-1 | └ Displacement control option (Global: GLOBAL / Master Node: NODE) | `CTRL_OPT.DISPCTRLOPTION` | string (enum) | - | **Required** |
| 9-2 | └ Maximum translational displacement (required when GLOBAL, value > 0) | `CTRL_OPT.GLOBAL_MAX_DISP` | number | - | **Required** |
| 9-3 | └ Node number (required when NODE, must pass ExistNode) | `CTRL_OPT.MASTERNODE` | integer | - | **Required** |
| 9-4 | └ Direction (DX: DX / DY: DY / DZ: DZ) (required when NODE) | `CTRL_OPT.MASTERDIRECTION` | string (enum) | - | **Required** |
| 9-5 | └ Maximum displacement (required when NODE, value != 0.0) | `CTRL_OPT.MASTERMAXDISP` | number | - | **Required** |
| 10 | Load pattern type (static load case: LOAD / uniform acceleration: ACC / mode shape: MODE / normalized mode shape: NOR_MODE) | `LOADPATTERNTYPE` | string (enum) | - | **Required** |
| 11 | Load pattern array (size ≥ 1; ACC/MODE/NOR_MODE limited to 1 element) | `LOADPATTERN` | array [object] | - | **Required** |
| **When LOADPATTERNTYPE = "LOAD"** (DIR, MODE cannot be provided) |
| 11-1 | └ Load case name (must pass ExistStld; Static Load Case name) | `LOADPATTERN[].LCNAME` | string | - | Required |
| 11-2 | └ Scale Factor, value != 0.0 (UI default 1.0) | `LOADPATTERN[].SF` | number | - | Required |
| **When LOADPATTERNTYPE = "ACC"** (exactly 1 array element; LCNAME, MODE cannot be provided) |
| 12-1 | └ Direction (DX: DX / DY: DY / DZ: DZ) | `LOADPATTERN[].DIR` | string (enum) | - | Required |
| 12-2 | └ Scale Factor, value != 0.0 | `LOADPATTERN[].SF` | number | - | Required |
| **When LOADPATTERNTYPE = "MODE" or "NOR_MODE"** (exactly 1 array element; LCNAME, DIR cannot be provided) |
| 13-1 | └ Mode number, value > 0 | `LOADPATTERN[].MODE` | integer | - | Required |
| 13-2 | └ Scale Factor, value != 0.0 | `LOADPATTERN[].SF` | number | - | Required |

### Request / Response JSON

**PUT Request Body — Increment Method: Load Control**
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

**PUT Request Body — Increment Method: Displacement Control**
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

### Python Example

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

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following is the full pushover analysis setup workflow for seismic performance evaluation.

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

## POGD vs POGD-M1 / POLC vs POLC-M1 Comparison Summary<a id="pogd-polc-comparison"></a>

| Item | General | Hyper-S(-M1) |
|------|:--------------:|:------------:|
| Active Methods | POST, GET, PUT, DELETE | GET, PUT, DELETE (no POST) |
| Field naming convention | Abbreviated flat structure (`GEOMNONLINEAR_TYPE`) | Grouped enum/nested structure (`GEO_NONL_TYPE`: 0/1/2) |
| JSON Schema style | Simple list of `properties` | `allOf` / `if-then` conditional schema |
| Applies to | Common to Civil NX / Gen NX | Hyper-S solver models only |
