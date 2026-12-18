# 402. POST – Analysis Result Tables (Part 1)（分析結果表格）

> **非官方參考譯文**，原文為 [402_POST_AnalysisResult_1.md](../402_POST_AnalysisResult_1.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涵蓋分析結果表格中**反力·位移·桁架·索·梁·同時節點力（Concurrent Joint Force）**的結果。所有端點均使用**通用 URI `{base url}/post/TABLE`**，僅支持 `POST` 方法。通過請求本文 `"Argument"` 物件中的 `TABLE_TYPE` 值決定表格類型。

---

## 通用事項<a id="common"></a>

### Input URI（分析結果表格通用）

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 結構及參數<a id="common-request"></a>

其結構比前處理表格（第 401 章）更為擴展，支持 `UNIT`·`STYLES`·`COMPONENTS`·`NODE_ELEMS`·`LOAD_CASE_NAMES`·`OPT_CS`·`STAGE_STEP`。**下方參數表適用于全部 13 個表格**，各節僅另行說明 `TABLE_TYPE` enum、回應 `HEAD` 列及代表性範例。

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

**`LOAD_CASE_NAMES` 後綴規則**

| 載重類型 | 標記 |
|-----------|------|
| 靜力載重狀況 | `NAME(ST)` |
| 一般組合 | `NAME(CB)` / `NAME(CB:all)` / `NAME(CB:max)` / `NAME(CB:min)` |
| 施工階段 | `NAME(CS)` |
| 反應譜 | `NAME(RS)` |
| 移動載重 | `NAME(MV:all)` / `NAME(MV:max)` / `NAME(MV:min)` |
| 沉陷載重 | `NAME(SM:all)` / `NAME(SM:max)` / `NAME(SM:min)` |

> **注意：** `OPT_CS`·`STAGE_STEP` 用于查詢施工階段結果（Reaction 的 Local–Surface Spring 變體、Beam Force (Static Prestress)、Concurrent Joint Force 不支援這兩個字段 — 參見各節）。`STAGE_STEP` 項的格式為 `"CS1:001(first)"`、`"CS1:002(last)"`。

> ⚠️ **`OPT_CS` 有 3 種狀態 — 省略與 `false` 的行為不同（2026-09-15 確認）。** 2026-09-11 原文更新後，Reaction 文章（`36009349748249`）的 Specifications 表中新增了按取值區分的行為說明。
>
> | 發送的值 | 行為 |
> | --- | --- |
> | `true` | 切換到 Construction Stage（**第一個階段**）並返回 CS 結果 |
> | `false` | 切換到 PostCS（**最終階段**）並返回 Post 結果 |
> | **省略字段** | **保持目前視圖模式**，並返回相應的 Post/CS 結果 |
>
> 也就是說，顯式發送 `"OPT_CS": false` 並不表示“不使用施工階段”，而是指示**將視圖切換到最終階段**，其結果可能與完全不發送不同。
>
> 但同一表中的 Default 列仍寫為 `false`，與上述說明不一致。既然已另行描述了省略時的行為，就難以將 Default 視為 `false`，因此在上表的預設值欄中補充了 `(표기상)`。
>
> 該說明截至 2026-09-15 **僅出現在 Reaction 文章中**。同一 `post/TABLE` 端點的同級文章（Displacements `36009638400281`、Beam Stress `36011455813273` 等）目前仍只有 "Activation - Construction Stage Step" 一行。由于是同一字段，可以自然地認為行為也相同，但需說明原文依據僅有 Reaction 一處。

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
| 1 | [Reaction](#reaction) | `REACTIONG` / `REACTIONL` / `REACTIONSURFACESPRING` |
| 2 | [Displacements](#displacements) | `DISPLACEMENTG` / `DISPLACEMENTL` |
| 3 | [Truss Force](#truss-force) | `TRUSSFORCE` |
| 4 | [Truss Stress](#truss-stress) | `TRUSSSTRESS` |
| 5 | [Cable Force](#cable-force) | `CABLEFORCE` |
| 6 | [Cable Configuration](#cable-configuration) | `CABLECONFIG` |
| 7 | [Cable Efficiency](#cable-efficiency) | `CABLEEFFIENCY` |
| 8 | [Beam Force](#beam-force) | `BEAMFORCE` / `BEAMFORCEVBM` |
| 9 | [Beam Force (Static Prestress)](#beam-force-static-prestress) | `BEAMFORCESTP` |
| 10 | [Beam Stress](#beam-stress) | `BEAMSTRESS` / `BEAMSTRESS7DOF` / `BEAMSTRESSVBM` |
| 11 | [Beam Stress (Equivalent)](#beam-stress-equivalent) | `BEAMSTRESSDETAIL` |
| 12 | [Beam Stress (PSC)](#beam-stress-psc) | `BEAMSTRESSPSC` / `BEAMSTRESS7DOFPSC` |
| 13 | [Concurrent Joint Force](#concurrent-joint-force) | `CONCURRENT_JOINT_FORCE` |
| 14 | [Castellated Beam Force](#castellated-beam-force) | `CASTELLATEDBEAMFORCE` |

---

## 1. Reaction（反力）<a id="reaction"></a>

> **功能：** 提取支承反力（整體/局部/面彈簧局部）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"REACTIONG"` | Global (整體座標系) |
| `"REACTIONL"` | Local (局部座標系) |
| `"REACTIONSURFACESPRING"` | Local – Surface Spring (面彈簧局部) |

> ⚠️ 2026-08-26 確認（article id `36009349748249`）：官方 Specifications 表和 JSON Schema enum 均為 `"REACTIONSURFACESPRING"`，僅 "Reaction(Local-Surface Spring)" 的一個 Request Example 使用了 `"REACTIONLSURFACESPRING"`（多了一個 L）。采用表和 Schema 2 處一致的寫法，判斷範例中的寫法為個别筆誤。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `REACTIONSURFACESPRING`：兩種語言版本的 Schema enum 與請求範例中的 `REACTIONLSURFACESPRING` 不同，因此保留現有寫法。

### Response HEAD

根據 `TABLE_TYPE` 值，回應列的構成不同。

- `REACTIONG`(Global)：`["Index", "Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"]`（查詢施工階段時在 `Load` 之後增加 `Stage`/`Step`）
- `REACTIONL`(Local)：`["Index", "Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"]`（與 Global 結構相同，但字段名為小寫）
- `REACTIONSURFACESPRING`(Local-Surface Spring)：`["Index", "ElementType", "SurfaceSpringType", "Element", "Load", "Node&Part", "Reaction/Area", "Reaction/Length", "Displacement"]`（結構完全不同）

> ⚠️ 2026-08-26 確認：`REACTIONG` 回應中，除 `DATA` 陣列外，最上層還多出 `SUB_TABLES` 陣列，其中包含 `SUMMATIONOFREACTIONFORCESPRINTOUT` 子表（`HEAD`：`["Load", "FX(kN)", "FY(kN)", "FZ(kN)"]`，查詢施工階段時增加 `Stage`/`Step`）。舊版文檔未體現這一點，已在下方範例中補充。`REACTIONL`/`REACTIONSURFACESPRING` 沒有 `SUB_TABLES`。

### Request / Response JSON

**POST Request Body — 整體反力(一般/Post CS)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Global)",
    "TABLE_TYPE": "REACTIONG",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Request Body — 整體反力(施工階段)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Global)",
    "TABLE_TYPE": "REACTIONG",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Node", "Load", "Stage", "Step", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS1:001(first)", "CS1:002(last)"]
  }
}
```

**POST Response Body — 整體反力(General/Post CS)**

```json
{
  "Reaction(Global)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"],
    "DATA": [
      ["1", "1", "DL", "3.082169679668", "0.536339553582", "160.905188552207", "-0.531870057302", "3.112177384191", "0.000000000000", "0.000000000000"]
    ],
    "SUB_TABLES": [
      {
        "SUMMATIONOFREACTIONFORCESPRINTOUT": {
          "HEAD": ["Load", "FX(kN)", "FY(kN)", "FZ(kN)"],
          "DATA": [
            ["DL", "0.000000000000", "0.000000000000", "686.683352297500"]
          ]
        }
      }
    ]
  }
}
```

**POST Request Body — 局部反力(Local)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Local)",
    "TABLE_TYPE": "REACTIONL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"],
    "NODE_ELEMS": { "KEYS": [9] },
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body — 局部反力(Local)**

```json
{
  "Reaction(Local)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"],
    "DATA": [
      ["1", "9", "DL", "-9.528467668945", "108.534577627514", "105.577135693819", "-2.014716071930", "-6.655711206332", "6.655708849960", "0.000000000000"]
    ]
  }
}
```

**POST Request Body — 面彈簧局部反力(Local-Surface Spring)**

```json
{
  "Argument": {
    "TABLE_NAME": "Reaction(Local-SurfaceSpring)",
    "TABLE_TYPE": "REACTIONSURFACESPRING",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 }
  }
}
```

**POST Response Body — 面彈簧局部反力(Local-Surface Spring)**

```json
{
  "Reaction(Local-SurfaceSpring)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "ElementType", "SurfaceSpringType", "Element", "Load", "Node&Part", "Reaction/Area", "Reaction/Length", "Displacement"],
    "DATA": [
      ["1", "PLATE", "Planar(Face)", "9", "UL", "5", "1.768850000000", "-", "-0.000901864"]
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

# ── POST: 1번 노드의 DL 하중케이스 전역 반력 추출 ──────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Reaction",
        "TABLE_TYPE": "REACTIONG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [1]},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Reaction", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Node {d['Node']} ({d['Load']}): FZ={d['FZ']}")
```

<!-- om-fields:50694365571993 -->
**OM 原文補充字段 — Concurrent Reaction - Analysis Result Table ([50694365571993](https://support.midasuser.com/hc/ko/articles/50694365571993))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | [Method 3: Specify Structure Group Name] Additional Input | `"ADDITIONAL"` | Object | - | **Required** |
| (1) | Set Concurrent Reation Group | `"SET_REACTION_PARAMS"` | Array [Integer] | - | **Required** |
| - | Concurrent Reation Group Name | `"GROUP_NAME"` | String | - | **Required** |
| - | Components of Result Table · [FX,FY,FZ,MX,MY,MZ] / Active : 1 / Inactive : 0 | `"COMPONENT"` | String | - | **Required** |

<!-- /om-fields -->


---

## 2. Displacements（位移）<a id="displacements"></a>

> **功能：** 提取節點位移（整體/局部）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"DISPLACEMENTG"` | Global (整體座標系) |
| `"DISPLACEMENTL"` | Local (局部座標系) |

### Response HEAD

`["Index", "Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"]`（查詢施工階段時在 `Load` 之後增加 `Stage`/`Step`）

### 施工階段(Construction Stage)專用參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 啟用 - 施工階段步驟 | `"OPT_CS"` | Boolean | `false`（按表格寫法） | Optional |
| 2 | [Construction Stage] Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |
| 3 | [Construction Stage] Displacement Option · "Accumulative" · "Current" · "Real" | `"DISP_OPT"` | String | `"Accumulative"` | Optional |

> ⚠️ 2026-08-26 確認（article id `36009638400281`）：`DISP_OPT` 在舊版文檔中缺失 — 該字段僅在 `OPT_CS=true`（查詢施工階段）時有意義，官方 Specifications 表和 JSON Schema 中均存在。

### Request / Response JSON

**POST Request Body — 整體位移(General/Post CS)**

```json
{
  "Argument": {
    "TABLE_NAME": "Displacement",
    "TABLE_TYPE": "DISPLACEMENTG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 3 },
    "COMPONENTS": ["Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "LOAD_CASE_NAMES": ["Self(ST)"]
  }
}
```

**POST Response Body — 整體位移(General/Post CS)**

```json
{
  "Displacement": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "43", "Self", "5.047e+00", "5.234e-10", "-6.718e-07", "0.000e+00", "-5.108e-03", "1.903e-07"]
    ]
  }
}
```

**POST Request Body — 整體位移(施工階段)**

```json
{
  "Argument": {
    "TABLE_NAME": "Displacement",
    "TABLE_TYPE": "DISPLACEMENTG",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 6 },
    "COMPONENTS": ["Node", "Load", "Stage", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": { "KEYS": [43] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS16:001(first)", "CS16:002(last)"],
    "DISP_OPT": "Accumulative"
  }
}
```

**POST Response Body — 整體位移(施工階段)**

```json
{
  "Displacement": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Load", "Stage", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "43", "Summation", "CS16", "001(first)", "-1.950282e+01", "-5.770649e-09", "-5.955365e-07", "0.000000e+00", "1.629373e-03", "2.975638e-06"],
      ["2", "43", "Summation", "CS16", "002(last)", "-7.132734e+01", "2.112468e-08", "-6.235268e-07", "0.000000e+00", "1.215839e-03", "8.756069e-06"]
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

# ── POST: 전역 변위 테이블 추출 ────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Displacement",
        "TABLE_TYPE": "DISPLACEMENTG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 3},
        "LOAD_CASE_NAMES": ["Self(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Displacement", {})
print(f"변위 결과 {len(table.get('DATA', []))}행")
```

---

## 3. 桁架內力<a id="truss-force"></a>

> **功能：** 提取桁架單元的構件內力（I 端·J 端軸力）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TRUSSFORCE"` | 桁架內力 |

### Response HEAD

`["Index", "Elem", "Load", "Force-I", "Force-J"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TrussForce",
    "TABLE_TYPE": "TRUSSFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Force-I", "Force-J"],
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "TrussForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Force-I", "Force-J"],
    "DATA": [
      ["1", "33", "DL", "788.459634387094", "772.759634387094"]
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

# ── POST: 트러스 부재력 추출 ───────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TrussForce",
        "TABLE_TYPE": "TRUSSFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TrussForce", {})
for row in table.get("DATA", []):
    print(f"  Elem {row[1]}: Force-I={row[3]}, Force-J={row[4]}")
```

---

## 4. Truss Stress（桁架應力）<a id="truss-stress"></a>

> **功能：** 提取桁架單元的應力（I 端·J 端）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"TRUSSSTRESS"` | 桁架應力 |

### Response HEAD

`["Index", "Elem", "Load", "Stress-I", "Stress-J"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "TrussStress",
    "TABLE_TYPE": "TRUSSSTRESS",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Stress-I", "Stress-J"],
    "LOAD_CASE_NAMES": ["DL(ST)"]
  }
}
```

**POST Response Body**

```json
{
  "TrussStress": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Stress-I", "Stress-J"],
    "DATA": [
      ["1", "33", "DL", "157691.926877418999", "154551.926877418999"]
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

# ── POST: 트러스 응력 추출 ─────────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "TrussStress",
        "TABLE_TYPE": "TRUSSSTRESS",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["DL(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("TrussStress", {})
print(f"트러스 응력 {len(table.get('DATA', []))}행")
```

---

## 5. Cable Force（索力）<a id="cable-force"></a>

> **功能：** 按 I 端·J 端提取索單元的張力（Tension）和分力（FX/FY/FZ）。按施工階段步驟（`Step`）查詢。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"CABLEFORCE"` | 索構件內力 |

### Response HEAD

- General/Post CS：`["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"]`（後面 4 個 `Tension`·`FX`·`FY`·`FZ` 為 J 端分量）
- 施工階段(Construction Stage)：在 `Step` 之前增加 `Stage` 的 `["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"]`

> ⚠️ 2026-08-26 確認（article id `36010315199001`）：舊版文檔在 General/Post CS 回應範例中錯誤地附帶了 `OPT_CS: true`·`STAGE_STEP: ["nl_001"]`·`LOAD_CASE_NAMES: ["SelfWeight(CS)"]` 請求，導致請求與回應實際上並不匹配（`nl_001` 不是施工階段步驟，而是 Post-CS 非線性步驟的自動標籤）。下方已將兩種場景（General/Post CS、施工階段）拆分為准確的請求/回應配對並予以更正。

### Request / Response JSON

**POST Request Body — General/Post CS**

```json
{
  "Argument": {
    "TABLE_NAME": "CableForce",
    "TABLE_TYPE": "CABLEFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
  }
}
```

**POST Response Body — General/Post CS**

```json
{
  "CableForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "1", "1", "2", "SelfWeight", "nl_001", "27419.266299103001", "-26808.034545985502", "-0.002024057832", "-5757.208365377180", "27431.024313956001", "26808.034545985502", "0.002024057832", "5812.949225142650"]
    ]
  }
}
```

**POST Request Body — 施工階段(Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "CableForce",
    "TABLE_TYPE": "CABLEFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS2:001(last)"]
  }
}
```

**POST Response Body — 施工階段(Construction Stage)**

```json
{
  "CableForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"],
    "DATA": [
      ["1", "1", "1", "2", "Summation", "CS2", "001(last)", "15538.648867201100", "-15187.887452924801", "-0.000971965905", "-3282.938216819810", "15550.520996389199", "15187.887452924801", "0.000971965905", "3338.679076585290"]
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

# ── POST: 케이블 장력 추출 (일반/Post CS) ──────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "CableForce",
        "TABLE_TYPE": "CABLEFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CableForce", {})
for row in table.get("DATA", []):
    print(f"  Cable {row[1]}: Tension(I)={row[6]}")
```

---

## 6. Cable Configuration（索形狀）<a id="cable-configuration"></a>

> **功能：** 提取索單元的形狀資訊（總長度·伸長量·無應力長度·垂度·水平/垂直距離·坡度·斜交角等）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"CABLECONFIG"` | 索形狀 |

### Response HEAD

- General/Post CS：`["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient", "SkewAngle/IEnd", "SkewAngle/JEnd"]`
- 施工階段(Construction Stage)：在 `Step` 之前增加 `Stage`，同時回應中缺少後面的 `SkewAngle/IEnd`·`SkewAngle/JEnd` 2 列 — `["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient"]`（14 列）

> ⚠️ 2026-08-26 確認（article id `36011013418905`）：舊版文檔在 General/Post CS 回應範例中錯誤地附帶了 `OPT_CS: true`·`STAGE_STEP: ["nl_001"]`·`LOAD_CASE_NAMES: ["SelfWeight(CS)"]` 請求，導致請求與回應實際上並不匹配（與第 5 節 Cable Force 的問題相同）。下方已將兩種場景拆分為准確的請求/回應配對並予以更正。施工階段回應完全缺少 `SkewAngle` 2 列，這是原文自身的特殊情況：原文的施工階段 Request Example 在 `COMPONENTS` 中明確請求了 `"IEnd"`/`"JEnd"`，但回應範例中並未體現，屬于自相矛盾。

### Request / Response JSON

**POST Request Body — General/Post CS**

```json
{
  "Argument": {
    "TABLE_NAME": "CableConfig",
    "TABLE_TYPE": "CABLECONFIG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
  }
}
```

**POST Response Body — General/Post CS**

```json
{
  "CableConfig": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient", "SkewAngle/IEnd", "SkewAngle/JEnd"],
    "DATA": [
      ["1", "1", "1", "2", "SelfWeight", "nl_001", "16.511543914801", "0.055076495942", "16.456467418860", "0.004194907068", "16.140012646203", "3.482956316281", "0.215796380872", "12.121120396140", "12.233836223754"]
    ]
  }
}
```

**POST Request Body — 施工階段(Construction Stage)**

```json
{
  "Argument": {
    "TABLE_NAME": "CableConfiguration",
    "TABLE_TYPE": "CABLECONFIG",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS2:001(last)"]
  }
}
```

**POST Response Body — 施工階段(Construction Stage)**

```json
{
  "CableConfiguration": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient"],
    "DATA": [
      ["1", "1", "1", "2", "Summation", "CS2", "001(last)", "16.487684968322", "0.031217549462", "16.456467418860", "0.007390270826", "16.109363292361", "3.511679349731", "0.217989953172"]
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

# ── POST: 케이블 형상 정보 추출 (일반/Post CS) ─────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "CableConfig",
        "TABLE_TYPE": "CABLECONFIG",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SelfWeight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CableConfig", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Cable {d['Elem']}: 전체길이={d['TotalLength']}, 무변형길이={d['UnstrainedLength']}")
```

---

## 7. Cable Efficiency（索效率）<a id="cable-efficiency"></a>

> **功能：** 提取與索單元效率（Efficiency，等效勁度折減指標）相關的值（目前長度·ExA·重量·張力·修正 ExA·效率）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"CABLEEFFIENCY"` | 索效率（保留原文拼寫） |

> **注意：** `TABLE_TYPE` 值按原文 API 為 `"CABLEEFFIENCY"`，是 `EFFIENCY` 而不是 `EFFICIENCY`（拼寫錯誤原樣體現在 API 規格中）。

### Response HEAD

`["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "ChordLength", "ExA", "Weight", "Tension", "ExA(mod)", "Efficiency"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "CableEfficiency",
    "TABLE_TYPE": "CABLEEFFIENCY",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "LOAD_CASE_NAMES": ["SelfWeight(CS)"],
    "OPT_CS": true,
    "STAGE_STEP": ["nl_001"]
  }
}
```

**POST Response Body**

```json
{
  "CableEfficiency": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "ChordLength", "ExA", "Weight", "Tension", "ExA(mod)", "Efficiency"],
    "DATA": [
      ["1", "1", "1", "2", "SelfWeight", "nl_001", "16.511541203676", "8194436.740000000224", "55.740859765477", "27425.145306529499", "8193631.458022129722", "0.999901728209"]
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

# ── POST: 케이블 효율 추출 ─────────────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "CableEfficiency",
        "TABLE_TYPE": "CABLEEFFIENCY",   # 원문 철자 그대로 (EFFIENCY)
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["SelfWeight(CS)"],
        "OPT_CS": True,
        "STAGE_STEP": ["nl_001"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("CableEfficiency", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Cable {d['Elem']}: 효율={d['Efficiency']}")
```

---

## 8. 梁單元內力<a id="beam-force"></a>

> **功能：** 按構件位置（Part）提取梁單元的構件內力/彎矩（軸力·剪力·扭矩·彎矩·雙力矩等）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"BEAMFORCE"` | 梁構件內力（按構件位置） |
| `"BEAMFORCEVBM"` | 梁構件內力（按最大值，View by Max Value） |

> ✅ **2026-09-06 確認已解決**（article id `36011262919705`）：官方 JSON Schema 的 enum 中單獨錯寫為 `"BEAMFORCEBYMAX"`（Request Example 和 Specifications 表原本就是 `"BEAMFORCEVBM"`），已在 2026-09-01 的原文更新中更正 — 複核時原文中 `BEAMFORCEBYMAX` 出現 0 次，enum 為 `["BEAMFORCE", "BEAMFORCEVBM"]`。上表從一開始就以範例和表為准，因此無需修改。

### 構件位置(Parts)指定 — 第 8~12 節通用

`Beam Force`/`Beam Force (Static Prestress)`/`Beam Stress`/`Beam Stress (Equivalent)`/ `Beam Stress (PSC)` 這 5 個表格可通過下方 `PARTS` 參數指定要查詢的構件位置（省略時為全部位置）。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 單元位置編號 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 確認：官方 Specifications 表將取值寫為帶空格的 `"Part I"`/`"Part J"`，JSON Schema 的 `enum` 寫為 `"Part1"`（數字 1，而不是 I），而實際 Request Example 使用的是與二者都不同的無空格 `"PartI"`/`"PartJ"`。上表照搬官方表的寫法，下方範例沿用官方範例的寫法。

### Response HEAD

- `BEAMFORCE`: `["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Bi-Moment", "T-Moment", "W-Moment"]`
- `BEAMFORCEVBM`：在 `Part` 之後增加表示由哪個分量產生最大值的 `Component` 列，並且沒有 Bi/T/W-Moment — `["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

### Request / Response JSON

**POST Request Body — BEAMFORCE**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForce",
    "TABLE_TYPE": "BEAMFORCE",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "TO": "1 to 10" },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"]
  }
}
```

**POST Response Body — BEAMFORCE**

```json
{
  "BeamForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Bi-Moment", "T-Moment", "W-Moment"],
    "DATA": [
      ["1", "1", "Selfweight", "I", "0.0000", "0.0000", "12.5000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000"],
      ["2", "1", "Selfweight", "J", "0.0000", "0.0000", "-12.5000", "0.0000", "25.0000", "0.0000", "0.0000", "0.0000", "0.0000"]
    ]
  }
}
```

**POST Request Body — BEAMFORCEVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForceViewByMaxValue",
    "TABLE_TYPE": "BEAMFORCEVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [2833] },
    "LOAD_CASE_NAMES": ["STLENV_STR(CB:max)", "STLENV_STR(CB:min)"],
    "PARTS": ["PartI", "PartJ"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]
  }
}
```

**POST Response Body — BEAMFORCEVBM(View by Max Value)**

```json
{
  "BeamForceViewByMaxValue": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "2833", "STLENV_STR(max)", "I[781]", "Axial", "182.614058593750", "0.041735554695", "6.277819091797", "0.006796598315", "21.295148437500", "0.051163814545"],
      ["2", "2833", "STLENV_STR(max)", "I[781]", "Shear-y", "180.999328125000", "0.041774380684", "6.222307861328", "0.006750476599", "21.106847412109", "0.051366916656"]
    ]
  }
}
```

> ⚠️ 2026-08-26 確認：`ITEM_TO_DISPLAY`（`BEAMFORCEVBM` 專用，enum：`Axial`/`Shear-y`/`Shear-z`/ `Torsion`/`Moment-y`/`Moment-z`）在舊版文檔中缺失 — 該字段用于指定計算最大值的目標分量，與所顯示的 `Component` 值對應。

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 1~10번 보 요소의 부재력 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamForce",
        "TABLE_TYPE": "BEAMFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "NODE_ELEMS": {"TO": "1 to 10"},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamForce", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} ({d['Part']}): Moment-y={d['Moment-y']}")
```

---

## 9. Beam Force (Static Prestress)（梁構件內力（靜力預力））<a id="beam-force-static-prestress"></a>

> **功能：** 提取靜力預力（Static Prestress）載重下的梁構件內力。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"BEAMFORCESTP"` | 梁構件內力（靜力預力） |

> ✅ **2026-09-06 確認已解決**（article id `36011373070745`）：官方 JSON Schema enum 中單獨錯寫為 `"BEAMFORCESIP"`（Request Example 和 Specifications 表原本就是 `"BEAMFORCESTP"`），已在 2026-09-01 的原文更新中更正 — 複核時原文中 `BEAMFORCESIP` 出現 0 次，`BEAMFORCESTP` 出現 3 次。上表無需修改。`PARTS`（參見第 8 節通用參數，取值例：`"PartI"`/`"PartJ"`）也適用于該表格，但舊版中缺失。

### Response HEAD

`["Index", "Elem", "Load", "Part", "Type", "Axial", "Shear-z", "Moment-y"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForcePS",
    "TABLE_TYPE": "BEAMFORCESTP",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "Type", "Axial", "Shear-z", "Moment-y"],
    "LOAD_CASE_NAMES": ["Prestress(ST)"],
    "PARTS": ["PartI", "PartJ"]
  }
}
```

**POST Response Body**

```json
{
  "BeamForcePS": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Type", "Axial", "Shear-z", "Moment-y"],
    "DATA": [
      ["1", "1", "Prestress", "I", "Pre", "-1200.0000", "50.0000", "0.0000"]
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

# ── POST: 정적 프리스트레스 보 부재력 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamForcePS",
        "TABLE_TYPE": "BEAMFORCESTP",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "LOAD_CASE_NAMES": ["Prestress(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamForcePS", {})
print(f"프리스트레스 부재력 {len(table.get('DATA', []))}행")
```

---

## 10. Beam Stress（梁應力）<a id="beam-stress"></a>

> **功能：** 提取梁單元的應力（軸嚮應力·剪應力·彎曲應力·組合應力）。支持包含第 7 自由度（翹曲，Warping）的選項。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"BEAMSTRESS"` | 梁應力 |
| `"BEAMSTRESS7DOF"` | 梁應力（包含第 7 自由度 – Warping） |
| `"BEAMSTRESSVBM"` | 梁應力（按最大值，View by Max Value） |

> ⚠️ 2026-08-26 確認（article id `36011455813273`）：`BEAMSTRESSVBM` 在舊版文檔中缺失 — 官方 JSON Schema 的 enum 中沒有該值，但 Specifications 表和完整的 Request/Response 範例均存在，因此判斷其為真實存在的值並予以補充（Schema 滯後于範例和表的案例）。

### 構件位置·斷面位置（Parts / Section Position）指定

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 單元位置編號 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | [Beam Stress - 7th DOF] Section Position · "Pos-1" · "Pos-2" · "Pos-3" · "Pos-4" · "Max" | `"SECTION_POSITION"` | Array [String] | All | Optional |
| 13 | Select Component · Beam Stress / "Axial" / "Shear-y" / "Shear-z" / "Bend(+y)" / "Bend(-y)" / "Bend(+z)" / "Bend(-z)" | `"ITEM_TO_DISPLAY"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 確認：上述 3 個參數（`PARTS`/`SECTION_POSITION`/`ITEM_TO_DISPLAY`）在舊版文檔中均缺失。

### 施工階段(Construction Stage)專用參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 啟用 - 施工階段步驟 | `"OPT_CS"` | Boolean | `false`（按表格寫法） | Optional |
| 2 | [Construction Stage] Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |

> ⚠️ 2026-08-30 定期檢查確認（article id `36011455813273`，原文更新于 2026-08-27）：原文已新增/補充 `BEAMSTRESS`· `BEAMSTRESS7DOF` 的施工階段(CS)查詢範例，但舊版文檔未體現 — 通過 `OPT_CS`/`STAGE_STEP`（通用參數）按施工階段步驟查詢結果，而 `BEAMSTRESSVBM` 在原文中沒有 CS 專用範例（僅有非 CS 範例）。

### Response HEAD

- `BEAMSTRESS`：`["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"]`（查詢施工階段時在 `Load` 之後增加 `Stage`/`Step`）
- `BEAMSTRESSVBM`：除在 `Part` 之後增加 `Component` 列外，與 `BEAMSTRESS` 相同 — `["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"]`
- `BEAMSTRESS7DOF`：結構完全不同 — `["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"]`（查詢施工階段時在 `Load` 之後增加 `Stage`/`Step`）

> ⚠️ 2026-08-26 確認：舊版文檔只標註了單一 HEAD，容易讓人誤以為 `BEAMSTRESS7DOF` 與 `BEAMSTRESS` 使用相同的 HEAD；實際上它使用第 7 自由度專用列（`SectionPosition`、`Sax(Warping)`、`Ssy/Ssz(Mt/Mw)`、`Cb(Ssy/Ssz)`），是獨立的結構，現已明確說明。

### Request / Response JSON

**POST Request Body — BEAMSTRESS(General)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress",
    "TABLE_TYPE": "BEAMSTRESS",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)"],
    "NODE_ELEMS": { "TO": "1 to 10" },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"]
  }
}
```

**POST Response Body — BEAMSTRESS(General)**

```json
{
  "BeamStress": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "DATA": [
      ["1", "1", "Selfweight", "I", "0.0000", "0.0000", "1250.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000", "0.0000"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS(施工階段)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress",
    "TABLE_TYPE": "BEAMSTRESS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Stage", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "PARTS": ["PartI", "PartJ"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS3:001(first)", "CS3:002(last)"]
  }
}
```

**POST Response Body — BEAMSTRESS(施工階段)**

```json
{
  "BeamStress": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Stage", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "DATA": [
      ["1", "1", "Summation", "CS3", "001(first)", "I[1]", "-0.774105629705", "0.000000000000", "-0.633378895214", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-0.774105629705", "-0.774105629705", "-0.774105629705", "-0.774105629705", "-0.774105629705"],
      ["2", "1", "Summation", "CS3", "001(first)", "J[2]", "-0.787581597130", "0.000000000000", "-0.510199230117", "0.000000000000", "0.000000000000", "-1.517545803005", "1.519418342486", "-2.328225752254", "-2.282028873379", "-2.328225752254", "0.754933827124", "0.708739639195"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS7DOF(General)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress(7thDOF)",
    "TABLE_TYPE": "BEAMSTRESS7DOF",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["EccentricLoads(ST)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Pos-1", "Max"]
  }
}
```

**POST Response Body — BEAMSTRESS7DOF(General)**

```json
{
  "BeamStress(7thDOF)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "DATA": [
      ["1", "1", "EccentricLoads", "I[1]", "Pos-1", "0.000000000000", "-0.000769832639", "0.014441854460", "-0.000722966974", "0.009767207099", "0.013672021820", "0.009044240125"],
      ["2", "1", "EccentricLoads", "I[1]", "Max", "0.000000000000", "-0.000769832639", "0.014441854460", "-0.000722966974", "0.009767207099", "0.013672021820", "0.009044240125"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS7DOF(施工階段)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress(7thDOF)",
    "TABLE_TYPE": "BEAMSTRESS7DOF",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Stage", "Step", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["Summation(CS)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Pos-1", "Max"],
    "OPT_CS": true,
    "STAGE_STEP": ["CS3:001(first)", "CS3:002(last)"]
  }
}
```

**POST Response Body — BEAMSTRESS7DOF(施工階段)**

```json
{
  "BeamStress(7thDOF)": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Stage", "Step", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"],
    "DATA": [
      ["1", "1", "Summation", "CS3", "001(first)", "I[1]", "Pos-1", "0.000000000000", "-0.202862111996", "69.145522875219", "-0.190512326587", "46.763983379006", "68.942660763224", "46.573471052419"],
      ["2", "1", "Summation", "CS3", "001(first)", "I[1]", "Max", "0.000000000000", "-0.202862111996", "69.145522875219", "-0.190512326587", "46.763983379006", "68.942660763224", "46.573471052419"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESSVBM(View by Max Value)**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStressViewByMaxValue",
    "TABLE_TYPE": "BEAMSTRESSVBM",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "NODE_ELEMS": { "KEYS": [2833] },
    "LOAD_CASE_NAMES": ["STLENV_SER(CB:max)", "STLENV_SER(CB:min)"],
    "PARTS": ["PartI", "PartJ"],
    "ITEM_TO_DISPLAY": ["Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)"]
  }
}
```

**POST Response Body — BEAMSTRESSVBM(View by Max Value)**

```json
{
  "BeamStressViewByMaxValue": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"],
    "DATA": [
      ["1", "2833", "STLENV_SER(max)", "I[781]", "Axial", "14501.204492710700", "10.364105217203", "1287.477776027480", "-190.557266825830", "190.557266825830", "-12261.744480687799", "32108.382246495301", "46800.144006031900", "2430.017278848780", "2048.902745197120", "46419.029472380200", "46800.144006031900"]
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

# ── POST: 보 응력 추출 (7th DOF 포함 시 TABLE_TYPE=BEAMSTRESS7DOF) ─
payload = {
    "Argument": {
        "TABLE_NAME": "BeamStress",
        "TABLE_TYPE": "BEAMSTRESS",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "NODE_ELEMS": {"TO": "1 to 10"},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamStress", {})
print(f"보 응력 {len(table.get('DATA', []))}행")
```

---

## 11. Beam Stress (Equivalent)（梁等效應力）<a id="beam-stress-equivalent"></a>

> **功能：** 提取梁單元的等效應力（Equivalent，按斷面位置的詳細應力 – 正應力·剪應力·Von-Mises·最大剪應力·主應力）。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"BEAMSTRESSDETAIL"` | 梁等效應力（詳細） |

### 構件位置·斷面位置（Parts / Section Position）指定

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 單元位置編號 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | Section Position · Beam Stress (Equivalent) / "Maximum" / "1"~"28" | `"SECTION_POSITION"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 確認（article id `36011572000153`）：`PARTS`·`SECTION_POSITION` 在舊版文檔中均缺失。請注意，`SECTION_POSITION` 的取值體系與第 10 節（Beam Stress）`BEAMSTRESS7DOF` 的 `"Pos-1"`~`"Pos-4"`/`"Max"` 不同，是該表格專用的編號（`"1"`~`"28"`）/`"Maximum"` 體系。

### Response HEAD

`["Index", "Elem", "Load", "Part", "SectionPosition", "Normal", "Tau_xy", "Tau_xz", "Von-Mises", "Max-Shear", "Princ.(max)", "Princ.(min)"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStressEq",
    "TABLE_TYPE": "BEAMSTRESSDETAIL",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Normal", "Tau_xy", "Tau_xz", "Von-Mises", "Max-Shear", "Princ.(max)", "Princ.(min)"],
    "NODE_ELEMS": { "KEYS": [32] },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Maximum", "12"]
  }
}
```

**POST Response Body**

```json
{
  "BeamStressEq": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Normal", "Tau_xy", "Tau_xz", "Von-Mises", "Max-Shear", "Princ.(max)", "Princ.(min)"],
    "DATA": [
      ["1", "32", "Selfweight", "I", "1", "0.0000", "0.0000", "1250.0000", "2165.0635", "1250.0000", "1250.0000", "-1250.0000"]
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

# ── POST: 보 등가 응력(상세) 추출 ──────────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamStressEq",
        "TABLE_TYPE": "BEAMSTRESSDETAIL",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [32]},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamStressEq", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} 위치{d['SectionPosition']}: Von-Mises={d['Von-Mises']}")
```

---

## 12. Beam Stress (PSC)（PSC 梁應力）<a id="beam-stress-psc"></a>

> **功能：** 按分量（軸力·彎矩·預力筋·合計·剪力·扭轉·主應力等）詳細提取 PSC（預力混凝土）梁單元的應力。支持包含第 7 自由度的選項。

### `TABLE_TYPE`

| 值 | 說明 |
|----|------|
| `"BEAMSTRESSPSC"` | PSC 梁應力 |
| `"BEAMSTRESS7DOFPSC"` | PSC 梁應力（包含第 7 自由度 – Warping） |

### 構件位置·斷面位置（Parts / Section Position）指定

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 單元位置編號 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | Section Position · Beam Stress - PSC / "Pos-1" ~ "Pos-10" / "Max" / "Min" / "All" | `"SECTION_POSITION"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 確認（article id `36011704177561`）：`PARTS`·`SECTION_POSITION` 在舊版文檔中均缺失。`SECTION_POSITION` 在官方 Specifications 表中為 `"Pos-1"` ~ `"Pos-10"`，而 JSON Schema 的 `enum` 為 `"Pos-1"` ~ `"Pos-16"`。上表的說明照搬官方表。

### Response HEAD

- `BEAMSTRESSPSC`: `["Index", "Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Moment-z)", "Sig-xx(Bar)", "Sig-xx(Summation)", "Sig-zz", "Sig-xz(shear)", "Sig-xz(torsion)", "Sig-xz(bar)", "Sig-Is(shear)", "Sig-Is(shear+torsion)", "Sig-Ps(Max)", "Sig-Ps(Min)"]`
- `BEAMSTRESS7DOFPSC`：結構完全不同 — `["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"]`

> ⚠️ 2026-08-26 確認：`BEAMSTRESS7DOFPSC` 與第 10 節 `BEAMSTRESS7DOF` 概念相似（同為 Sax/Ssy/Ssz 結構），但最後兩列的名稱不是 `Cb(Ssy)`/`Cb(Ssz)`，而是 `Combined(Ssy)`/ `Combined(Ssz)`，寫法不同 — 判斷為原文中分别撰寫的兩篇文章之間命名不一致（與其說是錯誤，不如說是資訊性記錄）。

### Request / Response JSON

**POST Request Body — BEAMSTRESSPSC**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStressPSC",
    "TABLE_TYPE": "BEAMSTRESSPSC",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Scientific", "PLACE": 4 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Summation)", "Sig-Ps(Max)", "Sig-Ps(Min)"],
    "NODE_ELEMS": { "TO": "1 to 5" },
    "LOAD_CASE_NAMES": ["Selfweight(ST)"]
  }
}
```

**POST Response Body — BEAMSTRESSPSC**

```json
{
  "BeamStressPSC": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Moment-z)", "Sig-xx(Bar)", "Sig-xx(Summation)", "Sig-zz", "Sig-xz(shear)", "Sig-xz(torsion)", "Sig-xz(bar)", "Sig-Is(shear)", "Sig-Is(shear+torsion)", "Sig-Ps(Max)", "Sig-Ps(Min)"],
    "DATA": [
      ["1", "1", "Selfweight", "I", "1", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00", "0.000e+00"]
    ]
  }
}
```

**POST Request Body — BEAMSTRESS7DOFPSC**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamStress(7thDOF)(PSC)",
    "TABLE_TYPE": "BEAMSTRESS7DOFPSC",
    "UNIT": { "FORCE": "N", "DIST": "mm" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"],
    "NODE_ELEMS": { "KEYS": [1] },
    "LOAD_CASE_NAMES": ["EccentricLoads(ST)"],
    "PARTS": ["PartI", "PartJ"],
    "SECTION_POSITION": ["Pos-7", "All"]
  }
}
```

**POST Response Body — BEAMSTRESS7DOFPSC**

```json
{
  "BeamStress(7thDOF)(PSC)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"],
    "DATA": [
      ["1", "1", "EccentricLoads", "I[1]", "Pos-7", "0.000000000000", "-0.000020377582", "-0.000013533950", "-0.023715019562", "-0.006463496296", "-0.000033911532", "-0.030178515858"],
      ["2", "1", "EccentricLoads", "I[1]", "All", "0.000000000000", "-0.023715019562", "-0.023273488440", "0.023715021748", "-0.015750538530", "-0.039465558092", "-0.039465558092"]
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

# ── POST: PSC 보 응력 추출 (7th DOF 포함 시 BEAMSTRESS7DOFPSC) ─────
payload = {
    "Argument": {
        "TABLE_NAME": "BeamStressPSC",
        "TABLE_TYPE": "BEAMSTRESSPSC",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Scientific", "PLACE": 4},
        "NODE_ELEMS": {"TO": "1 to 5"},
        "LOAD_CASE_NAMES": ["Selfweight(ST)"]
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("BeamStressPSC", {})
head = table.get("HEAD", [])
for row in table.get("DATA", []):
    d = dict(zip(head, row))
    print(f"  Elem {d['Elem']} 위치{d['SectionPosition']}: 합계응력={d['Sig-xx(Summation)']}")
```

---

## 13. Concurrent Joint Force（同時節點力）<a id="concurrent-joint-force"></a>

> **功能：** 針對指定反力節點（`NODE_KEY`）的反力分量達到極值（max/min）的時刻，將指定載重狀況列表的節點力作為同時（concurrent）值提取。主要與移動載重（Moving Load）分析中 `(MV:max)` / `(MV:min)` 系列載重狀況一起使用。

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"CONCURRENT_JOINT_FORCE"` | 同時節點力(Concurrent Joint Force) |

> ⚠️ 2026-08-26 確認（article id `59520540732185`）：該表格不使用通用參數表（上文“通用 Request 結構及參數”），而是擁有**自己獨立的 Schema**，官方 JSON Schema 中設置了 `"additionalProperties": false`，因此通用項中的 `NODE_ELEMS`/`OPT_CS`/`STAGE_STEP` **在該表格中不存在，也無法使用**（發送時可能被拒絕）。允許的字段僅有 `TABLE_TYPE`/`LOAD_CASE_NAMES`/`TABLE_NAME`/`EXPORT_PATH`/`UNIT`/`STYLES`/`COMPONENTS`/ `ADDITIONAL` 8 個。此外，與其他 12 個表格不同（通用表中為 Optional，預設 All），`LOAD_CASE_NAMES` 包含在官方 Schema 的 `required` 中，因此為 **Required**。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Load Case Names | `"LOAD_CASE_NAMES"` | Array [String] | — | **Required** |
| 2 | [General] ADDITIONAL | `"ADDITIONAL"` | Object | — | **Required** |
| 2-1 | └ 反力節點基准設置 | `ADDITIONAL.SET_REACTION_PARAMS` | Object | — | **Required** |
| 2-1-1 | 　└ 反力節點 ID | `SET_REACTION_PARAMS.NODE_KEY` | Integer | — | **Required** |
| 2-1-2 | 　└ 是否使用反力分量，6 位數字(0/1)，順序 Fx·Fy·Fz·Mx·My·Mz | `SET_REACTION_PARAMS.COMPONENT` | String | — | **Required** |

### Response HEAD

回應 `HEAD` 在預設的 `"Index"`/`"Elem."`/`"Load"` 3 列之後，依次拼接 13 列的塊：`"Elem./Component"` + `9[J]/Fx`~ `10[I]/Mz`（反力節點兩側相鄰的兩個單元 × 6 個分量 = 12 列），該塊**按反力分量的個數（Fx/Fy/Fz/Mx/My/Mz 最多 6 個）**重複。

`DATA` **按單元每個單元一行**（與舊版文檔相反）— 節點兩側的兩個單元（`9[J]`、`10[I]`）各佔一行，每行中上述 13 列的塊按反力分量（Fx/Fy/Fz/Mx/My/Mz）的個數重複（每個塊的第一格為 `"Fx"`~`"Mz"` 標籤，其餘 12 格為該分量達到極值時刻的同時節點力）。

> ⚠️ 2026-08-26 確認：舊版文檔對該結構的說明是反的（“每個分量一行，按單元重複塊”）— 實際如上所述，是每個單元一行，按分量重複塊。下方範例直接照搬官方範例（選擇 1 個載重狀況 × 6 個反力分量時為 81 列：`Index`/`Elem.`/`Load` 3 列 + 13 列 × 6 個塊）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "CONCURRENT_JOINT_FORCE",
    "LOAD_CASE_NAMES": ["case_01(MV:max)"],
    "TABLE_NAME": "Concurrent Joint Forces",
    "ADDITIONAL": {
      "SET_REACTION_PARAMS": {
        "NODE_KEY": 10,
        "COMPONENT": "111111"
      }
    },
    "UNIT": { "FORCE": "KN", "DIST": "M" }
  }
}
```

**POST Response Body**

```json
{
  "Concurrent Joint Forces": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index", "Elem.", "Load",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz",
      "Elem./Component", "9[J]/Fx", "9[J]/Fy", "9[J]/Fz", "9[J]/Mx", "9[J]/My", "9[J]/Mz", "10[I]/Fx", "10[I]/Fy", "10[I]/Fz", "10[I]/Mx", "10[I]/My", "10[I]/Mz"
    ],
    "DATA": [
      [
        "1", "9[J]", "case_01(max)",
        "Fx", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fy", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fz", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000",
        "Mx", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000",
        "My", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000",
        "Mz", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"
      ],
      [
        "2", "10[I]", "case_01(max)",
        "Fx", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fy", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000",
        "Fz", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000", "0.000000000000", "0.000000000000", "437.017000000000", "-558.415000000000", "938.805000000000", "0.000000000000",
        "Mx", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-41.903300000000", "216.858000000000", "190.624000000000", "0.000000000000",
        "My", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000", "0.000000000000", "0.000000000000", "399.782000000000", "-422.014000000000", "1067.630000000000", "0.000000000000",
        "Mz", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000"
      ]
    ]
  }
}
```

> ⚠️ 2026-08-26 確認：官方 Response Example 雖然與上述請求（`TABLE_NAME: "Concurrent Joint Forces"`）配對，但回應最上層的鍵不是請求的 `TABLE_NAME`，而是字面值 `"empty"`（`{"empty": {...}}`）。這與本章其他所有表格及通用 Response 結構（`{"<TABLE_NAME>": {...}}`）的慣例不符，無法判斷這是原文撰寫時未替換為實際值的複製粘貼失誤，還是僅該端點的特殊意圖，因此上述範例按慣例保留了 `"Concurrent Joint Forces"` 鍵。

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 반력 절점 10의 극값 시점 동시 절점력 추출 ──────────────────
payload = {
    "Argument": {
        "TABLE_TYPE": "CONCURRENT_JOINT_FORCE",
        "TABLE_NAME": "Concurrent Joint Forces",
        "LOAD_CASE_NAMES": ["case_01(MV:max)"],
        "ADDITIONAL": {
            "SET_REACTION_PARAMS": {"NODE_KEY": 10, "COMPONENT": "111111"}
        },
        "UNIT": {"FORCE": "KN", "DIST": "M"}
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get("Concurrent Joint Forces", {})
print(f"동시 절점력 {len(table.get('DATA', []))}행")
```

---

## 14. Castellated Beam Force（蜂窩梁構件內力）<a id="castellated-beam-force"></a>

> **功能：** 按構件位置（I 端、腹板開孔、J 端）提取蜂窩梁（Castellated）單元的剪力（Shear-z）·彎矩（Moment-y）。（2026-11-30 官方新增，[Castellated Beam Force - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/64860454342425)）

### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"CASTELLATEDBEAMFORCE"` | Castellated Beam - Beam Force |

> 該表格的官方 Schema 中沒有 `ADDITIONAL`，且 `PARTS` 值（`"Part i"`/`"Part n"`/`"Part j"`）和 `NODE_ELEMS` 預設值（All castellated elements）與其他梁表格不同，因此不使用上方的通用表，而是照搬下方的官方 Specifications 表。斷面組通過 [`/db/CSGR`](.././103_DB_Properties.md#db-csgr) 定義。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 請求物件。其字段列于下表。 | `"Argument"` | object | - | **Required** |
| 1 | 表格名稱 | `"TABLE_NAME"` | string | "empty" | Optional |
| 2 | 結果表格類型 · Castellated Beam - Beam Force: "CASTELLATEDBEAMFORCE" | `"TABLE_TYPE"` | string (enum) | - | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | 回應單位設置 | `"UNIT"` | object | Model unit | Optional |
| (1) | └ 力 匹配: 不區分大小寫 · kgf: "KGF" · tonf: "TONF" · N: "N" · kN: "KN" · lbf: "LBF" · kips: "KIPS" | `"FORCE"` | string (enum) | - | Optional |
| (2) | └ 長度 匹配: 不區分大小寫 · mm: "MM" · cm: "CM" · m: "M" · in: "IN" · ft: "FT" | `"DIST"` | string (enum) | - | Optional |
| (3) | └ 熱量 匹配: 不區分大小寫 · cal: "CAL" · kcal: "KCAL" · J: "J" · Btu: "BTU" · kJ: "KJ" | `"HEAT"` | string (enum) | - | Optional |
| (4) | └ 溫度 匹配: 不區分大小寫 · 攝氏: "C" · 華氏: "F" | `"TEMP"` | string (enum) | - | Optional |
| 5 | 回應數字格式 | `"STYLES"` | object | - | Optional |
| (1) | └ 數字格式 匹配: 不區分大小寫 · 預設: "Default" · 固定: "Fixed" · 科學: "Scientific" · 通用: "General" | `"FORMAT"` | string (enum) | - | Optional |
| (2) | └ 小數位數 | `"PLACE"` | integer | - | Optional |
| 6 | 結果表格成分 匹配: 不區分大小寫，忽略空格 · 蜂窩梁斷面組: "Section Group" · 單元: "Elem" · 載重: "Load" · 施工階段: "Stage" 當 OPT_CS = true 時 · 步驟: "Step" 當 OPT_CS = true，或存在非線性、Pushover 或時程結果時 · 位置(I, n/m, J): "Part" · 距構件 i 端的距離: "Distance" · 剪力-z: "Shear-z" · 彎矩-y: "Moment-y" | `"COMPONENTS"` | array [string] | All | Optional |
| 7 | 單元號輸入 | `"NODE_ELEMS"` | object | All castellated elements | Optional |
| (1) | └ 逐個指定 ID 當未發送 TO 和 STRUCTURE_GROUP_NAME 時 | `"KEYS"` | array [integer] | - | Optional |
| (2) | └ 指定 ID 範圍 格式: \<first\>to\<last\>（例: "1to5"） 當未發送 KEYS 和 STRUCTURE_GROUP_NAME 時 | `"TO"` | string | - | Optional |
| (3) | └ 指定結構群組名稱 當未發送 KEYS 和 TO 時 | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |
| 8 | 載重名稱與類型 匹配: 不區分大小寫，忽略空格 · 靜力載重狀況: "\<Name\>(ST)" 當 OPT_CS 不為 true 時 · 施工階段載重狀況: "\<Name\>(CS)" 當 OPT_CS = true 時 · 反應譜載重狀況: "\<Name\>(RS)" · 時程載重狀況(全部): "\<Name\>(TH:all)" · 時程載重狀況(最大): "\<Name\>(TH:max)" · 時程載重狀況(最小): "\<Name\>(TH:min)" · 移動載重狀況(全部): "\<Name\>(MV:all)" · 移動載重狀況(最大): "\<Name\>(MV:max)" · 移動載重狀況(最小): "\<Name\>(MV:min)" · 沉陷載重狀況(全部): "\<Name\>(SM:all)" · 沉陷載重狀況(最大): "\<Name\>(SM:max)" · 沉陷載重狀況(最小): "\<Name\>(SM:min)" · 載重組合: "\<Name\>(CB)" 當 OPT_CS 不為 true 時 · 載重組合(全部): "\<Name\>(CB:all)" 當 OPT_CS 不為 true 時 · 載重組合(最大): "\<Name\>(CB:max)" 當 OPT_CS 不為 true 時 · 載重組合(最小): "\<Name\>(CB:min)" 當 OPT_CS 不為 true 時 · 包絡(全部): "\<Name\>(EN:all)" 當 OPT_CS 不為 true 時 · 包絡(最大): "\<Name\>(EN:max)" 當 OPT_CS 不為 true 時 · 包絡(最小): "\<Name\>(EN:min)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBS)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBC)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBR)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBF)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBA)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBSC)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBCFS)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBSM)" 當 OPT_CS 不為 true 時 · "\<Name\>(CBLN)" 當 OPT_CS 不為 true 時 · "\<Name\>(BF)" · "\<Name\>(ES)" 當 OPT_CS 不為 true 時 · "\<Name\>(NES)" 當 OPT_CS 不為 true 時 · "\<Name\>(GI)" · "\<Name\>(GI:all)" · "\<Name\>(GI:max)" · "\<Name\>(GI:min)" | `"LOAD_CASE_NAMES"` | array [string] | All | Optional |
| 9 | 位置 匹配: 不區分大小寫，忽略空格 · 構件 I 端: "Part i" · 腹板開孔: "Part n" · 構件 J 端: "Part j" | `"PARTS"` | array [string] | All | Optional |
| 10 | 啟用 - 施工階段步驟 · 第一個施工階段(施工階段結果): true · 最終階段(施工完成後結果): false | `"OPT_CS"` | boolean (enum) | Current stage | Optional |
| 11 | 施工階段步驟名稱 格式: \<Stage Name\>:\<Step Name\>（例: "CS3:001(first)", "Min/Max:max"） 匹配: 不區分大小寫，忽略空格 當 OPT_CS = true 時 | `"STAGE_STEP"` | array [string] | All | Optional |

### Response HEAD

`["Index", "Section Group", "Elem", "Load", "Part", "Distance", "Shear-z", "Moment-y"]`

### Request / Response JSON

**POST Request Body — 單元、載重狀況和位置**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "NODE_ELEMS": { "KEYS": [3] },
    "LOAD_CASE_NAMES": ["DEAD(ST)", "HLOAD(ST)"],
    "PARTS": ["Part i", "Part j"]
  }
}
```

**POST Response Body — 單元、載重狀況和位置**

```json
{
  "empty": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Section Group", "Elem", "Load", "Part", "Distance", "Shear-z", "Moment-y"],
    "DATA": [
      ["1", "-", "3", "DEAD", "I", "0.00", "-14.00", "-5.60"],
      ["2", "-", "3", "DEAD", "J", "2.80", "14.00", "-5.60"],
      ["3", "-", "3", "HLOAD", "I", "0.00", "59.57", "83.40"],
      ["4", "-", "3", "HLOAD", "J", "2.80", "59.57", "-83.40"]
    ]
  }
}
```

**POST Request Body — 全部蜂窩梁單元和組**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "LOAD_CASE_NAMES": ["DEAD(ST)"],
    "PARTS": ["Part i", "Part j"]
  }
}
```

**POST Request Body — 選定列**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "LOAD_CASE_NAMES": ["DEAD(ST)"],
    "PARTS": ["Part i"],
    "COMPONENTS": ["Elem", "Load", "Part", "Moment-y"]
  }
}
```

**POST Request Body — 施工階段步驟**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "OPT_CS": true,
    "NODE_ELEMS": { "KEYS": [3] },
    "STAGE_STEP": ["CS3: 001 (last)"]
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "YOUR_API_KEY", "Content-Type": "application/json"}

payload = {
    "Argument": {
        "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
        "NODE_ELEMS": {"KEYS": [3]},
        "LOAD_CASE_NAMES": ["DEAD(ST)", "HLOAD(ST)"],
        "PARTS": ["Part i", "Part j"],
    }
}
resp = requests.post(f"{BASE_URL}/post/TABLE", headers=HEADERS, json=payload)
table = resp.json().get("empty", {})
print(f"캐스텔레이티드 보 부재력 {len(table.get('DATA', []))}행")
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下是在分析執行後批量提取反力·位移·構件內力·應力的工作流。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

def get_result(table_type, name, load_cases, extra=None):
    """해석 결과 테이블 추출 공통 함수"""
    arg = {
        "TABLE_NAME": name,
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "LOAD_CASE_NAMES": load_cases
    }
    if extra:
        arg.update(extra)
    resp = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    return resp.json().get(name, {})

# ── STEP 1: 지점 반력 (전역) ───────────────────────────────────────
reac = get_result("REACTIONG", "Reaction", ["DL(ST)"])
print(f"STEP1 반력 {len(reac.get('DATA', []))}행")

# ── STEP 2: 절점 변위 (전역) ───────────────────────────────────────
disp = get_result("DISPLACEMENTG", "Disp", ["DL(ST)"])
print(f"STEP2 변위 {len(disp.get('DATA', []))}행")

# ── STEP 3: 트러스 부재력·응력 ─────────────────────────────────────
tf = get_result("TRUSSFORCE", "TrussF", ["DL(ST)"])
ts = get_result("TRUSSSTRESS", "TrussS", ["DL(ST)"])
print(f"STEP3 트러스: 부재력 {len(tf.get('DATA', []))}, 응력 {len(ts.get('DATA', []))}")

# ── STEP 4: 보 부재력·응력 (1~10번 요소) ───────────────────────────
bf = get_result("BEAMFORCE", "BeamF", ["DL(ST)"], extra={"NODE_ELEMS": {"TO": "1 to 10"}})
bs = get_result("BEAMSTRESS", "BeamS", ["DL(ST)"], extra={"NODE_ELEMS": {"TO": "1 to 10"}})
print(f"STEP4 보: 부재력 {len(bf.get('DATA', []))}, 응력 {len(bs.get('DATA', []))}")

# ── STEP 5: 케이블 장력 (시공단계) ─────────────────────────────────
cf = get_result("CABLEFORCE", "CableF", ["SelfWeight(CS)"],
                extra={"OPT_CS": True, "STAGE_STEP": ["nl_001"]})
print(f"STEP5 케이블 장력 {len(cf.get('DATA', []))}행")
```
