# 403. POST – Analysis Result Tables (Part 2)（分析結果表（下篇））

> **非官方參考譯文**，原文為 [403_POST_AnalysisResult_2.md](../403_POST_AnalysisResult_2.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涵蓋分析結果表中**板（Plate）、平面應力（Plane Stress）、平面應變（Plane Strain）、軸對稱（Axisymmetric）、實體（Solid）、連接（Link）、模態（Mode）、鋼束（Tendon）、施工階段組合斷面（Composite Section for C.S.）、牆（Wall）**的結果。第 40~49 節為**合力（Resultant Forces）、有效跨度、反應譜節點結果、施工階段單元/斷面特性、Lack of Fit Force、平衡/初始單元力**表。所有端點均使用**通用 URI `{base url}/post/TABLE`**，僅支持 `POST` 方法。通過請求本文 `"Argument"` 物件中的 `TABLE_TYPE` 值確定表的類型。

---

## 通用事項<a id="common"></a>

### Input URI（分析結果表格通用）

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 結構及參數

相比預處理表（第 401 章），本部分結構更為擴展，支持 `UNIT`、`STYLES`、`COMPONENTS`、`NODE_ELEMS`、`LOAD_CASE_NAMES`、`OPT_CS`、`STAGE_STEP`。**下方參數表通用于本部分第 1~39 節的表**（第 40~49 節請參見 [40~49 節通用參數](#common-parameters-40-49)），各節中僅單獨說明 `TABLE_TYPE` enum、回應 `HEAD` 列和代表性範例。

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

> **參考：** `OPT_CS` 和 `STAGE_STEP` 用于查詢施工階段結果。在包含 `Step`、`Stage` 列的表（板/實體應變（非線性、施工階段）、鋼束伸長量等）中一併指定。`STAGE_STEP` 項的格式為 `"CS1:001(first)"`、`"CS1:002(last)"` 或 `"nl_001"`。但部分鋼束類表（第 30、31、33、34、36 節）、同時節點力流（類似第 402 章第 13 節）、鋼束佈置（第 32 節）不支援這兩個字段，請查看對應節的專用參數。

> ⚠️ 2026-08-26 確認：以下兩個參數在舊版文檔中被整體遺漏 — 在 39 個表中的多數（第 1~19、22~25 節）官方 Schema 中存在，但各表是否適用不同，因此未放入通用表，而是整理在此表中。各節中如有適用項，會另以“專用參數”單獨標註。
>
> | 參數 | 說明 | Value 類型 | 預設值 | 適用節（以第 1~25 節為准） |
> |---|---|---|---|---|
> | `"AVERAGE_NODAL_RESULT"` | 節點平均值結果選項 | Boolean | `false` | 1,2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,23,24,25 |
> | `"NODE_FLAG"`（子項：`CENTER`/`NODES`，均為 Boolean/`false`） | 是否按單元中心（Cent）/節點（Node）輸出 | Object | — | 3,4,5,6,7,10,11,14,15,18,19,22,23,24,25 |
>
> 已確認第 20~21 節（Solid Force Local/Global）在原文中均無這兩個參數（無變更）。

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
| 1 | [Plate Force (Local)](#plate-force-local) | `PLATEFORCEL` |
| 2 | [Plate Force (Global)](#plate-force-global) | `PLATEFORCEG` |
| 3 | [Plate Force (Unit Length)](#plate-force-unit-length) | `PLATEFORCEUL` / `PLATEFORCEUG` / `PLATEFORCEULVBM` / `PLATEFORCEUGVBM` / `PLATEFORCEWA` |
| 4 | [Plate Stress (Local)](#plate-stress-local) | `PLATESTRESSL` |
| 5 | [Plate Stress (Global)](#plate-stress-global) | `PLATESTRESSG` |
| 6 | [Plate Strain (Local)](#plate-strain-local) | `PLATESTRAINPL` / `PLATESTRAINTL` |
| 7 | [Plate Strain (Global)](#plate-strain-global) | `PLATESTRAINPG` / `PLATESTRAINTG` |
| 8 | [Plane Stress Force (Local)](#plane-stress-force-local) | `PLANESTRESSFL` |
| 9 | [Plane Stress Force (Global)](#plane-stress-force-global) | `PLANESTRESSFG` |
| 10 | [Plane Stress (Local)](#plane-stress-local) | `PLANESTRESSSL` |
| 11 | [Plane Stress (Global)](#plane-stress-global) | `PLANESTRESSSG` |
| 12 | [Plane Strain Force (Local)](#plane-strain-force-local) | `PLANESTRAINFL` |
| 13 | [Plane Strain Force (Global)](#plane-strain-force-global) | `PLANESTRAINFG` |
| 14 | [Plane Strain Stress (Local)](#plane-strain-stress-local) | `PLANESTRAINSL` |
| 15 | [Plane Strain Stress (Global)](#plane-strain-stress-global) | `PLANESTRAINSG` |
| 16 | [Axisymmetric Force (Local)](#axisymmetric-force-local) | `AXISYMMETRICFL` |
| 17 | [Axisymmetric Force (Global)](#axisymmetric-force-global) | `AXISYMMETRICFG` |
| 18 | [Axisymmetric Stress (Local)](#axisymmetric-stress-local) | `AXISYMMETRICSL` |
| 19 | [Axisymmetric Stress (Global)](#axisymmetric-stress-global) | `AXISYMMETRICSG` |
| 20 | [Solid Force (Local)](#solid-force-local) | `SOLIDFL` |
| 21 | [Solid Force (Global)](#solid-force-global) | `SOLIDFG` |
| 22 | [Solid Stress (Local)](#solid-stress-local) | `SOLIDSL` |
| 23 | [Solid Stress (Global)](#solid-stress-global) | `SOLIDSG` |
| 24 | [Solid Strain (Local)](#solid-strain-local) | `SOLID_LOCA_PLAST_STRAIN` / `SOLID_LOCA_TOTAL_STRAIN` |
| 25 | [Solid Strain (Global)](#solid-strain-global) | `SOLID_GLOB_PLAST_STRAIN` / `SOLID_GLOB_TOTAL_STRAIN` |
| 26 | [Elastic Link](#elastic-link) | `ELASTICLINK` / `ELASTICLINKVBM` |
| 27 | [General Link](#general-link) | `GENERAL_LINK_FORCE` / `GENERAL_LINK_FORCEVBM` / `GENERAL_LINK_DEFORM` |
| 28 | [Vibration Mode Shape](#vibration-mode-shape) | `EIGENVALUEMODE` / `PARTICIPATIONVECTORMODE` |
| 29 | [Buckling Mode Shape](#buckling-mode-shape) | `BUCKLINGMODE` |
| 30 | [Tendon Coordinates](#tendon-coordinates) | `TNDN_COORDINATES` |
| 31 | [Tendon Elongation](#tendon-elongation) | `TNDN_ELONGATION` |
| 32 | [Tendon Arrangement](#tendon-arrangement) | `TNDN_ARRANGEMENT` |
| 33 | [Tendon Loss](#tendon-loss) | `TNDN_LOSS_FORCE` / `TNDN_LOSS_STRESS` |
| 34 | [Tendon Weight](#tendon-weight) | `TNDN_WEIGHT_GROUP` / `TNDN_WEIGHT_PROFILE` / `TNDN_WEIGHT_PROPERTY` |
| 35 | [Tendon Stress Limit Check](#tendon-stress-limit-check) | `TNDN_STRS_LIMIT_CHECK` |
| 36 | [Tendon Approximate Loss](#tendon-approximate-loss) | `TNDN_APPROX_LOSS_FORCE` / `TNDN_APPROX_LOSS_STRESS` |
| 37 | [Composite Section for C.S. (Force and Stress)](#composite-section-for-c-s-force-and-stress) | `COMPSECTBEAMFORCE` / `COMPSECTBEAMSTRESS` |
| 38 | [Composite Section for C.S. (Self-Constraint Force and Stress)](#composite-section-for-c-s-self-constraint-force-and-stress) | `SELF_CONST_BEAM_FORCE` / `SELF_CONST_BEAM_STRESS` |
| 39 | [Wall Force](#wall-force) | `WALL_FORCE_MOMENT` |
| 40 | [Resultant Forces](#resultant-forces) | `RESULTANT_FORCES` / `RESULTANT_FORCESVBM` |
| 41 | [Effective Span Length](#effective-span-length) | `EFFECTIVE_LENGTH_TRUSS` / `EFFECTIVE_LENGTH_BEAM` / `EFFECTIVE_LENGTH_PLATE` |
| 42 | [Nodal Results of RS](#nodal-results-of-rs) | `RS_NODAL_INERTIA` / `RS_NODAL_ACCEL` |
| 43 | [Element Properties at Each Stage](#element-properties-at-each-stage) | `ELEM_PROP_EACH_STAGE` |
| 44 | [Beam Section Properties at Last Stage](#beam-section-properties-at-last-stage) | `SECT_PROP_LAST_STAGE` |
| 45 | [Lack of Fit Force (Truss)](#lack-of-fit-force-truss) | `LACK_OF_FIT_FORCE_TRUSS` |
| 46 | [Lack of Fit Force (Beam)](#lack-of-fit-force-beam) | `LACK_OF_FIT_FORCE_BEAM` |
| 47 | [Lack of Fit Force (Plate)](#lack-of-fit-force-plate) | `LACK_OF_FIT_FORCE_PLATE` |
| 48 | [Equilibrium Element Nodal Force](#equilibrium-element-nodal-force) | `EQUILIBRIUM_ELEM_FORCE` |
| 49 | [Initial Element Force](#initial-element-force) | `INITIAL_ELEM_FORCE` |

---

## 1. Plate Force (Local)（板內力（局部））<a id="plate-force-local"></a>

> **功能：** 按單元局部座標系（Local）逐節點提取板（Plate）單元的內力/彎矩。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATEFORCEL"` | 板內力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateForceLocal",
    "TABLE_TYPE": "PLATEFORCEL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "NODE_ELEMS": { "KEYS": [592] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlateForceLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "592", "DL", "773", "39.425020700000", "0.000000000025", "10.288067200000", "0.000000000090", "-2.325503050000", "0.000000000297"]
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

# ── POST: 판 요소 부재력 (국부 좌표계) 추출 ────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlateForceLocal",
        "TABLE_TYPE": "PLATEFORCEL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [592]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateForceLocal", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} Node {d['Node']}: Fx={d['Fx']}, Mz={d['Mz']}")
```

---

## 2. Plate Force (Global)（板內力（整體））<a id="plate-force-global"></a>

> **功能：** 按整體座標系（Global）逐節點提取板（Plate）單元的內力/彎矩。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATEFORCEG"` | 板內力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "FX", "FY", "FZ", "MX", "MY", "MZ"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateForceGlobal",
    "TABLE_TYPE": "PLATEFORCEG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "NODE_ELEMS": { "KEYS": [592] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlateForceGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "DATA": [
      ["1", "592", "DL", "773", "39.425020700000", "0.000000000025", "10.288067200000", "0.000000000090", "-2.325503050000", "0.000000000297"]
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

# ── POST: 판 요소 부재력 (전역 좌표계) 추출 ────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlateForceGlobal",
        "TABLE_TYPE": "PLATEFORCEG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [592]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateForceGlobal", {})
print(f"판 부재력(전역) {len(table.get('DATA', []))}행")
```

---

## 3. Plate Force (Unit Length)（板單位長度內力）<a id="plate-force-unit-length"></a>

> **功能：** 提取板（Plate）單元每單位長度的內力/彎矩（膜力 Fxx·Fyy·Fxy、彎矩 Mxx·Myy·Mxy、主值 Fmax/Fmin·Mmax/Mmin、剪力 Vxx·Vyy）。選填擇局部/整體、一般/最大值方式（by-max）以及 Wood-Armer 設計彎矩。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATEFORCEUL"` | 單位長度內力（局部座標系，Unit Length Local） |
| `"PLATEFORCEUG"` | 單位長度內力（整體座標系，Unit Length Global） |
| `"PLATEFORCEULVBM"` | 單位長度內力（局部，按最大值，View by Max Value） |
| `"PLATEFORCEUGVBM"` | 單位長度內力（整體，按最大值，View by Max Value） |
| `"PLATEFORCEWA"` | 單位長度內力（Wood-Armer 設計彎矩） |

> ⚠️ 2026-08-26 確認（article id `36012822385817`）：除 `AVERAGE_NODAL_RESULT`/ `NODE_FLAG`（參見通用事項）外，該表還支持 `ULVBM`/`UGVBM` 專用的 `"ITEM_TO_DISPLAY"`（Array [String]，enum：`Fxx`/`Fyy`/`Fxy`/`Mxx`/`Myy`/`Mxy`/`Vxx`/`Vyy`，預設值 All，Optional）。此外，舊版文檔僅標註了 `PLATEFORCEUL`/`UG` 用的一個 Response HEAD，容易讓人誤以為 `ULVBM`/`UGVBM`·`WA` 也是相同結構 — 實際上具有如下 3 種不同的回應結構。

### Response HEAD

- `PLATEFORCEUL`/`PLATEFORCEUG`: `["Index", "Elem", "Load", "Node", "Fxx", "Fyy", "Fxy", "Fmax", "Fmin", "Angle", "Mxx", "Myy", "Mxy", "Mmax", "Mmin", "Angle", "Vxx", "Vyy"]`
- `PLATEFORCEULVBM`/`PLATEFORCEUGVBM`：在 `Node` 之後增加 `Component` 列，不含 `Fmax`/`Fmin`/`Mmax`/`Mmin`/`Angle` — `["Index", "Elem", "Load", "Node", "Component", "Fxx", "Fyy", "Fxy", "Mxx", "Myy", "Mxy", "Vxx", "Vyy"]`
- `PLATEFORCEWA`（Wood-Armer）：結構完全不同 — 完全沒有 `Fxx`/`Fyy` 系列，而是按 4 個方向（Top Dir.1/Dir.2、Bot Dir.1/Dir.2）重複 `Ma`/`Mb`/`Mab`/`W-AMoment` 塊 — `["Index", "Elem", "Load", "Node", "Ma", "Mb", "Mab", "W-AMomentTopDir.1", "Ma", "Mb", "Mab", "W-AMomentTopDir.2", "Ma", "Mb", "Mab", "W-AMomentBotDir.1", "Ma", "Mb", "Mab", "W-AMomentBotDir.2"]`

### Request / Response JSON

**POST Request Body — PLATEFORCEUL**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateForceUnitLength",
    "TABLE_TYPE": "PLATEFORCEUL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Fxx", "Fyy", "Fxy", "Fmax", "Fmin", "Mxx", "Myy", "Mxy", "Mmax", "Mmin", "Vxx", "Vyy"],
    "NODE_ELEMS": { "KEYS": [592] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body — PLATEFORCEUL**

```json
{
  "PlateForceUnitLength": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Fxx", "Fyy", "Fxy", "Fmax", "Fmin", "Angle", "Mxx", "Myy", "Mxy", "Mmax", "Mmin", "Angle", "Vxx", "Vyy"],
    "DATA": [
      ["1", "592", "DL", "773", "-108.226897000000", "5.103138340000", "-0.000000011818", "5.103138340000", "-108.226897000000", "-89.999999994025", "1.744257540000", "0.141650776000", "0.000000000120", "1.744257540000", "0.141650776000", "0.000000004303", "-1.405381470000", "-0.000000000024"]
    ]
  }
}
```

**POST Request Body — PLATEFORCEULVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateForce(UL:L)ViewByMaxValue",
    "TABLE_TYPE": "PLATEFORCEULVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Component", "Fxx", "Fyy", "Fxy", "Mxx", "Myy", "Mxy", "Vxx", "Vyy"],
    "NODE_ELEMS": { "KEYS": [503] },
    "LOAD_CASE_NAMES": ["STLENV_STR(CB:max)", "STLENV_STR(CB:min)"],
    "AVERAGE_NODAL_RESULT": true,
    "NODE_FLAG": { "CENTER": false, "NODES": true },
    "ITEM_TO_DISPLAY": ["Fxx", "Fyy", "Fxy", "Mxx", "Myy", "Mxy", "Vxx", "Vyy"]
  }
}
```

**POST Response Body — PLATEFORCEULVBM(View by Max Value)**

```json
{
  "PlateForce(UL:L)ViewByMaxValue": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Component", "Fxx", "Fyy", "Fxy", "Mxx", "Myy", "Mxy", "Vxx", "Vyy"],
    "DATA": [
      ["1", "503", "STLENV_STR(max)", "52", "Fxx", "14.643051500000", "14.413288400000", "28.554175400000", "6.211062100000", "11.092328400000", "11.090774500000", "23.467790500000", "69.014747700000"],
      ["2", "503", "STLENV_STR(max)", "52", "Fyy", "14.643051500000", "14.413288400000", "28.554175400000", "6.211062100000", "11.092328400000", "11.090774500000", "23.467790500000", "69.014747700000"]
    ]
  }
}
```

**POST Request Body — PLATEFORCEWA(Wood-Armer)**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateForce(UnitLength:W-AMoment)",
    "TABLE_TYPE": "PLATEFORCEWA",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Ma", "Mb", "Mab", "W-AMomentTopDir.1", "Ma", "Mb", "Mab", "W-AMomentTopDir.2", "Ma", "Mb", "Mab", "W-AMomentBotDir.1", "Ma", "Mb", "Mab", "W-AMomentBotDir.2"],
    "NODE_ELEMS": { "KEYS": [592] },
    "LOAD_CASE_NAMES": ["DL(ST)"],
    "AVERAGE_NODAL_RESULT": true,
    "NODE_FLAG": { "CENTER": false, "NODES": true }
  }
}
```

**POST Response Body — PLATEFORCEWA(Wood-Armer)**

```json
{
  "PlateForce(UnitLength:W-AMoment)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Ma", "Mb", "Mab", "W-AMomentTopDir.1", "Ma", "Mb", "Mab", "W-AMomentTopDir.2", "Ma", "Mb", "Mab", "W-AMomentBotDir.1", "Ma", "Mb", "Mab", "W-AMomentBotDir.2"],
    "DATA": [
      ["1", "592", "DL", "773", "1.744257540000", "0.141650776000", "0.000000000120", "0.054348959200", "1.744257540000", "0.141650776000", "0.000000000120", "0.105709883000", "1.744257540000", "0.141650776000", "0.000000000120", "1.788450260000", "1.744257540000", "0.141650776000", "0.000000000120", "0.237204424000"]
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

# ── POST: 단위 길이당 판 부재력 추출 ───────────────────────────────
#   Wood-Armer 설계 모멘트: TABLE_TYPE="PLATEFORCEWA"
#   최댓값 기준(by-max):   TABLE_TYPE="PLATEFORCEULVBM" / "PLATEFORCEUGVBM"
payload = {
    "Argument": {
        "TABLE_NAME": "PlateForceUnitLength",
        "TABLE_TYPE": "PLATEFORCEUL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [592]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateForceUnitLength", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']}: Mmax={d['Mmax']}, Mmin={d['Mmin']}")
```

---

## 4. Plate Stress (Local)（板應力（局部））<a id="plate-stress-local"></a>

> **功能：** 按單元局部座標系（Local）分上/下表面（Top/Bot）提取板（Plate）單元的應力。包括分量應力（Sig-xx·yy·xy）、主應力（Sig-Max/Min）、有效應力（Sig-EFF）、最大剪應力（Max-Shear）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATESTRESSL"` | 板應力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Part", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear", "Part", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"]`  
（前 8 個為 `Top` 分量，後 8 個為 `Bot` 分量）

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateStressLocal",
    "TABLE_TYPE": "PLATESTRESSL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Part", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Sig-EFF", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [592] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlateStressLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Part", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear", "Part", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"],
    "DATA": [
      ["1", "592", "DL", "773", "Top", "-0.600356311193", "0.006814078891", "-0.000000000059", "0.006814078891", "-0.600356311193", "-89.999999994449", "0.603792188859", "0.303585195042", "Bot", "-0.265458864386", "0.034011027791", "-0.000000000036", "0.034011027791", "-0.265458864386", "-89.999999993166", "0.283995928680", "0.149734946089"]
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

# ── POST: 판 응력 (국부 좌표계) 추출 ───────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlateStressLocal",
        "TABLE_TYPE": "PLATESTRESSL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [592]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateStressLocal", {})
print(f"판 응력(국부) {len(table.get('DATA', []))}행")
```

---

## 5. Plate Stress (Global)（板應力（整體））<a id="plate-stress-global"></a>

> **功能：** 按整體座標系（Global）分上/下表面（Top/Bot）提取板（Plate）單元的應力。包括 6 分量應力（Sig-XX·YY·ZZ·XY·YZ·XZ）以及主應力、有效應力、最大剪應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATESTRESSG"` | 板應力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Part", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "ANG", "Sig-EFF", "Max-Shear", "Part", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "ANG", "Sig-EFF", "Max-Shear"]`  
（前 11 個為 `Top` 分量，後 11 個為 `Bot` 分量）

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateStressGlobal",
    "TABLE_TYPE": "PLATESTRESSG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Part", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "Sig-EFF", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [592] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlateStressGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Part", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "ANG", "Sig-EFF", "Max-Shear", "Part", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "ANG", "Sig-EFF", "Max-Shear"],
    "DATA": [
      ["1", "592", "DL", "773", "Top", "-0.600356311193", "0.006814078891", "0.000000000000", "-0.000000000059", "0.000000000000", "0.000000000000", "0.006814078891", "-0.600356311193", "0.000000005579", "0.603792188859", "0.303585195042", "Bot", "-0.265458864386", "0.034011027791", "0.000000000000", "-0.000000000036", "0.000000000000", "0.000000000000", "0.034011027791", "-0.265458864386", "0.000000026901", "0.283995928680", "0.149734946089"]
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

# ── POST: 판 응력 (전역 좌표계) 추출 ───────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlateStressGlobal",
        "TABLE_TYPE": "PLATESTRESSG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [592]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateStressGlobal", {})
print(f"판 응력(전역) {len(table.get('DATA', []))}행")
```

---

## 6. Plate Strain (Local)（板應變（局部））<a id="plate-strain-local"></a>

> **功能：** 按單元局部座標系（Local）分上/下表面（Top/Bot）提取板（Plate）單元的應變。選填擇塑性應變（Plastic）/總應變（Total），並按非線性、施工階段的 `Step` 查詢。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATESTRAINPL"` | 板應變（局部，塑性應變 Plastic Strain） |
| `"PLATESTRAINTL"` | 板應變（局部，總應變 Total Strain） |

> ⚠️ 2026-08-26 確認：該表支持 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional — 是否按單元中心（Cent）/節點輸出）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Step", "Node", "Part", "Strain-xx", "Strain-yy", "Strain-xy", "Strain-Max", "Strain-Min", "Angle", "Max-Shear", "Part", "Strain-xx", "Strain-yy", "Strain-xy", "Strain-Max", "Strain-Min", "Angle", "Max-Shear"]`  
（前 7 個為 `Top` 分量，後 7 個為 `Bot` 分量）

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateStrainLocal",
    "TABLE_TYPE": "PLATESTRAINTL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Step", "Node", "Part", "Strain-xx", "Strain-yy", "Strain-xy", "Strain-Max", "Strain-Min", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Comp(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["nl_001"]
  }
}
```

**POST Response Body**

```json
{
  "PlateStrainLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Step", "Node", "Part", "Strain-xx", "Strain-yy", "Strain-xy", "Strain-Max", "Strain-Min", "Angle", "Max-Shear", "Part", "Strain-xx", "Strain-yy", "Strain-xy", "Strain-Max", "Strain-Min", "Angle", "Max-Shear"],
    "DATA": [
      ["1", "1", "Comp", "nl_001", "Cent", "Top", "-8.741440490892e-07", "9.705634584017e-06", "3.124953352515e-06", "1.055970672867e-05", "-1.728216193741e-06", "7.471396063715e+01", "6.143961461205e-06", "Bot", "-8.741440490892e-07", "9.705634584017e-06", "3.124953352515e-06", "1.055970672867e-05", "-1.728216193741e-06", "7.471396063715e+01", "6.143961461205e-06"]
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

# ── POST: 판 변형률 (국부) 추출 ───────────────────────────────────
#   소성 변형률: TABLE_TYPE="PLATESTRAINPL"
payload = {
    "Argument": {
        "TABLE_NAME": "PlateStrainLocal",
        "TABLE_TYPE": "PLATESTRAINTL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["Comp(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["nl_001"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateStrainLocal", {})
print(f"판 변형률(국부) {len(table.get('DATA', []))}행")
```

---

## 7. Plate Strain (Global)（板應變（整體））<a id="plate-strain-global"></a>

> **功能：** 按整體座標系（Global）分上/下表面（Top/Bot）提取板（Plate）單元的應變。選填擇塑性/總應變，包括 6 分量（Strain-XX·YY·ZZ·XY·YZ·XZ）以及主應變、最大剪應變。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLATESTRAINPG"` | 板應變（整體，塑性應變 Plastic Strain） |
| `"PLATESTRAINTG"` | 板應變（整體，總應變 Total Strain） |

> ⚠️ 2026-08-26 確認：該表支持 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional — 是否按單元中心（Cent）/節點輸出）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Step", "Node", "Part", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-Max", "Strain-Min", "Angle", "Max-Shear", "Part", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-Max", "Strain-Min", "Angle", "Max-Shear"]`  
（前 10 個為 `Top` 分量，後 10 個為 `Bot` 分量）

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlateStrainGlobal",
    "TABLE_TYPE": "PLATESTRAINTG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Step", "Node", "Part", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-Max", "Strain-Min", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Comp(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["nl_001"]
  }
}
```

**POST Response Body**

```json
{
  "PlateStrainGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Step", "Node", "Part", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-Max", "Strain-Min", "Angle", "Max-Shear", "Part", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-Max", "Strain-Min", "Angle", "Max-Shear"],
    "DATA": [
      ["1", "1", "Comp", "nl_001", "Cent", "Top", "-8.741440490892e-07", "0.000000000000e+00", "9.705634584017e-06", "0.000000000000e+00", "0.000000000000e+00", "3.124953352515e-06", "1.055970672867e-05", "-1.728216193741e-06", "7.471396063715e+01", "6.143961461205e-06", "Bot", "-8.741440490892e-07", "0.000000000000e+00", "9.705634584017e-06", "0.000000000000e+00", "0.000000000000e+00", "3.124953352515e-06", "1.055970672867e-05", "-1.728216193741e-06", "7.471396063715e+01", "6.143961461205e-06"]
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

# ── POST: 판 변형률 (전역) 추출 ───────────────────────────────────
#   소성 변형률: TABLE_TYPE="PLATESTRAINPG"
payload = {
    "Argument": {
        "TABLE_NAME": "PlateStrainGlobal",
        "TABLE_TYPE": "PLATESTRAINTG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["Comp(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["nl_001"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlateStrainGlobal", {})
print(f"판 변형률(전역) {len(table.get('DATA', []))}행")
```

---

## 8. Plane Stress Force (Local)（平面應力內力（局部））<a id="plane-stress-force-local"></a>

> **功能：** 按單元局部座標系（Local）提取平面應力（Plane Stress）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRESSFL"` | 平面應力單元內力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Fx", "Fy"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStressForceLocal",
    "TABLE_TYPE": "PLANESTRESSFL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Fx", "Fy"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlaneStressForceLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Fx", "Fy"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "-920.132331101835", "-13.885776516351"]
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

# ── POST: 평면응력 요소 부재력 (국부) 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStressForceLocal",
        "TABLE_TYPE": "PLANESTRESSFL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStressForceLocal", {})
for row in table.get("DATA", []):
    print(f"  Elem {row[1]} Node {row[3]}: Fx={row[4]}, Fy={row[5]}")
```

---

## 9. Plane Stress Force (Global)（平面應力內力（整體））<a id="plane-stress-force-global"></a>

> **功能：** 按整體座標系（Global）提取平面應力（Plane Stress）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRESSFG"` | 平面應力單元內力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStressForceGlobal",
    "TABLE_TYPE": "PLANESTRESSFG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "FX", "FY", "FZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlaneStressForceGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "-920.132331101835", "-13.885776516351", "0.000000000000"]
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

# ── POST: 평면응력 요소 부재력 (전역) 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStressForceGlobal",
        "TABLE_TYPE": "PLANESTRESSFG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStressForceGlobal", {})
print(f"평면응력 부재력(전역) {len(table.get('DATA', []))}행")
```

---

## 10. Plane Stress (Local)（平面應力（局部））<a id="plane-stress-local"></a>

> **功能：** 按單元局部座標系（Local）提取平面應力（Plane Stress）單元的應力。包括分量應力、主應力、有效應力（Sig-EFF）、最大剪應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRESSSL"` | 平面應力單元應力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStressLocal",
    "TABLE_TYPE": "PLANESTRESSSL",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

> ⚠️ 2026-08-26 確認：`COMPONENTS` 中遺漏了 `"Angle"`（HEAD 中已有），且 `UNIT` 被誤標為 `kN`/`m`（DATA 值本身與原文範例的 N/mm 值相同，僅單位標註不一致 — 已更正為 N/mm）。

**POST Response Body**

```json
{
  "PlaneStressLocal": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-xy", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "9.923982961671", "1.180584451040", "-0.319470675593", "9.935640398605", "1.168927014105", "-2.089787188087", "9.405812140923", "4.967820199303"]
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

# ── POST: 평면응력 요소 응력 (국부) 추출 ───────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStressLocal",
        "TABLE_TYPE": "PLANESTRESSSL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStressLocal", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']}: Sig-EFF={d['Sig-EFF']}")
```

---

## 11. Plane Stress (Global)（平面應力（整體））<a id="plane-stress-global"></a>

> **功能：** 按整體座標系（Global）提取平面應力（Plane Stress）單元的應力。包括 6 分量應力（Sig-XX·YY·ZZ·XY·YZ·XZ）以及主應力、有效應力、最大剪應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRESSSG"` | 平面應力單元應力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStressGlobal",
    "TABLE_TYPE": "PLANESTRESSSG",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

> ⚠️ 2026-08-26 確認：`COMPONENTS` 中遺漏了 `"Angle"`，且 `UNIT` 被誤標為 `kN`/`m`（數值與原文 N/mm 範例相同 — 與第 10 節模式相同）。

**POST Response Body**

```json
{
  "PlaneStressGlobal": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-Max", "Sig-Min", "Angle", "Sig-EFF", "Max-Shear"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "9.923982961671", "1.180584451040", "0.000000000000", "-0.319470675593", "0.000000000000", "0.000000000000", "9.935640398605", "1.168927014105", "-2.089787188087", "9.405812140923", "4.967820199303"]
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

# ── POST: 평면응력 요소 응력 (전역) 추출 ───────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStressGlobal",
        "TABLE_TYPE": "PLANESTRESSSG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStressGlobal", {})
print(f"평면응력 응력(전역) {len(table.get('DATA', []))}행")
```

---

## 12. Plane Strain Force (Local)（平面應變內力（局部））<a id="plane-strain-force-local"></a>

> **功能：** 按單元局部座標系（Local）提取平面應變（Plane Strain）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRAINFL"` | 平面應變單元內力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStrainForceLocal",
    "TABLE_TYPE": "PLANESTRAINFL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Fx", "Fy", "Fz"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlaneStrainForceLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "-1027.821540000000", "-45.249848700000", "0.000000000000"]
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

# ── POST: 평면변형률 요소 부재력 (국부) 추출 ───────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStrainForceLocal",
        "TABLE_TYPE": "PLANESTRAINFL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStrainForceLocal", {})
print(f"평면변형률 부재력(국부) {len(table.get('DATA', []))}행")
```

---

## 13. Plane Strain Force (Global)（平面應變內力（整體））<a id="plane-strain-force-global"></a>

> **功能：** 按整體座標系（Global）提取平面應變（Plane Strain）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRAINFG"` | 平面應變單元內力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStrainForceGlobal",
    "TABLE_TYPE": "PLANESTRAINFG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "FX", "FY", "FZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "PlaneStrainForceGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "-1027.821540000000", "0.000000000000", "-45.249848700000"]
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

# ── POST: 평면변형률 요소 부재력 (전역) 추출 ───────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStrainForceGlobal",
        "TABLE_TYPE": "PLANESTRAINFG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStrainForceGlobal", {})
print(f"평면변형률 부재력(전역) {len(table.get('DATA', []))}행")
```

---

## 14. Plane Strain Stress (Local)（平面應變應力（局部））<a id="plane-strain-stress-local"></a>

> **功能：** 按單元局部座標系（Local）提取平面應變（Plane Strain）單元的應力。包括分量應力、主應力（Sig-P1/P2/P3）、最大剪應力、有效應力（Sig-EFF）、八面體應力（Sig-OCT）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRAINSL"` | 平面應變單元應力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStrainStressLocal",
    "TABLE_TYPE": "PLANESTRAINSL",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

> ⚠️ 2026-08-26 確認：`UNIT` 被誤標為 `kN`/`m`（數值與原文 N/mm 範例相同）。

**POST Response Body**

```json
{
  "PlaneStrainStressLocal": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "11.045924719309", "1.590139074056", "2.274491482806", "-0.288713831615", "11.054731825832", "2.274491482806", "1.581331967533", "4.736699929150", "9.146540205732", "4.311720402579"]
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

# ── POST: 평면변형률 요소 응력 (국부) 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStrainStressLocal",
        "TABLE_TYPE": "PLANESTRAINSL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStrainStressLocal", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']}: Sig-EFF={d['Sig-EFF']}")
```

---

## 15. Plane Strain Stress (Global)（平面應變應力（整體））<a id="plane-strain-stress-global"></a>

> **功能：** 按整體座標系（Global）提取平面應變（Plane Strain）單元的應力。包括分量應力、主應力、最大剪應力、有效應力、八面體應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"PLANESTRAINSG"` | 平面應變單元應力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "PlaneStrainStressGlobal",
    "TABLE_TYPE": "PLANESTRAINSG",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
  }
}
```

> ⚠️ 2026-08-26 確認：`UNIT` 被誤標為 `kN`/`m`（數值與原文 N/mm 範例相同）。

**POST Response Body**

```json
{
  "PlaneStrainStressGlobal": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "DATA": [
      ["1", "1", "DeadLoads", "1", "11.045924719309", "2.274491482806", "1.590139074056", "-0.288713831615", "11.054731825832", "2.274491482806", "1.581331967533", "4.736699929150", "9.146540205732", "4.311720402579"]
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

# ── POST: 평면변형률 요소 응력 (전역) 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "PlaneStrainStressGlobal",
        "TABLE_TYPE": "PLANESTRAINSG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DeadLoads(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("PlaneStrainStressGlobal", {})
print(f"평면변형률 응력(전역) {len(table.get('DATA', []))}행")
```

---

## 16. Axisymmetric Force (Local)（軸對稱內力（局部））<a id="axisymmetric-force-local"></a>

> **功能：** 按單元局部座標系（Local）提取軸對稱（Axisymmetric）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"AXISYMMETRICFL"` | 軸對稱單元內力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "AxiForceLocal",
    "TABLE_TYPE": "AXISYMMETRICFL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Fx", "Fy", "Fz"],
    "NODE_ELEMS": { "KEYS": [168] },
    "LOAD_CASE_NAMES": ["Pressure(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "AxiForceLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz"],
    "DATA": [
      ["1", "168", "Pressure", "195", "38.836185000000", "-21.331526100000", "0.000000000000"]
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

# ── POST: 축대칭 요소 부재력 (국부) 추출 ───────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "AxiForceLocal",
        "TABLE_TYPE": "AXISYMMETRICFL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [168]},
        "LOAD_CASE_NAMES": ["Pressure(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("AxiForceLocal", {})
print(f"축대칭 부재력(국부) {len(table.get('DATA', []))}행")
```

---

## 17. Axisymmetric Force (Global)（軸對稱內力（整體））<a id="axisymmetric-force-global"></a>

> **功能：** 按整體座標系（Global）提取軸對稱（Axisymmetric）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"AXISYMMETRICFG"` | 軸對稱單元內力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional — 節點平均值結果選項）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "AxiForceGlobal",
    "TABLE_TYPE": "AXISYMMETRICFG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "FX", "FY", "FZ"],
    "NODE_ELEMS": { "KEYS": [168] },
    "LOAD_CASE_NAMES": ["Pressure(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "AxiForceGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "168", "Pressure", "195", "37.968593500000", "0.000000000000", "-22.839378200000"]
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

# ── POST: 축대칭 요소 부재력 (전역) 추출 ───────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "AxiForceGlobal",
        "TABLE_TYPE": "AXISYMMETRICFG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [168]},
        "LOAD_CASE_NAMES": ["Pressure(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("AxiForceGlobal", {})
print(f"축대칭 부재력(전역) {len(table.get('DATA', []))}행")
```

---

## 18. Axisymmetric Stress (Local)（軸對稱應力（局部））<a id="axisymmetric-stress-local"></a>

> **功能：** 按單元局部座標系（Local）提取軸對稱（Axisymmetric）單元的應力。包括分量應力、主應力、最大剪應力、有效應力、八面體應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"AXISYMMETRICSL"` | 軸對稱單元應力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "AxiStressLocal",
    "TABLE_TYPE": "AXISYMMETRICSL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": { "KEYS": [168] },
    "LOAD_CASE_NAMES": ["Pressure(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "AxiStressLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "DATA": [
      ["1", "168", "Pressure", "195", "1990.431496539230", "2083.494588655180", "2037.166754685250", "593.843481294873", "2632.626761027040", "2037.166754685250", "1441.299324167370", "595.663718429839", "1031.719844657850", "486.357398961529"]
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

# ── POST: 축대칭 요소 응력 (국부) 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "AxiStressLocal",
        "TABLE_TYPE": "AXISYMMETRICSL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [168]},
        "LOAD_CASE_NAMES": ["Pressure(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("AxiStressLocal", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']}: Sig-P1={d['Sig-P1']}, Sig-EFF={d['Sig-EFF']}")
```

---

## 19. Axisymmetric Stress (Global)（軸對稱應力（整體））<a id="axisymmetric-stress-global"></a>

> **功能：** 按整體座標系（Global）提取軸對稱（Axisymmetric）單元的應力。包括分量應力、主應力、最大剪應力、有效應力、八面體應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"AXISYMMETRICSG"` | 軸對稱單元應力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "AxiStressGlobal",
    "TABLE_TYPE": "AXISYMMETRICSG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": { "KEYS": [168] },
    "LOAD_CASE_NAMES": ["Pressure(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "AxiStressGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "DATA": [
      ["1", "168", "Pressure", "195", "2037.166754718370", "2037.166754685250", "2036.759330476040", "595.663683594885", "2632.626761026030", "2037.166754685250", "1441.299324168380", "595.663718428826", "1031.719844655510", "486.357398960426"]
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

# ── POST: 축대칭 요소 응력 (전역) 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "AxiStressGlobal",
        "TABLE_TYPE": "AXISYMMETRICSG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [168]},
        "LOAD_CASE_NAMES": ["Pressure(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("AxiStressGlobal", {})
print(f"축대칭 응력(전역) {len(table.get('DATA', []))}행")
```

---

## 20. Solid Force (Local)（實體內力（局部））<a id="solid-force-local"></a>

> **功能：** 按單元局部座標系（Local）提取實體（Solid）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SOLIDFL"` | 實體單元內力（局部座標系，Local） |

### Response HEAD

`["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "SolidForceLocal",
    "TABLE_TYPE": "SOLIDFL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Fx", "Fy", "Fz"],
    "NODE_ELEMS": { "KEYS": [3381] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "SolidForceLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Fx", "Fy", "Fz"],
    "DATA": [
      ["1", "3381", "DL", "4052", "0.707825934544", "0.602292418927", "0.687505765503"]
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

# ── POST: 솔리드 요소 부재력 (국부) 추출 ───────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "SolidForceLocal",
        "TABLE_TYPE": "SOLIDFL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [3381]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SolidForceLocal", {})
print(f"솔리드 부재력(국부) {len(table.get('DATA', []))}행")
```

---

## 21. Solid Force (Global)（實體內力（整體））<a id="solid-force-global"></a>

> **功能：** 按整體座標系（Global）提取實體（Solid）單元的節點內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SOLIDFG"` | 實體單元內力（整體座標系，Global） |

### Response HEAD

`["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "SolidForceGlobal",
    "TABLE_TYPE": "SOLIDFG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "FX", "FY", "FZ"],
    "NODE_ELEMS": { "KEYS": [3381] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "SolidForceGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "3381", "DL", "4052", "0.845100207437", "-0.386754897708", "0.687505765503"]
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

# ── POST: 솔리드 요소 부재력 (전역) 추출 ───────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "SolidForceGlobal",
        "TABLE_TYPE": "SOLIDFG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [3381]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SolidForceGlobal", {})
print(f"솔리드 부재력(전역) {len(table.get('DATA', []))}행")
```

---

## 22. Solid Stress (Local)（實體應力（局部））<a id="solid-stress-local"></a>

> **功能：** 按單元局部座標系（Local）提取實體（Solid）單元的應力。包括 6 分量應力、主應力（Sig-P1/P2/P3）及各主應力的方向餘弦（P1/ux·uy·uz 等）、最大剪應力、有效應力、八面體應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SOLIDSL"` | 實體單元應力（局部座標系，Local） |

> ⚠️ 2026-08-26 確認：該表支持 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional — 是否按單元中心（Cent）/節點輸出）（參見通用事項中的適用節表）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT", "Sig-P1/ux", "Sig-P1/uy", "Sig-P1/uz", "Sig-P2/ux", "Sig-P2/uy", "Sig-P2/uz", "Sig-P3/ux", "Sig-P3/uy", "Sig-P3/uz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "SolidStressLocal",
    "TABLE_TYPE": "SOLIDSL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": { "KEYS": [3381] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "SolidStressLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT", "Sig-P1/ux", "Sig-P1/uy", "Sig-P1/uz", "Sig-P2/ux", "Sig-P2/uy", "Sig-P2/uz", "Sig-P3/ux", "Sig-P3/uy", "Sig-P3/uz"],
    "DATA": [
      ["1", "3381", "DL", "Cent", "-0.009540404177", "-0.009754688093", "-0.067613370680", "0.000000149510", "-0.000003700681", "-0.003643177715", "-0.009312743454", "-0.009754688186", "-0.067841031311", "0.029264143929", "0.058308571635", "0.027486924270", "0.998052857758", "0.000859886913", "-0.062367890106", "-0.000862168620", "0.999999628286", "-0.000009672638", "0.062367858606", "0.000063425441", "0.998053228135"]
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

# ── POST: 솔리드 요소 응력 (국부) 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "SolidStressLocal",
        "TABLE_TYPE": "SOLIDSL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [3381]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SolidStressLocal", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']}: Sig-P1={d['Sig-P1']}, Sig-EFF={d['Sig-EFF']}")
```

---

## 23. Solid Stress (Global)（實體應力（整體））<a id="solid-stress-global"></a>

> **功能：** 按整體座標系（Global）提取實體（Solid）單元的應力。包括 6 分量應力、主應力、方向餘弦、最大剪應力、有效應力、八面體應力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SOLIDSG"` | 實體單元應力（整體座標系，Global） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

`["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT", "Sig-P1/ux", "Sig-P1/uy", "Sig-P1/uz", "Sig-P2/ux", "Sig-P2/uy", "Sig-P2/uz", "Sig-P3/ux", "Sig-P3/uy", "Sig-P3/uz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "SolidStressGlobal",
    "TABLE_TYPE": "SOLIDSG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": { "KEYS": [3381] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "SolidStressGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT", "Sig-P1/ux", "Sig-P1/uy", "Sig-P1/uz", "Sig-P2/ux", "Sig-P2/uy", "Sig-P2/uz", "Sig-P3/ux", "Sig-P3/uy", "Sig-P3/uz"],
    "DATA": [
      ["1", "3381", "DL", "4052", "-0.013482340647", "-0.013660921945", "-0.066735565488", "0.000127121684", "0.003275593336", "-0.002050775097", "-0.013403458224", "-0.013459546178", "-0.067015823678", "0.026806182727", "0.053584343493", "0.025259901766", "0.999095568656", "0.020691098082", "-0.037147316882", "-0.018358914462", "0.997903478478", "0.062061243156", "0.038353552001", "-0.061323128609", "0.997380809393"]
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

# ── POST: 솔리드 요소 응력 (전역) 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "SolidStressGlobal",
        "TABLE_TYPE": "SOLIDSG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [3381]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SolidStressGlobal", {})
print(f"솔리드 응력(전역) {len(table.get('DATA', []))}행")
```

---

## 24. Solid Strain (Local)（實體應變（局部））<a id="solid-strain-local"></a>

> **功能：** 按單元局部座標系（Local）提取實體（Solid）單元的應變。選填擇塑性/總應變，並按非線性、施工階段的 `Step` 查詢。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SOLID_LOCA_PLAST_STRAIN"` | 實體應變（局部，塑性應變 Plastic Strain） |
| `"SOLID_LOCA_TOTAL_STRAIN"` | 實體應變（局部，總應變 Total Strain） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

- `SOLID_LOCA_TOTAL_STRAIN`: `["Index", "Elem", "Load", "Step", "Node", "Strain-xx", "Strain-yy", "Strain-zz", "Strain-xy", "Strain-yz", "Strain-xz", "Strain-P1", "Strain-P2", "Strain-P3", "Max-Shear"]`
- `SOLID_LOCA_PLAST_STRAIN`：在上述列之後增加 `Comp.Damage`/`Tens.Damage`/`Damage` 3 列。

> ⚠️ 2026-08-26 確認：`SOLID_LOCA_PLAST_STRAIN` 專用的 3 列（`Comp.Damage`/`Tens.Damage`/ `Damage`）在舊版文檔中被遺漏（以單一 HEAD 標註，容易讓人誤以為塑性/總應變結構相同）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "SolidStrainLocal",
    "TABLE_TYPE": "SOLID_LOCA_TOTAL_STRAIN",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Step", "Node", "Strain-xx", "Strain-yy", "Strain-zz", "Strain-xy", "Strain-yz", "Strain-xz", "Strain-P1", "Strain-P2", "Strain-P3", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [205] },
    "LOAD_CASE_NAMES": ["Comp(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["nl_001"]
  }
}
```

**POST Response Body**

```json
{
  "SolidStrainLocal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Step", "Node", "Strain-xx", "Strain-yy", "Strain-zz", "Strain-xy", "Strain-yz", "Strain-xz", "Strain-P1", "Strain-P2", "Strain-P3", "Max-Shear"],
    "DATA": [
      ["1", "205", "Comp", "nl_001", "1", "4.390947924304e-06", "-1.526607997151e-07", "-1.869003906363e-07", "1.999020761608e-06", "-2.101840625867e-08", "6.652619107252e-07", "5.215377841926e-06", "-1.701366927411e-07", "-9.938544152325e-07", "3.104616128579e-06"]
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

# ── POST: 솔리드 변형률 (국부) 추출 ───────────────────────────────
#   소성 변형률: TABLE_TYPE="SOLID_LOCA_PLAST_STRAIN"
payload = {
    "Argument": {
        "TABLE_NAME": "SolidStrainLocal",
        "TABLE_TYPE": "SOLID_LOCA_TOTAL_STRAIN",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [205]},
        "LOAD_CASE_NAMES": ["Comp(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["nl_001"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SolidStrainLocal", {})
print(f"솔리드 변형률(국부) {len(table.get('DATA', []))}행")
```

---

## 25. Solid Strain (Global)（實體應變（整體））<a id="solid-strain-global"></a>

> **功能：** 按整體座標系（Global）提取實體（Solid）單元的應變。選填擇塑性/總應變，並按非線性、施工階段的 `Step` 查詢。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SOLID_GLOB_PLAST_STRAIN"` | 實體應變（整體，塑性應變 Plastic Strain） |
| `"SOLID_GLOB_TOTAL_STRAIN"` | 實體應變（整體，總應變 Total Strain） |

> ⚠️ 2026-08-26 確認：該表同時支持 `"AVERAGE_NODAL_RESULT"`（Boolean，預設值 `false`，Optional）和 `"NODE_FLAG"`（Object：`CENTER`/`NODES`，均為 Boolean·預設值 `false`，Optional）（參見通用事項中的適用節表）。舊版文檔中遺漏了這兩項。

### Response HEAD

- `SOLID_GLOB_TOTAL_STRAIN`: `["Index", "Elem", "Load", "Step", "Node", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-P1", "Strain-P2", "Strain-P3", "Max-Shear"]`
- `SOLID_GLOB_PLAST_STRAIN`：在上述列之後增加 `Comp.Damage`/`Tens.Damage`/`Damage` 3 列。

> ⚠️ 2026-08-26 確認：`SOLID_GLOB_PLAST_STRAIN` 專用的 3 列（`Comp.Damage`/`Tens.Damage`/ `Damage`）在舊版文檔中被遺漏（與第 24 節模式相同）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "SolidStrainGlobal",
    "TABLE_TYPE": "SOLID_GLOB_TOTAL_STRAIN",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Step", "Node", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-P1", "Strain-P2", "Strain-P3", "Max-Shear"],
    "NODE_ELEMS": { "KEYS": [205] },
    "LOAD_CASE_NAMES": ["Comp(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["nl_001"]
  }
}
```

**POST Response Body**

```json
{
  "SolidStrainGlobal": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Step", "Node", "Strain-XX", "Strain-YY", "Strain-ZZ", "Strain-XY", "Strain-YZ", "Strain-XZ", "Strain-P1", "Strain-P2", "Strain-P3", "Max-Shear"],
    "DATA": [
      ["1", "205", "Comp", "nl_001", "1", "-1.526607997151e-07", "-1.869003906363e-07", "4.390947924304e-06", "-2.101840625867e-08", "6.652619107252e-07", "1.999020761608e-06", "5.215377841926e-06", "-1.701366927411e-07", "-9.938544152325e-07", "3.104616128579e-06"]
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

# ── POST: 솔리드 변형률 (전역) 추출 ───────────────────────────────
#   소성 변형률: TABLE_TYPE="SOLID_GLOB_PLAST_STRAIN"
payload = {
    "Argument": {
        "TABLE_NAME": "SolidStrainGlobal",
        "TABLE_TYPE": "SOLID_GLOB_TOTAL_STRAIN",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [205]},
        "LOAD_CASE_NAMES": ["Comp(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["nl_001"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SolidStrainGlobal", {})
print(f"솔리드 변형률(전역) {len(table.get('DATA', []))}행")
```

---

## 26. 彈性連結<a id="elastic-link"></a>

> **功能：** 逐節點提取彈性連結（Elastic Link）單元的內力（軸力·剪力·扭矩·彎矩）。選填擇一般/最大值方式（by-max）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"ELASTICLINK"` | 彈性連結內力 |
| `"ELASTICLINKVBM"` | 彈性連結內力（按最大值，View by Max Value） |

> ⚠️ 2026-08-26 確認（article id `36017416195737`）：舊版文檔遺漏了 `ELASTICLINKVBM` 專用參數 `"ITEM_TO_DISPLAY"`（Array [String]，enum：`Axial`/`Shear-y`/`Shear-z`/`Torsion`/`Moment-y`/ `Moment-z`，預設值 All，Optional）— 該字段用于指定計算最大值的分量。

### Response HEAD

- `ELASTICLINK`: `["Index", "No.", "Load", "Node", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`
- `ELASTICLINKVBM`：在 `Node` 之後增加 `Component` 列，用于表示哪個分量產生了最大值 — `["Index", "No.", "Load", "Node", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

### Request / Response JSON

**POST Request Body — ELASTICLINK**

```json
{
  "Argument": {
    "TABLE_NAME": "ElasticLink",
    "TABLE_TYPE": "ELASTICLINK",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["No.", "Load", "Node", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "LOAD_CASE_NAMES": ["SWofGirders(ST)"]
  }
}
```

**POST Response Body — ELASTICLINK**

```json
{
  "ElasticLink": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "No.", "Load", "Node", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "1", "SWofGirders", "1", "-2.163226913452", "0.262795234546", "7.112188879013", "-0.000000245586", "1.306126533508", "0.030306393385"]
    ]
  }
}
```

**POST Request Body — ELASTICLINKVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "ElasticLinkViewByMaxValueItems",
    "TABLE_TYPE": "ELASTICLINKVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["STLENV_STR(CB:max)", "STLENV_STR(CB:min)"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]
  }
}
```

**POST Response Body — ELASTICLINKVBM(View by Max Value)**

```json
{
  "ElasticLinkViewByMaxValueItems": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "No.", "Load", "Node", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "1", "STLENV_STR(max)", "1", "Axial", "8.761203247070", "16.289886962891", "45.691238769531", "0.000035891681", "8.390747558594", "6.234448486328"],
      ["2", "1", "STLENV_STR(max)", "1", "Shear-y", "8.761203247070", "16.289886962891", "45.691238769531", "0.000035891681", "8.390747558594", "6.234448486328"]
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

# ── POST: 탄성 링크 부재력 추출 ────────────────────────────────────
#   최댓값 기준(by-max): TABLE_TYPE="ELASTICLINKVBM"
payload = {
    "Argument": {
        "TABLE_NAME": "ElasticLink",
        "TABLE_TYPE": "ELASTICLINK",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SWofGirders(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("ElasticLink", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Link {d['No.']}: Axial={d['Axial']}, Shear-z={d['Shear-z']}")
```

---

## 27. General Link（一般連接）<a id="general-link"></a>

> **功能：** 提取一般連接（General Link）單元的內力（軸力·剪力·扭矩·彎矩）或變形（Deform）。內力選填擇一般/最大值方式（by-max）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"GENERAL_LINK_FORCE"` | 一般連接內力 |
| `"GENERAL_LINK_FORCEVBM"` | 一般連接內力（按最大值，View by Max Value） |
| `"GENERAL_LINK_DEFORM"` | 一般連接變形（Deform） |

> ⚠️ 2026-08-26 確認（article id `36017500761369`）：舊版文檔遺漏了 `GENERAL_LINK_FORCEVBM` 專用參數 `"ITEM_TO_DISPLAY"`（Array [String]，enum：`Axial`/`Shear-y`/`Shear-z`/`Torsion`/`Moment-y`/ `Moment-z`，預設值 All，Optional）（與第 26 節 Elastic Link 模式相同）。此外，`GENERAL_LINK_DEFORM` 的回應結構（兩端位移/轉角）與內力完全不同，而舊版文檔僅標註了內力用的一個 Response HEAD，容易讓人誤以為 DEFORM 也是相同結構。

### Response HEAD

- `GENERAL_LINK_FORCE`: `["Index", "No.", "Load", "Node", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`
- `GENERAL_LINK_FORCEVBM`：在 `Node` 之後增加 `Component` 列 — `["Index", "No.", "Load", "Node", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`
- `GENERAL_LINK_DEFORM`：結構完全不同 — 連接兩端的位移（Dx/Dy/Dz）·轉角（Rx/Ry/Rz）按 `Node` 塊重複 — `["Index", "No.", "Load", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"]`

### Request / Response JSON

**POST Request Body — GENERAL_LINK_FORCE**

```json
{
  "Argument": {
    "TABLE_NAME": "GeneralLink",
    "TABLE_TYPE": "GENERAL_LINK_FORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["No.", "Load", "Node", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "LOAD_CASE_NAMES": ["SWofGirders(ST)"]
  }
}
```

**POST Response Body — GENERAL_LINK_FORCE**

```json
{
  "GeneralLink": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "No.", "Load", "Node", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "1", "SWofGirders", "3536", "-24.885666367763", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"]
    ]
  }
}
```

**POST Request Body — GENERAL_LINK_FORCEVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "GeneralLink-Force-ViewByMaxValueItems",
    "TABLE_TYPE": "GENERAL_LINK_FORCEVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "NODE_ELEMS": { "KEYS": [2] },
    "LOAD_CASE_NAMES": ["STLENV_STR(CB:max)", "STLENV_STR(CB:min)"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]
  }
}
```

**POST Request Body — GENERAL_LINK_DEFORM**

```json
{
  "Argument": {
    "TABLE_NAME": "GeneralLink-Deformation",
    "TABLE_TYPE": "GENERAL_LINK_DEFORM",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["No.", "Load", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["SWofGirders(ST)"]
  }
}
```

**POST Response Body — GENERAL_LINK_DEFORM**

```json
{
  "GeneralLink-Deformation": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "No.", "Load", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz", "Node", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"],
    "DATA": [
      ["1", "1", "SWofGirders", "3536", "-2.537631746597e-05", "1.256078938754e-04", "-1.455055139484e-01", "-4.829228297583e-07", "1.587459476372e-04", "-1.964780569004e-05", "1236", "-2.537631746597e-05", "1.256078938754e-04", "-1.455055139484e-01", "-4.829228297583e-07", "1.587459476372e-04", "-1.964780569004e-05"]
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

# ── POST: 일반 링크 부재력 추출 ────────────────────────────────────
#   최댓값 기준(by-max): TABLE_TYPE="GENERAL_LINK_FORCEVBM"
#   변형(Deform):        TABLE_TYPE="GENERAL_LINK_DEFORM"
payload = {
    "Argument": {
        "TABLE_NAME": "GeneralLink",
        "TABLE_TYPE": "GENERAL_LINK_FORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SWofGirders(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("GeneralLink", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Link {d['No.']}: Axial={d['Axial']}")
```

---

## 28. Vibration Mode Shape（振型）<a id="vibration-mode-shape"></a>

> **功能：** 逐節點、逐模態提取特徵值分析（Eigenvalue）的振動模態振型或參與向量（Participation Vector）模態振型（平動 UX·UY·UZ，轉動 RX·RY·RZ）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"EIGENVALUEMODE"` | 特徵值（Eigenvalue）振動模態振型 |
| `"PARTICIPATIONVECTORMODE"` | 參與向量（Participation Vector）模態振型 |

### 專用參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 8 | Mode Number · "Mode " + "#" | `"MODES"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 確認（article id `36017669319321`）：`MODES` 參數和回應中的 `SUB_TABLES` 陣列（模態分析彙總資訊）在舊版文檔中均被遺漏。

### Response HEAD

主 `HEAD`/`DATA`：`["Index", "Node", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"]`

此外，回應最上層增加了包含模態分析彙總資訊的 `SUB_TABLES` 陣列，其中包含以下 4 種子表（各 `HEAD`/`DATA` 按模態編號每模態 1 行）：

| 子表 Key | 內容 | HEAD |
|---|---|---|
| `EIGENVALUEANALYSIS` | 固有頻率·周期 | `["ModeNo", "Frequency(rad/sec)", "Frequency(cycle/sec)", "Period(sec)", "Tolerance"]` |
| `MODALPARTICIPATIONMASSESPRINTOUT(1)` | 模態參與質量（%，累計 %） | `["ModeNo", "TRAN-XMASS(%)", "TRAN-XSUM(%)", "TRAN-YMASS(%)", "TRAN-YSUM(%)", "TRAN-ZMASS(%)", "TRAN-ZSUM(%)", "ROTN-XMASS(%)", "ROTN-XSUM(%)", "ROTN-YMASS(%)", "ROTN-YSUM(%)", "ROTN-ZMASS(%)", "ROTN-ZSUM(%)"]` |
| `MODALPARTICIPATIONMASSESPRINTOUT(2)` | 模態參與質量（絕對值，累計值） | 與上相同的列名，去掉 `(%)` |
| `MODALPARTICIPATIONFACTORPRINTOUT(kN,m)` | 模態參與係數 | `["ModeNo", "TRAN-XValue", "TRAN-YValue", "TRAN-ZValue", "ROTN-XValue", "ROTN-YValue", "ROTN-ZValue"]` |
| `MODALDIRECTIONFACTORPRINTOUT` | 模態方向係數 | 與上相同 |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "EigenvalueMode",
    "TABLE_TYPE": "EIGENVALUEMODE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["Node", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "MODES": ["Mode1", "Mode2"]
  }
}
```

**POST Response Body**

```json
{
  "EigenvalueMode": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "1", "1", "3.837572718516e-02", "-2.976241858587e-07", "0.000000000000e+00", "2.380992695526e-07", "4.126895212051e-06", "-5.142371718861e-07"],
      ["2", "1", "2", "4.396886676826e-05", "7.802487500606e-04", "3.449011941636e-10", "-6.241987277788e-04", "-5.791213526283e-04", "1.761254899933e-03"]
    ],
    "SUB_TABLES": [
      {
        "EIGENVALUEANALYSIS": {
          "HEAD": ["ModeNo", "Frequency(rad/sec)", "Frequency(cycle/sec)", "Period(sec)", "Tolerance"],
          "DATA": [
            ["1.0000", "9.1608", "1.4580", "0.6859", "0.0000e+00"],
            ["2.0000", "9.8717", "1.5711", "0.6365", "0.0000e+00"]
          ]
        }
      },
      {
        "MODALPARTICIPATIONMASSESPRINTOUT(1)": {
          "HEAD": ["ModeNo", "TRAN-XMASS(%)", "TRAN-XSUM(%)", "TRAN-YMASS(%)", "TRAN-YSUM(%)", "TRAN-ZMASS(%)", "TRAN-ZSUM(%)", "ROTN-XMASS(%)", "ROTN-XSUM(%)", "ROTN-YMASS(%)", "ROTN-YSUM(%)", "ROTN-ZMASS(%)", "ROTN-ZSUM(%)"],
          "DATA": [
            ["1.0000", "91.64", "91.64", "0.00", "0.00", "0.00", "0.00", "0.00", "0.00", "0.01", "0.01", "0.00", "0.00"]
          ]
        }
      },
      {
        "MODALPARTICIPATIONMASSESPRINTOUT(2)": {
          "HEAD": ["ModeNo", "TRAN-XMASS", "TRAN-XSUM", "TRAN-YMASS", "TRAN-YSUM", "TRAN-ZMASS", "TRAN-ZSUM", "ROTN-XMASS", "ROTN-XSUM", "ROTN-YMASS", "ROTN-YSUM", "ROTN-ZMASS", "ROTN-ZSUM"],
          "DATA": [
            ["1.0000", "724.1700", "724.1700", "0.00", "0.00", "0.00", "0.00", "0.00", "0.00", "148.1200", "148.1200", "0.00", "0.00"]
          ]
        }
      },
      {
        "MODALPARTICIPATIONFACTORPRINTOUT(kN,m)": {
          "HEAD": ["ModeNo", "TRAN-XValue", "TRAN-YValue", "TRAN-ZValue", "ROTN-XValue", "ROTN-YValue", "ROTN-ZValue"],
          "DATA": [
            ["1.0000", "26.91", "-0.01", "0.06", "0.00", "0.18", "0.00"]
          ]
        }
      },
      {
        "MODALDIRECTIONFACTORPRINTOUT": {
          "HEAD": ["ModeNo", "TRAN-XValue", "TRAN-YValue", "TRAN-ZValue", "ROTN-XValue", "ROTN-YValue", "ROTN-ZValue"],
          "DATA": [
            ["1.0000", "99.98", "0.00", "0.00", "0.00", "0.01", "0.00"]
          ]
        }
      }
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

# ── POST: 진동 모드형상 추출 ───────────────────────────────────────
#   참여벡터: TABLE_TYPE="PARTICIPATIONVECTORMODE"
payload = {
    "Argument": {
        "TABLE_NAME": "VibrationMode",
        "TABLE_TYPE": "EIGENVALUEMODE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [1]}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("VibrationMode", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Node {d['Node']} Mode {d['Mode']}: UX={d['UX']}")
```

---

## 29. Buckling Mode Shape（挫屈振型）<a id="buckling-mode-shape"></a>

> **功能：** 逐節點、逐模態提取挫屈分析（Buckling）的模態振型（平動 UX·UY·UZ，轉動 RX·RY·RZ）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"BUCKLINGMODE"` | 挫屈（Buckling）模態振型 |

### 專用參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 8 | Mode Number · "Mode " + "#" | `"MODES"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 確認（article id `36017712087065`）：`MODES` 參數和回應中的 `SUB_TABLES`（`BUCKLINGANALYSIS` — 各模態的挫屈係數（Eigenvalue）·Tolerance）在舊版文檔中被遺漏（與第 28 節 Vibration Mode Shape 模式相同）。

### Response HEAD

主 `HEAD`/`DATA`：`["Index", "Node", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"]`

此外，回應最上層增加了 `SUB_TABLES` 陣列，其中包含 `BUCKLINGANALYSIS` 子表（`HEAD`：`["Mode", "Eigenvalue", "Tolerance"]`，按模態編號每模態 1 行）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "BucklingMode",
    "TABLE_TYPE": "BUCKLINGMODE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 12 },
    "COMPONENTS": ["Node", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "MODES": ["Mode1", "Mode2"]
  }
}
```

**POST Response Body**

```json
{
  "BucklingMode": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Mode", "UX", "UY", "UZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "1", "1", "-3.068406433733e-05", "1.071752325513e-10", "-2.756625224655e-08", "0.000000000000e+00", "2.040060468720e-08", "1.430189905494e-10"],
      ["2", "1", "2", "8.776101828229e-08", "0.000000000000e+00", "-1.232408164286e-08", "0.000000000000e+00", "4.962889338148e-08", "0.000000000000e+00"]
    ],
    "SUB_TABLES": [
      {
        "BUCKLINGANALYSIS": {
          "HEAD": ["Mode", "Eigenvalue", "Tolerance"],
          "DATA": [
            ["1", "2.909991059676e+03", "0.0000e+00"],
            ["2", "3.056712238985e+03", "0.0000e+00"]
          ]
        }
      }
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

# ── POST: 좌굴 모드형상 추출 ───────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BucklingMode",
        "TABLE_TYPE": "BUCKLINGMODE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [1]}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BucklingMode", {})
print(f"좌굴 모드형상 {len(table.get('DATA', []))}행")
```

---

## 30. Tendon Coordinates（鋼束座標）<a id="tendon-coordinates"></a>

> **功能：** 按鋼束、按區段（No）提取鋼束（Tendon）的線形座標（x·y·z）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_COORDINATES"` | 鋼束座標 |

### Response HEAD

`["Index", "TendonName", "No", "x", "y", "z"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonCoordinates",
    "TABLE_TYPE": "TNDN_COORDINATES",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["TendonName", "No", "x", "y", "z"]
  }
}
```

**POST Response Body**

```json
{
  "TendonCoordinates": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "TendonName", "No", "x", "y", "z"],
    "DATA": [
      ["1", "Bot-Key-A01", "0", "139.500000000000", "0.000000000000", "0.000000000000"]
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

# ── POST: 텐던 좌표 추출 ───────────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TendonCoordinates",
        "TABLE_TYPE": "TNDN_COORDINATES",
        "UNIT": {"FORCE": "kN", "DIST": "m"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonCoordinates", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['TendonName']} #{d['No']}: ({d['x']}, {d['y']}, {d['z']})")
```

---

## 31. Tendon Elongation（鋼束伸長量）<a id="tendon-elongation"></a>

> **功能：** 按施工階段（Stage）、步驟（Step）提取鋼束（Tendon）的伸長量（Elongation）。將鋼束自身伸長、單元伸長、合計按起始端（Begin）/終端（End）區分。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_ELONGATION"` | 鋼束伸長量 |

### Response HEAD

`["Index", "TendonName", "Stage", "Step", "TendonElongation/Begin", "TendonElongation/End", "ElementElongation/Begin", "ElementElongation/End", "Summation/Begin", "Summation/End"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonElongation",
    "TABLE_TYPE": "TNDN_ELONGATION",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["TendonName", "Stage", "Step", "TendonElongation/Begin", "TendonElongation/End", "ElementElongation/Begin", "ElementElongation/End", "Summation/Begin", "Summation/End"]
  }
}
```

**POST Response Body**

```json
{
  "TendonElongation": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "TendonName", "Stage", "Step", "TendonElongation/Begin", "TendonElongation/End", "ElementElongation/Begin", "ElementElongation/End", "Summation/Begin", "Summation/End"],
    "DATA": [
      ["1", "Bot-Key-A01", "CS16", "001(first)", "0.127805425338", "0.000000000000", "0.000217812956", "0.000000000000", "0.128023238294", "0.000000000000"]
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

# ── POST: 텐던 신장량 추출 ─────────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TendonElongation",
        "TABLE_TYPE": "TNDN_ELONGATION",
        "UNIT": {"FORCE": "kN", "DIST": "m"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonElongation", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['TendonName']} ({d['Stage']}): 합계={d['Summation/Begin']}")
```

---

## 32. Tendon Arrangement（鋼束佈置）<a id="tendon-arrangement"></a>

> **功能：** 按單元、位置（Part）、鋼束編號提取鋼束（Tendon）在單元內的佈置資訊（斷面位置 Yp·Zp、平均方向 sin/cos、平均應力·平均力）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_ARRANGEMENT"` | 鋼束佈置 |

### ADDITIONAL — 鋼束組·施工階段指定（2026-08-26 官方已更新）

該表**不使用**通用事項中的 `NODE_ELEMS`，而是通過下方 `ADDITIONAL` 物件指定鋼束組和施工階段（兩者均為 Required）。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 7 | Additional Input | `"ADDITIONAL"` | Object | — | **Required** |
| 7-1 | └ 鋼束組·施工階段設置 | `ADDITIONAL.SET_TENDON_PARAMS` | Object | — | **Required** |
| 7-1-1 | 　└ 鋼束組名稱 | `SET_TENDON_PARAMS.TENDON_GROUP` | String | — | **Required** |
| 7-1-2 | 　└ 施工階段名稱 | `SET_TENDON_PARAMS.STAGE` | String | — | **Required** |

> ⚠️ 2026-08-26 確認（article id `36018062664857`）：舊版文檔將該表也誤記為使用通用 `NODE_ELEMS`（單元指定），但官方 Schema 中根本沒有 `NODE_ELEMS`，而是通過 `ADDITIONAL.SET_TENDON_PARAMS`（鋼束組名 + 施工階段名，兩者均為 Required）指定物件 — 使用舊範例無法選取實際資料。

### Response HEAD

`["Index", "Elem", "Part", "TendonNumber", "Yp", "Zp", "AverageSinθ", "AverageCosθ", "AverageStress", "AverageForce"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonArrangement(TendonGroup)",
    "TABLE_TYPE": "TNDN_ARRANGEMENT",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Part", "TendonNumber", "Yp", "Zp", "AverageSinθ", "AverageCosθ", "AverageStress", "AverageForce"],
    "ADDITIONAL": {
      "SET_TENDON_PARAMS": {
        "TENDON_GROUP": "Top-P2-A",
        "STAGE": "CS2"
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "TendonArrangement(TendonGroup)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Part", "TendonNumber", "Yp", "Zp", "AverageSinθ", "AverageCosθ", "AverageStress", "AverageForce"],
    "DATA": [
      ["1", "50", "I", "0", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"],
      ["2", "50", "J", "0", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"]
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

# ── POST: 텐던 배치 추출 (텐던그룹 + 시공단계 지정) ────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TendonArrangement(TendonGroup)",
        "TABLE_TYPE": "TNDN_ARRANGEMENT",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "ADDITIONAL": {
            "SET_TENDON_PARAMS": {"TENDON_GROUP": "Top-P2-A", "STAGE": "CS2"}
        }
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonArrangement(TendonGroup)", {})
print(f"텐던 배치 {len(table.get('DATA', []))}행")
```

---

## 33. Tendon Loss（鋼束損失）<a id="tendon-loss"></a>

> **功能：** 按單元、位置（Part）提取鋼束（Tendon）的損失（Loss）。包括瞬時損失後應力、彈性變形損失、潛變/乾縮損失、鬆弛損失、全部損失後/瞬時損失後應力比、有效根數。選填擇內力（Force）/應力（Stress）方式。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_LOSS_FORCE"` | 鋼束損失（按內力 Force） |
| `"TNDN_LOSS_STRESS"` | 鋼束損失（按應力 Stress） |

### ADDITIONAL — 鋼束組·施工階段指定（2026-08-26 官方已更新）

該表**不支援**通用事項中的 `NODE_ELEMS`/`LOAD_CASE_NAMES`/`OPT_CS`/`STAGE_STEP`，而是與第 32 節（Tendon Arrangement）相同，通過 `ADDITIONAL.SET_TENDON_PARAMS`（鋼束組名 + 施工階段名，兩者均為 Required）指定物件。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 7 | Additional Input | `"ADDITIONAL"` | Object | — | **Required** |
| 7-1 | └ 鋼束組·施工階段設置 | `ADDITIONAL.SET_TENDON_PARAMS` | Object | — | **Required** |
| 7-1-1 | 　└ 鋼束組名稱 | `SET_TENDON_PARAMS.TENDON_GROUP` | String | — | **Required** |
| 7-1-2 | 　└ 施工階段名稱 | `SET_TENDON_PARAMS.STAGE` | String | — | **Required** |

> ⚠️ 2026-08-26 確認（article id `36018150905881`）：舊版文檔使用 `NODE_ELEMS` 指定物件，但這是官方 Schema 中不存在的字段，實際上需要 `ADDITIONAL.SET_TENDON_PARAMS`。

### Response HEAD

- `TNDN_LOSS_STRESS`: `["Index", "Elem", "Part", "Stress(AfterImmediateLoss):A", "ElasticDeform.Loss:B", "Ratio/A", "Creep/ShrinkageLoss", "RelaxationLoss", "Stress(AfterAllLoss)/Stress(AfterImmediateLoss)", "EffectiveNum."]`
- `TNDN_LOSS_FORCE`：使用 `Force(...)` 列名代替 `Stress(...)` — `["Index", "Elem", "Part", "Force(AfterImmediateLoss):A", "ElasticDeform.Loss:B", "Ratio/A", "Creep/ShrinkageLoss", "RelaxationLoss", "Force(AfterAllLoss)/Force(AfterImmediateLoss)", "EffectiveNum."]`

### Request / Response JSON

**POST Request Body — TNDN_LOSS_STRESS**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonLoss(Stress)",
    "TABLE_TYPE": "TNDN_LOSS_STRESS",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Part", "Stress(AfterImmediateLoss):A", "ElasticDeform.Loss:B", "Ratio/A", "Creep/ShrinkageLoss", "RelaxationLoss", "Stress(AfterAllLoss)/Stress(AfterImmediateLoss)", "EffectiveNum."],
    "ADDITIONAL": {
      "SET_TENDON_PARAMS": { "TENDON_GROUP": "Bot-Key-B", "STAGE": "CS16" }
    }
  }
}
```

**POST Response Body — TNDN_LOSS_STRESS**

```json
{
  "TendonLoss(Stress)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Part", "Stress(AfterImmediateLoss):A", "ElasticDeform.Loss:B", "Ratio/A", "Creep/ShrinkageLoss", "RelaxationLoss", "Stress(AfterAllLoss)/Stress(AfterImmediateLoss)", "EffectiveNum."],
    "DATA": [
      ["1", "33", "I", "1029.576204812610", "1.193871724644", "1.001159575871", "-68.776503747849", "-44.450510039386", "0.891185187130", "2.000000000000"],
      ["2", "33", "J", "1135.213914944730", "0.738061054845", "1.000650151522", "-64.974951541191", "-49.011270158760", "0.900240686663", "2.000000000000"]
    ]
  }
}
```

**POST Request Body — TNDN_LOSS_FORCE**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonLoss(Force)",
    "TABLE_TYPE": "TNDN_LOSS_FORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Part", "Force(AfterImmediateLoss):A", "ElasticDeform.Loss:B", "Ratio/A", "Creep/ShrinkageLoss", "RelaxationLoss", "Force(AfterAllLoss)/Force(AfterImmediateLoss)", "EffectiveNum."],
    "ADDITIONAL": {
      "SET_TENDON_PARAMS": { "TENDON_GROUP": "Bot-Key-B", "STAGE": "CS16" }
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

# ── POST: 텐던 손실 추출 (응력 기준) ───────────────────────────────
#   부재력 기준: TABLE_TYPE="TNDN_LOSS_FORCE"
payload = {
    "Argument": {
        "TABLE_NAME": "TendonLoss(Stress)",
        "TABLE_TYPE": "TNDN_LOSS_STRESS",
        "UNIT": {"FORCE": "N", "DIST": "mm"},
        "ADDITIONAL": {
            "SET_TENDON_PARAMS": {"TENDON_GROUP": "Bot-Key-B", "STAGE": "CS16"}
        }
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonLoss(Stress)", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} ({d['Part']}): 릴랙세이션손실={d['RelaxationLoss']}")
```

---

## 34. Tendon Weight（鋼束用量）<a id="tendon-weight"></a>

> **功能：** 按組/按線形/按特性提取鋼束（Tendon）的用量（Weight）。包括鋼束根數、斷面積、長度、單位長度重量、重量、總重量。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_WEIGHT_PROFILE"` | 鋼束用量（按線形 Profile） |
| `"TNDN_WEIGHT_PROPERTY"` | 鋼束用量（按特性 Property） |
| `"TNDN_WEIGHT_GROUP"` | 鋼束用量（按組 Group） |

> ⚠️ 2026-08-26 確認（article id `36018235852569`）：舊版文檔將 `TABLE_TYPE` 標為 `"TNDN_WEIGHT_GROUP"`，但範例本身實際上直接使用了 `"TNDN_WEIGHT_PROFILE"`（按線形）的回應資料（`TendonName`/`TendonNum` 列，`"Bot-Key-A01"` 等）— Group 回應的列構成完全不同。3 種類型的回應結構各不相同，因此在下方分别予以更正·補充。

### Response HEAD

- `TNDN_WEIGHT_PROFILE`: `["Index", "TendonName", "TendonNum", "Area", "Length", "Weight/Length", "Weight", "TotalWeight"]`
- `TNDN_WEIGHT_PROPERTY`: `["Index", "TendonProperty", "Area", "TotalLength", "Weight/Length", "TotalWeight"]`
- `TNDN_WEIGHT_GROUP`: `["Index", "TendonGroup", "TotalLength", "TotalWeight"]`

### Request / Response JSON

**POST Request Body — TNDN_WEIGHT_PROFILE**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonProfile",
    "TABLE_TYPE": "TNDN_WEIGHT_PROFILE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["TendonName", "TendonNum", "Area", "Length", "Weight/Length", "Weight", "TotalWeight"]
  }
}
```

**POST Response Body — TNDN_WEIGHT_PROFILE**

```json
{
  "TendonProfile": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "TendonName", "TendonNum", "Area", "Length", "Weight/Length", "Weight", "TotalWeight"],
    "DATA": [
      ["1", "Bot-Key-A01", "1.000000000000", "0.002635300000", "21.048299083539", "0.202871198248", "4.270093656165", "4.270093656165"],
      ["2", "Bot-Key-A02", "1.000000000000", "0.002635300000", "21.035730337216", "0.202871198248", "4.267543819538", "4.267543819538"]
    ]
  }
}
```

**POST Request Body — TNDN_WEIGHT_PROPERTY**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonProperty",
    "TABLE_TYPE": "TNDN_WEIGHT_PROPERTY",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["TendonProperty", "Area", "TotalLength", "Weight/Length", "TotalWeight"]
  }
}
```

**POST Response Body — TNDN_WEIGHT_PROPERTY**

```json
{
  "TendonProperty": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "TendonProperty", "Area", "TotalLength", "Weight/Length", "TotalWeight"],
    "DATA": [
      ["1", "Bot", "0.002635300000", "2073.687453151790", "0.202871198248", "420.691458413265"],
      ["2", "Top", "0.002635300000", "5553.015935350260", "0.202871198248", "1126.546996696130"],
      ["3", "SUM", "-", "7626.703388502000", "-", "1547.238455109000"]
    ]
  }
}
```

**POST Request Body — TNDN_WEIGHT_GROUP**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonGroup",
    "TABLE_TYPE": "TNDN_WEIGHT_GROUP",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["TendonGroup", "TotalLength", "TotalWeight"]
  }
}
```

**POST Response Body — TNDN_WEIGHT_GROUP**

```json
{
  "TendonGroup": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "TendonGroup", "TotalLength", "TotalWeight"],
    "DATA": [
      ["1", "Bot-Key-A", "446.379820137516", "90.557608985136"]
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

# ── POST: 텐던 물량 추출 (형상별) ──────────────────────────────────
#   특성별: TABLE_TYPE="TNDN_WEIGHT_PROPERTY"
#   그룹별: TABLE_TYPE="TNDN_WEIGHT_GROUP"
payload = {
    "Argument": {
        "TABLE_NAME": "TendonProfile",
        "TABLE_TYPE": "TNDN_WEIGHT_PROFILE",
        "UNIT": {"FORCE": "kN", "DIST": "m"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonProfile", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['TendonName']}: 총중량={d['TotalWeight']}")
```

---

## 35. Tendon Stress Limit Check（鋼束應力限值檢核）<a id="tendon-stress-limit-check"></a>

> **功能：** 提取鋼束（Tendon）的應力限值檢核結果。將鋼束應力（f_p1·f_p2·f_pe）與錨固區/遠離錨固區/使用狀態應力限值進行比較。可通過 `ADDITIONAL.REDUCTION_FACTOR` 直接指定乘以各應力限值的折減係數。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_STRS_LIMIT_CHECK"` | 鋼束應力限值檢核 |

### Response HEAD

`["Index", "Tendon", "Tendon Stress/f_p1", "Tendon Stress/f_p2", "Tendon Stress/f_pe", "Tendon Stress Limit/Immediately after anchor set/At anch.", "Tendon Stress Limit/Immediately after anchor set/Away from anch.", "Tendon Stress Limit/At service"]`

### `ADDITIONAL.REDUCTION_FACTOR` (Optional)

乘以錨固後（anchor set）/ 使用狀態（service）應力限值的折減係數。省略時使用預設值。

| Key | 說明 | 值類型 | 預設值 |
|-----|------|-----------|---------|
| `"AT_ANCH"` | 錨固區（anchorage）應力限值折減係數（僅限 post-tensioning） | Number | 0.7 |
| `"AWAY_FROM_ANCH"` | 遠離錨固區（away from anchorages）應力限值折減係數（僅限 post-tensioning） | Number | 0.74 |
| `"AT_SERVICE"` | 使用狀態（service）應力限值折減係數 | Number | 0.8 |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonStressLimitCheck",
    "TABLE_TYPE": "TNDN_STRS_LIMIT_CHECK",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Tendon", "TendonStress/f_p1", "TendonStress/f_p2", "TendonStress/f_pe", "TendonStressLimit/Atanch.", "TendonStressLimit/Awayfromanch.", "TendonStressLimit/Atservice"],
    "ADDITIONAL": {
      "REDUCTION_FACTOR": { "AT_ANCH": 1, "AWAY_FROM_ANCH": 1, "AT_SERVICE": 1 }
    }
  }
}
```

**POST Response Body**

```json
{
  "TendonStressLimitCheck": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Tendon", "Tendon Stress/f_p1", "Tendon Stress/f_p2", "Tendon Stress/f_pe", "Tendon Stress Limit/Immediately after anchor set/At anch.", "Tendon Stress Limit/Immediately after anchor set/Away from anch.", "Tendon Stress Limit/At service"],
    "DATA": [
      ["1", "A1L", "1094382.612985240063", "1209052.195195989916", "1037017.037908399943", "1900000.000000000000", "1900000.000000000000", "1600000.000000000000"]
    ]
  }
}
```

> ⚠️ 回應根 Key 已由 `TendonStressLimit` 變更為 **`TendonStressLimitCheck`**（反映 2026-07 官方手冊更新）。

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 텐던 응력 한계 검토 추출 ─────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TendonStressLimitCheck",
        "TABLE_TYPE": "TNDN_STRS_LIMIT_CHECK",
        "UNIT": {"FORCE": "kN", "DIST": "m"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonStressLimitCheck", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  {d['Tendon']}: f_pe={d['Tendon Stress/f_pe']} / 한계(service)={d['Tendon Stress Limit/At service']}")
```

---

## 36. Tendon Approximate Loss（鋼束近似損失）<a id="tendon-approximate-loss"></a>

> **功能：** 按單元、位置（Part）提取鋼束（Tendon）的近似損失（Approximate Loss）。包括瞬時損失、潛變/乾縮/鬆弛損失、全部損失，以及瞬時/全部損失後的應力和應力比。選填擇內力（Force）/應力（Stress）方式。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TNDN_APPROX_LOSS_FORCE"` | 鋼束近似損失（按內力 Force） |
| `"TNDN_APPROX_LOSS_STRESS"` | 鋼束近似損失（按應力 Stress） |

> ⚠️ 2026-08-26 確認（article id `36018411935129`）：該表**不支援**通用事項中的 `NODE_ELEMS`（官方 Schema 為 `additionalProperties: false`，且沒有 `NODE_ELEMS`）— 舊版文檔中被錯誤包含。
>
> ✅ **已反映 2026-11-13 官方修訂。** 限定物件的方式由 `NODE_ELEMS` 改為該表專用的兩個參數（均為 `Array [String]`，Optional，省略時為全部）：
>
> | No. | 說明 | Key | Value 類型 | 預設值 | 必填 |
> | --- | --- | --- | --- | --- | --- |
> | 1 | 鋼束名稱 | `"TENDON_NAME"` | Array [String] | All | Optional |
> | 2 | 定義了鋼束預力的靜力載重狀況名稱 | `"LCNAME"` | Array [String] | All | Optional |
>
> 據此，回應中增加了 `LoadCase` 列（`TNDN_APPROX_LOSS_FORCE` 還增加了 `Tendon` 列），`COMPONENTS` enum 中加入了 `Tendon`·`LoadCase`，最後一個比值列的名稱展開標註為 `Stress(AllLoss)/Stress(ImmediateLoss)`·`Force(AllLoss)/Force(ImmediateLoss)`（舊文檔中的 `.../Stress`·`.../Force` 簡寫為原文修訂前的標註）。

### Response HEAD

- `TNDN_APPROX_LOSS_STRESS`: `["Index", "LoadCase", "Elem", "Part", "ImmediateLoss", "CreepLoss", "ShrinkageLoss", "RelaxationLoss", "AllLoss", "Stress(ImmediateLoss)", "Stress(AllLoss)", "Stress(AllLoss)/Stress(ImmediateLoss)"]`
- `TNDN_APPROX_LOSS_FORCE`：使用 `Force(...)` 列名代替 `Stress(...)`，並增加 `Tendon` 列 — `["Index", "Tendon", "LoadCase", "Elem", "Part", "ImmediateLoss", "CreepLoss", "ShrinkageLoss", "RelaxationLoss", "AllLoss", "Force(ImmediateLoss)", "Force(AllLoss)", "Force(AllLoss)/Force(ImmediateLoss)"]`

### Request / Response JSON

**POST Request Body — TNDN_APPROX_LOSS_STRESS**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonApproximateLoss(Stress)",
    "TABLE_TYPE": "TNDN_APPROX_LOSS_STRESS",
    "TENDON_NAME": ["tendon_strand"],
    "LCNAME": ["PS"],
    "UNIT": { "FORCE": "kips", "DIST": "in" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["LoadCase", "Elem", "Part", "ImmediateLoss", "CreepLoss", "ShrinkageLoss", "RelaxationLoss", "AllLoss", "Stress(ImmediateLoss)", "Stress(AllLoss)", "Stress(AllLoss)/Stress(ImmediateLoss)"]
  }
}
```

**POST Response Body — TNDN_APPROX_LOSS_STRESS**

```json
{
  "TendonApproximateLoss(Stress)": {
    "FORCE": "kips",
    "DIST": "in",
    "HEAD": ["Index", "LoadCase", "Elem", "Part", "ImmediateLoss", "CreepLoss", "ShrinkageLoss", "RelaxationLoss", "AllLoss", "Stress(ImmediateLoss)", "Stress(AllLoss)", "Stress(AllLoss)/Stress(ImmediateLoss)"],
    "DATA": [
      ["1", "PS", "1", "I", "-6.424509690435", "-8.904593184079", "-9.582009033589", "-2.465640773855", "-27.376752681958", "196.075490309565", "175.123247318042", "0.893141957934"]
    ]
  }
}
```

**POST Request Body — TNDN_APPROX_LOSS_FORCE**

```json
{
  "Argument": {
    "TABLE_NAME": "TendonApproximateLoss(Force)",
    "TABLE_TYPE": "TNDN_APPROX_LOSS_FORCE",
    "TENDON_NAME": ["tendon_strand"],
    "LCNAME": ["PS"],
    "UNIT": { "FORCE": "kips", "DIST": "in" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Tendon", "LoadCase", "Elem", "Part", "ImmediateLoss", "CreepLoss", "ShrinkageLoss", "RelaxationLoss", "AllLoss", "Force(ImmediateLoss)", "Force(AllLoss)", "Force(AllLoss)/Force(ImmediateLoss)"]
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

# ── POST: 텐던 근사 손실 추출 (응력 기준) ──────────────────────────
#   부재력 기준: TABLE_TYPE="TNDN_APPROX_LOSS_FORCE"
payload = {
    "Argument": {
        "TABLE_NAME": "TendonApproximateLoss(Stress)",
        "TABLE_TYPE": "TNDN_APPROX_LOSS_STRESS",
        "TENDON_NAME": ["tendon_strand"],
        "LCNAME": ["PS"],
        "UNIT": {"FORCE": "kips", "DIST": "in"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TendonApproximateLoss(Stress)", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} ({d['Part']}): 전체손실={d['AllLoss']}")
```

---

## 37. Composite Section for C.S. (Force and Stress)（施工階段組合斷面（內力與應力））<a id="composite-section-for-c-s-force-and-stress"></a>

> **功能：** 按斷面部分（SectionPart）、構件位置（Part）提取施工階段組合斷面（Composite Section for Construction Stage）的內力/應力。包括軸力·彎矩-y·彎矩-z，選填擇內力/應力方式。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"COMPSECTBEAMFORCE"` | 施工階段組合斷面內力（Beam Force） |
| `"COMPSECTBEAMSTRESS"` | 施工階段組合斷面應力（Beam Stress） |

> ⚠️ 2026-08-26 確認（article id `36018521410457`）：該表支持指定構件位置的參數 `"PARTS"`（Array [String]，值：`"PartI"`/`"Part1/4"`/`"Part2/4"`/`"Part3/4"`/`"PartJ"`，預設值 All，Optional — 與第 402 章第 8~12 節的 PARTS 模式相同）。舊版文檔中遺漏了該項。

### Response HEAD

`["Index", "Elem", "Load", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "CompSectForce",
    "TABLE_TYPE": "COMPSECTBEAMFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DL(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS1:001(first)"],
    "PARTS": ["PartI", "PartJ"]
  }
}
```

**POST Response Body**

```json
{
  "CompSectForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "1", "DL", "1", "I", "-0.000471429623", "-0.000083949590", "-0.077218286415"]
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

# ── POST: 시공단계 합성단면 부재력 추출 ────────────────────────────
#   응력 기준: TABLE_TYPE="COMPSECTBEAMSTRESS"
payload = {
    "Argument": {
        "TABLE_NAME": "CompSectForce",
        "TABLE_TYPE": "COMPSECTBEAMFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DL(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["CS1:001(first)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CompSectForce", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} 단면{d['SectionPart']}: Moment-z={d['Moment-z']}")
```

---

## 38. Composite Section for C.S. (Self-Constraint Force and Stress)（施工階段組合斷面（自約束內力與應力））<a id="composite-section-for-c-s-self-constraint-force-and-stress"></a>

> **功能：** 按斷面部分（SectionPart）、構件位置（Part）提取施工階段組合斷面的自約束（Self-Constraint）內力/應力。包括溫度梯度（TG）等自平衡載重下的軸力·彎矩-y·彎矩-z，選填擇內力/應力方式。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"SELF_CONST_BEAM_FORCE"` | 組合斷面自約束內力（Self-Constraint Beam Force） |
| `"SELF_CONST_BEAM_STRESS"` | 組合斷面自約束應力（Self-Constraint Beam Stress） |

> ⚠️ 2026-08-26 確認（article id `36018582743705`）：該表支持指定構件位置的參數 `"PARTS"`（Array [String]，值：`"PartI"`/`"Part1/4"`/`"Part2/4"`/`"Part3/4"`/`"PartJ"`，預設值 All，Optional）（與第 37 節相同）。舊版文檔中遺漏了該項。

### Response HEAD

- General/Post CS：`["Index", "Elem", "Load", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"]`
- 施工階段（Construction Stage，`COMPONENTS` 中包含 `Stage`/`Step` 時）：在 `Load` 之後增加 `Stage`/`Step` — `["Index", "Elem", "Load", "Stage", "Step", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"]`

> ⚠️ 2026-08-26 確認：查詢施工階段時會增加 `Stage`/`Step` 列，這一點在舊版文檔中被遺漏（第 37 節的官方範例不包含這些列，因此第 37 節本身未作更正 — 判斷為原文文章之間的標註差異）。

### Request / Response JSON

**POST Request Body — General/Post CS**

```json
{
  "Argument": {
    "TABLE_NAME": "SelfConstForce",
    "TABLE_TYPE": "SELF_CONST_BEAM_FORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["TG(+)(CS)"],
    "PARTS": ["PartI", "PartJ"]
  }
}
```

**POST Response Body — General/Post CS**

```json
{
  "SelfConstForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "1", "TG(+)", "1", "I", "326.337945299092", "-691.230653270694", "0.000000000000"]
    ]
  }
}
```

**POST Request Body — 施工階段(Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "Self-ConstraintBeamForce",
    "TABLE_TYPE": "SELF_CONST_BEAM_FORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Stage", "Step", "SectionPart", "Part", "Axial", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "PARTS": ["PartI", "PartJ"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS4:001(first)", "CS4:002(last)"]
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

# ── POST: 시공단계 합성단면 자기구속 부재력 추출 ───────────────────
#   응력 기준: TABLE_TYPE="SELF_CONST_BEAM_STRESS"
payload = {
    "Argument": {
        "TABLE_NAME": "SelfConstForce",
        "TABLE_TYPE": "SELF_CONST_BEAM_FORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["TG(+)(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["CS1:001(first)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("SelfConstForce", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} 단면{d['SectionPart']}: Axial={d['Axial']}, Moment-y={d['Moment-y']}")
```

---

## 39. Wall Force（牆內力）<a id="wall-force"></a>

> **功能：** 按樓層（Story）、標高（top/bot）提取牆（Wall）單元的內力/彎矩。與一般 Plate Force 不同，可通過 `STORY_NAMES` 指定樓層，回應中同時提供上/下端（Part：`top`/`bot`）的值。
>
> ℹ️ **2026-07-22 新增反映：** 這是此次在官方手冊中確認的項目，舊版文檔中遺漏了該項。

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"WALL_FORCE_MOMENT"` | 牆內力/彎矩（按樓層·上下端） |

### Response HEAD

`["Index", "Story", "Level", "Wall", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

> HEAD 中 `Part`·`Axial`·... 列重複兩次，分别表示上端（`top`）和下端（`bot`）的值。

### 專用參數

除通用參數（`TABLE_NAME`/`TABLE_TYPE`/`EXPORT_PATH`/`UNIT`/`STYLES`/`COMPONENTS`/`NODE_ELEMS`/`LOAD_CASE_NAMES`）外，還額外支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 樓層名稱 | `"STORY_NAMES"` | Array [String] | All | Optional |

> ℹ️ **2026-07-30 官方確認：** 舊版文檔附帶推測性說明，收錄了僅出現在 JSON Schema 中的 `SECT_POSITION`·`PARTS`，但在該 Table Type（`WALL_FORCE_MOMENT`）的官方文章中已移除了這兩項。據此，上表中也已將其移除。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "WALL_FORCE_MOMENT",
    "TABLE_TYPE": "WALL_FORCE_MOMENT",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 3 },
    "NODE_ELEMS": { "KEYS": [1, 2, 3] },
    "LOAD_CASE_NAMES": ["gLCB6(CB)"],
    "STORY_NAMES": ["1F"],
    "COMPONENTS": ["Story", "Level", "Wall", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]
  }
}
```

**POST Response Body**

```json
{
  "WALL_FORCE_MOMENT": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Story", "Level", "Wall", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "1F", "0.000", "1", "gLCB6", "top", "-8546.789", "0.000", "-57.818", "0.000", "114.403", "0.000", "bot", "-8750.140", "0.000", "-57.818", "0.000", "-174.688", "0.000"]
    ]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 벽체 부재력(층별) 추출 ───────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "WALL_FORCE_MOMENT",
        "TABLE_TYPE": "WALL_FORCE_MOMENT",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [1, 2, 3]},
        "LOAD_CASE_NAMES": ["gLCB6(CB)"],
        "STORY_NAMES": ["1F"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("WALL_FORCE_MOMENT", {})

# 주의: 이 테이블은 HEAD에 Part·Axial·… 열이 top/bot 두 번 반복되므로
# 다른 절처럼 dict(zip(head, row))로 감싸면 bot 값이 top 값을 덮어씁니다.
# 위치 인덱스로 상·하단을 분리해서 읽습니다.
for row in table.get("DATA", []):
    story, wall, load = row[1], row[3], row[4]
    top = row[5:12]    # Part, Axial, Shear-y, Shear-z, Torsion, Moment-y, Moment-z
    bot = row[12:19]   # 동일 순서의 하단 값
    print(f"  Wall {wall} ({story}, {load}): Axial top={top[1]} / bot={bot[1]}")
```

---

## 第 40~49 節通用參數<a id="common-parameters-40-49"></a>

第 40~49 節不使用上述第 1~39 節的通用參數表，而是共用下列 6 個項目，其餘請查看各節的專用參數。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 表格名稱 · 回應表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 | `"TABLE_TYPE"` | String | - | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | - | Optional |
| 4 | 回應單位設置 | `"UNIT"` | Object | System | Optional |
| (1) | └ 力 | `"FORCE"` | String | - | Optional |
| (2) | └ 長度 | `"DIST"` | String | - | Optional |
| (3) | └ 熱量 | `"HEAT"` | String | - | Optional |
| (4) | └ 溫度 | `"TEMP"` | String | - | Optional |
| 5 | 回應數字格式 | `"STYLES"` | Object | System | Optional |
| (1) | └ 數字格式 · "Default" · "Fixed" · "Scientific" · "General" | `"FORMAT"` | String | - | Optional |
| (2) | └ 小數位數 · 0 to 15 | `"PLACE"` | Integer | - | Optional |
| 6 | 結果表格成分 | `"COMPONENTS"` | Array[String] | All | Optional |

---

## 40. Resultant Forces（合力）<a id="resultant-forces"></a>

> **功能：** 以一般/最終施工階段、施工階段、最大值項目查看方式提取虛擬梁（Virtual Beam）的合力（Resultant Force）。
>
> **Source**: [Resultant Forces - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36017614482201) (2026-11-26 已文檔化)
>
> ⚠️ `PARTS` 的取值在 Specifications 表中寫為 `"Part I"` 這樣帶空格的形式，而請求範例為 `"PartI"`/`"PartJ"`。與第 402 章相同，采用範例寫法。

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"RESULTANT_FORCES"` | 力 |
| `"RESULTANT_FORCESVBM"` | Force - View by Max Value Items |

### Response HEAD

**Resultant Forces - General/Post CS**: `["Index", "VirtualBeam", "Load", "Part", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"]`

**Resultant Forces - Construction Stage**: `["Index", "VirtualBeam", "Load", "Stage", "Step", "Part", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"]`

**Resultant Forces - View By Max Value Items**: `["Index", "VirtualBeam", "Load", "Part", "Component", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"]`

### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 載重名稱與類型 · 靜力載重狀況 / NAME + "(ST)" · 載重組合 / NAME + "(CB)" / NAME + "(CB:all)" / NAME + "(CB:max)" / NAME + "(CB:min)" · 施工階段 / NAME + "(CS)" · 反應譜 / NAME + "(RS)" · 移動載重 / NAME + "(MV:all)" / NAME + "(MV:max)" / NAME + "(MV:min)" · 沉陷載重 / NAME + "(SM:all)" / NAME + "(SM:max)" / NAME + "(SM:min)" | `"LOAD_CASE_NAMES"` | Array[String] | All | Optional |
| 9 | 單元部分編號 · "Part I" · "Part J" | `"PARTS"` | Array[String] | ALL | Optional |
| 10 | 啟用 - 施工階段步驟 | `"OPT_CS"` | Boolean | false | Optional |
| 11 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array[String] | All | Optional |
| 12 | [View By Max Value Items] 選擇分量 · 合力 / "Axial" / "Shear-y" / "Shear-z" / "Torsion" / "Moment-y" / "Moment-z" | `"ITEM_TO_DISPLAY"` | Array[String] | All | Optional |

### Request / Response JSON

**POST Request Body — Resultant Forces - General/Post CS**

```json
{
  "Argument": {
    "TABLE_NAME": "ResultantForces",
    "TABLE_TYPE": "RESULTANT_FORCES",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["VirtualBeam", "Load", "Part", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"],
    "NODE_ELEMS": {"KEYS": [1]},
    "LOAD_CASE_NAMES": ["SWofGirders(ST)"],
    "PARTS": ["PartI", "PartJ"]
  }
}
```

**POST Request Body — Resultant Forces - Construction Stage**

```json
{
  "Argument": {
    "TABLE_NAME": "ResultantForces",
    "TABLE_TYPE": "RESULTANT_FORCES",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["VirtualBeam", "Load", "Stage", "Step", "Part", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"],
    "NODE_ELEMS": {"KEYS": [1]},
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "PARTS": ["PartI", "PartJ"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS1:001(first)", "CS1:002(last)"]
  }
}
```

**POST Request Body — Resultant Forces - View By Max Value Items**

```json
{
  "Argument": {
    "TABLE_NAME": "ResultantForcesViewByMaxValueItems",
    "TABLE_TYPE": "RESULTANT_FORCESVBM",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["VirtualBeam", "Load", "Part", "Component", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"],
    "NODE_ELEMS": {"KEYS": [1]},
    "LOAD_CASE_NAMES": ["STLENV_STR(CB:max)", "STLENV_STR(CB:min)"],
    "PARTS": ["PartI", "PartJ"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]
  }
}
```

**POST Response Body — Resultant Forces - General/Post CS**

```json
{
  "ResultantForces": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "VirtualBeam", "Load", "Part", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"],
    "DATA": [
      ["1", "1", "SWofGirders", "I", "0.238908000000", "-2.412530000000", "-24.814800000000", "3.963010000000", "-0.080275500000", "-0.297629000000"],
      ["2", "1", "SWofGirders", "J", "-0.977785000000", "3.309780000000", "21.382900000000", "-3.866080000000", "-27.834000000000", "-1.721530000000"]
    ]
  }
}
```

**POST Response Body — Resultant Forces - Construction Stage**

```json
{
  "ResultantForces": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "VirtualBeam", "Load", "Stage", "Step", "Part", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"],
    "DATA": [
      ["1", "1", "Summation", "CS1", "001(first)", "I", "0.238908000000", "-2.412530000000", "-24.814800000000", "3.963010000000", "-0.080275500000", "-0.297629000000"],
      ["2", "1", "Summation", "CS1", "001(first)", "J", "-0.977785000000", "3.309780000000", "21.382900000000", "-3.866080000000", "-27.834000000000", "-1.721530000000"],
      ["3", "1", "Summation", "CS1", "002(last)", "I", "0.238908000000", "-2.412530000000", "-24.814800000000", "3.963010000000", "-0.080275500000", "-0.297629000000"],
      ["4", "1", "Summation", "CS1", "002(last)", "J", "-0.977785000000", "3.309780000000", "21.382900000000", "-3.866080000000", "-27.834000000000", "-1.721530000000"]
    ]
  }
}
```

**POST Response Body — Resultant Forces - View By Max Value Items**

> 原文 `DATA` 為 24 行，此處僅節選前 4 行。

```json
{
  "ResultantForcesViewByMaxValueItems": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "VirtualBeam", "Load", "Part", "Component", "Axial", "Shear-Y", "Shear-Z", "Torsion", "Moment-Y", "Moment-Z"],
    "DATA": [
      ["1", "1", "STLENV_STR(max)", "I", "Axial", "5.367480000000", "10.895500000000", "45.612500000000", "18.700800000000", "3.595340000000", "12.620600000000"],
      ["2", "1", "STLENV_STR(max)", "I", "Shear-y", "5.367480000000", "10.895500000000", "45.612500000000", "18.700800000000", "3.595340000000", "12.620600000000"],
      ["3", "1", "STLENV_STR(max)", "I", "Shear-z", "5.320110000000", "10.883100000000", "45.941600000000", "18.548000000000", "3.563550000000", "12.509000000000"],
      ["4", "1", "STLENV_STR(max)", "I", "Torsion", "5.367480000000", "10.895500000000", "45.612500000000", "18.700800000000", "3.595340000000", "12.620600000000"]
    ]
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
        'TABLE_NAME': 'ResultantForces',
        'TABLE_TYPE': 'RESULTANT_FORCES',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1]},
        'LOAD_CASE_NAMES': ['SWofGirders(ST)'],
        'PARTS': ['PartI', 'PartJ']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('ResultantForces', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 41. Effective Span Length（有效跨度）<a id="effective-span-length"></a>

> **功能：** 提取桁架·梁·板單元的有效跨度長度表。
>
> **Source**: [Effective Span Length - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36017771824281) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"EFFECTIVE_LENGTH_TRUSS"` | 桁架 |
| `"EFFECTIVE_LENGTH_BEAM"` | 梁 |
| `"EFFECTIVE_LENGTH_PLATE"` | 板 |

### Response HEAD

**Effective Span Length-Truss**: `["Index", "Element", "Lane", "Max", "Min"]`

**Effective Span Length-Beam**: `["Index", "Element", "Lane", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor"]`

**Effective Span Length-Plate**: `["Index", "Element", "Lane", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor"]`

### 專用參數

除通用參數（第 1~6 項）外，沒有其他項目。

### Request / Response JSON

**POST Request Body — Effective Span Length-Truss**

```json
{
  "Argument": {
    "TABLE_NAME": "EffectiveSpanLength-Truss",
    "TABLE_TYPE": "EFFECTIVE_LENGTH_TRUSS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Element", "Lane", "Max", "Min"]
  }
}
```

**POST Request Body — Effective Span Length-Beam**

```json
{
  "Argument": {
    "TABLE_NAME": "EffectiveSpanLength-Beam",
    "TABLE_TYPE": "EFFECTIVE_LENGTH_BEAM",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Element", "Lane", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor"]
  }
}
```

**POST Request Body — Effective Span Length-Plate**

```json
{
  "Argument": {
    "TABLE_NAME": "EffectiveSpanLength-Plate",
    "TABLE_TYPE": "EFFECTIVE_LENGTH_PLATE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Element", "Lane", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor"]
  }
}
```

**POST Response Body — Effective Span Length-Truss**

```json
{
  "EffectiveSpanLength-Truss": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Element", "Lane", "Max", "Min"],
    "DATA": [
      ["1", "327", "Lane", "29.093330383301", "30.662572860718"],
      ["2", "328", "Lane", "17.065862655640", "30.806716918945"],
      ["3", "329", "Lane", "29.448398590088", "30.999086380005"],
      ["4", "330", "Lane", "29.602096557617", "31.021806716919"]
    ]
  }
}
```

**POST Response Body — Effective Span Length-Beam**

```json
{
  "EffectiveSpanLength-Beam": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Element", "Lane", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor", "Parts", "My_max", "My_min", "Mz_max", "Mz_min", "Fx_max", "Fx_min", "ImpactFactor"],
    "DATA": [
      ["1", "1", "Lane", "i", "0.191279277205", "29.755615234375", "31.169471740723", "58.730529785156", "29.762704849243", "0.264897286892", "0.299999952316", "1/4", "0.108969882131", "0.119683347642", "29.775735855102", "30.720029830933", "29.762704849243", "0.264897286892", "0.299999952316", "1/2", "0.115155965090", "0.134036958218", "29.775785446167", "30.720037460327", "29.762704849243", "0.264897286892", "0.299999952316", "3/4", "30.765277862549", "30.130084991455", "29.775802612305", "30.720039367676", "29.762704849243", "0.264897286892", "0.299999952316", "j", "30.709918975830", "30.175632476807", "29.775810241699", "30.720041275024", "29.762704849243", "0.264897286892", "0.299999952316"],
      ["2", "2", "Lane", "i", "0.037728607655", "0.288700938225", "24.931282043457", "5.864111423492", "6.163604736328", "0.337865054607", "0.299999952316", "1/4", "0.018981337547", "0.344051897526", "24.788684844971", "5.992788314819", "6.163604736328", "0.337865054607", "0.299999952316", "1/2", "0.114104285836", "0.337574899197", "24.624288558960", "6.142559528351", "6.163604736328", "0.337865054607", "0.299999952316", "3/4", "0.241120323539", "0.378061115742", "24.458116531372", "6.293346881866", "6.163604736328", "0.337865054607", "0.299999952316", "j", "0.467901885509", "0.384000271559", "24.290094375610", "6.445161342621", "6.163604736328", "0.337865054607", "0.299999952316"],
      ["3", "3", "Lane", "i", "0.090889587998", "0.370849847794", "24.290128707886", "6.445128440857", "11.433344841003", "0.382448524237", "0.299999952316", "1/4", "0.793539702892", "0.379059672356", "24.033523559570", "6.708457946777", "11.433344841003", "0.382448524237", "0.299999952316", "1/2", "2.534597396851", "0.387370228767", "23.773052215576", "6.976361751556", "11.433344841003", "0.382448524237", "0.299999952316", "3/4", "29.703187942505", "0.395783394575", "23.508718490601", "7.248959541321", "11.433344841003", "0.382448524237", "0.299999952316", "j", "29.779031753540", "0.404031515121", "23.221227645874", "7.545688152313", "11.433344841003", "0.382448524237", "0.299999952316"]
    ]
  }
}
```

**POST Response Body — Effective Span Length-Plate**

```json
{
  "EffectiveSpanLength-Plate": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Element", "Lane", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor", "Parts", "Mxx_max", "Mxx_min", "Myy_max", "Myy_min", "Fxx_max", "Fxx_min", "Fyy_max", "Fyy_min", "ImpactFactor"],
    "DATA": [
      ["1", "339", "Lane", "cent", "8.194928169250", "3.990395784378", "16.432098388672", "44.075096130371", "0.289318472147", "0.110953427851", "10.210454940796", "3.109512567520", "0.299999952316", "i", "20.367460250854", "40.312923431396", "19.770799636841", "40.934535980225", "30.207958221436", "30.833641052246", "9.251276969910", "3.376792669296", "0.299999952316", "j", "20.538070678711", "0.144980564713", "21.649600982666", "39.096378326416", "30.207958221436", "30.833641052246", "11.539132118225", "2.641301631927", "0.299999952316", "k", "39.278167724609", "21.461851119995", "39.036582946777", "21.714025497436", "37.399719238281", "23.596715927124", "11.539132118225", "2.641301631927", "0.299999952316", "l", "40.664421081543", "20.028676986694", "40.946784973145", "19.759052276611", "37.399719238281", "23.596715927124", "9.251276969910", "3.376792669296", "0.299999952316"],
      ["2", "340", "Lane", "cent", "0.833887219429", "0.343698084354", "15.838577270508", "44.656791687012", "0.346579194069", "0.338133722544", "12.353896141052", "2.192885875702", "0.299999952316", "i", "22.068010330200", "38.647983551025", "21.693302154541", "39.051540374756", "0.357556343079", "0.123849913478", "11.643419265747", "2.554860353470", "0.299999952316", "j", "21.633064270019", "39.114875793457", "22.323507308960", "38.429588317871", "0.357556343079", "0.123849913478", "13.108088493347", "1.770145893097", "0.299999952316", "k", "39.911121368408", "20.847139358521", "38.400314331055", "22.359739303589", "43.762157440185", "17.726825714111", "13.108088493347", "1.770145893097", "0.299999952316", "l", "36.910839080810", "23.815031051636", "38.972236633301", "21.777887344360", "43.762157440185", "17.726825714111", "11.643419265747", "2.554860353470", "0.299999952316"],
      ["3", "341", "Lane", "cent", "26.133829116821", "0.375847131014", "16.451019287109", "44.120464324951", "0.383964627981", "29.946046829224", "13.805335998535", "1.529893159866", "0.299999952316", "i", "0.547343730927", "29.925048828125", "21.305864334106", "39.260505676270", "0.380776822567", "1.294615387917", "12.385931015015", "2.184647560120", "0.299999952316", "j", "30.084039688110", "31.028837203979", "25.375816345215", "35.468116760254", "0.380776822567", "1.294615387917", "14.907189369202", "1.230780839920", "0.299999952316", "k", "20.361610412598", "10.287482261658", "37.442798614502", "23.197538375854", "0.430020511150", "29.004285812378", "14.907189369202", "1.230780839920", "0.299999952316", "l", "31.022487640381", "30.161306381226", "37.257297515869", "23.595695495606", "0.430020511150", "29.004285812378", "12.385931015015", "2.184647560120", "0.299999952316"],
      ["4", "342", "Lane", "cent", "29.845573425293", "0.384712785482", "29.585195541382", "31.146570205689", "0.436751663685", "29.880912780762", "15.834495544434", "1.952278614044", "0.299999952316", "i", "2.897219896317", "27.674240112305", "23.361423492432", "37.307735443115", "0.456818223000", "29.835124969482", "30.335161209106", "6.911101818085", "0.299999952316", "j", "30.150735855102", "30.924144744873", "29.887788772583", "30.896802902222", "0.456818223000", "29.835124969482", "29.891567230225", "31.353021621704", "0.299999952316", "k", "16.665954589844", "13.994219779968", "30.865278244019", "29.833909988403", "30.901102066040", "30.348457336426", "29.891567230225", "31.353021621704", "0.299999952316", "l", "31.037590026856", "30.119352340698", "35.723594665527", "25.107400894165", "30.901102066040", "30.348457336426", "30.335161209106", "6.911101818085", "0.299999952316"]
    ]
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
        'TABLE_NAME': 'EffectiveSpanLength-Truss',
        'TABLE_TYPE': 'EFFECTIVE_LENGTH_TRUSS',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('EffectiveSpanLength-Truss', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 42. Nodal Results of RS（反應譜節點結果）<a id="nodal-results-of-rs"></a>

> **功能：** 提取反應譜分析中各模態的節點慣性力·節點加速度。
>
> **Source**: [Nodal Results of RS - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36017837129241) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"RS_NODAL_INERTIA"` | 節點慣性力（Nodal Inertia Force） |
| `"RS_NODAL_ACCEL"` | 節點加速度（Nodal Acceleration） |

### Response HEAD

**Nodal Inertia force**: `["Index", "LoadCase", "Mode", "Node", "FX", "FY", "FZ", "MX", "MY", "MZ"]`

**Nodal Acceleration**: `["Index", "LoadCase", "Mode", "Node", "DX", "DY", "DZ", "RX", "RY", "RZ"]`

### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 載重名稱與類型 · Response Spectrum / NAME + "(RS)" | `"LOAD_CASE_NAMES"` | Array[String] | All | Optional |
| 9 | Mode Number · "Mode " + "#" | `"MODES"` | Array[String] | All | Optional |

### Request / Response JSON

**POST Request Body — Nodal Inertia force**

```json
{
  "Argument": {
    "TABLE_NAME": "NodalInertiaforce",
    "TABLE_TYPE": "RS_NODAL_INERTIA",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["LoadCase", "Mode", "Node", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "NODE_ELEMS": {"KEYS": [30]},
    "LOAD_CASE_NAMES": ["X-dir(RS)", "Y-dir(RS)"],
    "MODES": ["Mode1", "Mode2"]
  }
}
```

**POST Request Body — Nodal Acceleration**

```json
{
  "Argument": {
    "TABLE_NAME": "NodalAcceleration",
    "TABLE_TYPE": "RS_NODAL_ACCEL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["LoadCase", "Mode", "Node", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": {"KEYS": [30]},
    "LOAD_CASE_NAMES": ["X-dir(RS)", "Y-dir(RS)"],
    "MODES": ["Mode1", "Mode2"]
  }
}
```

**POST Response Body — Nodal Inertia force**

```json
{
  "NodalInertiaforce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "LoadCase", "Mode", "Node", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "DATA": [
      ["1", "X-dir", "1", "30", "25.943058430198", "-0.003640586497", "-1.472398533814", "0.000000000000", "0.000000000000", "0.000000000000"],
      ["2", "X-dir", "2", "30", "0.000019431928", "0.006628306916", "-0.002590681069", "0.000000000000", "0.000000000000", "0.000000000000"],
      ["3", "Y-dir", "1", "30", "-0.002095291305", "0.000000294032", "0.000118918278", "0.000000000000", "0.000000000000", "0.000000000000"],
      ["4", "Y-dir", "2", "30", "0.115858734863", "39.519869125563", "-15.446384437339", "0.000000000000", "0.000000000000", "0.000000000000"]
    ]
  }
}
```

**POST Response Body — Nodal Acceleration**

```json
{
  "NodalAcceleration": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "LoadCase", "Mode", "Node", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "X-dir", "1", "30", "2.349857717681", "-0.000329755272", "-0.133366197648", "0.000013094089", "-0.002231134732", "-0.000009241792"],
      ["2", "X-dir", "2", "30", "0.000001760096", "0.000600375557", "-0.000234657449", "-0.000061111265", "0.000000000660", "-0.000000000295"],
      ["3", "Y-dir", "1", "30", "-0.000189786276", "0.000000026633", "0.000010771322", "-0.000000001058", "0.000000180198", "0.000000000746"],
      ["4", "Y-dir", "2", "30", "0.010494196088", "3.579611467796", "-1.399095090427", "-0.364362907273", "0.000003932477", "-0.000001758164"]
    ]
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
        'TABLE_NAME': 'NodalInertiaforce',
        'TABLE_TYPE': 'RS_NODAL_INERTIA',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [30]},
        'LOAD_CASE_NAMES': ['X-dir(RS)', 'Y-dir(RS)'],
        'MODES': ['Mode1', 'Mode2']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('NodalInertiaforce', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 43. Element Properties at Each Stage（各階段單元特性）<a id="element-properties-at-each-stage"></a>

> **功能：** 提取指定施工階段的單元特性表。
>
> **Source**: [Element Properties at Each Stage - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018688503065) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"ELEM_PROP_EACH_STAGE"` | Element Properties at Each Stage（各階段單元特性） |

### Response HEAD

`["Index", "Elem", "StartAge", "EndAge", "StartElasticity", "EndElasticity", "CumulativeShrinkage", "CreepCoeff."]`

### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | Additional Input | `"ADDITIONAL"` | Object | - | **Required** |
| (1) | └ 設置階段（Set Stage） | `"SET_STAGE"` | Object | - | **Required** |
| - | 　　└ 施工階段名稱（Construction Stage Name） | `"STAGE"` | String | - | **Required** |

### Request / Response JSON

**POST Request Body — Element Properties at Each Stage**

```json
{
  "Argument": {
    "TABLE_NAME": "ElementPropertiesatEachStage",
    "TABLE_TYPE": "ELEM_PROP_EACH_STAGE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "StartAge", "EndAge", "StartElasticity", "EndElasticity", "CumulativeShrinkage", "CreepCoeff."],
    "ADDITIONAL": {"SET_STAGE": {"STAGE": "CS14"}}
  }
}
```

**POST Response Body — Element Properties at Each Stage**

```json
{
  "ElementPropertiesatEachStage": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "StartAge", "EndAge", "StartElasticity", "EndElasticity", "CumulativeShrinkage", "CreepCoeff."],
    "DATA": [
      ["1", "1", "60.000000000000", "120.000000000000", "35277722.607700698078", "36171162.923823803663", "-0.000014369503", "0.613274715020"],
      ["2", "2", "60.000000000000", "120.000000000000", "35277722.607700698078", "36171162.923823803663", "-0.000014369503", "0.613274715020"],
      ["3", "3", "60.000000000000", "120.000000000000", "35277722.607700698078", "36171162.923823803663", "-0.000014369503", "0.613274715020"],
      ["4", "4", "60.000000000000", "120.000000000000", "35277722.607700698078", "36171162.923823803663", "-0.000014369503", "0.613274715020"]
    ]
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
        'TABLE_NAME': 'ElementPropertiesatEachStage',
        'TABLE_TYPE': 'ELEM_PROP_EACH_STAGE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'ADDITIONAL': {'SET_STAGE': {'STAGE': 'CS14'}}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('ElementPropertiesatEachStage', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 44. Beam Section Properties at Last Stage（最終階段梁斷面特性）<a id="beam-section-properties-at-last-stage"></a>

> **功能：** 提取最終施工階段的梁斷面特性表。
>
> **Source**: [Beam Section Properties at Last Stage - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018718339353) (2026-11-26 已文檔化)
>
> ⚠️ 官方請求範例發送了 `NODE_ELEMS.KEYS`，但 Specifications 表和 JSON Schema 中沒有 `NODE_ELEMS`。已按範例將其加入參數表。

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"SECT_PROP_LAST_STAGE"` | 階段梁斷面特性（Beam Section Properties at Stage） |

### Response HEAD

`["Index", "Elem", "Part", "Area", "Ixx", "Iyy", "Izz", "Cyp", "Cym", "Czp", "Czm", "WArea", "TranslationalDistance/Local-y", "TranslationalDistance/Local-z"]`

### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 最終階段斷面特性的單元部分編號 · "I" · "J" | `"PART"` | Array[String] | All | Optional |
| 8 | 節點/單元號輸入 | `"NODE_ELEMS"` | Object | - | Optional |
| (1) | └ 逐個指定 ID（Specify Each ID） | `"KEYS"` | Array[Integer] | - | Optional |

### Request / Response JSON

**POST Request Body — Beam Section Properties at Last Stage**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamSectionPropertiesatLastStage",
    "TABLE_TYPE": "SECT_PROP_LAST_STAGE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Part", "Area", "Ixx", "Iyy", "Izz", "Cyp", "Cym", "Czp", "Czm", "WArea", "TranslationalDistance/Local-y", "TranslationalDistance/Local-z"],
    "NODE_ELEMS": {"KEYS": [1]},
    "PART": ["I", "J"]
  }
}
```

**POST Response Body — Beam Section Properties at Last Stage**

```json
{
  "BeamSectionPropertiesatLastStage": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Part", "Area", "Ixx", "Iyy", "Izz", "Cyp", "Cym", "Czp", "Czm", "WArea", "TranslationalDistance/Local-y", "TranslationalDistance/Local-z"],
    "DATA": [
      ["1", "1", "I", "8.727994548810", "20.682435509704", "9.223590468456", "89.978467537933", "6.350000000000", "6.350000000000", "1.052513157089", "1.647486842911", "8.640750000000", "0.000000000000", "-0.009566653602"],
      ["2", "1", "J", "8.727994548810", "20.682435509704", "9.291774354805", "90.033273016173", "6.350000000000", "6.350000000000", "1.055989001303", "1.644010998697", "8.640750000000", "0.000000000000", "-0.013042497817"]
    ]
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
        'TABLE_NAME': 'BeamSectionPropertiesatLastStage',
        'TABLE_TYPE': 'SECT_PROP_LAST_STAGE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1]},
        'PART': ['I', 'J']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('BeamSectionPropertiesatLastStage', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 45. Lack of Fit Force (Truss)（桁架 Lack of Fit 力）<a id="lack-of-fit-force-truss"></a>

> **功能：** 提取桁架單元的 Lack-of-Fit Force 表。
>
> **Source**: [Lack of Fit Force (Truss) - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018798699161) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"LACK_OF_FIT_FORCE_TRUSS"` | Lack-of-Fit-Force - Truss |

### Response HEAD

`["Index", "Elem", "NodeI", "NodeJ", "Pretension", "LOFForce", "SUM", "LocalVector/V-X", "LocalVector/V-Y", "LocalVector/V-Z", "Angle", "Elasticity", "Area", "I-NodeDisp./DX", "I-NodeDisp./DY", "I-NodeDisp./DZ", "J-NodeDisp./DX", "J-NodeDisp./DY", "J-NodeDisp./DZ", "Deform"]`

### 專用參數

除通用參數（第 1~6 項）外，沒有其他項目。

### Request / Response JSON

**POST Request Body — Lack-of-Fit-Force-Truss**

```json
{
  "Argument": {
    "TABLE_NAME": "Lack-of-Fit-Force-Truss",
    "TABLE_TYPE": "LACK_OF_FIT_FORCE_TRUSS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "NodeI", "NodeJ", "Pretension", "LOFForce", "SUM", "LocalVector/V-X", "LocalVector/V-Y", "LocalVector/V-Z", "Angle", "Elasticity", "Area", "I-NodeDisp./DX", "I-NodeDisp./DY", "I-NodeDisp./DZ", "J-NodeDisp./DX", "J-NodeDisp./DY", "J-NodeDisp./DZ", "Deform"]
  }
}
```

**POST Response Body — Lack-of-Fit-Force-Truss**

> 原文 `DATA` 為 8 行，此處僅節選前 4 行。

```json
{
  "Lack-of-Fit-Force-Truss": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Pretension", "LOFForce", "SUM", "LocalVector/V-X", "LocalVector/V-Y", "LocalVector/V-Z", "Angle", "Elasticity", "Area", "I-NodeDisp./DX", "I-NodeDisp./DY", "I-NodeDisp./DZ", "J-NodeDisp./DX", "J-NodeDisp./DY", "J-NodeDisp./DZ", "Deform"],
    "DATA": [
      ["1", "33", "34", "1", "3338.000000000000", "-71.570441945596", "3266.429558054400", "-0.707106781187", "-0.000000000000", "-0.707106781187", "45.000000000000", "157000000.000000000000", "0.005000000000", "-0.003645948432", "0.000000000000", "-0.003460574125", "0.000315659595", "0.000000000000", "-0.000125217000", "-0.005159733542"],
      ["2", "34", "34", "3", "2544.000000000000", "1.201148565196", "2545.201148565200", "-0.447213595500", "-0.000000000000", "-0.894427191000", "63.434948822922", "157000000.000000000000", "0.005000000000", "0.000658780901", "0.000000000000", "-0.000523418293", "0.000156927287", "0.000000000000", "-0.000349016495", "0.000068446049"],
      ["3", "35", "34", "7", "1930.000000000000", "516.135267421538", "2446.135267421540", "0.447213595500", "-0.000000000000", "-0.894427191000", "63.434948822922", "157000000.000000000000", "0.005000000000", "-0.029293751687", "0.000000000000", "-0.002012649350", "-0.000022599389", "0.000000000000", "-0.020270365002", "0.029420654589"],
      ["4", "36", "34", "9", "3408.000000000000", "1798.293672338930", "5206.293672338930", "0.707106781187", "-0.000000000000", "-0.707106781187", "45.000000000000", "157000000.000000000000", "0.005000000000", "-0.047840849588", "0.000000000000", "-0.005208223202", "-0.000338171604", "0.000000000000", "-0.141045799290", "0.129641136919"]
    ]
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
        'TABLE_NAME': 'Lack-of-Fit-Force-Truss',
        'TABLE_TYPE': 'LACK_OF_FIT_FORCE_TRUSS',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('Lack-of-Fit-Force-Truss', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 46. Lack of Fit Force (Beam)（梁 Lack of Fit 力）<a id="lack-of-fit-force-beam"></a>

> **功能：** 提取梁單元的 Lack-of-Fit Force 表。
>
> **Source**: [Lack of Fit Force (Beam) - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018843180057) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"LACK_OF_FIT_FORCE_BEAM"` | Lack-of-Fit-Force - Beam |

### Response HEAD

`["Index", "Elem", "Node", "LOFForce/Axial", "LOFForce/Shear-y", "LOFForce/Shear-z", "LOFForce/Torsion", "LOFForce/Moment-y", "LOFForce/Moment-z", "LOFForce/Bi-Moment", "Displacement/DX", "Displacement/DY", "Displacement/DZ", "Displacement/RX", "Displacement/RY", "Displacement/RZ", "Displacement/RW"]`

### 專用參數

除通用參數（第 1~6 項）外，沒有其他項目。

### Request / Response JSON

**POST Request Body — Lack-of-Fit-Force-Beam**

```json
{
  "Argument": {
    "TABLE_NAME": "Lack-of-Fit-Force-Beam",
    "TABLE_TYPE": "LACK_OF_FIT_FORCE_BEAM",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Node", "LOFForce/Axial", "LOFForce/Shear-y", "LOFForce/Shear-z", "LOFForce/Torsion", "LOFForce/Moment-y", "LOFForce/Moment-z", "LOFForce/Bi-Moment", "Displacement/DX", "Displacement/DY", "Displacement/DZ", "Displacement/RX", "Displacement/RY", "Displacement/RZ", "Displacement/RW"]
  }
}
```

**POST Response Body — Lack-of-Fit-Force-Beam**

```json
{
  "Lack-of-Fit-Force-Beam": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Node", "LOFForce/Axial", "LOFForce/Shear-y", "LOFForce/Shear-z", "LOFForce/Torsion", "LOFForce/Moment-y", "LOFForce/Moment-z", "LOFForce/Bi-Moment", "Displacement/DX", "Displacement/DY", "Displacement/DZ", "Displacement/RX", "Displacement/RY", "Displacement/RZ", "Displacement/RW"],
    "DATA": [
      ["1", "1", "1", "0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000000", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000000", "-0.000125217000", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000"],
      ["2", "1", "2", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-0.000125217000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"],
      ["3", "2", "2", "0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000000", "-0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000000", "-0.000125217000", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000"],
      ["4", "2", "3", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000", "-0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-0.000125217000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"]
    ]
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
        'TABLE_NAME': 'Lack-of-Fit-Force-Beam',
        'TABLE_TYPE': 'LACK_OF_FIT_FORCE_BEAM',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('Lack-of-Fit-Force-Beam', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 47. Lack of Fit Force (Plate)（板 Lack of Fit 力）<a id="lack-of-fit-force-plate"></a>

> **功能：** 提取板單元的 Lack-of-Fit Force 表。
>
> **Source**: [Lack of Fit Force (Plate) - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018883915289) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"LACK_OF_FIT_FORCE_PLATE"` | Lack-of-Fit-Force - Plate |

### Response HEAD

`["Index", "Elem", "Node", "LOFForce/Axial", "LOFForce/Shear-y", "LOFForce/Shear-z", "LOFForce/Torsion", "LOFForce/Moment-y", "LOFForce/Moment-z", "Displacement/DX", "Displacement/DY", "Displacement/DZ", "Displacement/RX", "Displacement/RY", "Displacement/RZ"]`

### 專用參數

除通用參數（第 1~6 項）外，沒有其他項目。

### Request / Response JSON

**POST Request Body — Lack-of-Fit-Force-Plate**

```json
{
  "Argument": {
    "TABLE_NAME": "Lack-of-Fit-Force-Plate",
    "TABLE_TYPE": "LACK_OF_FIT_FORCE_PLATE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Node", "LOFForce/Axial", "LOFForce/Shear-y", "LOFForce/Shear-z", "LOFForce/Torsion", "LOFForce/Moment-y", "LOFForce/Moment-z", "Displacement/DX", "Displacement/DY", "Displacement/DZ", "Displacement/RX", "Displacement/RY", "Displacement/RZ"]
  }
}
```

**POST Response Body — Lack-of-Fit-Force-Plate**

```json
{
  "Lack-of-Fit-Force-Plate": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Node", "LOFForce/Axial", "LOFForce/Shear-y", "LOFForce/Shear-z", "LOFForce/Torsion", "LOFForce/Moment-y", "LOFForce/Moment-z", "Displacement/DX", "Displacement/DY", "Displacement/DZ", "Displacement/RX", "Displacement/RY", "Displacement/RZ"],
    "DATA": [
      ["1", "41", "10", "-168321.598386127996", "68553.467320799595", "-15055.328025669400", "6633.732291029450", "-137174.032178383000", "0.000000000000", "-0.001238722669", "0.000000000000", "0.100460883867", "0.000000000000", "-0.002622458857", "0.000000000000"],
      ["2", "41", "11", "82629.756116493401", "-68553.389381897607", "15055.336527274600", "-6633.780871639610", "102900.577065460006", "0.000000000000", "0.000000000000", "0.000000000000", "0.105523438833", "0.000000000000", "0.000000000000", "0.000000000000"],
      ["3", "41", "36", "-0.015566130713", "0.006494908504", "0.018618598860", "0.008981147036", "-0.071881229766", "0.000000000000", "0.000236808412", "-0.000271504041", "0.102153857884", "-0.000400408227", "-0.000499190607", "0.000000000000"],
      ["4", "41", "37", "85691.857835765797", "-0.084433810480", "-0.027120204827", "0.005593038773", "109550.074029498996", "0.000000000000", "0.000000000000", "0.000511963192", "0.105668578602", "-0.000348787316", "0.000000000000", "0.000000000000"]
    ]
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
        'TABLE_NAME': 'Lack-of-Fit-Force-Plate',
        'TABLE_TYPE': 'LACK_OF_FIT_FORCE_PLATE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('Lack-of-Fit-Force-Plate', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 48. Equilibrium Element Nodal Force（平衡單元節點力）<a id="equilibrium-element-nodal-force"></a>

> **功能：** 提取平衡單元節點力（Equilibrium Element Nodal Force）表。
>
> **Source**: [Equilibrium Element Nodal Force - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018955537177) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"EQUILIBRIUM_ELEM_FORCE"` | Equilibrium Element Nodal Force（平衡單元節點力） |

### Response HEAD

`["Index", "Type", "ID", "ElementNodalForce-i/Fx", "ElementNodalForce-i/Fy", "ElementNodalForce-i/Fz", "ElementNodalForce-i/Mx", "ElementNodalForce-i/My", "ElementNodalForce-i/Mz", "ElementNodalForce-j/Fx", "ElementNodalForce-j/Fy", "ElementNodalForce-j/Fz", "ElementNodalForce-j/Mx", "ElementNodalForce-j/My", "ElementNodalForce-j/Mz"]`

### 專用參數

除通用參數（第 1~6 項）外，沒有其他項目。

### Request / Response JSON

**POST Request Body — Equilibrium Element Nodal Force**

```json
{
  "Argument": {
    "TABLE_NAME": "EquilibriumElementNodalForce",
    "TABLE_TYPE": "EQUILIBRIUM_ELEM_FORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Type", "ID", "ElementNodalForce-i/Fx", "ElementNodalForce-i/Fy", "ElementNodalForce-i/Fz", "ElementNodalForce-i/Mx", "ElementNodalForce-i/My", "ElementNodalForce-i/Mz", "ElementNodalForce-j/Fx", "ElementNodalForce-j/Fy", "ElementNodalForce-j/Fz", "ElementNodalForce-j/Mx", "ElementNodalForce-j/My", "ElementNodalForce-j/Mz"]
  }
}
```

**POST Response Body — Equilibrium Element Nodal Force**

> 原文 `DATA` 共 5 行，此處只摘錄前 4 行。

```json
{
  "EquilibriumElementNodalForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Type", "ID", "ElementNodalForce-i/Fx", "ElementNodalForce-i/Fy", "ElementNodalForce-i/Fz", "ElementNodalForce-i/Mx", "ElementNodalForce-i/My", "ElementNodalForce-i/Mz", "ElementNodalForce-j/Fx", "ElementNodalForce-j/Fy", "ElementNodalForce-j/Fz", "ElementNodalForce-j/Mx", "ElementNodalForce-j/My", "ElementNodalForce-j/Mz"],
    "DATA": [
      ["1", "Beam", "1", "0.000000000000", "0.000000000000", "50.000000000001", "0.000000000000", "-300.000000000011", "0.000000000000", "0.000000000000", "0.000000000000", "-50.000000000001", "0.000000000000", "200.000000000009", "0.000000000000"],
      ["2", "Beam", "2", "0.000000000000", "0.000000000000", "40.000000000001", "0.000000000000", "-200.000000000009", "0.000000000000", "0.000000000000", "0.000000000000", "-40.000000000001", "0.000000000000", "120.000000000007", "0.000000000000"],
      ["3", "Beam", "3", "0.000000000000", "0.000000000000", "30.000000000002", "0.000000000000", "-120.000000000007", "0.000000000000", "0.000000000000", "0.000000000000", "-30.000000000002", "0.000000000000", "60.000000000003", "0.000000000000"],
      ["4", "Beam", "4", "0.000000000000", "0.000000000000", "20.000000000001", "0.000000000000", "-60.000000000003", "0.000000000000", "0.000000000000", "0.000000000000", "-20.000000000001", "0.000000000000", "20.000000000002", "0.000000000000"]
    ]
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
        'TABLE_NAME': 'EquilibriumElementNodalForce',
        'TABLE_TYPE': 'EQUILIBRIUM_ELEM_FORCE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('EquilibriumElementNodalForce', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 49. Initial Element Force（初始單元力）<a id="initial-element-force"></a>

> **功能：** 提取初始單元力（Initial Element Force）表。
>
> **Source**: [Initial Element Force - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36018962493721) (2026-11-26 已文檔化)

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"INITIAL_ELEM_FORCE"` | Initial Element Force（初始單元力） |

### Response HEAD

`["Index", "Type", "ID", "MemberForce-i/Axial", "MemberForce-i/Shear(y)", "MemberForce-i/Shear(z)", "MemberForce-i/Torsion", "MemberForce-i/Moment(y)", "MemberForce-i/Moment(z)", "MemberForce-j/Axial", "MemberForce-j/Shear(y)", "MemberForce-j/Shear(z)", "MemberForce-j/Torsion", "MemberForce-j/Moment(y)", "MemberForce-j/Moment(z)"]`

### 專用參數

除通用參數（第 1~6 項）外，沒有其他項目。

### Request / Response JSON

**POST Request Body — Initial Element Force**

```json
{
  "Argument": {
    "TABLE_NAME": "InitialElementForce",
    "TABLE_TYPE": "INITIAL_ELEM_FORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Type", "ID", "MemberForce-i/Axial", "MemberForce-i/Shear(y)", "MemberForce-i/Shear(z)", "MemberForce-i/Torsion", "MemberForce-i/Moment(y)", "MemberForce-i/Moment(z)", "MemberForce-j/Axial", "MemberForce-j/Shear(y)", "MemberForce-j/Shear(z)", "MemberForce-j/Torsion", "MemberForce-j/Moment(y)", "MemberForce-j/Moment(z)"]
  }
}
```

**POST Response Body — Initial Element Force**

> 原文 `DATA` 共 5 行，此處只摘錄前 4 行。

```json
{
  "InitialElementForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Type", "ID", "MemberForce-i/Axial", "MemberForce-i/Shear(y)", "MemberForce-i/Shear(z)", "MemberForce-i/Torsion", "MemberForce-i/Moment(y)", "MemberForce-i/Moment(z)", "MemberForce-j/Axial", "MemberForce-j/Shear(y)", "MemberForce-j/Shear(z)", "MemberForce-j/Torsion", "MemberForce-j/Moment(y)", "MemberForce-j/Moment(z)"],
    "DATA": [
      ["1", "Beam", "1", "0.000000000000", "0.000000000000", "-50.000000000001", "0.000000000000", "-300.000000000011", "0.000000000000", "0.000000000000", "0.000000000000", "-50.000000000001", "0.000000000000", "-200.000000000009", "0.000000000000"],
      ["2", "Beam", "2", "0.000000000000", "0.000000000000", "-40.000000000001", "0.000000000000", "-200.000000000009", "0.000000000000", "0.000000000000", "0.000000000000", "-40.000000000001", "0.000000000000", "-120.000000000007", "0.000000000000"],
      ["3", "Beam", "3", "0.000000000000", "0.000000000000", "-30.000000000002", "0.000000000000", "-120.000000000007", "0.000000000000", "0.000000000000", "0.000000000000", "-30.000000000002", "0.000000000000", "-60.000000000003", "0.000000000000"],
      ["4", "Beam", "4", "0.000000000000", "0.000000000000", "-20.000000000001", "0.000000000000", "-60.000000000003", "0.000000000000", "0.000000000000", "0.000000000000", "-20.000000000001", "0.000000000000", "-20.000000000002", "0.000000000000"]
    ]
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
        'TABLE_NAME': 'InitialElementForce',
        'TABLE_TYPE': 'INITIAL_ELEM_FORCE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12}
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('InitialElementForce', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下工作流在分析執行後，依次批量提取板應力·實體應力·連接內力·振動模態振型·鋼束損失。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

def get_result(table_type, name, load_cases=None, extra=None):
    """해석 결과 테이블 추출 공통 함수"""
    arg = {
        "TABLE_NAME": name,
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6}
    }
    if load_cases:
        arg["LOAD_CASE_NAMES"] = load_cases
    if extra:
        arg.update(extra)
    resp = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    return resp.json().get(name, {})

# ── STEP 1: 판 응력 (전역) ─────────────────────────────────────────
ps = get_result("PLATESTRESSG", "PlateStress", ["DL(ST)"],
                extra={"NODE_ELEMS": {"KEYS": [592]}})
print(f"STEP1 판 응력 {len(ps.get('DATA', []))}행")

# ── STEP 2: 솔리드 응력 (전역) ─────────────────────────────────────
ss = get_result("SOLIDSG", "SolidStress", ["DL(ST)"],
                extra={"NODE_ELEMS": {"KEYS": [3381]}})
print(f"STEP2 솔리드 응력 {len(ss.get('DATA', []))}행")

# ── STEP 3: 탄성 링크 부재력 ───────────────────────────────────────
lf = get_result("ELASTICLINK", "ElasticLink", ["SWofGirders(ST)"])
print(f"STEP3 링크 부재력 {len(lf.get('DATA', []))}행")

# ── STEP 4: 진동 모드형상 (하중케이스 불필요) ──────────────────────
vm = get_result("EIGENVALUEMODE", "VibMode",
                extra={"STYLES": {"FORMAT": "Scientific", "PLACE": 12},
                       "NODE_ELEMS": {"KEYS": [1]}})
print(f"STEP4 진동 모드형상 {len(vm.get('DATA', []))}행")

# ── STEP 5: 텐던 손실 (응력 기준) ──────────────────────────────────
tl = get_result("TNDN_LOSS_STRESS", "TendonLoss",
                extra={"NODE_ELEMS": {"KEYS": [33]}})
print(f"STEP5 텐던 손실 {len(tl.get('DATA', []))}행")
```
