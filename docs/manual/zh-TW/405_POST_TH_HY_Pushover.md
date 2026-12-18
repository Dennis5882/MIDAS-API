# 405. POST – TH / HY / Pushover Result Tables（時程·水化熱·Pushover 結果表）

> **非官方參考譯文**，原文為 [405_POST_TH_HY_Pushover.md](../405_POST_TH_HY_Pushover.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涵蓋**時程（Time History）· 水化熱（Heat of Hydration）· Pushover** 分析結果，共包含 **33 個端點**。與前面的第 402~404 章不同，本部分的端點分屬 **5 個組**，因此各組的請求結構不同。

> 2026-12-17 整理：按照官方目錄分類，水化熱結果**顯示**（`view/RESULTGRAPHIC`）已移至[第 302 章第 29~33 節](.././302_VIEW_ResultGraphic.md#hydration-result-common)，時程智能圖表（`db/THR*`）和水化熱結果圖表（`db/HHND`）已移至[第 114 章第 5~9 節](.././114_DB_Bridge.md#th-smart-graph-common)。其餘的組重新整理為 C（時程結果表）·D（Fiber Section）·E（水化熱結果表）。

| 組 | 內容 | 通用 URI | 方法 | 端點數 |
|------|------|----------|--------|:---:|
| **A** | 時程 / Pushover 文本結果 | `POST {base url}/post/TEXT` | `POST` | 10 |
| **B** | 非彈性鉸（Inelastic Hinge）時程結果表 | `POST {base url}/post/TABLE` | `POST` | 9 |
| **C** | 時程結果表 | `POST {base url}/post/TABLE` | `POST` | 4 |
| **D** | Fiber Section 時程結果表 | `POST {base url}/post/TABLE` | `POST` | 5 |
| **E** | 水化熱結果表 | `POST {base url}/post/TABLE` | `POST` | 5 |

### 全部端點彙總（33 個）<a id="endpoints"></a>

| # | 節 | 端點（標題） | 組 | URI | 方法 |
|---|-----|------------------|:---:|-----|--------|
| 1 | [A-1](#time-history-text-node-results) | Time History Text – Node Results | A | `post/TEXT` | POST |
| 2 | [A-2](#time-history-text-element-result-truss-beam-plane-stress-strain-solid) | TH Text – Element (Truss/Beam/Plane/Solid) | A | `post/TEXT` | POST |
| 3 | [A-3](#time-history-text-element-result-plate) | TH Text – Element (Plate) | A | `post/TEXT` | POST |
| 4 | [A-4](#time-history-text-element-result-wall) | TH Text – Element (Wall) | A | `post/TEXT` | POST |
| 5 | [A-5](#time-history-text-general-link-result) | TH Text – General Link | A | `post/TEXT` | POST |
| 6 | [A-6](#pushover-text-displacement) | Pushover Text – Displacement | A | `post/TEXT` | POST |
| 7 | [A-7](#pushover-text-element-result-beam-truss) | Pushover Text – Element (Beam, Truss) | A | `post/TEXT` | POST |
| 8 | [A-8](#pushover-text-element-result-wall) | Pushover Text – Element (Wall) | A | `post/TEXT` | POST |
| 9 | [A-9](#pushover-text-general-link) | Pushover Text – General Link | A | `post/TEXT` | POST |
| 10 | [A-10](#pushover-text-elastic-link) | Pushover Text – Elastic Link | A | `post/TEXT` | POST |
| 11 | [B-1](#inelastic-hinge-event-time) | Inelastic Hinge Event Time | B | `post/TABLE` | POST |
| 12 | [B-2](#inelastic-hinge-beam-summary) | Inelastic Hinge Beam Summary | B | `post/TABLE` | POST |
| 13 | [B-3](#inelastic-hinge-truss-summary) | Inelastic Hinge Truss Summary | B | `post/TABLE` | POST |
| 14 | [B-4](#inelastic-hinge-general-link-summary) | Inelastic Hinge General Link Summary | B | `post/TABLE` | POST |
| 15 | [B-5](#inelastic-hinge-force) | Inelastic Hinge Force | B | `post/TABLE` | POST |
| 16 | [B-6](#inelastic-hinge-deformation) | Inelastic Hinge Deformation | B | `post/TABLE` | POST |
| 17 | [B-7](#inelastic-hinge-element-rotation) | Inelastic Hinge Element Rotation | B | `post/TABLE` | POST |
| 18 | [B-8](#inelastic-hinge-ductility-factor-d-d1) | Inelastic Hinge Ductility Factor (D/D1) | B | `post/TABLE` | POST |
| 19 | [B-9](#inelastic-hinge-ductility-factor-d-d2) | Inelastic Hinge Ductility Factor (D/D2) | B | `post/TABLE` | POST |
| 20 | [C-1](#displacement-velocity-acceleration) | Displacement / Velocity / Acceleration | C | `post/TABLE` | POST |
| 21 | [C-2](#beam-force-time-history) | Beam Force (Time History) | C | `post/TABLE` | POST |
| 22 | [C-3](#truss-force-time-history) | Truss Force (Time History) | C | `post/TABLE` | POST |
| 23 | [C-4](#general-link-time-history) | General Link (Time History) | C | `post/TABLE` | POST |
| 24 | [D-1](#fiber-section-estimate-yield-strength) | Fiber Section Estimate Yield Strength | D | `post/TABLE` | POST |
| 25 | [D-2](#fiber-section-elastic-modulus-retention-rate) | Fiber Section Elastic Modulus Retention Rate ᴶ⁾ | D | `post/TABLE` | POST |
| 26 | [D-3](#fiber-section-maximum-strain-of-the-cell) | Fiber Section Maximum Strain of The Cell ᴶ⁾ | D | `post/TABLE` | POST |
| 27 | [D-4](#fiber-section-event-step) | Fiber Section Event Step ᴶ⁾ | D | `post/TABLE` | POST |
| 28 | [D-5](#fiber-section-average-compression-strain) | Fiber Section Average Compression Strain ᴶ⁾ | D | `post/TABLE` | POST |
| 29 | [E-1](#stress-heat-of-hydration-table) | Stress (Heat of Hydration Table) | E | `post/TABLE` | POST |
| 30 | [E-2](#temperature-heat-of-hydration-table) | Temperature (Heat of Hydration Table) | E | `post/TABLE` | POST |
| 31 | [E-3](#displacement-heat-of-hydration-table) | Displacement (Heat of Hydration Table) | E | `post/TABLE` | POST |
| 32 | [E-4](#tensile-stress-heat-of-hydration-table) | Tensile Stress (Heat of Hydration Table) | E | `post/TABLE` | POST |
| 33 | [E-5](#pipe-cooling-nodal-temperature) | Pipe Cooling Nodal Temperature | E | `post/TABLE` | POST |

> ᴶ⁾ = 僅限 MIDAS Civil NX JP 版本 ([jp_only.json](.././jp_only.json))

---

## 組 A. Time History / Pushover Text 結果（`post/TEXT`）<a id="group-a"></a>

將時程·Pushover 分析的詳細結果提取為**文本（JSON）表**。反應·位移表（第 402 章）使用 `post/TABLE` + `TABLE_TYPE`，與之不同，本組使用 **`post/TEXT` + `TEXT_TYPE`**。

### Input URI（組 A 通用）

```
{base url}/post/TEXT
```

### Active Methods

`POST`

### 通用 Request 結構及參數

通過請求本文 `"Argument"` 物件中的 `TEXT_TYPE` 選擇結果類型。**下表通用于組 A 的全部 10 個端點**，各節中僅單獨說明 `TEXT_TYPE` enum、回應 `HEAD` 和代表性範例。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 結果文本類型（Result Text Type） | `"TEXT_TYPE"` | String | — | **Required** |
| 2 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 3 | 回應單位設置 | `"UNIT"` | Object | System | Optional |
| 3-1 | └ 力(Force) | `UNIT.FORCE` | String | — | Optional |
| 3-2 | └ 長度(Length) | `UNIT.DIST` | String | — | Optional |
| 3-3 | └ 熱量(Heat) | `UNIT.HEAT` | String | — | Optional |
| 3-4 | └ 溫度(Temperature) | `UNIT.TEMP` | String | — | Optional |
| 4 | 回應數字格式 | `"STYLES"` | Object | System | Optional |
| 4-1 | └ 數字格式 · `"Fixed"` / `"Exponential"` | `STYLES.FORMAT` | String | — | Optional |
| 4-2 | └ 小數位數 (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 5 | 結果表格成分 | `"COMPONENTS"` | Array [String] | All | Optional |
| 6 | 節點 / 單元編號輸入 · 兩種方法只能使用其一 | `"NODE_ELEMS"` | Object | — | **Required** |
| 6-1 | 方式 1：逐個指定 ID（例：`[101, 102, 103]`） | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 6-2 | 方式 2：指定 ID 範圍（例：`"101 to 105"`） | `NODE_ELEMS.TO` | String | — | Optional |
| 6-3 | 方式 3：指定結構群組名稱（例：`"SG1"`） | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |
| 7 | 單元部分（Element Part） | `"PARTS"` | Array [String] | — | Optional |
| 8 | 時程載重狀況（Time History Load Case） | `"TH_CASE_NAME"` | Array [String] | — | **Required** |
| 9 | Pushover 載重狀況（Pushover Load Case） | `"PO_CASE_NAME"` | Array [String] | — | **Required** |
| 10 | 輸出時間步（Output Time Step） | `"STEP"` | Object | — | **Required** |
| 10-1 | └ 起始時間/步 | `STEP.FROM` | Number | — | Required |
| 10-2 | └ 結束時間/步 | `STEP.TO` | Number | — | Required |
| 10-3 | └ 時間間隔/步間隔 | `STEP.STEPS` | Integer | — | Required |
| 11 | [參考點：方法 1] 參考點 · "Ground" · "Add Ground Motion" | `"REF_PT"` | String | `"Ground"` | Optional |
| 12 | [參考點：方法 2] 參考點 · 其他節點 | `"ANR_NODE"` | Integer | — | Optional |

> **參考**
> - **`TH_CASE_NAME` 與 `PO_CASE_NAME`：** 時程結果（A-1~A-5）使用 `TH_CASE_NAME`，Pushover 結果（A-6~A-10）使用 `PO_CASE_NAME`。
> - **`STEP`：** 時程中 `FROM`/`TO` 為**時間（秒）**，Pushover 中為**步驟編號**。
> - **`PARTS`：** 梁/桁架/牆結果使用 `["PartI", "PartJ"]`，平板（Plate）4 節點單元使用 `["PartI", "PartJ", "PartK", "PartL"]`。節點結果·一般連接結果不使用。
> - **`REF_PT`/`ANR_NODE`：** 慣性回應（位移/速度/加速度）的參考點設置。用于節點結果·位移結果。
>
> ⚠️ 2026-08-26 確認（article id `36704969941913` 等組 A 全部）：官方 JSON Schema 將選擇結果類型的字段名錯寫為 `"TABLE_TYPE"`（疑似複製了 `post/TABLE` 的規格）。但所有 Request/Response 範例實際上都使用 `"TEXT_TYPE"`，必須按此值才能獲得回應（範例優先于表/Schema — CLAUDE.md 判斷原則）。本倉庫從一開始就正確地寫作 `"TEXT_TYPE"`，因此無需更正，僅以註釋形式留存，避免下次同步時依據 Schema 中的 `"TABLE_TYPE"` 標註而改回。

### 通用 Response 結構

```json
{
  "<TEXT_TYPE>": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

---

### A-1. Time History Text – Node Results（時程文本 – 節點結果）<a id="time-history-text-node-results"></a>

> **功能：** 在時程分析中按時間步提取節點（Node）的**位移·速度·加速度**。

#### `TEXT_TYPE`

| 值 | 說明 |
|----|------|
| `"TH_DISP"` | 位移（Displacement） |
| `"TH_VELOCITY"` | 速度（Velocity） |
| `"TH_ACCEL"` | 加速度（Acceleration） |

#### Response HEAD

`["Index", "Node", "Load", "Time/Step", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"]`

#### Request / Response JSON

**POST Request Body — 位移(TH_DISP)**

```json
{
  "Argument": {
    "TEXT_TYPE": "TH_DISP",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\TH_Displacement_Out.JSON",
    "UNIT": { "FORCE": "N", "DIST": "MM" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Node", "Load", "Time/Step", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"],
    "NODE_ELEMS": { "KEYS": [10] },
    "TH_CASE_NAME": ["Elcent"],
    "STEP": { "FROM": 0.1, "TO": 0.5, "STEPS": 1 },
    "REF_PT": "Ground"
  }
}
```

**POST Response Body**

```json
{
  "TH_DISP": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Load", "Time/Step", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"],
    "DATA": [
      ["1", "10", "Elcent", "0.100", "-0.212573", "-0.367424", "-0.374784", "0.000018", "-0.000011", "0.000022"],
      ["2", "10", "Elcent", "0.200", "-0.748871", "-1.793398", "-1.889303", "0.000136", "-0.000116", "0.000139"],
      ["3", "10", "Elcent", "0.300", "-2.190583", "-6.156868", "-6.706040", "0.000636", "-0.000576", "0.000505"],
      ["4", "10", "Elcent", "0.400", "-2.740721", "-12.268332", "-14.108861", "0.001874", "-0.001677", "0.001110"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 절점 10번의 시간이력 변위를 0.1~0.5초 구간에서 추출 ─────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "TH_DISP",                 # 변위 결과
        "UNIT": {"FORCE": "N", "DIST": "MM"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [10]},           # 절점 10번
        "TH_CASE_NAME": ["Elcent"],             # 시간이력 하중케이스명
        "STEP": {"FROM": 0.1, "TO": 0.5, "STEPS": 1},
        "REF_PT": "Ground",                     # 기준점: 지반
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
table = res["TH_DISP"]
print("HEAD:", table["HEAD"])
for row in table["DATA"]:
    print(f"  t={row[3]}s  Dx={row[4]}  Dy={row[5]}  Dz={row[6]}")
```

---

### A-2. Time History Text – Element Result(Truss, Beam, Plane Stress/Strain, Solid)（時程文本 – 單元結果（桁架、梁、平面應力/應變、實體））<a id="time-history-text-element-result-truss-beam-plane-stress-strain-solid"></a>

> **功能：** 提取時程分析中**桁架·梁·平面應力·平面應變·實體**單元的內力/應力。共有 10 個 `TEXT_TYPE`，每種類型的回應 `HEAD` 各不相同。

#### `TEXT_TYPE` 及 Response HEAD

| `TEXT_TYPE` | 說明 | Response `HEAD` |
|-------------|------|-----------------|
| `"TH_TRUSSFORCE"` | 桁架內力 | `["Index", "Elem", "Load", "Time/Step", "Force-I", "Force-J"]` |
| `"TH_TRUSSSTRESS"` | 桁架應力 | `["Index", "Elem", "Load", "Time/Step", "Stress-I", "Stress-J"]` |
| `"TH_BEAMFORCE"` | 梁內力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]` |
| `"TH_BEAMSTRESS"` | 梁應力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)"]` |
| `"TH_PLANE_STRESS_FORCE"` | 平面應力內力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Fx", "Fy"]` |
| `"TH_PLANESTRESS"` | 平面應力應力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Sig-xx", "Sig-yy", "Sig-xy"]` |
| `"TH_PLANE_STRAIN_FORCE"` | 平面應變內力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Fx", "Fy", "Fz"]` |
| `"TH_PLANE_STRAIN_STRESS"` | 平面應變應力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy"]` |
| `"TH_SOLIDFORCE"` | 實體內力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Fx", "Fy", "Fz"]` |
| `"TH_SOLIDSTRESS"` | 實體應力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz"]` |

#### Request / Response JSON

**POST Request Body — 梁內力(TH_BEAMFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "TH_BEAMFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\TH_BeamForce_Out.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Part", "Time/Step", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [5] },
    "PARTS": ["PartI", "PartJ"],
    "TH_CASE_NAME": ["Elcent"],
    "STEP": { "FROM": 0.1, "TO": 0.5, "STEPS": 1 }
  }
}
```

**POST Response Body**

```json
{
  "TH_BEAMFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Time/Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "5", "Elcent", "0.100", "I[10]", "2.856739", "-1.766507", "0.146287", "-0.353369", "0.592988", "-2.089716"],
      ["2", "5", "Elcent", "0.100", "J[34]", "2.856739", "-1.766507", "0.146287", "-0.353369", "0.519845", "-1.206463"],
      ["3", "5", "Elcent", "0.200", "I[10]", "11.636477", "-6.609388", "0.440853", "-1.620535", "3.932866", "-7.363094"],
      ["4", "5", "Elcent", "0.200", "J[34]", "11.636477", "-6.609388", "0.440853", "-1.620535", "3.712440", "-4.058400"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 보 요소 5번의 I/J 단면 부재력 시간이력 추출 ─────────────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "TH_BEAMFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [5]},
        "PARTS": ["PartI", "PartJ"],            # 요소 결과 출력 위치
        "TH_CASE_NAME": ["Elcent"],
        "STEP": {"FROM": 0.1, "TO": 0.5, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
for row in res["TH_BEAMFORCE"]["DATA"]:
    print(f"  elem {row[1]} {row[4]} t={row[3]}  Axial={row[5]}  My={row[9]}")
```

---

### A-3. Time History Text – Element Result(Plate)（時程文本 – 單元結果（板））<a id="time-history-text-element-result-plate"></a>

> **功能：** 提取時程分析中**平板（Plate）**單元的內力·單位內力·應力。

#### `TEXT_TYPE` 及 Response HEAD

| `TEXT_TYPE` | 說明 | Response `HEAD` |
|-------------|------|-----------------|
| `"TH_PLATEFORCE"` | 板內力 | `["Index", "Elem", "Load", "Time/Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"]` |
| `"TH_PLATE_UNIT_FORCE"` | 板單位內力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Fxx", "Fyy", "Fxy", "Mxx", "Myy", "Mxy", "Vxx", "Vyy"]` |
| `"TH_PLATESTRESS"` | 板應力 | `["Index", "Elem", "Load", "Time/Step", "Part", "Sig-xx(Top)", "Sig-yy(Top)", "Sig-xy(Top)", "Sig-xx(Bot)", "Sig-yy(Bot)", "Sig-xy(Bot)"]` |

#### Request / Response JSON

**POST Request Body — 板內力(TH_PLATEFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "TH_PLATEFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\TH_PlateForce_Out.JSON",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Time/Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "NODE_ELEMS": { "KEYS": [51] },
    "PARTS": ["PartI", "PartJ", "PartK", "PartL"],
    "TH_CASE_NAME": ["Elcent"],
    "STEP": { "FROM": 0.1, "TO": 0.3, "STEPS": 1 }
  }
}
```

**POST Response Body**

```json
{
  "TH_PLATEFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Time/Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "DATA": [
      ["1", "51", "Elcent", "0.100", "I", "0.383964", "1.085381", "-0.000122", "-0.000976", "0.000148", "0.000000"],
      ["2", "51", "Elcent", "0.100", "J", "0.376184", "-0.912407", "-0.000206", "-0.000988", "-0.000230", "0.000000"],
      ["3", "51", "Elcent", "0.100", "K", "-0.356719", "-0.607889", "0.000128", "-0.000000", "-0.000092", "0.000000"],
      ["4", "51", "Elcent", "0.100", "L", "-0.403429", "0.434915", "0.000200", "-0.000000", "-0.000059", "0.000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 판 요소 51번의 4절점(I,J,K,L) 판 응력 시간이력 추출 ───────────
payload = {
    "Argument": {
        "TEXT_TYPE": "TH_PLATESTRESS",          # 판 응력
        "UNIT": {"FORCE": "N", "DIST": "MM"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 4},
        "NODE_ELEMS": {"KEYS": [51]},
        "PARTS": ["PartI", "PartJ", "PartK", "PartL"],
        "TH_CASE_NAME": ["Elcent"],
        "STEP": {"FROM": 0.1, "TO": 0.3, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
print("HEAD:", res["TH_PLATESTRESS"]["HEAD"])
print("rows:", len(res["TH_PLATESTRESS"]["DATA"]))
```

---

### A-4. Time History Text – Element Result(Wall)（時程文本 – 單元結果（牆））<a id="time-history-text-element-result-wall"></a>

> **功能：** 提取時程分析中**牆（Wall）**單元的內力。

#### `TEXT_TYPE`

| 值 | 說明 |
|----|------|
| `"TH_WALLFORCE"` | 牆內力 |

#### Response HEAD

`["Index", "WallID", "Load", "Time/Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

> ⚠️ 2026-08-26 確認（article id `36705611314585`）：官方文章的 Request/Response 範例配對了不同的值（請求為 `NODE_ELEMS.KEYS: [466]`·`STEP.TO: 0.2`·`PLACE: 6`，但回應 `DATA` 為 `WallID "12"`·3 位指數（例如 `-4.386e+02`）的值）。本倉庫按回應的實際值將請求範例調整為內部一致（KEYS `[12]`，STEP.TO `0.18`，PLACE `3`）— 因為若原樣照搬官方原文，請求與回應會成為互不匹配的範例。

#### Request / Response JSON

**POST Request Body — 牆內力(TH_WALLFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "TH_WALLFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\TH_WallForce_Out.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "M" },
    "STYLES": { "FORMAT": "Exponential", "PLACE": 3 },
    "COMPONENTS": ["WallID", "Load", "Time/Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [12] },
    "PARTS": ["PartI", "PartJ"],
    "TH_CASE_NAME": ["EQ1"],
    "STEP": { "FROM": 0.1, "TO": 0.18, "STEPS": 1 }
  }
}
```

**POST Response Body**

```json
{
  "TH_WALLFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "WallID", "Load", "Time/Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "12", "EQ1", "0.100", "I[308]", "-4.386e+02", "0.000e+00", "6.012e+00", "0.000e+00", "1.492e+02", "0.000e+00"],
      ["2", "12", "EQ1", "0.100", "J[314]", "-4.386e+02", "0.000e+00", "6.012e+00", "0.000e+00", "1.323e+02", "0.000e+00"],
      ["3", "12", "EQ1", "0.120", "I[308]", "-4.381e+02", "0.000e+00", "6.313e+00", "0.000e+00", "1.491e+02", "0.000e+00"],
      ["4", "12", "EQ1", "0.120", "J[314]", "-4.381e+02", "0.000e+00", "6.313e+00", "0.000e+00", "1.314e+02", "0.000e+00"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 벽체 12번의 부재력 시간이력을 지수(Exponential) 형식으로 추출 ──
payload = {
    "Argument": {
        "TEXT_TYPE": "TH_WALLFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "M"},
        "STYLES": {"FORMAT": "Exponential", "PLACE": 3},
        "NODE_ELEMS": {"KEYS": [12]},
        "PARTS": ["PartI", "PartJ"],
        "TH_CASE_NAME": ["EQ1"],
        "STEP": {"FROM": 0.1, "TO": 0.18, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
for row in res["TH_WALLFORCE"]["DATA"]:
    print(f"  Wall {row[1]} {row[4]} t={row[3]}  Axial={row[5]}")
```

---

### A-5. Time History Text – General Link Result（時程文本 – 一般連接結果）<a id="time-history-text-general-link-result"></a>

> **功能：** 提取時程分析中**一般連接（General Link）**的內力和變形。

#### `TEXT_TYPE` 及 Response HEAD

| `TEXT_TYPE` | 說明 | Response `HEAD` |
|-------------|------|-----------------|
| `"TH_GLINKFORCE"` | 一般連接內力 | `["Index", "Key", "Node1", "Node2", "Load", "Time/Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"]` |
| `"TH_GLINKDEFORM"` | 一般連接變形 | `["Index", "Key", "Node1", "Node2", "Load", "Time/Step", "DX", "DY", "DZ", "RX", "RY", "RZ"]` |

#### Request / Response JSON

> ⚠️ 2026-08-26 確認（article id `36705822943257`）：舊版將 `TH_GLINKFORCE` 回應與 `TH_GLINKDEFORM` 請求配對，導致請求·回應屬于不同的 `TEXT_TYPE`（我方撰寫失誤）。已按官方範例，將兩個 `TEXT_TYPE` 各自的請求·回應正確配對並予以補充。

**POST Request Body — 一般連接變形(TH_GLINKDEFORM)**

```json
{
  "Argument": {
    "TEXT_TYPE": "TH_GLINKDEFORM",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\TH_GlinkDeform_Out.JSON",
    "UNIT": { "FORCE": "N", "DIST": "MM" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Key", "Node1", "Node2", "Load", "Time/Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "TH_CASE_NAME": ["Elcent"],
    "STEP": { "FROM": 0.1, "TO": 0.5, "STEPS": 1 }
  }
}
```

**POST Response Body — 一般連接變形(TH_GLINKDEFORM)**

```json
{
  "TH_GLINKDEFORM": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Key", "Node1", "Node2", "Load", "Time/Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "1", "18", "10", "Elcent", "0.100", "-0.366319", "0.249123", "-0.138251", "0.000003", "-0.000004", "-0.000018"],
      ["2", "1", "18", "10", "Elcent", "0.200", "-1.862090", "1.407943", "-0.515132", "0.000043", "-0.000107", "-0.000011"]
    ]
  }
}
```

**POST Request Body — 一般連接內力(TH_GLINKFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "TH_GLINKFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\TH_GlinkForce_Out.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Key", "Node1", "Node2", "Load", "Time/Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "PARTS": ["PartI", "PartJ"],
    "TH_CASE_NAME": ["Elcent"],
    "STEP": { "FROM": 0.1, "TO": 0.3, "STEPS": 1 }
  }
}
```

**POST Response Body — 一般連接內力(TH_GLINKFORCE)**

```json
{
  "TH_GLINKFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Key", "Node1", "Node2", "Load", "Time/Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "DATA": [
      ["1", "1", "18", "10", "Elcent", "0.100", "I", "-1.216319", "1.099123", "-0.941257", "0.274092", "-0.408692", "-1.029260"],
      ["2", "1", "18", "10", "Elcent", "0.100", "J", "-1.216319", "1.099123", "-0.941257", "0.274092", "-0.408692", "-1.029260"],
      ["3", "1", "18", "10", "Elcent", "0.200", "I", "-2.712090", "2.257943", "-1.365132", "1.280736", "-1.921911", "-0.327463"],
      ["4", "1", "18", "10", "Elcent", "0.200", "J", "-2.712090", "2.257943", "-1.365132", "1.280736", "-1.921911", "-0.327463"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 일반링크 1번의 변형 시간이력 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "TH_GLINKDEFORM",
        "UNIT": {"FORCE": "N", "DIST": "MM"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [1]},
        "TH_CASE_NAME": ["Elcent"],
        "STEP": {"FROM": 0.1, "TO": 0.5, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
tbl = res["TH_GLINKDEFORM"]
print("HEAD:", tbl["HEAD"])
```

---

### A-6. Pushover Text – Displacement（Pushover 文本 – 位移）<a id="pushover-text-displacement"></a>

> **功能：** 按步驟提取 Pushover 分析中節點的位移。載重狀況通過 `PO_CASE_NAME` 指定。

#### `TEXT_TYPE`

| 值 | 說明 |
|----|------|
| `"PO_DISP"` | Pushover 位移（Displacement） |

#### Response HEAD

`["Index", "Node", "Load", "Step", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"]`

#### Request / Response JSON

**POST Request Body — Pushover 位移(PO_DISP)**

```json
{
  "Argument": {
    "TEXT_TYPE": "PO_DISP",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\PO_Displacement_Out.JSON",
    "UNIT": { "FORCE": "N", "DIST": "MM" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Node", "Load", "Step", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"],
    "NODE_ELEMS": { "KEYS": [22] },
    "PO_CASE_NAME": ["PX"],
    "STEP": { "FROM": 1, "TO": 10, "STEPS": 1 },
    "REF_PT": "Ground"
  }
}
```

**POST Response Body**

```json
{
  "PO_DISP": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Load", "Step", "Dx", "Dy", "Dz", "Rx", "Ry", "Rz"],
    "DATA": [
      ["1", "22", "PX", "1", "-4.986447", "0.000000", "-0.017857", "0.000000", "0.000403", "0.000000"],
      ["2", "22", "PX", "2", "-9.972893", "0.000000", "-0.035714", "0.000000", "0.000806", "0.000000"],
      ["3", "22", "PX", "3", "-14.959340", "0.000000", "-0.053572", "0.000000", "0.001210", "0.000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 절점 22번(제어점)의 푸시오버 변위 곡선을 스텝 1~10에서 추출 ────
payload = {
    "Argument": {
        "TEXT_TYPE": "PO_DISP",
        "UNIT": {"FORCE": "N", "DIST": "MM"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [22]},
        "PO_CASE_NAME": ["PX"],                 # 푸시오버 하중케이스
        "STEP": {"FROM": 1, "TO": 10, "STEPS": 1},
        "REF_PT": "Ground",
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
for row in res["PO_DISP"]["DATA"]:
    print(f"  step {row[3]}  Dx={row[4]}")
```

---

### A-7. Pushover Text – Element Result(Beam, Truss)（Pushover 文本 – 單元結果（梁、桁架））<a id="pushover-text-element-result-beam-truss"></a>

> **功能：** 按步驟提取 Pushover 分析中**梁·桁架**單元的內力/應力。

#### `TEXT_TYPE` 及 Response HEAD

| `TEXT_TYPE` | 說明 | Response `HEAD` |
|-------------|------|-----------------|
| `"PO_BEAMFORCE"` | 梁內力 | `["Index", "Elem", "Load", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]` |
| `"PO_BEAMSTRESS"` | 梁應力 | `["Index", "Elem", "Load", "Step", "Part", "Axial", "Shear-y", "Shear-z"]` |
| `"PO_TRUSSFORCE"` | 桁架內力 | `["Index", "Elem", "Load", "Force-I", "Force-J"]` |
| `"PO_TRUSSSTRESS"` | 桁架應力 | `["Index", "Elem", "Load", "Step", "Stress-I", "Stress-J"]` |

#### Request / Response JSON

> ⚠️ 2026-08-26 確認（article id `36706062373657`）：舊版將 `PO_TRUSSFORCE` 回應與 `PO_BEAMFORCE` 請求配對，且其回應 `DATA` 也不是實際值，而是 `12.345678`/`24.691356` 之類的任意填充值（我方撰寫失誤）。已替換為官方範例中的實際值，並將兩個 `TEXT_TYPE` 正確配對。

**POST Request Body — 梁內力(PO_BEAMFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "PO_BEAMFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\PO_BeamForce_Out.JSON",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Part", "Step", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [16] },
    "PARTS": ["PartI", "PartJ"],
    "PO_CASE_NAME": ["PX"],
    "STEP": { "FROM": 1, "TO": 5, "STEPS": 1 }
  }
}
```

**POST Response Body — 梁內力(PO_BEAMFORCE)**

```json
{
  "PO_BEAMFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "16", "PX", "1", "I[19]", "270.506367", "0.000000", "13.449733", "0.000000", "27.545039", "0.000000"],
      ["2", "16", "PX", "1", "J[22]", "270.506367", "0.000000", "14.095306", "0.000000", "0.000000", "0.000000"]
    ]
  }
}
```

**POST Request Body — 桁架內力(PO_TRUSSFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "PO_TRUSSFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\PO_TrussForce_Out.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Elem", "Load", "Time/Step", "Force-I", "Force-J"],
    "NODE_ELEMS": { "KEYS": [18] },
    "PARTS": ["PartI", "PartJ"],
    "PO_CASE_NAME": ["PX"],
    "STEP": { "FROM": 1, "TO": 10, "STEPS": 1 }
  }
}
```

**POST Response Body — 桁架內力(PO_TRUSSFORCE)**

```json
{
  "PO_TRUSSFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Force-I", "Force-J"],
    "DATA": [
      ["1", "18", "PX", "-273.752455", "-273.752455"],
      ["2", "18", "PX", "-546.467417", "-546.467417"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 보 요소 16번의 푸시오버 부재력을 스텝 1~5에서 추출 ─────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "PO_BEAMFORCE",
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [16]},
        "PARTS": ["PartI", "PartJ"],
        "PO_CASE_NAME": ["PX"],
        "STEP": {"FROM": 1, "TO": 5, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
print("rows:", len(res["PO_BEAMFORCE"]["DATA"]))
```

---

### A-8. Pushover Text – Element Result(Wall)（Pushover 文本 – 單元結果（牆））<a id="pushover-text-element-result-wall"></a>

> **功能：** 按步驟提取 Pushover 分析中**牆（Wall）**單元的內力。

#### `TEXT_TYPE`

| 值 | 說明 |
|----|------|
| `"PO_WALLFORCE"` | 牆內力 |

#### Response HEAD

`["Index", "WallID", "Load", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

> ⚠️ 2026-08-26 確認（article id `36706217576217`）：與 [A-4](#time-history-text-element-result-wall) 同類型的官方原文自相矛盾 — 請求範例為 `NODE_ELEMS.KEYS: [466]`·`STEP.TO: 5`，但回應 `DATA` 為 `WallID "12"` 的值。本倉庫按回應值將請求調整為內部一致。

#### Request / Response JSON

**POST Request Body — 牆內力(PO_WALLFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "PO_WALLFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\PO_WallForce_Out.JSON",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Exponential", "PLACE": 3 },
    "COMPONENTS": ["WallID", "Load", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "NODE_ELEMS": { "KEYS": [12] },
    "PARTS": ["PartI", "PartJ"],
    "PO_CASE_NAME": ["PX"],
    "STEP": { "FROM": 1, "TO": 4, "STEPS": 1 }
  }
}
```

**POST Response Body**

```json
{
  "PO_WALLFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "WallID", "Load", "Step", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"],
    "DATA": [
      ["1", "12", "PX", "1", "I[308]", "-2.045e+02", "0.000e+00", "6.953e+01", "0.000e+00", "-6.679e+01", "0.000e+00"],
      ["2", "12", "PX", "1", "J[314]", "-2.045e+02", "0.000e+00", "6.953e+01", "0.000e+00", "1.279e+02", "0.000e+00"],
      ["3", "12", "PX", "2", "I[308]", "-5.294e+01", "0.000e+00", "1.152e+02", "0.000e+00", "-1.675e+02", "0.000e+00"],
      ["4", "12", "PX", "2", "J[314]", "-5.294e+01", "0.000e+00", "1.152e+02", "0.000e+00", "1.551e+02", "0.000e+00"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 벽체 12번의 푸시오버 부재력 추출 ──────────────────────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "PO_WALLFORCE",
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Exponential", "PLACE": 3},
        "NODE_ELEMS": {"KEYS": [12]},
        "PARTS": ["PartI", "PartJ"],
        "PO_CASE_NAME": ["PX"],
        "STEP": {"FROM": 1, "TO": 4, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
print("HEAD:", res["PO_WALLFORCE"]["HEAD"])
```

---

### A-9. Pushover Text – General Link（Pushover 文本 – 一般連接）<a id="pushover-text-general-link"></a>

> **功能：** 按步驟提取 Pushover 分析中**一般連接（General Link）**的內力·變形。

#### `TEXT_TYPE` 及 Response HEAD

| `TEXT_TYPE` | 說明 | Response `HEAD` |
|-------------|------|-----------------|
| `"PO_GLINKFORCE"` | 一般連接內力 | `["Index", "Key", "Node1", "Node2", "Load", "Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"]` |
| `"PO_GLINKDEFORM"` | 一般連接變形 | `["Index", "Key", "Node1", "Node2", "Load", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"]` |

#### Request / Response JSON

**POST Request Body — 一般連接變形(PO_GLINKDEFORM)**

```json
{
  "Argument": {
    "TEXT_TYPE": "PO_GLINKDEFORM",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\PO_GlinkDeform_Out.JSON",
    "UNIT": { "FORCE": "N", "DIST": "MM" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Key", "Node1", "Node2", "Load", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "PO_CASE_NAME": ["PX"],
    "STEP": { "FROM": 1, "TO": 5, "STEPS": 1 }
  }
}
```

**POST Response Body**

> ⚠️ 2026-08-26 確認（article id `36706344369049`）：舊版的 `DATA` 值不是實際回應，而是 `-0.010000`/`-0.020000` 等任意填充值（我方撰寫失誤，`Node1`/`Node2` 也誤記為 `18`/`10`，而非實際的 `20`/`22`）。已替換為官方範例中的實際值。

```json
{
  "PO_GLINKDEFORM": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Key", "Node1", "Node2", "Load", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "1", "20", "22", "PX", "1", "0.013553", "0.000000", "-0.008622", "0.000000", "-0.000407", "0.000000"],
      ["2", "1", "20", "22", "PX", "2", "0.027107", "0.000000", "-0.017094", "0.000000", "-0.000810", "0.000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 일반링크 1번의 푸시오버 부재력을 스텝별로 추출 ────────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "PO_GLINKFORCE",
        "UNIT": {"FORCE": "kN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [1]},
        "PO_CASE_NAME": ["PX"],
        "STEP": {"FROM": 1, "TO": 5, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
print("HEAD:", res["PO_GLINKFORCE"]["HEAD"])
```

---

### A-10. Pushover Text – Elastic Link（Pushover 文本 – 彈性連結）<a id="pushover-text-elastic-link"></a>

> **功能：** 按步驟提取 Pushover 分析中**彈性連結（Elastic Link）**的內力·變形。

#### `TEXT_TYPE` 及 Response HEAD

| `TEXT_TYPE` | 說明 | Response `HEAD` |
|-------------|------|-----------------|
| `"PO_ELINKFORCE"` | 彈性連結內力 | `["Index", "Key", "Node1", "Node2", "Load", "Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"]` |
| `"PO_ELINKDEFORM"` | 彈性連結變形 | `["Index", "Key", "Node1", "Node2", "Load", "Step", "DX", "DY", "DZ", "RX", "RY", "RZ"]` |

#### Request / Response JSON

**POST Request Body — 彈性連結內力(PO_ELINKFORCE)**

```json
{
  "Argument": {
    "TEXT_TYPE": "PO_ELINKFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\PO_ElinkForce_Out.JSON",
    "UNIT": { "FORCE": "KN", "DIST": "M" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 6 },
    "COMPONENTS": ["Key", "Node1", "Node2", "Load", "Part", "Step", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "NODE_ELEMS": { "KEYS": [1] },
    "PARTS": ["PartI", "PartJ"],
    "PO_CASE_NAME": ["PX"],
    "STEP": { "FROM": 1, "TO": 5, "STEPS": 1 }
  }
}
```

**POST Response Body**

```json
{
  "PO_ELINKFORCE": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Key", "Node1", "Node2", "Load", "Step", "Part", "FX", "FY", "FZ", "MX", "MY", "MZ"],
    "DATA": [
      ["1", "1", "16", "4", "PX", "1", "I", "0.000000", "0.000060", "0.000547", "-0.063083", "0.000000", "0.000000"],
      ["2", "1", "16", "4", "PX", "1", "J", "0.000000", "0.000060", "0.000547", "-0.063083", "0.000000", "0.000000"],
      ["3", "1", "16", "4", "PX", "2", "I", "0.000000", "0.000060", "0.000547", "-0.063083", "0.000000", "0.000000"],
      ["4", "1", "16", "4", "PX", "2", "J", "0.000000", "0.000060", "0.000547", "-0.063083", "0.000000", "0.000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 탄성링크 1번의 푸시오버 변형 추출 ────────────────────────────
payload = {
    "Argument": {
        "TEXT_TYPE": "PO_ELINKDEFORM",
        "UNIT": {"FORCE": "N", "DIST": "MM"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [1]},
        "PO_CASE_NAME": ["PX"],
        "STEP": {"FROM": 1, "TO": 5, "STEPS": 1},
    }
}
res = requests.post(f"{BASE_URL}/post/TEXT", json=payload, headers=HEADERS).json()
print("HEAD:", res["PO_ELINKDEFORM"]["HEAD"])
```

---

## 組 B. Inelastic Hinge 時程結果表（`post/TABLE`）<a id="group-b"></a>

以表的形式提取非彈性鉸（Inelastic Hinge）的時程結果。該組與**第 402 章的 `post/TABLE` 通用結構相同**，通過 `"Argument"` 物件中的 `TABLE_TYPE` 選擇表類型。

### Input URI（組 B 通用）

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 結構（與第 402 章通用相同）

與第 402 章相同，使用 `TABLE_NAME`·`TABLE_TYPE`·`EXPORT_PATH`·`UNIT`（FORCE/DIST）·`STYLES`（FORMAT/PLACE）·`COMPONENTS`·`NODE_ELEMS`（KEYS/TO/STRUCTURE_GROUP_NAME）。不同之處在于僅載重狀況使用時程專用 Key。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名稱 · 回應表格標題 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 結果表格類型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 回應單位設置 | `"UNIT"` | Object | System | Optional |
| 5 | 回應數字格式 | `"STYLES"` | Object | System | Optional |
| 6 | 結果表格成分 | `"COMPONENTS"` | Array [String] | All | Optional |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| 8 | 時程載重狀況名稱（Time History Load Case Name）· NAME · NAME + "(TH:all)" · NAME + "(TH:max)" · NAME + "(TH:min)" | `"TH_LOAD_CASE_NAMES"` | Array [String] | All | Optional |

> **`TH_LOAD_CASE_NAMES` 後綴規則：** 使用 `NAME(all)`（全部步驟）、`NAME(TH:max)`（最大包絡）、`NAME(TH:min)`（最小包絡）、`NAME(max)` / `NAME(min)` 形式。

### `TABLE_TYPE` 後綴（鉸類型）通用含義

| 後綴 | 含義 |
|--------|------|
| `LUMPED` | 集中型（Lumped）鉸 |
| `DIST` | 分佈型（Distributed）鉸 |
| `SPRING` | 彈簧（Spring）鉸 |
| `TRUSS` | 桁架（Truss）鉸 |
| `WALL` | 牆（Wall）鉸 |

### 通用 Response 結構

```json
{
  "<TABLE_NAME>": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."]]
  }
}
```

---

### B-1. Inelastic Hinge Event Time（非彈性鉸事件時刻）<a id="inelastic-hinge-event-time"></a>

> **功能：** 按 6 個分量（Dx~Rz）提取非彈性鉸的**第 1/2/3 次降伏發生時刻（Event Time）**。

#### `TABLE_TYPE`

| 值 | 鉸類型 |
|----|-----------|
| `"IEHG_EVENT_TIME_LUMPED"` | 集中型 |
| `"IEHG_EVENT_TIME_DIST"` | 分佈型 |
| `"IEHG_EVENT_TIME_SPRING"` | 彈簧 |
| `"IEHG_EVENT_TIME_TRUSS"` | 桁架 |
| `"IEHG_EVENT_TIME_WALL"` | 牆 |

#### Response HEAD（按鉸類型）

- **Lumped / Dist / Spring:** `["Index", "Elem", "HingeLocation", "Load", "1stYield/Dx", "1stYield/Dy", "1stYield/Dz", "1stYield/Rx", "1stYield/Ry", "1stYield/Rz", "2ndYield/Dx", "2ndYield/Dy", "2ndYield/Dz", "2ndYield/Rx", "2ndYield/Ry", "2ndYield/Rz", "3rdYield/Dx", "3rdYield/Dy", "3rdYield/Dz", "3rdYield/Rx", "3rdYield/Ry", "3rdYield/Rz"]`
- **Truss:** `["Index", "Elem", "InelasticHingeProp.", "Load", "1stYield/Dx", "2ndYield/Dx", "3rdYield/Dx"]`
- **Wall:** `["Index", "WallID", "Story", "HingeLocation", "Load", "1stYield/Dx", ... , "3rdYield/Rz"]`（在 Lumped 的列之前增加 `Story`·`WallID`）
- **General Link 分量（Spring 系列）:** `["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "1stYield/Dx", ... , "3rdYield/Rz"]`

#### Request / Response JSON

**POST Request Body — 集中型(IEHG_EVENT_TIME_LUMPED)**

```json
{
  "Argument": {
    "TABLE_NAME": "Lumped",
    "TABLE_TYPE": "IEHG_EVENT_TIME_LUMPED",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": [
      "Elem", "HingeLocation", "Load",
      "1stYield/Dx", "1stYield/Dy", "1stYield/Dz", "1stYield/Rx", "1stYield/Ry", "1stYield/Rz",
      "2ndYield/Dx", "2ndYield/Dy", "2ndYield/Dz", "2ndYield/Rx", "2ndYield/Ry", "2ndYield/Rz",
      "3rdYield/Dx", "3rdYield/Dy", "3rdYield/Dz", "3rdYield/Rx", "3rdYield/Ry", "3rdYield/Rz"
    ],
    "TH_LOAD_CASE_NAMES": ["Elcent"]
  }
}
```

**POST Response Body**

```json
{
  "Lumped": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "HingeLocation", "Load", "1stYield/Dx", "1stYield/Dy", "1stYield/Dz", "1stYield/Rx", "1stYield/Ry", "1stYield/Rz", "2ndYield/Dx", "2ndYield/Dy", "2ndYield/Dz", "2ndYield/Rx", "2ndYield/Ry", "2ndYield/Rz", "3rdYield/Dx", "3rdYield/Dy", "3rdYield/Dz", "3rdYield/Rx", "3rdYield/Ry", "3rdYield/Rz"],
    "DATA": [
      ["1", "3", "Center", "Elcent(all)", "1.100000023842", "-", "-", "-", "-", "-", "1.100000023842", "-", "-", "-", "-", "-", "0.000000000000", "-", "-", "-", "-", "-"],
      ["2", "3", "I", "Elcent(all)", "-", "0.100000001490", "0.100000001490", "-", "0.300000011921", "0.300000011921", "-", "0.100000001490", "0.100000001490", "-", "0.500000000000", "0.500000000000", "-", "0.000000000000", "0.000000000000", "-", "0.000000000000", "0.000000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 집중형 힌지의 항복 이벤트 시각 테이블 추출 ────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Lumped",
        "TABLE_TYPE": "IEHG_EVENT_TIME_LUMPED",  # 집중형 힌지
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
        "TH_LOAD_CASE_NAMES": ["Elcent"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
tbl = res["Lumped"]
print("HEAD 개수:", len(tbl["HEAD"]), "/ DATA 행:", len(tbl["DATA"]))
```

---

### B-2. Inelastic Hinge Beam Summary（非彈性梁鉸彙總）<a id="inelastic-hinge-beam-summary"></a>

> **功能：** 提取非彈性梁（Beam）鉸的**按分量（Dx/Dy/Dz/Ry/Rz）彙總**。在一個表中提供變形·內力·延性係數·狀態（Status）·性能（Performance）。

#### `TABLE_TYPE`

| 值 | 分量 |
|----|------|
| `"IEHG_BEAM_SUM_DX"` | Dx |
| `"IEHG_BEAM_SUM_DY"` | Dy |
| `"IEHG_BEAM_SUM_DZ"` | Dz |
| `"IEHG_BEAM_SUM_RY"` | Ry |
| `"IEHG_BEAM_SUM_RZ"` | Rz |

#### Response HEAD

`["Index", "Type", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"]`

#### Request / Response JSON

**POST Request Body — Dx 分量(IEHG_BEAM_SUM_DX)**

```json
{
  "Argument": {
    "TABLE_NAME": "Dx",
    "TABLE_TYPE": "IEHG_BEAM_SUM_DX",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Type", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"],
    "NODE_ELEMS": { "KEYS": [2, 3] },
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Dx": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Type", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"],
    "DATA": [
      ["1", "Distributed", "2", "1-Pos", "Column-1", "Elcent(max)", "3.099999904633", "0.004527841229", "3173.563500000000", "36.361083984375", "25.025245666504", "2ndYield", "5~Level", "672.750118000000", "825.120000000000", "-", "0.000124524377", "0.000180930947", "-"],
      ["2", "Lumped", "3", "Center", "Column", "Elcent(max)", "3.099999904633", "0.004969955422", "3412.418000000000", "39.911506652832", "27.468795776367", "2ndYield", "5~Level", "672.750118000000", "825.120000000000", "-", "0.000124524377", "0.000180930947", "-"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 보 힌지 요소 2,3번의 Dx 요약(포락 max/min)을 추출 ─────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Dx",
        "TABLE_TYPE": "IEHG_BEAM_SUM_DX",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
        "NODE_ELEMS": {"KEYS": [2, 3]},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
for row in res["Dx"]["DATA"]:
    # Status=11번째, Performance=12번째 열
    print(f"  elem {row[2]} {row[3]}: {row[11]} / {row[12]}")
```

---

### B-3. Inelastic Hinge Truss Summary（非彈性桁架鉸彙總）<a id="inelastic-hinge-truss-summary"></a>

> **功能：** 提取非彈性桁架（Truss）鉸的彙總（Dx）。

#### `TABLE_TYPE`

| 值 | 分量 |
|----|------|
| `"IEHG_TRUSS_SUM_DX"` | Dx |

#### Response HEAD

`["Index", "Truss/Elem", "Truss/Node1", "Truss/Node2", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"]`

#### Request / Response JSON

**POST Request Body — Dx(IEHG_TRUSS_SUM_DX)**

```json
{
  "Argument": {
    "TABLE_NAME": "Dx",
    "TABLE_TYPE": "IEHG_TRUSS_SUM_DX",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Truss/Elem", "Truss/Node1", "Truss/Node2", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"],
    "NODE_ELEMS": { "KEYS": [49] },
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Dx": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Truss/Elem", "Truss/Node1", "Truss/Node2", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"],
    "DATA": [
      ["1", "49", "54", "57", "Truss", "Elcent(min)", "1.799999952316", "-0.000726116123", "-841.719187500000", "0.123781532049", "0.123781532049", "Elastic", "0~1Level", "-0.500000000000", "-1.000000000000", "-", "-0.005866110325", "-0.005866110325", "-"],
      ["2", "49", "54", "57", "Truss", "Elcent(max)", "2.099999904633", "0.001163915265", "832.173000000000", "1.557814478874", "1.072154164314", "2ndYield", "2~3Level", "0.500000000000", "1.000000000000", "-", "0.000747146260", "0.001085585682", "-"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 트러스 힌지 49번의 Dx 요약 추출 ──────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Dx",
        "TABLE_TYPE": "IEHG_TRUSS_SUM_DX",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "NODE_ELEMS": {"KEYS": [49]},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
print("rows:", len(res["Dx"]["DATA"]))
```

---

### B-4. Inelastic Hinge General Link Summary（非彈性一般連接鉸彙總）<a id="inelastic-hinge-general-link-summary"></a>

> **功能：** 提取非彈性一般連接（General Link）鉸的按分量（Dx/Dy/Dz/Rx/Ry/Rz）彙總。

#### `TABLE_TYPE`

| 值 | 分量 |
|----|------|
| `"IEHG_GL_LINK_SUM_DX"` | Dx |
| `"IEHG_GL_LINK_SUM_DY"` | Dy |
| `"IEHG_GL_LINK_SUM_DZ"` | Dz |
| `"IEHG_GL_LINK_SUM_RX"` | Rx |
| `"IEHG_GL_LINK_SUM_RY"` | Ry |
| `"IEHG_GL_LINK_SUM_RZ"` | Rz |

#### Response HEAD

`["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"]`

#### Request / Response JSON

**POST Request Body — Dx(IEHG_GL_LINK_SUM_DX)**

```json
{
  "Argument": {
    "TABLE_NAME": "Dx",
    "TABLE_TYPE": "IEHG_GL_LINK_SUM_DX",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"],
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Dx": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Time/Step", "Deform", "Force", "max(D/D1)", "max(D/D2)", "Status", "Performance", "P1", "P2", "P3", "D1", "D2", "D3"],
    "DATA": [
      ["1", "1", "GL_1", "18", "10", "GeneralLink", "Elcent(min)", "2.000000000000", "-0.669099271297", "-669.949250000000", "13381.985351562500", "4460.661621093750", "2ndYield", "3~4Level", "-0.500000000000", "-1.000000000000", "-", "-0.000049999999", "-0.000150000007", "-"],
      ["2", "1", "GL_1", "18", "10", "GeneralLink", "Elcent(max)", "2.400000095367", "0.500326693058", "499.476687500000", "10006.534179687500", "3335.511230468750", "2ndYield", "5~Level", "0.500000000000", "1.000000000000", "-", "0.000049999999", "0.000150000007", "-"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 일반링크 힌지의 Dx 요약(포락)을 추출 ─────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Dx",
        "TABLE_TYPE": "IEHG_GL_LINK_SUM_DX",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
print("HEAD:", res["Dx"]["HEAD"])
```

---

### B-5. Inelastic Hinge Force（非彈性鉸內力）<a id="inelastic-hinge-force"></a>

> **功能：** 按 6 個分量（Fx~Mz）提取非彈性鉸的**最大內力（Force）及發生時刻（Time）**。

#### `TABLE_TYPE`

| 值 | 鉸類型 |
|----|-----------|
| `"IEHG_FORCE_LUMPED"` | 集中型 |
| `"IEHG_FORCE_DIST"` | 分佈型 |
| `"IEHG_FORCE_SPRING"` | 彈簧 |
| `"IEHG_FORCE_TRUSS"` | 桁架 |
| `"IEHG_FORCE_WALL"` | 牆 |

#### Response HEAD（按鉸類型）

> ⚠️ 2026-08-26 確認（article id `36020436094105`）：舊版下方 Truss/Spring 兩個 HEAD 的標籤互相顛倒（我方撰寫失誤）— 僅有單一 `Fx` 分量的一側實際上是 Truss，具有 `GeneralLink/*` 字段的一側實際上是 Spring（一般連接鉸）。

- **Lumped / Dist:** `["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Fx/Force", "Fx/Time", "Fy/Force", "Fy/Time", "Fz/Force", "Fz/Time", "Mx/Force", "Mx/Time", "My/Force", "My/Time", "Mz/Force", "Mz/Time"]`
- **Truss:** `["Index", "Elem", "InelasticHingeProp.", "Load", "Fx/Force", "Fx/Time"]`
- **Wall:** `["Index", "WallID", "Story", "HingeLocation", "InelasticHingeProp.", "Load", "Fx/Force", "Fx/Time", ... , "Mz/Force", "Mz/Time"]`
- **Spring:** `["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Fx/Force", "Fx/Time", ... , "Mz/Force", "Mz/Time"]`

#### Request / Response JSON

**POST Request Body — 集中型(IEHG_FORCE_LUMPED)**

```json
{
  "Argument": {
    "TABLE_NAME": "Lumped",
    "TABLE_TYPE": "IEHG_FORCE_LUMPED",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Fx/Force", "Fx/Time", "Fy/Force", "Fy/Time", "Fz/Force", "Fz/Time", "Mx/Force", "Mx/Time", "My/Force", "My/Time", "Mz/Force", "Mz/Time"],
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Lumped": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Fx/Force", "Fx/Time", "Fy/Force", "Fy/Time", "Fz/Force", "Fz/Time", "Mx/Force", "Mx/Time", "My/Force", "My/Time", "Mz/Force", "Mz/Time"],
    "DATA": [
      ["1", "3", "Center", "Column", "Elcent(max)", "3412.418000000000", "3.099999904633", "-", "-", "-", "-", "-", "-", "-", "-", "-", "-"],
      ["2", "3", "I", "Column", "Elcent(max)", "-", "-", "750.083437500000", "3.200000047684", "902.629812500000", "2.599999904633", "-", "-", "2828.398250000000", "2.599999904633", "3067.439000000000", "2.099999904633"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 집중형 힌지의 최대 부재력/발생시각 테이블 추출 ────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Lumped",
        "TABLE_TYPE": "IEHG_FORCE_LUMPED",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
print("rows:", len(res["Lumped"]["DATA"]))
```

---

### B-6. Inelastic Hinge Deformation（非彈性鉸變形）<a id="inelastic-hinge-deformation"></a>

> **功能：** 按 6 個分量（Dx~Rz）提取非彈性鉸的**最大變形（Deform）及發生時刻（Time）**。

#### `TABLE_TYPE`

| 值 | 鉸類型 |
|----|-----------|
| `"IEHG_DEFORM_LUMPED"` | 集中型 |
| `"IEHG_DEFORM_DIST"` | 分佈型 |
| `"IEHG_DEFORM_SPRING"` | 彈簧 |
| `"IEHG_DEFORM_TRUSS"` | 桁架 |
| `"IEHG_DEFORM_WALL"` | 牆 |

#### Response HEAD（按鉸類型）

> ⚠️ 2026-08-26 確認（article id `36020548520601`）：與 [B-5](#inelastic-hinge-force) 相同，舊版中 Truss/Spring 標籤互相顛倒 — 已更正。

- **Lumped / Dist:** `["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/Deform", "Dx/Time", "Dy/Deform", "Dy/Time", "Dz/Deform", "Dz/Time", "Rx/Deform", "Rx/Time", "Ry/Deform", "Ry/Time", "Rz/Deform", "Rz/Time"]`
- **Truss:** `["Index", "Elem", "InelasticHingeProp.", "Load", "Dx/Deform", "Dx/Time"]`
- **Wall:** `["Index", "WallID", "Story", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/Deform", "Dx/Time", ... , "Rz/Deform", "Rz/Time"]`
- **Spring:** `["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Dx/Deform", "Dx/Time", ... , "Rz/Deform", "Rz/Time"]`

#### Request / Response JSON

**POST Request Body — 集中型(IEHG_DEFORM_LUMPED)**

```json
{
  "Argument": {
    "TABLE_NAME": "Lumped",
    "TABLE_TYPE": "IEHG_DEFORM_LUMPED",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/Deform", "Dx/Time", "Dy/Deform", "Dy/Time", "Dz/Deform", "Dz/Time", "Rx/Deform", "Rx/Time", "Ry/Deform", "Ry/Time", "Rz/Deform", "Rz/Time"],
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Lumped": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/Deform", "Dx/Time", "Dy/Deform", "Dy/Time", "Dz/Deform", "Dz/Time", "Rx/Deform", "Rx/Time", "Ry/Deform", "Ry/Time", "Rz/Deform", "Rz/Time"],
    "DATA": [
      ["1", "3", "Center", "Column", "Elcent(max)", "0.004969955422", "3.099999904633", "-", "-", "-", "-", "-", "-", "-", "-", "-", "-"],
      ["2", "3", "I", "Column", "Elcent(max)", "-", "-", "0.003640656127", "3.200000047684", "0.004381065723", "2.599999904633", "-", "-", "0.053212597966", "2.599999904633", "0.057932153344", "2.099999904633"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 분포형 힌지의 변형 테이블을 추출 ─────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Distributed",
        "TABLE_TYPE": "IEHG_DEFORM_DIST",     # 분포형
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
key = next(iter(res))
print("table:", key, "/ rows:", len(res[key]["DATA"]))
```

---

### B-7. Inelastic Hinge Element Rotation（非彈性鉸單元轉角）<a id="inelastic-hinge-element-rotation"></a>

> **功能：** 按 Ry·Rz 分量提取非彈性鉸單元的**轉角（Rotation）及發生時刻（Time）**。有梁和牆兩種類型。

#### `TABLE_TYPE`

| 值 | 類型 |
|----|------|
| `"IEHG_ELEM_ROT_BEAM"` | 梁（Beam）單元轉角 |
| `"IEHG_ELEM_ROT_WALL"` | 牆（Wall）單元轉角 |

#### Response HEAD（按類型）

- **Beam:** `["Index", "Elem", "Load", "Part", "Ry/Rotation", "Ry/Time", "Rz/Rotation", "Rz/Time"]`
- **Wall:** `["Index", "Story", "WallID", "Load", "Part", "Ry/Rotation", "Ry/Time", "Rz/Rotation", "Rz/Time"]`

#### Request / Response JSON

**POST Request Body — 梁(IEHG_ELEM_ROT_BEAM)**

```json
{
  "Argument": {
    "TABLE_NAME": "Beam",
    "TABLE_TYPE": "IEHG_ELEM_ROT_BEAM",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "Load", "Part", "Ry/Rotation", "Ry/Time", "Rz/Rotation", "Rz/Time"],
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Beam": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Ry/Rotation", "Ry/Time", "Rz/Rotation", "Rz/Time"],
    "DATA": [
      ["1", "2", "Elcent(max)", "I", "0.074839800000", "2.600000000000", "0.096699700000", "3.200000000000"],
      ["2", "2", "Elcent(max)", "J", "0.056081600000", "2.600000000000", "0.080104800000", "3.200000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 보 요소의 소성 회전각(Ry/Rz)과 발생 시각 추출 ────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Beam",
        "TABLE_TYPE": "IEHG_ELEM_ROT_BEAM",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
for row in res["Beam"]["DATA"]:
    print(f"  elem {row[1]} {row[3]}  Ry={row[4]} (t={row[5]})  Rz={row[6]} (t={row[7]})")
```

---

### B-8. Inelastic Hinge Ductility Factor(D/D1)（非彈性鉸延性係數）<a id="inelastic-hinge-ductility-factor-d-d1"></a>

> **功能：** 按 6 個分量提取非彈性鉸的**延性係數 D/D1**（相對于第 1 次降伏）的最大值及發生時刻。

#### `TABLE_TYPE`

| 值 | 鉸類型 |
|----|-----------|
| `"IEHG_DUCT_D1_LUMPED"` | 集中型 |
| `"IEHG_DUCT_D1_DIST"` | 分佈型 |
| `"IEHG_DUCT_D1_SPRING"` | 彈簧 |
| `"IEHG_DUCT_D1_TRUSS"` | 桁架 |
| `"IEHG_DUCT_D1_WALL"` | 牆 |

#### Response HEAD（按鉸類型）

> ⚠️ 2026-08-26 確認（article id `36020795064089`）：與 [B-5](#inelastic-hinge-force) 相同，舊版中 Truss/Spring 標籤互相顛倒 — 已更正。

- **Lumped:** `["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max", "Dx/Time", "Dy/max", "Dy/Time", "Dz/max", "Dz/Time", "Rx/max", "Rx/Time", "Ry/max", "Ry/Time", "Rz/max", "Rz/Time"]`
- **Dist:** `["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max(D/D1)", "Dx/Time", "Dy/max(D/D1)", "Dy/Time", "Dz/max(D/D1)", "Dz/Time", "Rx/max(D/D1)", "Rx/Time", "Ry/max(D/D1)", "Ry/Time", "Rz/max(D/D1)", "Rz/Time"]`
- **Truss:** `["Index", "Elem", "InelasticHingeProp.", "Load", "Dx/max(D/D1)", "Dx/Time"]`
- **Wall:** `["Index", "WallID", "Story", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max", "Dx/Time", ... , "Rz/max", "Rz/Time"]`
- **Spring:** `["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Dx/max(D/D1)", "Dx/Time", ... , "Rz/max(D/D1)", "Rz/Time"]`

#### Request / Response JSON

**POST Request Body — 集中型(IEHG_DUCT_D1_LUMPED)**

```json
{
  "Argument": {
    "TABLE_NAME": "Lumped",
    "TABLE_TYPE": "IEHG_DUCT_D1_LUMPED",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max", "Dx/Time", "Dy/max", "Dy/Time", "Dz/max", "Dz/Time", "Rx/max", "Rx/Time", "Ry/max", "Ry/Time", "Rz/max", "Rz/Time"],
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Lumped": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max", "Dx/Time", "Dy/max", "Dy/Time", "Dz/max", "Dz/Time", "Rx/max", "Rx/Time", "Ry/max", "Ry/Time", "Rz/max", "Rz/Time"],
    "DATA": [
      ["1", "3", "Center", "Column", "Elcent(max)", "53.748348", "3.100000", "-", "-", "-", "-", "-", "-", "-", "-", "-", "-"],
      ["2", "3", "I", "Column", "Elcent(max)", "-", "-", "16.149096", "3.200000", "20.864525", "2.700000", "-", "-", "609.587769", "2.600000", "663.790100", "3.200000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 집중형 힌지 연성도 D/D1 테이블 추출 ──────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Lumped",
        "TABLE_TYPE": "IEHG_DUCT_D1_LUMPED",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
print("HEAD:", res["Lumped"]["HEAD"])
```

---

### B-9. Inelastic Hinge Ductility Factor(D/D2)（非彈性鉸延性係數）<a id="inelastic-hinge-ductility-factor-d-d2"></a>

> **功能：** 按 6 個分量提取非彈性鉸的**延性係數 D/D2**（相對于第 2 次降伏）的最大值及發生時刻。

#### `TABLE_TYPE`

| 值 | 鉸類型 |
|----|-----------|
| `"IEHG_DUCT_D2_LUMPED"` | 集中型 |
| `"IEHG_DUCT_D2_DIST"` | 分佈型 |
| `"IEHG_DUCT_D2_SPRING"` | 彈簧 |
| `"IEHG_DUCT_D2_TRUSS"` | 桁架 |
| `"IEHG_DUCT_D2_WALL"` | 牆 |

#### Response HEAD（按鉸類型）

> ⚠️ 2026-08-26 確認（article id `36020877017497`）：與 [B-5](#inelastic-hinge-force) 相同，舊版中 Truss/Spring 標籤互相顛倒 — 已更正。

- **Lumped:** `["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max(D/D2)", "Dx/Time", "Dy/max(D/D2)", "Dy/Time", "Dz/max(D/D2)", "Dz/Time", "Rx/max(D/D2)", "Rx/Time", "Ry/max(D/D2)", "Ry/Time", "Rz/max(D/D2)", "Rz/Time"]`
- **Dist / Wall:** `["Index", ... , "Dx/max", "Dx/Time", ... , "Rz/max", "Rz/Time"]`（Dist 使用 `Elem` 列，Wall 使用 `WallID`·`Story` 列）
- **Truss:** `["Index", "Elem", "InelasticHingeProp.", "Load", "Dx/max(D/D2)", "Dx/Time"]`
- **Spring:** `["Index", "GeneralLink/No", "GeneralLink/Prop.", "GeneralLink/Node1", "GeneralLink/Node2", "InelasticHingeProp.", "Load", "Dx/max(D/D2)", "Dx/Time", ... , "Rz/max(D/D2)", "Rz/Time"]`

#### Request / Response JSON

**POST Request Body — 集中型(IEHG_DUCT_D2_LUMPED)**

```json
{
  "Argument": {
    "TABLE_NAME": "Lumped",
    "TABLE_TYPE": "IEHG_DUCT_D2_LUMPED",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": { "FORCE": "kN", "DIST": "m" },
    "STYLES": { "FORMAT": "Fixed", "PLACE": 12 },
    "COMPONENTS": ["Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max", "Dx/Time", "Dy/max", "Dy/Time", "Dz/max", "Dz/Time", "Rx/max", "Rx/Time", "Ry/max", "Ry/Time", "Rz/max", "Rz/Time"],
    "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body**

```json
{
  "Lumped": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "HingeLocation", "InelasticHingeProp.", "Load", "Dx/max(D/D2)", "Dx/Time", "Dy/max(D/D2)", "Dy/Time", "Dz/max(D/D2)", "Dz/Time", "Rx/max(D/D2)", "Rx/Time", "Ry/max(D/D2)", "Ry/Time", "Rz/max(D/D2)", "Rz/Time"],
    "DATA": [
      ["1", "3", "Center", "Column", "Elcent(max)", "27.468795776367", "3.099999904633", "-", "-", "-", "-", "-", "-", "-", "-", "-", "-"],
      ["2", "3", "I", "Column", "Elcent(max)", "-", "-", "0.000000000000", "0.000000000000", "0.000000000000", "0.000000000000", "-", "-", "96.578498840332", "2.599999904633", "105.144279479980", "2.099999904633"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── 벽체 힌지 연성도 D/D2 테이블 추출 ────────────────────────────
payload = {
    "Argument": {
        "TABLE_NAME": "Wall",
        "TABLE_TYPE": "IEHG_DUCT_D2_WALL",     # 벽체 힌지
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "TH_LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    }
}
res = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS).json()
key = next(iter(res))
print("table:", key, "/ rows:", len(res[key]["DATA"]))
```

<!-- om-fields:36020548520601 -->
**OM 原文附加字段 — Inelastic Hinge Deformation - TH Result Table ([36020548520601](https://support.midasuser.com/hc/en-us/articles/36020548520601))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | Time History Load Case Name · NAME · NAME + "(TH:all)" · NAME + "(TH:max)" · NAME + "(TH:min)" | `"STAGE_STEP"` | Array [String] | All | Optional |

<!-- /om-fields -->


---

## 組 C. 時程結果表（`post/TABLE`）<a id="group-c"></a>

### 組 C 通用參數

`POST {base url}/post/TABLE` · Active Methods: `POST`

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

### C-1. Displacement / Velocity / Acceleration（位移 / 速度 / 加速度）<a id="displacement-velocity-acceleration"></a>

> **功能：** 提取時程分析的節點位移·速度·絕對加速度·相對加速度。
>
> **Source**: [Displacement/Velocity/Acceleration - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36019076720921) (2026-11-26 已文檔化)
>
> ⚠️ Displacement 回應範例的最上層 Key 為 `"Example"`。其餘三個範例使用與請求中的 `TABLE_NAME` 相同的 Key。已保持原文原樣。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"THISDISPLACEMENT"` | 位移 |
| `"THISVELOCITY"` | 速度 |
| `"THISABSOLUTEACCEL"` | 絕對加速度（Absolute Acceleration） |
| `"THISRELATIVEACCEL"` | 相對加速度（Relative Acceleration） |

#### Response HEAD

`["Index", "Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 載重名稱與類型 · 靜力載重狀況 / NAME + "(ST)" · 載重組合 / NAME + "(CB)" / NAME + "(CB:all)" / NAME + "(CB:max)" / NAME + "(CB:min)" · 施工階段 / NAME + "(CS)" · 反應譜 / NAME + "(RS)" · 移動載重 / NAME + "(MV:all)" / NAME + "(MV:max)" / NAME + "(MV:min)" · 沉陷載重 / NAME + "(SM:all)" / NAME + "(SM:max)" / NAME + "(SM:min)" | `"LOAD_CASE_NAMES"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Displacement**

```json
{
  "Argument": {
    "TABLE_NAME": "Displacement",
    "TABLE_TYPE": "THISDISPLACEMENT",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "NODE_ELEMS": {"KEYS": [10]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Request Body — Velocity**

```json
{
  "Argument": {
    "TABLE_NAME": "Velocity",
    "TABLE_TYPE": "THISVELOCITY",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "NODE_ELEMS": {"KEYS": [10]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Request Body — Absolute Acceleration**

```json
{
  "Argument": {
    "TABLE_NAME": "AbsoluteAcceleration",
    "TABLE_TYPE": "THISABSOLUTEACCEL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "NODE_ELEMS": {"KEYS": [10]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Request Body — Relative Acceleration**

```json
{
  "Argument": {
    "TABLE_NAME": "RelativeAcceleration",
    "TABLE_TYPE": "THISRELATIVEACCEL",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "NODE_ELEMS": {"KEYS": [10]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body — Displacement**

```json
{
  "Example": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "DATA": [
      ["1", "10", "Elcent(max)", "596.416378612533", "2.600000000000", "653.432783248434", "2.600000000000", "500.789364547815", "2.400000000000", "0.246347948089", "2.100000000000", "0.203149986317", "2.400000000000", "0.081485738031", "4.600000000000"],
      ["2", "10", "Elcent(min)", "-793.410551124026", "2.100000000000", "-763.692215616999", "2.100000000000", "-669.752215933897", "2.000000000000", "-0.203251540673", "2.400000000000", "-0.244702299160", "2.100000000000", "-0.085078675200", "5.000000000000"]
    ]
  }
}
```

**POST Response Body — Velocity**

```json
{
  "Velocity": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "DATA": [
      ["1", "10", "Elcent(max)", "4.195017337799", "2.400000000000", "4.122277736664", "2.400000000000", "6.590407848358", "2.200000000000", "2.059892416000", "2.500000000000", "2.164476156235", "2.200000000000", "0.510402321815", "4.400000000000"],
      ["2", "10", "Elcent(min)", "-4.455899715424", "1.900000000000", "-4.244371891022", "1.900000000000", "-4.951992511749", "1.900000000000", "-2.163064241409", "2.200000000000", "-2.091286659241", "2.500000000000", "-0.613315522671", "4.900000000000"]
    ]
  }
}
```

**POST Response Body — Absolute Acceleration**

```json
{
  "AbsoluteAcceleration": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "DATA": [
      ["1", "10", "Elcent(max)", "16.357984730419", "5.000000000000", "12.261610814314", "3.100000000000", "51.913863260315", "2.700000000000", "27.889919281006", "2.400000000000", "24.016025543213", "2.100000000000", "3.462173938751", "4.200000000000"],
      ["2", "10", "Elcent(min)", "-15.169878465651", "2.600000000000", "-17.553484422682", "2.600000000000", "-48.886538532521", "2.300000000000", "-24.006631851196", "2.100000000000", "-28.005668640137", "2.400000000000", "-3.807588338852", "4.700000000000"]
    ]
  }
}
```

**POST Response Body — Relative Acceleration**

```json
{
  "RelativeAcceleration": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Node", "Load", "DX/DX", "DX/Time/Step", "DY/DY", "DY/Time/Step", "DZ/DZ", "DZ/Time/Step", "RX/RX", "RX/Time/Step", "RY/RY", "RY/Time/Step", "RZ/RZ", "RZ/Time/Step"],
    "DATA": [
      ["1", "10", "Elcent(max)", "40.562923431396", "2.100000000000", "41.699108123779", "2.100000000000", "66.987838745117", "2.100000000000", "27.889919281006", "2.400000000000", "24.016025543213", "2.100000000000", "3.462173938751", "4.200000000000"],
      ["2", "10", "Elcent(min)", "-33.107425689697", "4.500000000000", "-34.653484344482", "2.600000000000", "-55.846538543701", "2.300000000000", "-24.006631851196", "2.100000000000", "-28.005668640137", "2.400000000000", "-3.807588338852", "4.700000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'Displacement',
        'TABLE_TYPE': 'THISDISPLACEMENT',
        'UNIT': {'FORCE': 'N', 'DIST': 'mm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [10]},
        'LOAD_CASE_NAMES': ['Elcent(TH:max)', 'Elcent(TH:min)']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = next(iter(resp.json().values()), {})  # 응답 최상위 키가 예제마다 다를 수 있음
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### C-2. Beam Force (Time History)（梁內力（時程））<a id="beam-force-time-history"></a>

> **功能：** 提取時程分析的梁內力。
>
> **Source**: [Beam Force - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36020023438361) (2026-11-26 已文檔化)
>
> ⚠️ `PARTS` 的取值在 Specifications 表中寫為 `"Part I"` 這樣帶空格的形式，而請求範例為 `"PartI"`/`"PartJ"`。與第 402 章相同，采用範例寫法。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"THISBEAMFORCE"` | 梁單元內力 |

#### Response HEAD

`["Index", "Elem", "Load", "Part", "Axial/Force", "Axial/Time/Step", "Shear-y/Force", "Shear-y/Time/Step", "Shear-z/Force", "Shear-z/Time/Step", "Torsion/Force", "Torsion/Time/Step", "Moment-y/Force", "Moment-y/Time/Step", "Moment-z/Force", "Moment-z/Time/Step"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 載重名稱與類型 · 靜力載重狀況 / NAME + "(ST)" · 載重組合 / NAME + "(CB)" / NAME + "(CB:all)" / NAME + "(CB:max)" / NAME + "(CB:min)" · 施工階段 / NAME + "(CS)" · 反應譜 / NAME + "(RS)" · 移動載重 / NAME + "(MV:all)" / NAME + "(MV:max)" / NAME + "(MV:min)" · 沉陷載重 / NAME + "(SM:all)" / NAME + "(SM:max)" / NAME + "(SM:min)" | `"LOAD_CASE_NAMES"` | Array[String] | All | Optional |
| 9 | 單元位置編號 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Beam Force**

```json
{
  "Argument": {
    "TABLE_NAME": "BeamForce",
    "TABLE_TYPE": "THISBEAMFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Load", "Part", "Axial/Force", "Axial/Time/Step", "Shear-y/Force", "Shear-y/Time/Step", "Shear-z/Force", "Shear-z/Time/Step", "Torsion/Force", "Torsion/Time/Step", "Moment-y/Force", "Moment-y/Time/Step", "Moment-z/Force", "Moment-z/Time/Step"],
    "NODE_ELEMS": {"KEYS": [2]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"],
    "PARTS": ["PartI", "PartJ"]
  }
}
```

**POST Response Body — Beam Force**

```json
{
  "BeamForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Part", "Axial/Force", "Axial/Time/Step", "Shear-y/Force", "Shear-y/Time/Step", "Shear-z/Force", "Shear-z/Time/Step", "Torsion/Force", "Torsion/Time/Step", "Moment-y/Force", "Moment-y/Time/Step", "Moment-z/Force", "Moment-z/Time/Step"],
    "DATA": [
      ["1", "2", "Elcent(max)", "I", "3173.563394791860", "3.100000000000", "577.907231453647", "3.200000000000", "699.454595387362", "2.700000000000", "480.302606335478", "4.600000000000", "1568.113590604420", "2.600000000000", "1914.476246927190", "3.200000000000"],
      ["2", "2", "Elcent(max)", "J", "3173.563394791860", "3.100000000000", "577.907231453647", "3.200000000000", "699.454595387362", "2.700000000000", "480.302606335478", "4.600000000000", "908.701560443666", "2.600000000000", "1346.071767485260", "2.100000000000"],
      ["3", "2", "Elcent(min)", "I", "-3128.073061845680", "2.800000000000", "-718.715116909429", "2.700000000000", "-533.203881847885", "2.300000000000", "-495.045917555815", "5.000000000000", "-1710.453319273460", "5.000000000000", "-1743.503716441520", "2.600000000000"],
      ["4", "2", "Elcent(min)", "J", "-3128.073061845680", "2.800000000000", "-718.715116909429", "2.700000000000", "-533.203881847885", "2.300000000000", "-495.045917555815", "5.000000000000", "-1330.633282797570", "2.100000000000", "-1030.259814079540", "2.600000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'BeamForce',
        'TABLE_TYPE': 'THISBEAMFORCE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [2]},
        'LOAD_CASE_NAMES': ['Elcent(TH:max)', 'Elcent(TH:min)'],
        'PARTS': ['PartI', 'PartJ']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('BeamForce', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### C-3. Truss Force (Time History)（桁架內力（時程））<a id="truss-force-time-history"></a>

> **功能：** 提取時程分析的桁架內力。
>
> **Source**: [Truss Force - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36020089749913) (2026-11-26 已文檔化)
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"THISTRUSSFORCE"` | 桁架內力 |

#### Response HEAD

`["Index", "Elem", "Load", "Force-I/Force", "Force-I/Time/Step", "Force-J/Force", "Force-J/Time/Step"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 載重名稱與類型 · 靜力載重狀況 / NAME + "(ST)" · 載重組合 / NAME + "(CB)" / NAME + "(CB:all)" / NAME + "(CB:max)" / NAME + "(CB:min)" · 施工階段 / NAME + "(CS)" · 反應譜 / NAME + "(RS)" · 移動載重 / NAME + "(MV:all)" / NAME + "(MV:max)" / NAME + "(MV:min)" · 沉陷載重 / NAME + "(SM:all)" / NAME + "(SM:max)" / NAME + "(SM:min)" | `"LOAD_CASE_NAMES"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Truss Force**

```json
{
  "Argument": {
    "TABLE_NAME": "TrussForce",
    "TABLE_TYPE": "THISTRUSSFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Load", "Force-I/Force", "Force-I/Time/Step", "Force-J/Force", "Force-J/Time/Step"],
    "NODE_ELEMS": {"KEYS": [49]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body — Truss Force**

```json
{
  "TrussForce": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Elem", "Load", "Force-I/Force", "Force-I/Time/Step", "Force-J/Force", "Force-J/Time/Step"],
    "DATA": [
      ["1", "49", "Elcent(max)", "832.172999263829", "2.100000000000", "832.172999263829", "2.100000000000"],
      ["2", "49", "Elcent(min)", "-841.719193446358", "5.000000000000", "-841.719193446358", "5.000000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'TrussForce',
        'TABLE_TYPE': 'THISTRUSSFORCE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [49]},
        'LOAD_CASE_NAMES': ['Elcent(TH:max)', 'Elcent(TH:min)']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('TrussForce', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### C-4. General Link (Time History)（一般連接（時程））<a id="general-link-time-history"></a>

> **功能：** 提取時程分析的一般連接內力·變形。
>
> **Source**: [General Link - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36020136483353) (2026-11-26 已文檔化)
>
> ⚠️ JSON Schema 中有 `OPT_CS`·`STAGE_STEP`，但 Specifications 表中沒有。按照表，未將其放入參數表。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"THISGLINKFORCE"` | 一般連接 - 內力（General Link - Force） |
| `"THISGLINKDEFORMATION"` | 一般連接 - 變形（General Link - Deformation） |

#### Response HEAD

**General Link-Force**: `["Index", "No.", "Load", "Node", "Axial/Force", "Axial/Time/Step", "Shear-y/Force", "Shear-y/Time/Step", "Shear-z/Force", "Shear-z/Time/Step", "Torsion/Force", "Torsion/Time/Step", "Moment-y/Force", "Moment-y/Time/Step", "Moment-z/Force", "Moment-z/Time/Step"]`

**General Link-Deformation**: `["Index", "No.", "Load", "Node1", "Node2", "Dx/Deformation", "Dx/Time/Step", "Dy/Deformation", "Dy/Time/Step", "Dz/Deformation", "Dz/Time/Step", "Rx/Deformation", "Rx/Time/Step", "Ry/Deformation", "Ry/Time/Step", "Rz/Deformation", "Rz/Time/Step"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 載重名稱與類型 · 靜力載重狀況 / NAME + "(ST)" · 載重組合 / NAME + "(CB)" / NAME + "(CB:all)" / NAME + "(CB:max)" / NAME + "(CB:min)" · 施工階段 / NAME + "(CS)" · 反應譜 / NAME + "(RS)" · 移動載重 / NAME + "(MV:all)" / NAME + "(MV:max)" / NAME + "(MV:min)" · 沉陷載重 / NAME + "(SM:all)" / NAME + "(SM:max)" / NAME + "(SM:min)" | `"LOAD_CASE_NAMES"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — General Link-Force**

```json
{
  "Argument": {
    "TABLE_NAME": "GeneralLink-Force",
    "TABLE_TYPE": "THISGLINKFORCE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["No.", "Load", "Node", "Axial/Force", "Axial/Time/Step", "Shear-y/Force", "Shear-y/Time/Step", "Shear-z/Force", "Shear-z/Time/Step", "Torsion/Force", "Torsion/Time/Step", "Moment-y/Force", "Moment-y/Time/Step", "Moment-z/Force", "Moment-z/Time/Step"],
    "NODE_ELEMS": {"KEYS": [1]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Request Body — General Link-Deformation**

```json
{
  "Argument": {
    "TABLE_NAME": "GeneralLink-Deformation",
    "TABLE_TYPE": "THISGLINKDEFORMATION",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["No.", "Load", "Node1", "Node2", "Dx/Deformation", "Dx/Time/Step", "Dy/Deformation", "Dy/Time/Step", "Dz/Deformation", "Dz/Time/Step", "Rx/Deformation", "Rx/Time/Step", "Ry/Deformation", "Ry/Time/Step", "Rz/Deformation", "Rz/Time/Step"],
    "NODE_ELEMS": {"KEYS": [1]},
    "LOAD_CASE_NAMES": ["Elcent(TH:max)", "Elcent(TH:min)"]
  }
}
```

**POST Response Body — General Link-Force**

```json
{
  "GeneralLink-Force": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "No.", "Load", "Node", "Axial/Force", "Axial/Time/Step", "Shear-y/Force", "Shear-y/Time/Step", "Shear-z/Force", "Shear-z/Time/Step", "Torsion/Force", "Torsion/Time/Step", "Moment-y/Force", "Moment-y/Time/Step", "Moment-z/Force", "Moment-z/Time/Step"],
    "DATA": [
      ["1", "1", "Elcent(max)", "18", "499.476687500000", "2.400000000000", "450.036250000000", "3.200000000000", "515.898968750000", "2.600000000000", "475.261125000000", "4.600000000000", "1451.482750000000", "2.400000000000", "1180.272500000000", "2.100000000000"],
      ["2", "1", "Elcent(min)", "18", "-669.949250000000", "2.000000000000", "-555.443812500000", "2.600000000000", "-517.579125000000", "5.000000000000", "-487.232062500000", "5.000000000000", "-1146.132750000000", "2.100000000000", "-1339.953625000000", "2.400000000000"]
    ]
  }
}
```

**POST Response Body — General Link-Deformation**

```json
{
  "GeneralLink-Deformation": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "No.", "Load", "Node1", "Node2", "Dx/Deformation", "Dx/Time/Step", "Dy/Deformation", "Dy/Time/Step", "Dz/Deformation", "Dz/Time/Step", "Rx/Deformation", "Rx/Time/Step", "Ry/Deformation", "Ry/Time/Step", "Rz/Deformation", "Rz/Time/Step"],
    "DATA": [
      ["1", "1", "Elcent(max)", "18", "10", "0.500344097614", "2.400000000000", "0.450891047716", "3.200000000000", "0.515045344830", "2.600000000000", "0.047441307455", "4.600000000000", "0.145236372948", "2.400000000000", "0.117942161858", "2.100000000000"],
      ["2", "1", "Elcent(min)", "18", "10", "-0.669098973274", "2.000000000000", "-0.554590106010", "2.600000000000", "-0.516815662384", "5.000000000000", "-0.048638608307", "5.000000000000", "-0.114528223872", "2.100000000000", "-0.134083509445", "2.400000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'GeneralLink-Force',
        'TABLE_TYPE': 'THISGLINKFORCE',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1]},
        'LOAD_CASE_NAMES': ['Elcent(TH:max)', 'Elcent(TH:min)']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('GeneralLink-Force', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 組 D. Fiber Section 時程結果表（`post/TABLE`）<a id="group-d"></a>

### 組 D 通用參數

`POST {base url}/post/TABLE` · Active Methods: `POST`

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

### D-1. Fiber Section Estimate Yield Strength（纖維斷面降伏強度估算）<a id="fiber-section-estimate-yield-strength"></a>

> **功能：** 提取纖維斷面的降伏強度估算結果。
>
> **Source**: [Fiber Section Estimate Yield Strength - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/39237582598937) (2026-11-26 已文檔化)
>
> ⚠️ 載重狀況 Key 在 Specifications 表·JSON Schema 中為 `LOAD_CASE_NAMES`，在請求範例中為 `TH_LOAD_CASE_NAMES`，兩者不一致。按範例優先原則使用 `TH_LOAD_CASE_NAMES`（與第 405 章 B 組的時程表使用相同的 Key）。
>
> ⚠️ Specifications 表中 `TABLE_TYPE` 的說明為 "Beam Force"，而 JSON Schema 的 enum 為 `"THISBEAMFORCE"`。判斷是從 Beam Force 文章中複製而來，因此采用範例中的值。
>
> ⚠️ `TABLE_TYPE` 值中的 `YILED`（Yield 的筆誤）在表和範例中一致，因此原樣使用。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"FIBR_YILEDSTRENGTH"` | 降伏強度估算（Estimate Yield Strength） |

#### Response HEAD

`["Index", "Type", "Definition", "Elem", "Hinge Location", "Inelastic Hinge Prop.", "Load Case", "Crack/Rc'", "Crack/Mc'", "Crack/Step", "Yield/Ry'", "Yield/My'", "Yield/Step", "Ultimate/Ru", "Ultimate/Mu", "Ultimate/Step", "Estimate Yield/Ry", "Estimate Yield/My", "Estimate Yield/Step", "Mmax", "Ieff", "Ieff/I"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 時程載重名稱（Time History Load Name） | `"TH_LOAD_CASE_NAMES"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Yield Strength**

```json
{
  "Argument": {
    "TABLE_NAME": "YieldStrength",
    "TABLE_TYPE": "FIBR_YILEDSTRENGTH",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Type", "Definition", "Elem", "Hinge Location", "Inelastic Hinge Prop.", "Load Case", "Crack/Rc'", "Crack/Mc'", "Crack/Step", "Yield/Ry'", "Yield/My'", "Yield/Step", "Ultimate/Ru", "Ultimate/Mu", "Ultimate/Step", "Estimate Yield/Ry", "Estimate Yield/My", "Estimate Yield/Step", "Mmax", "Ieff", "Ieff/I"],
    "NODE_ELEMS": {"KEYS": [1240]},
    "TH_LOAD_CASE_NAMES": ["kh"]
  }
}
```

**POST Response Body — Yield Strength**

```json
{
  "YieldStrength": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "Type", "Definition", "Elem", "Hinge Location", "Inelastic Hinge Prop.", "Load Case", "Crack/Rc'", "Crack/Mc'", "Crack/Step", "Yield/Ry'", "Yield/My'", "Yield/Step", "Ultimate/Ru", "Ultimate/Mu", "Ultimate/Step", "Estimate Yield/Ry", "Estimate Yield/My", "Estimate Yield/Step", "Mmax", "Ieff", "Ieff/I"],
    "DATA": [
      ["1", "Distributed", "Fiber", "1240", "1-Pos", "P2(2) (CONC)", "kh(all)", "0.000000000000", "0.000000000000", "-1", "0.002047820000", "0.000000000000", "75", "0.002142960000", "49560.500000000000", "78", "0.002088760000", "48668.300000000003", "78", "48947.599999999999", "0.116501000000", "1.135970000000"],
      ["2", "Distributed", "Fiber", "1240", "2-Pos", "P2(2) (CONC)", "kh(all)", "0.000000000000", "0.000000000000", "-1", "0.002071200000", "0.000000000000", "79", "0.002132520000", "49410.199999999997", "81", "0.002076460000", "48357.500000000000", "81", "48824.900000000001", "0.116442000000", "1.135400000000"],
      ["3", "Distributed", "Fiber", "1240", "3-Pos", "P2(2) (CONC)", "kh(all)", "0.000000000000", "0.000000000000", "-1", "0.002058940000", "0.000000000000", "82", "0.002148490000", "49642.699999999997", "85", "0.002096510000", "48837.599999999999", "85", "49087.199999999997", "0.116474000000", "1.135710000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'YieldStrength',
        'TABLE_TYPE': 'FIBR_YILEDSTRENGTH',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1240]},
        'TH_LOAD_CASE_NAMES': ['kh']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('YieldStrength', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### D-2. Fiber Section Elastic Modulus Retention Rate（纖維斷面彈性模量保持率）<a id="fiber-section-elastic-modulus-retention-rate"></a>

> **功能：** 提取纖維斷面的彈性模量保持率結果。
>
> **Source**: [Fiber Section Elastic Modulus Retention Rate - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/39237678441497) (2026-11-26 已文檔化)
>
> **僅限 MIDAS Civil NX JP 版本**（官方目錄中的 `ᴶ⁾` 標記）。範例中的 `COMPONENTS` 和回應值為日語。
>
> ⚠️ 載重狀況 Key 在 Specifications 表·JSON Schema 中為 `LOAD_CASE_NAMES`，在請求範例中為 `TH_LOAD_CASE_NAMES`，兩者不一致。按範例優先原則使用 `TH_LOAD_CASE_NAMES`（與第 405 章 B 組的時程表使用相同的 Key）。
>
> ⚠️ Specifications 表中 `TABLE_TYPE` 的說明為 "Beam Force"，而 JSON Schema 的 enum 為 `"THISBEAMFORCE"`。判斷是從 Beam Force 文章中複製而來，因此采用範例中的值。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"FIBR_ELASTREMAIN"` | 彈性模量保持率（Elastic Modulus Retention Rate） |

#### Response HEAD

`["Index", "番号/要素", "番号/断面", "番号/セルNo.", "番号/荷重", "セル位置/y", "セル位置/z", "弾性剛性残存率/K", "セル面積/△A"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 時程載重名稱（Time History Load Name） | `"TH_LOAD_CASE_NAMES"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Elastic Modulus Retention Rate**

```json
{
  "Argument": {
    "TABLE_NAME": "ElasticModulus",
    "TABLE_TYPE": "FIBR_ELASTREMAIN",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["番号/要素", "番号/断面", "番号/セルNo.", "番号/荷重", "セル位置/y", "セル位置/z", "弾性剛性残存率/K", "セル面積/△A"],
    "TH_LOAD_CASE_NAMES": ["kh"]
  }
}
```

**POST Response Body — Elastic Modulus Retention Rate**

```json
{
  "ElasticModulus": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "番号/要素", "番号/断面", "番号/セルNo.", "番号/荷重", "セル位置/y", "セル位置/z", "弾性剛性残存率/K", "セル面積/△A"],
    "DATA": [
      ["1", "1203", "1-pos", "22", "kh", "-0.617750000000", "0.867600000000", "0.994194030762", "0.034029200000"],
      ["2", "1203", "1-pos", "23", "kh", "-0.441250000000", "0.867600000000", "0.996670603752", "0.034029200000"],
      ["1008", "1240", "3-pos", "183", "kh", "0.624750000000", "-0.874800000000", "0.797961592674", "0.034700400000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'ElasticModulus',
        'TABLE_TYPE': 'FIBR_ELASTREMAIN',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'TH_LOAD_CASE_NAMES': ['kh']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('ElasticModulus', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### D-3. Fiber Section Maximum Strain of The Cell（纖維斷面單元格最大應變）<a id="fiber-section-maximum-strain-of-the-cell"></a>

> **功能：** 提取纖維單元格的最大·最小應變結果。
>
> **Source**: [Fiber Section Maximum Strain of The Cell - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/39237774129433) (2026-11-26 已文檔化)
>
> **僅限 MIDAS Civil NX JP 版本**（官方目錄中的 `ᴶ⁾` 標記）。範例中的 `COMPONENTS` 和回應值為日語。
>
> ⚠️ 載重狀況 Key 在 Specifications 表·JSON Schema 中為 `LOAD_CASE_NAMES`，在請求範例中為 `TH_LOAD_CASE_NAMES`，兩者不一致。按範例優先原則使用 `TH_LOAD_CASE_NAMES`（與第 405 章 B 組的時程表使用相同的 Key）。
>
> ⚠️ Specifications 表中 `TABLE_TYPE` 的說明為 "Beam Force"，而 JSON Schema 的 enum 為 `"THISBEAMFORCE"`。判斷是從 Beam Force 文章中複製而來，因此采用範例中的值。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"FIBR_MAXCONTRACT"` | 單元格最大應變（Maximum Strain of The Cell） |

#### Response HEAD

`["Index", "要素", "断面位置", "材料", "荷重", "セルNo.", "最小/ε", "最小/時間/ステップ", "最大/ε", "最大/時間/ステップ"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點 / 單元編號輸入 · 兩種方法只能使用其一 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| 8 | 時程載重名稱（Time History Load Name） | `"TH_LOAD_CASE_NAMES"` | Array[String] | All | Optional |
| 9 | 斷面位置（Section Positions） | `"SECT_POSITION"` | String | All | Optional |
| 10 | 全部纖維單元格最小/最大應變表（All Fiber Cell Min/Max Strain Table） | `"FIBER_CELL_MINMAX"` | Boolean | false | Optional |

#### Request / Response JSON

**POST Request Body — Maximum Strain**

```json
{
  "Argument": {
    "TABLE_NAME": "MaximumStrain",
    "TABLE_TYPE": "FIBR_MAXCONTRACT",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["要素", "断面位置", "材料", "荷重", "セルNo.", "最小/ε", "最小/時間/ステップ", "最大/ε", "最大/時間/ステップ"],
    "NODE_ELEMS": {"KEYS": [1240]},
    "TH_LOAD_CASE_NAMES": ["kh"],
    "SECT_POSITION": "1to2",
    "FIBER_CELL_MINMAX": true
  }
}
```

**POST Response Body — Maximum Strain**

```json
{
  "MaximumStrain": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "要素", "断面位置", "材料", "荷重", "セルNo.", "最小/ε", "最小/時間/ステップ", "最大/ε", "最大/時間/ステップ"],
    "DATA": [
      ["1", "1240", "1-pos", "Concrete", "kh", "22", "-0.072529099882", "94.000000000000", "0.410933822393", "97.000000000000"],
      ["2", "1240", "1-pos", "Concrete", "kh", "24", "-0.086023047566", "93.000000000000", "0.337079584599", "97.000000000000"],
      ["408", "1240", "2-pos", "Steel", "kh", "204", "-0.417252540588", "94.000000000000", "0.165957629681", "100.000000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'MaximumStrain',
        'TABLE_TYPE': 'FIBR_MAXCONTRACT',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1240]},
        'TH_LOAD_CASE_NAMES': ['kh'],
        'SECT_POSITION': '1to2',
        'FIBER_CELL_MINMAX': True
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('MaximumStrain', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### D-4. Fiber Section Event Step（纖維斷面事件步）<a id="fiber-section-event-step"></a>

> **功能：** 提取纖維斷面的事件發生步驟結果。
>
> **Source**: [Fiber Section Event Step - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/39237785220505) (2026-11-26 已文檔化)
>
> **僅限 MIDAS Civil NX JP 版本**（官方目錄中的 `ᴶ⁾` 標記）。範例中的 `COMPONENTS` 和回應值為日語。
>
> ⚠️ 載重狀況 Key 在 Specifications 表·JSON Schema 中為 `LOAD_CASE_NAMES`，在請求範例中為 `TH_LOAD_CASE_NAMES`，兩者不一致。按範例優先原則使用 `TH_LOAD_CASE_NAMES`（與第 405 章 B 組的時程表使用相同的 Key）。
>
> ⚠️ Specifications 表中 `TABLE_TYPE` 的說明為 "Beam Force"，而 JSON Schema 的 enum 為 `"THISBEAMFORCE"`。判斷是從 Beam Force 文章中複製而來，因此采用範例中的值。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"FIBR_EVENTSTEP"` | 事件步（Event Step） |

#### Response HEAD

`["Index", "要素", "断面位置", "荷重", "鉄骨/引張降伏/セルNo.", "鉄骨/引張降伏/ε", "鉄骨/引張降伏/時間/ステップ", "鉄骨/圧縮降伏/セルNo.", "鉄骨/圧縮降伏/ε", "鉄骨/圧縮降伏/時間/ステップ"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點 / 單元編號輸入 · 兩種方法只能使用其一 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| 8 | 時程載重名稱（Time History Load Name） | `"TH_LOAD_CASE_NAMES"` | Array[String] | All | Optional |
| 9 | 斷面位置（Section Positions） | `"SECT_POSITION"` | String | All | Optional |

#### Request / Response JSON

**POST Request Body — Event Step**

```json
{
  "Argument": {
    "TABLE_NAME": "EventStep",
    "TABLE_TYPE": "FIBR_EVENTSTEP",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["要素", "断面位置", "荷重", "鉄骨/引張降伏/セルNo.", "鉄骨/引張降伏/ε", "鉄骨/引張降伏/時間/ステップ", "鉄骨/圧縮降伏/セルNo.", "鉄骨/圧縮降伏/ε", "鉄骨/圧縮降伏/時間/ステップ"],
    "NODE_ELEMS": {"KEYS": [1240]},
    "TH_LOAD_CASE_NAMES": ["kh"],
    "SECT_POSITION": "1to2"
  }
}
```

**POST Response Body — Event Step**

```json
{
  "EventStep": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "要素", "断面位置", "荷重", "鉄骨/引張降伏/セルNo.", "鉄骨/引張降伏/ε", "鉄骨/引張降伏/時間/ステップ", "鉄骨/圧縮降伏/セルNo.", "鉄骨/圧縮降伏/ε", "鉄骨/圧縮降伏/時間/ステップ"],
    "DATA": [
      ["1", "1240", "1-pos", "kh", "29", "0.001794418902", "78", "1", "-0.070452451706", "90"],
      ["2", "1240", "2-pos", "kh", "29", "0.001787770307", "81", "7", "-0.068571634591", "90"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'EventStep',
        'TABLE_TYPE': 'FIBR_EVENTSTEP',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1240]},
        'TH_LOAD_CASE_NAMES': ['kh'],
        'SECT_POSITION': '1to2'
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('EventStep', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### D-5. Fiber Section Average Compression Strain（纖維斷面平均壓應變）<a id="fiber-section-average-compression-strain"></a>

> **功能：** 提取纖維斷面的平均壓應變結果。
>
> **Source**: [Fiber Section Average Compression Strain - TH Result Table ↗](https://support.midasuser.com/hc/en-us/articles/39237854424601) (2026-11-26 已文檔化)
>
> **僅限 MIDAS Civil NX JP 版本**（官方目錄中的 `ᴶ⁾` 標記）。範例中的 `COMPONENTS` 和回應值為日語。
>
> ⚠️ 載重狀況 Key 在 Specifications 表·JSON Schema 中為 `LOAD_CASE_NAMES`，在請求範例中為 `TH_LOAD_CASE_NAMES`，兩者不一致。按範例優先原則使用 `TH_LOAD_CASE_NAMES`（與第 405 章 B 組的時程表使用相同的 Key）。
>
> ⚠️ Specifications 表中 `TABLE_TYPE` 的說明為 "Beam Force"，而 JSON Schema 的 enum 為 `"THISBEAMFORCE"`。判斷是從 Beam Force 文章中複製而來，因此采用範例中的值。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"FIBR_MEANCOMPCONTRACT"` | 平均壓應變（Average Compression Strain） |

#### Response HEAD

`["Index", "各ステップにおける外側セルの平均圧縮ひずみ/ステップ", "各ステップにおける外側セルの平均圧縮ひずみ/要素", "各ステップにおける外側セルの平均圧縮ひずみ/断面 位置", "各ステップにおける外側セルの平均圧縮ひずみ/材料", "各ステップにおける外側セルの平均圧縮ひずみ/荷重", "各ステップにおける外側セルの平均圧縮ひずみ/Ea"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點 / 單元編號輸入 · 兩種方法只能使用其一 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| 8 | 時程載重名稱（Time History Load Name） | `"TH_LOAD_CASE_NAMES"` | Array[String] | All | Optional |
| 9 | 斷面位置（Section Positions） | `"SECT_POSITION"` | String | All | Optional |
| 10 | 輸出步（Output Step） | `"OUTPUT_STEP"` | String | All | Optional |

#### Request / Response JSON

**POST Request Body — Average compression strain**

```json
{
  "Argument": {
    "TABLE_NAME": "AverageCompStrain",
    "TABLE_TYPE": "FIBR_MEANCOMPCONTRACT",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "kN", "DIST": "m"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["各ステップにおける外側セルの平均圧縮ひずみ/ステップ", "各ステップにおける外側セルの平均圧縮ひずみ/要素", "各ステップにおける外側セルの平均圧縮ひずみ/断面 位置", "各ステップにおける外側セルの平均圧縮ひずみ/材料", "各ステップにおける外側セルの平均圧縮ひずみ/荷重", "各ステップにおける外側セルの平均圧縮ひずみ/Ea"],
    "NODE_ELEMS": {"KEYS": [1240]},
    "TH_LOAD_CASE_NAMES": ["kh"],
    "SECT_POSITION": "1to2",
    "OUTPUT_STEP": "1,3"
  }
}
```

**POST Response Body — Average compression strain**

> 原文 `DATA` 為 12 行，此處僅節選前 4 行。

```json
{
  "AverageCompStrain": {
    "FORCE": "kN",
    "DIST": "m",
    "HEAD": ["Index", "各ステップにおける外側セルの平均圧縮ひずみ/ステップ", "各ステップにおける外側セルの平均圧縮ひずみ/要素", "各ステップにおける外側セルの平均圧縮ひずみ/断面 位置", "各ステップにおける外側セルの平均圧縮ひずみ/材料", "各ステップにおける外側セルの平均圧縮ひずみ/荷重", "各ステップにおける外側セルの平均圧縮ひずみ/Ea"],
    "DATA": [
      ["1", "1", "1240", "1-pos", "Steel (Top_Bottom)", "kh", "-0.000050183599"],
      ["2", "1", "1240", "1-pos", "Steel (Left_Right)", "kh", "-0.000110298402"],
      ["3", "1", "1240", "1-pos", "Concrete", "kh", "-0.000074351559"],
      ["4", "1", "1240", "2-pos", "Steel (Left_Right)", "kh", "-0.000105987026"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'AverageCompStrain',
        'TABLE_TYPE': 'FIBR_MEANCOMPCONTRACT',
        'UNIT': {'FORCE': 'kN', 'DIST': 'm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1240]},
        'TH_LOAD_CASE_NAMES': ['kh'],
        'SECT_POSITION': '1to2',
        'OUTPUT_STEP': '1,3'
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('AverageCompStrain', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## 組 E. 水化熱結果表（`post/TABLE`）<a id="group-e"></a>

### 組 E 通用參數

`POST {base url}/post/TABLE` · Active Methods: `POST`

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

### E-1. Stress (Heat of Hydration Table)（應力（水化熱表））<a id="stress-heat-of-hydration-table"></a>

> **功能：** 提取水化熱分析的應力（局部/整體座標系）表。
>
> **Source**: [Stress - HY Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36020924196249) (2026-11-26 已文檔化)
>
> ⚠️ Specifications 表將 `"HEAT_HYDR_STRESS_G"` 也寫為 "Hydration Stress - **Local**"。按範例名稱（"Hydration Stress - Global"）更正為 Global。
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"HEAT_HYDR_STRESS_L"` | 水化熱應力 - 局部（Hydration Stress - Local） |
| `"HEAT_HYDR_STRESS_G"` | 水化熱應力 - 整體（Hydration Stress - Global） |

#### Response HEAD

**Hydration Stress - Local**: `["Index", "Elem", "Stage", "Step", "Time", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"]`

**Hydration Stress - Global**: `["Index", "Elem", "Stage", "Step", "Time", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 節點標誌（Node Flag） | `"NODE_FLAG"` | Object | - | Optional |
| (1) | └ 中心（Center） | `"CENTER"` | Boolean | false | Optional |
| (2) | └ 節點（Nodes） | `"NODES"` | Boolean | false | Optional |
| 9 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Hydration Stress - Local**

```json
{
  "Argument": {
    "TABLE_NAME": "HydrationStress(Local)",
    "TABLE_TYPE": "HEAT_HYDR_STRESS_L",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Stage", "Step", "Time", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": {"KEYS": [2202]},
    "NODE_FLAG": {"CENTER": true, "NODES": true},
    "STAGE_STEP": ["CS2:013"]
  }
}
```

**POST Request Body — Hydration Stress - Global**

```json
{
  "Argument": {
    "TABLE_NAME": "HydrationStress(Global)",
    "TABLE_TYPE": "HEAT_HYDR_STRESS_G",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Elem", "Stage", "Step", "Time", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "NODE_ELEMS": {"KEYS": [2202]},
    "NODE_FLAG": {"CENTER": true, "NODES": true},
    "STAGE_STEP": ["CS2:013"]
  }
}
```

**POST Response Body — Hydration Stress - Local**

> 原文 `DATA` 為 9 行，此處僅節選前 4 行。

```json
{
  "HydrationStress(Local)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Stage", "Step", "Time", "Node", "Sig-xx", "Sig-yy", "Sig-zz", "Sig-xy", "Sig-yz", "Sig-xz", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "DATA": [
      ["1", "2202", "CS2", "013", "1100.000000000000", "Cent", "-0.496144128489", "-0.336760523832", "-0.019634210949", "0.186785826965", "-0.104255753806", "0.047534625575", "0.011726461498", "-0.229188262169", "-0.635077062600", "0.323401762049", "0.566189200348", "0.266904148667"],
      ["2", "2202", "CS2", "013", "1100.000000000000", "2543", "-0.055279503463", "0.065549401996", "0.456937191151", "0.168065944442", "-0.124931084692", "0.026165696447", "0.494405082664", "0.160204132991", "-0.187402125972", "0.340903604318", "0.590500404648", "0.278364560280"],
      ["3", "2202", "CS2", "013", "1100.000000000000", "2544", "-0.127527874786", "0.042629777689", "0.412455488654", "0.161996756951", "-0.135540360794", "0.072082150258", "0.457445958293", "0.122309304550", "-0.252197871286", "0.354821914789", "0.614884772252", "0.289859461405"],
      ["4", "2202", "CS2", "013", "1100.000000000000", "2560", "-0.010982230089", "0.171523810856", "0.503667834810", "0.186766078116", "-0.077078739625", "0.061582373261", "0.521605552354", "0.283683909671", "-0.141080046447", "0.331342799400", "0.581456502815", "0.274101224070"]
    ]
  }
}
```

**POST Response Body — Hydration Stress - Global**

> 原文 `DATA` 為 9 行，此處僅節選前 4 行。

```json
{
  "HydrationStress(Global)": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Elem", "Stage", "Step", "Time", "Node", "Sig-XX", "Sig-YY", "Sig-ZZ", "Sig-XY", "Sig-YZ", "Sig-XZ", "Sig-P1", "Sig-P2", "Sig-P3", "Max-Shear", "Sig-EFF", "Sig-OCT"],
    "DATA": [
      ["1", "2202", "CS2", "013", "1100.000000000000", "Cent", "-0.496144128489", "-0.336760523832", "-0.019634210949", "0.186785826965", "-0.104255753806", "0.047534625575", "0.011726461498", "-0.229188262169", "-0.635077062600", "0.323401762049", "0.566189200348", "0.266904148667"],
      ["2", "2202", "CS2", "013", "1100.000000000000", "2543", "-0.055279503463", "0.065549401996", "0.456937191151", "0.168065944442", "-0.124931084692", "0.026165696447", "0.494405082664", "0.160204132991", "-0.187402125972", "0.340903604318", "0.590500404648", "0.278364560280"],
      ["3", "2202", "CS2", "013", "1100.000000000000", "2544", "-0.127527874786", "0.042629777689", "0.412455488654", "0.161996756951", "-0.135540360794", "0.072082150258", "0.457445958293", "0.122309304550", "-0.252197871286", "0.354821914789", "0.614884772252", "0.289859461405"],
      ["4", "2202", "CS2", "013", "1100.000000000000", "2560", "-0.010982230089", "0.171523810856", "0.503667834810", "0.186766078116", "-0.077078739625", "0.061582373261", "0.521605552354", "0.283683909671", "-0.141080046447", "0.331342799400", "0.581456502815", "0.274101224070"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'HydrationStress(Local)',
        'TABLE_TYPE': 'HEAT_HYDR_STRESS_L',
        'UNIT': {'FORCE': 'N', 'DIST': 'mm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [2202]},
        'NODE_FLAG': {'CENTER': True, 'NODES': True},
        'STAGE_STEP': ['CS2:013']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('HydrationStress(Local)', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### E-2. Temperature (Heat of Hydration Table)（溫度（水化熱表））<a id="temperature-heat-of-hydration-table"></a>

> **功能：** 提取水化熱分析的節點溫度表。
>
> **Source**: [Temperature - HY Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36020983264793) (2026-11-26 已文檔化)
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"HEAT_HYDR_TEMPERATURE"` | 水化熱溫度（Hydration Temperature） |

#### Response HEAD

`["Index", "Node", "Stage", "Step", "Time", "Temperature"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Hydration Temperature**

```json
{
  "Argument": {
    "TABLE_NAME": "HydrationTemperature",
    "TABLE_TYPE": "HEAT_HYDR_TEMPERATURE",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Stage", "Step", "Time", "Temperature"],
    "NODE_ELEMS": {"KEYS": [1252]},
    "STAGE_STEP": ["CS2:013"]
  }
}
```

**POST Response Body — Hydration Temperature**

```json
{
  "HydrationTemperature": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Stage", "Step", "Time", "Temperature"],
    "DATA": [["1", "1252", "CS2", "013", "1100.000000000000", "20.000000200000"]]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'HydrationTemperature',
        'TABLE_TYPE': 'HEAT_HYDR_TEMPERATURE',
        'UNIT': {'FORCE': 'N', 'DIST': 'mm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [1252]},
        'STAGE_STEP': ['CS2:013']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('HydrationTemperature', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### E-3. Displacement (Heat of Hydration Table)（位移（水化熱表））<a id="displacement-heat-of-hydration-table"></a>

> **功能：** 提取水化熱分析的節點位移表。
>
> **Source**: [Displacement - HY Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36021071108377) (2026-11-26 已文檔化)
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"HEAT_HYDR_DISPLACEMENT"` | 水化熱位移（Hydration Displacement） |

#### Response HEAD

`["Index", "Node", "Stage", "Step", "Time", "DX", "DY", "DZ", "RX", "RY", "RZ"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元編號輸入 · 三種方法只能使用其一 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方法 1：逐個指定 ID] "KEYS": [ 101, 102, 103 ] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Hydration Displacement**

```json
{
  "Argument": {
    "TABLE_NAME": "HydrationDisplacement",
    "TABLE_TYPE": "HEAT_HYDR_DISPLACEMENT",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Stage", "Step", "Time", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "NODE_ELEMS": {"KEYS": [2809]},
    "STAGE_STEP": ["CS2:013"]
  }
}
```

**POST Response Body — Hydration Displacement**

```json
{
  "HydrationDisplacement": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Stage", "Step", "Time", "DX", "DY", "DZ", "RX", "RY", "RZ"],
    "DATA": [
      ["1", "2809", "CS2", "013", "1100.000000000000", "-0.403454540476", "0.294750103956", "-1.156321396074", "0.000000000000", "0.000000000000", "0.000000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'HydrationDisplacement',
        'TABLE_TYPE': 'HEAT_HYDR_DISPLACEMENT',
        'UNIT': {'FORCE': 'N', 'DIST': 'mm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [2809]},
        'STAGE_STEP': ['CS2:013']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('HydrationDisplacement', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### E-4. Tensile Stress (Heat of Hydration Table)（拉應力（水化熱表））<a id="tensile-stress-heat-of-hydration-table"></a>

> **功能：** 提取水化熱分析的拉應力表。
>
> **Source**: [Tensile Stress - HY Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36021119165081) (2026-11-26 已文檔化)
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"HEAT_HYDR_TENS_STRESS"` | 水化熱拉應力（Hydration Tensile Stress） |

#### Response HEAD

`["Index", "Node", "Stage", "Step", "Time", "Stress"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | All | Optional |
| (1) | └ [方式 1：逐個指定 ID] "KEYS": [101, 102, 103] | `"KEYS"` | Array[Integer] | - | Optional |
| (1) | └ [方式 2：指定 ID 範圍] "TO": "101 to 105" | `"TO"` | String | - | Optional |
| (1) | └ [方式 3：指定結構群組名稱] "STRUCTURE_GROUP_NAME": "SG1" | `"STRUCTURE_GROUP_NAME"` | String | - | Optional |
| 8 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Hydration Tensile Stress**

```json
{
  "Argument": {
    "TABLE_NAME": "HydrationTensileStress",
    "TABLE_TYPE": "HEAT_HYDR_TENS_STRESS",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["Node", "Stage", "Step", "Time", "Stress"],
    "NODE_ELEMS": {"KEYS": [2809]},
    "STAGE_STEP": ["CS2:013"]
  }
}
```

**POST Response Body — Hydration Tensile Stress**

```json
{
  "HydrationTensileStress": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "Node", "Stage", "Step", "Time", "Stress"],
    "DATA": [["1", "2809", "CS2", "013", "1100.000000000000", "2.425816923260"]]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'HydrationTensileStress',
        'TABLE_TYPE': 'HEAT_HYDR_TENS_STRESS',
        'UNIT': {'FORCE': 'N', 'DIST': 'mm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'NODE_ELEMS': {'KEYS': [2809]},
        'STAGE_STEP': ['CS2:013']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('HydrationTensileStress', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

### E-5. Pipe Cooling Nodal Temperature（冷卻水管節點溫度）<a id="pipe-cooling-nodal-temperature"></a>

> **功能：** 提取冷卻水管節點溫度表。
>
> **Source**: [Pipe Cooling Nodal Temperature - HY Result Table ↗](https://support.midasuser.com/hc/en-us/articles/36021224509977) (2026-11-26 已文檔化)
>
> ⚠️ JSON Schema 的最上層 Key 為 `"RESULTGRAPHIC"`，但該 API 為 `post/TABLE`，請求範例以 `"Argument"` 開頭。

#### `TABLE_TYPE`

| 值 | 說明 |
| --- | --- |
| `"HEAT_HYDR_PIPE_NODE_TEMP"` | Pipe Cooling Nodal Temperature |

#### Response HEAD

`["Index", "PipeCooling", "Stage", "Step", "Time", "Node", "Temperature"]`

#### 專用參數

除通用參數（第 1~6 項）外，還支持以下項目。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 7 | 施工階段步驟名稱 | `"STAGE_STEP"` | Array[String] | All | Optional |

#### Request / Response JSON

**POST Request Body — Pipe Cooling Nodal Temperature**

```json
{
  "Argument": {
    "TABLE_NAME": "PipeCoolingNodalTemperature",
    "TABLE_TYPE": "HEAT_HYDR_PIPE_NODE_TEMP",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\Output.JSON",
    "UNIT": {"FORCE": "N", "DIST": "mm"},
    "STYLES": {"FORMAT": "Fixed", "PLACE": 12},
    "COMPONENTS": ["PipeCooling", "Stage", "Step", "Time", "Node", "Temperature"],
    "STAGE_STEP": ["CS1:001"]
  }
}
```

**POST Response Body — Pipe Cooling Nodal Temperature**

> 原文 `DATA` 共 5 行，此處只摘錄前 4 行。

```json
{
  "PipeCoolingNodalTemperature": {
    "FORCE": "N",
    "DIST": "mm",
    "HEAD": ["Index", "PipeCooling", "Stage", "Step", "Time", "Node", "Temperature"],
    "DATA": [
      ["1", "PipeCooling", "CS1", "001", "10.000000000000", "296", "13.000000000000"],
      ["2", "PipeCooling", "CS1", "001", "10.000000000000", "283", "13.000000000000"],
      ["3", "PipeCooling", "CS1", "001", "10.000000000000", "270", "13.000000000000"],
      ["4", "PipeCooling", "CS1", "001", "10.000000000000", "257", "13.000000000000"]
    ]
  }
}
```

#### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    'Argument': {
        'TABLE_NAME': 'PipeCoolingNodalTemperature',
        'TABLE_TYPE': 'HEAT_HYDR_PIPE_NODE_TEMP',
        'UNIT': {'FORCE': 'N', 'DIST': 'mm'},
        'STYLES': {'FORMAT': 'Fixed', 'PLACE': 12},
        'STAGE_STEP': ['CS1:001']
    }
}

resp = requests.post(f"{BASE_URL}/post/TABLE", json=payload, headers=HEADERS)
table = resp.json().get('PipeCoolingNodalTemperature', {})
print(table.get("HEAD"))
print(len(table.get("DATA", [])), "rows")
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

在一個腳本中展示典型的後處理流程：定義時程智能圖表（[第 114 章第 5 節](.././114_DB_Bridge.md#db-thre)）→ 提取節點位移文本結果（組 A）→ 提取非彈性鉸內力表（組 B）。

```python
import requests

# ── 공통 설정 ─────────────────────────────────────────────────────
BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}
TH_CASE = "Elcent"    # 시간이력 하중케이스명


def post(uri, body):
    return requests.post(f"{BASE_URL}{uri}", json=body, headers=HEADERS).json()


# 1) [114장 5절] 요소 부재력 스마트 그래프 레코드 정의 (db/THRE) ─────────
graph_def = {
    "Assign": {
        "1": {
            "THIS_NAME": TH_CASE,
            "TYPE_ELEMENT": 0,     # 0=Beam
            "PROPERTY_KEY": 5,     # 보 요소 5번
            "STORY_NAME": "",
            "TYPE_RES": 0,         # Force
            "LOCATION": 0,         # I-end
            "COMP": 4,             # Moment-y
        }
    }
}
requests.post(f"{BASE_URL}/db/THRE", json=graph_def, headers=HEADERS)
print("[1] 스마트 그래프 정의 완료")

# 2) [그룹 A] 절점 10번의 시간이력 변위 텍스트 결과 추출 (post/TEXT) ──
disp = post("/post/TEXT", {
    "Argument": {
        "TEXT_TYPE": "TH_DISP",
        "UNIT": {"FORCE": "N", "DIST": "MM"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "NODE_ELEMS": {"KEYS": [10]},
        "TH_CASE_NAME": [TH_CASE],
        "STEP": {"FROM": 0.1, "TO": 0.5, "STEPS": 1},
        "REF_PT": "Ground",
    }
})
peak = max(disp["TH_DISP"]["DATA"], key=lambda r: abs(float(r[4])))
print(f"[2] 절점 10 최대 Dx = {peak[4]} mm (t={peak[3]}s)")

# 3) [그룹 B] 비탄성 힌지(집중형) 부재력 테이블 추출 (post/TABLE) ─────
force = post("/post/TABLE", {
    "Argument": {
        "TABLE_NAME": "Lumped",
        "TABLE_TYPE": "IEHG_FORCE_LUMPED",
        "UNIT": {"FORCE": "kN", "DIST": "m"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 6},
        "TH_LOAD_CASE_NAMES": [f"{TH_CASE}(TH:max)", f"{TH_CASE}(TH:min)"],
    }
})
tbl = force["Lumped"]
print(f"[3] 힌지 부재력 테이블: {len(tbl['DATA'])}행, HEAD {len(tbl['HEAD'])}열")
for row in tbl["DATA"]:
    print(f"     elem {row[1]} {row[2]}  Fx={row[5]} @ t={row[6]}")

print("\n워크플로 완료: 그래프 정의 → 변위 추출 → 힌지 부재력 추출")
```
