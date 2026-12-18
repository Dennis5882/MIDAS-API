# 402. POST – Analysis Result Tables (Part 1)（分析结果表格）

> **非官方参考译文**，原文为 [402_POST_AnalysisResult_1.md](../402_POST_AnalysisResult_1.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **认证请求头：** `MAPI-Key: <발급된 키>`  
> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涵盖分析结果表格中**反力·位移·桁架·索·梁·同时节点力（Concurrent Joint Force）**的结果。所有端点均使用**通用 URI `{base url}/post/TABLE`**，仅支持 `POST` 方法。通过请求体 `"Argument"` 对象中的 `TABLE_TYPE` 值决定表格类型。

---

## 通用事项<a id="common"></a>

### Input URI（分析结果表格通用）

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 结构及参数<a id="common-request"></a>

其结构比前处理表格（第 401 章）更为扩展，支持 `UNIT`·`STYLES`·`COMPONENTS`·`NODE_ELEMS`·`LOAD_CASE_NAMES`·`OPT_CS`·`STAGE_STEP`。**下方参数表适用于全部 13 个表格**，各节仅另行说明 `TABLE_TYPE` enum、响应 `HEAD` 列及代表性示例。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名称 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 结果表格类型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 结果表格保存路径 | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 响应单位设置 | `"UNIT"` | Object | System | Optional |
| 4-1 | └ 力(Force) | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ 长度(Length) | `UNIT.DIST` | String | — | Optional |
| 4-3 | └ 热量(Heat) | `UNIT.HEAT` | String | — | Optional |
| 4-4 | └ 温度(Temperature) | `UNIT.TEMP` | String | — | Optional |
| 5 | 响应数字格式 | `"STYLES"` | Object | System | Optional |
| 5-1 | └ 数字格式 · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ 小数位数 (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | 结果表格成分 | `"COMPONENTS"` | Array [String] | All | Optional |
| 7 | 节点/单元号输入 | `"NODE_ELEMS"` | Object | All | Optional |
| 7-1 | 方式 1：逐个指定 ID（例：`[101, 102, 103]`） | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 7-2 | 方式 2：指定 ID 范围（例：`"101 to 105"`） | `NODE_ELEMS.TO` | String | — | Optional |
| 7-3 | 方式 3：指定结构组名称（例：`"SG1"`） | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |
| 8 | 荷载名称与类型 | `"LOAD_CASE_NAMES"` | Array [String] | All | Optional |
| 9 | 激活 - 施工阶段步骤 | `"OPT_CS"` | Boolean | `false`（按表格写法） | Optional |
| 10 | 施工阶段步骤名称 | `"STAGE_STEP"` | Array [String] | All | Optional |

**`LOAD_CASE_NAMES` 后缀规则**

| 荷载类型 | 标记 |
|-----------|------|
| 静力荷载工况 | `NAME(ST)` |
| 一般组合 | `NAME(CB)` / `NAME(CB:all)` / `NAME(CB:max)` / `NAME(CB:min)` |
| 施工阶段 | `NAME(CS)` |
| 反应谱 | `NAME(RS)` |
| 移动荷载 | `NAME(MV:all)` / `NAME(MV:max)` / `NAME(MV:min)` |
| 沉降荷载 | `NAME(SM:all)` / `NAME(SM:max)` / `NAME(SM:min)` |

> **注意：** `OPT_CS`·`STAGE_STEP` 用于查询施工阶段结果（Reaction 的 Local–Surface Spring 变体、Beam Force (Static Prestress)、Concurrent Joint Force 不支持这两个字段 — 参见各节）。`STAGE_STEP` 项的格式为 `"CS1:001(first)"`、`"CS1:002(last)"`。

> ⚠️ **`OPT_CS` 有 3 种状态 — 省略与 `false` 的行为不同（2026-09-15 确认）。** 2026-09-11 原文更新后，Reaction 文章（`36009349748249`）的 Specifications 表中新增了按取值区分的行为说明。
>
> | 发送的值 | 行为 |
> | --- | --- |
> | `true` | 切换到 Construction Stage（**第一个阶段**）并返回 CS 结果 |
> | `false` | 切换到 PostCS（**最终阶段**）并返回 Post 结果 |
> | **省略字段** | **保持当前视图模式**，并返回相应的 Post/CS 结果 |
>
> 也就是说，显式发送 `"OPT_CS": false` 并不表示“不使用施工阶段”，而是指示**将视图切换到最终阶段**，其结果可能与完全不发送不同。
>
> 但同一表中的 Default 列仍写为 `false`，与上述说明不一致。既然已另行描述了省略时的行为，就难以将 Default 视为 `false`，因此在上表的默认值栏中补充了 `(표기상)`。
>
> 该说明截至 2026-09-15 **仅出现在 Reaction 文章中**。同一 `post/TABLE` 端点的同级文章（Displacements `36009638400281`、Beam Stress `36011455813273` 等）目前仍只有 "Activation - Construction Stage Step" 一行。由于是同一字段，可以自然地认为行为也相同，但需说明原文依据仅有 Reaction 一处。

### 通用 Response 结构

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

> **功能：** 提取支座反力（整体/局部/面弹簧局部）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"REACTIONG"` | Global (整体坐标系) |
| `"REACTIONL"` | Local (局部坐标系) |
| `"REACTIONSURFACESPRING"` | Local – Surface Spring (面弹簧局部) |

> ⚠️ 2026-08-26 确认（article id `36009349748249`）：官方 Specifications 表和 JSON Schema enum 均为 `"REACTIONSURFACESPRING"`，仅 "Reaction(Local-Surface Spring)" 的一个 Request Example 使用了 `"REACTIONLSURFACESPRING"`（多了一个 L）。采用表和 Schema 2 处一致的写法，判断示例中的写法为个别笔误。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `REACTIONSURFACESPRING`：两种语言版本的 Schema enum 与请求示例中的 `REACTIONLSURFACESPRING` 不同，因此保留现有写法。

### Response HEAD

根据 `TABLE_TYPE` 值，响应列的构成不同。

- `REACTIONG`(Global)：`["Index", "Node", "Load", "FX", "FY", "FZ", "MX", "MY", "MZ", "Mb"]`（查询施工阶段时在 `Load` 之后增加 `Stage`/`Step`）
- `REACTIONL`(Local)：`["Index", "Node", "Load", "Fx", "Fy", "Fz", "Mx", "My", "Mz", "Mb"]`（与 Global 结构相同，但字段名为小写）
- `REACTIONSURFACESPRING`(Local-Surface Spring)：`["Index", "ElementType", "SurfaceSpringType", "Element", "Load", "Node&Part", "Reaction/Area", "Reaction/Length", "Displacement"]`（结构完全不同）

> ⚠️ 2026-08-26 确认：`REACTIONG` 响应中，除 `DATA` 数组外，最上层还多出 `SUB_TABLES` 数组，其中包含 `SUMMATIONOFREACTIONFORCESPRINTOUT` 子表（`HEAD`：`["Load", "FX(kN)", "FY(kN)", "FZ(kN)"]`，查询施工阶段时增加 `Stage`/`Step`）。旧版文档未体现这一点，已在下方示例中补充。`REACTIONL`/`REACTIONSURFACESPRING` 没有 `SUB_TABLES`。

### Request / Response JSON

**POST Request Body — 整体反力(一般/Post CS)**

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

**POST Request Body — 整体反力(施工阶段)**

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

**POST Response Body — 整体反力(General/Post CS)**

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

**POST Request Body — 面弹簧局部反力(Local-Surface Spring)**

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

**POST Response Body — 面弹簧局部反力(Local-Surface Spring)**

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

### Python 示例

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
**OM 原文补充字段 — Concurrent Reaction - Analysis Result Table ([50694365571993](https://support.midasuser.com/hc/ko/articles/50694365571993))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | [Method 3: Specify Structure Group Name] Additional Input | `"ADDITIONAL"` | Object | - | **Required** |
| (1) | Set Concurrent Reation Group | `"SET_REACTION_PARAMS"` | Array [Integer] | - | **Required** |
| - | Concurrent Reation Group Name | `"GROUP_NAME"` | String | - | **Required** |
| - | Components of Result Table · [FX,FY,FZ,MX,MY,MZ] / Active : 1 / Inactive : 0 | `"COMPONENT"` | String | - | **Required** |

<!-- /om-fields -->


---

## 2. Displacements（位移）<a id="displacements"></a>

> **功能：** 提取节点位移（整体/局部）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"DISPLACEMENTG"` | Global (整体坐标系) |
| `"DISPLACEMENTL"` | Local (局部坐标系) |

### Response HEAD

`["Index", "Node", "Load", "DX", "DY", "DZ", "RX", "RY", "RZ"]`（查询施工阶段时在 `Load` 之后增加 `Stage`/`Step`）

### 施工阶段(Construction Stage)专用参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 激活 - 施工阶段步骤 | `"OPT_CS"` | Boolean | `false`（按表格写法） | Optional |
| 2 | [Construction Stage] Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |
| 3 | [Construction Stage] Displacement Option · "Accumulative" · "Current" · "Real" | `"DISP_OPT"` | String | `"Accumulative"` | Optional |

> ⚠️ 2026-08-26 确认（article id `36009638400281`）：`DISP_OPT` 在旧版文档中缺失 — 该字段仅在 `OPT_CS=true`（查询施工阶段）时有意义，官方 Specifications 表和 JSON Schema 中均存在。

### Request / Response JSON

**POST Request Body — 整体位移(General/Post CS)**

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

**POST Response Body — 整体位移(General/Post CS)**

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

**POST Request Body — 整体位移(施工阶段)**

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

**POST Response Body — 整体位移(施工阶段)**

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

### Python 示例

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

## 3. 桁架内力<a id="truss-force"></a>

> **功能：** 提取桁架单元的构件内力（I 端·J 端轴力）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"TRUSSFORCE"` | 桁架内力 |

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

### Python 示例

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

## 4. Truss Stress（桁架应力）<a id="truss-stress"></a>

> **功能：** 提取桁架单元的应力（I 端·J 端）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"TRUSSSTRESS"` | 桁架应力 |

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

### Python 示例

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

> **功能：** 按 I 端·J 端提取索单元的张力（Tension）和分力（FX/FY/FZ）。按施工阶段步骤（`Step`）查询。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"CABLEFORCE"` | 索构件内力 |

### Response HEAD

- General/Post CS：`["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"]`（后面 4 个 `Tension`·`FX`·`FY`·`FZ` 为 J 端分量）
- 施工阶段(Construction Stage)：在 `Step` 之前增加 `Stage` 的 `["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "Tension", "FX", "FY", "FZ", "Tension", "FX", "FY", "FZ"]`

> ⚠️ 2026-08-26 确认（article id `36010315199001`）：旧版文档在 General/Post CS 响应示例中错误地附带了 `OPT_CS: true`·`STAGE_STEP: ["nl_001"]`·`LOAD_CASE_NAMES: ["SelfWeight(CS)"]` 请求，导致请求与响应实际上并不匹配（`nl_001` 不是施工阶段步骤，而是 Post-CS 非线性步骤的自动标签）。下方已将两种场景（General/Post CS、施工阶段）拆分为准确的请求/响应配对并予以更正。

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

**POST Request Body — 施工阶段(Construction Stage)**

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

**POST Response Body — 施工阶段(Construction Stage)**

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

### Python 示例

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

## 6. Cable Configuration（索形状）<a id="cable-configuration"></a>

> **功能：** 提取索单元的形状信息（总长度·伸长量·无应力长度·垂度·水平/垂直距离·坡度·斜交角等）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"CABLECONFIG"` | 索形状 |

### Response HEAD

- General/Post CS：`["Index", "Elem", "NodeI", "NodeJ", "Load", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient", "SkewAngle/IEnd", "SkewAngle/JEnd"]`
- 施工阶段(Construction Stage)：在 `Step` 之前增加 `Stage`，同时响应中缺少后面的 `SkewAngle/IEnd`·`SkewAngle/JEnd` 2 列 — `["Index", "Elem", "NodeI", "NodeJ", "Load", "Stage", "Step", "TotalLength", "Elongation", "UnstrainedLength", "Sag", "HorizontalDistance", "VerticalDistance", "Gradient"]`（14 列）

> ⚠️ 2026-08-26 确认（article id `36011013418905`）：旧版文档在 General/Post CS 响应示例中错误地附带了 `OPT_CS: true`·`STAGE_STEP: ["nl_001"]`·`LOAD_CASE_NAMES: ["SelfWeight(CS)"]` 请求，导致请求与响应实际上并不匹配（与第 5 节 Cable Force 的问题相同）。下方已将两种场景拆分为准确的请求/响应配对并予以更正。施工阶段响应完全缺少 `SkewAngle` 2 列，这是原文自身的特殊情况：原文的施工阶段 Request Example 在 `COMPONENTS` 中明确请求了 `"IEnd"`/`"JEnd"`，但响应示例中并未体现，属于自相矛盾。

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

**POST Request Body — 施工阶段(Construction Stage)**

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

**POST Response Body — 施工阶段(Construction Stage)**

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

### Python 示例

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

> **功能：** 提取与索单元效率（Efficiency，等效刚度折减指标）相关的值（当前长度·ExA·重量·张力·修正 ExA·效率）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"CABLEEFFIENCY"` | 索效率（保留原文拼写） |

> **注意：** `TABLE_TYPE` 值按原文 API 为 `"CABLEEFFIENCY"`，是 `EFFIENCY` 而不是 `EFFICIENCY`（拼写错误原样体现在 API 规格中）。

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

### Python 示例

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

## 8. 梁单元内力<a id="beam-force"></a>

> **功能：** 按构件位置（Part）提取梁单元的构件内力/弯矩（轴力·剪力·扭矩·弯矩·双力矩等）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BEAMFORCE"` | 梁构件内力（按构件位置） |
| `"BEAMFORCEVBM"` | 梁构件内力（按最大值，View by Max Value） |

> ✅ **2026-09-06 确认已解决**（article id `36011262919705`）：官方 JSON Schema 的 enum 中单独错写为 `"BEAMFORCEBYMAX"`（Request Example 和 Specifications 表原本就是 `"BEAMFORCEVBM"`），已在 2026-09-01 的原文更新中更正 — 复核时原文中 `BEAMFORCEBYMAX` 出现 0 次，enum 为 `["BEAMFORCE", "BEAMFORCEVBM"]`。上表从一开始就以示例和表为准，因此无需修改。

### 构件位置(Parts)指定 — 第 8~12 节通用

`Beam Force`/`Beam Force (Static Prestress)`/`Beam Stress`/`Beam Stress (Equivalent)`/ `Beam Stress (PSC)` 这 5 个表格可通过下方 `PARTS` 参数指定要查询的构件位置（省略时为全部位置）。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 单元位置编号 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 确认：官方 Specifications 表将取值写为带空格的 `"Part I"`/`"Part J"`，JSON Schema 的 `enum` 写为 `"Part1"`（数字 1，而不是 I），而实际 Request Example 使用的是与二者都不同的无空格 `"PartI"`/`"PartJ"`。上表照搬官方表的写法，下方示例沿用官方示例的写法。

### Response HEAD

- `BEAMFORCE`: `["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z", "Bi-Moment", "T-Moment", "W-Moment"]`
- `BEAMFORCEVBM`：在 `Part` 之后增加表示由哪个分量产生最大值的 `Component` 列，并且没有 Bi/T/W-Moment — `["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Torsion", "Moment-y", "Moment-z"]`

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

> ⚠️ 2026-08-26 确认：`ITEM_TO_DISPLAY`（`BEAMFORCEVBM` 专用，enum：`Axial`/`Shear-y`/`Shear-z`/ `Torsion`/`Moment-y`/`Moment-z`）在旧版文档中缺失 — 该字段用于指定计算最大值的目标分量，与所显示的 `Component` 值对应。

### Python 示例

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

## 9. Beam Force (Static Prestress)（梁构件内力（静力预应力））<a id="beam-force-static-prestress"></a>

> **功能：** 提取静力预应力（Static Prestress）荷载下的梁构件内力。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BEAMFORCESTP"` | 梁构件内力（静力预应力） |

> ✅ **2026-09-06 确认已解决**（article id `36011373070745`）：官方 JSON Schema enum 中单独错写为 `"BEAMFORCESIP"`（Request Example 和 Specifications 表原本就是 `"BEAMFORCESTP"`），已在 2026-09-01 的原文更新中更正 — 复核时原文中 `BEAMFORCESIP` 出现 0 次，`BEAMFORCESTP` 出现 3 次。上表无需修改。`PARTS`（参见第 8 节通用参数，取值例：`"PartI"`/`"PartJ"`）也适用于该表格，但旧版中缺失。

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

### Python 示例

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

## 10. Beam Stress（梁应力）<a id="beam-stress"></a>

> **功能：** 提取梁单元的应力（轴向应力·剪应力·弯曲应力·组合应力）。支持包含第 7 自由度（翘曲，Warping）的选项。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BEAMSTRESS"` | 梁应力 |
| `"BEAMSTRESS7DOF"` | 梁应力（包含第 7 自由度 – Warping） |
| `"BEAMSTRESSVBM"` | 梁应力（按最大值，View by Max Value） |

> ⚠️ 2026-08-26 确认（article id `36011455813273`）：`BEAMSTRESSVBM` 在旧版文档中缺失 — 官方 JSON Schema 的 enum 中没有该值，但 Specifications 表和完整的 Request/Response 示例均存在，因此判断其为真实存在的值并予以补充（Schema 滞后于示例和表的案例）。

### 构件位置·截面位置（Parts / Section Position）指定

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 单元位置编号 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | [Beam Stress - 7th DOF] Section Position · "Pos-1" · "Pos-2" · "Pos-3" · "Pos-4" · "Max" | `"SECTION_POSITION"` | Array [String] | All | Optional |
| 13 | Select Component · Beam Stress / "Axial" / "Shear-y" / "Shear-z" / "Bend(+y)" / "Bend(-y)" / "Bend(+z)" / "Bend(-z)" | `"ITEM_TO_DISPLAY"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 确认：上述 3 个参数（`PARTS`/`SECTION_POSITION`/`ITEM_TO_DISPLAY`）在旧版文档中均缺失。

### 施工阶段(Construction Stage)专用参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 激活 - 施工阶段步骤 | `"OPT_CS"` | Boolean | `false`（按表格写法） | Optional |
| 2 | [Construction Stage] Stage Step Name | `"STAGE_STEP"` | Array [String] | All | Optional |

> ⚠️ 2026-08-30 定期检查确认（article id `36011455813273`，原文更新于 2026-08-27）：原文已新增/补充 `BEAMSTRESS`· `BEAMSTRESS7DOF` 的施工阶段(CS)查询示例，但旧版文档未体现 — 通过 `OPT_CS`/`STAGE_STEP`（通用参数）按施工阶段步骤查询结果，而 `BEAMSTRESSVBM` 在原文中没有 CS 专用示例（仅有非 CS 示例）。

### Response HEAD

- `BEAMSTRESS`：`["Index", "Elem", "Load", "Part", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"]`（查询施工阶段时在 `Load` 之后增加 `Stage`/`Step`）
- `BEAMSTRESSVBM`：除在 `Part` 之后增加 `Component` 列外，与 `BEAMSTRESS` 相同 — `["Index", "Elem", "Load", "Part", "Component", "Axial", "Shear-y", "Shear-z", "Bend(+y)", "Bend(-y)", "Bend(+z)", "Bend(-z)", "Cb(min/max)", "Cb1(-y+z)", "Cb2(+y+z)", "Cb3(+y-z)", "Cb4(-y-z)"]`
- `BEAMSTRESS7DOF`：结构完全不同 — `["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Cb(Ssy)", "Cb(Ssz)"]`（查询施工阶段时在 `Load` 之后增加 `Stage`/`Step`）

> ⚠️ 2026-08-26 确认：旧版文档只标注了单一 HEAD，容易让人误以为 `BEAMSTRESS7DOF` 与 `BEAMSTRESS` 使用相同的 HEAD；实际上它使用第 7 自由度专用列（`SectionPosition`、`Sax(Warping)`、`Ssy/Ssz(Mt/Mw)`、`Cb(Ssy/Ssz)`），是独立的结构，现已明确说明。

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

**POST Request Body — BEAMSTRESS(施工阶段)**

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

**POST Response Body — BEAMSTRESS(施工阶段)**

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

**POST Request Body — BEAMSTRESS7DOF(施工阶段)**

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

**POST Response Body — BEAMSTRESS7DOF(施工阶段)**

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

### Python 示例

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

## 11. Beam Stress (Equivalent)（梁等效应力）<a id="beam-stress-equivalent"></a>

> **功能：** 提取梁单元的等效应力（Equivalent，按截面位置的详细应力 – 正应力·剪应力·Von-Mises·最大剪应力·主应力）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BEAMSTRESSDETAIL"` | 梁等效应力（详细） |

### 构件位置·截面位置（Parts / Section Position）指定

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 单元位置编号 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | Section Position · Beam Stress (Equivalent) / "Maximum" / "1"~"28" | `"SECTION_POSITION"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 确认（article id `36011572000153`）：`PARTS`·`SECTION_POSITION` 在旧版文档中均缺失。请注意，`SECTION_POSITION` 的取值体系与第 10 节（Beam Stress）`BEAMSTRESS7DOF` 的 `"Pos-1"`~`"Pos-4"`/`"Max"` 不同，是该表格专用的编号（`"1"`~`"28"`）/`"Maximum"` 体系。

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

### Python 示例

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

## 12. Beam Stress (PSC)（PSC 梁应力）<a id="beam-stress-psc"></a>

> **功能：** 按分量（轴力·弯矩·预应力筋·合计·剪力·扭转·主应力等）详细提取 PSC（预应力混凝土）梁单元的应力。支持包含第 7 自由度的选项。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BEAMSTRESSPSC"` | PSC 梁应力 |
| `"BEAMSTRESS7DOFPSC"` | PSC 梁应力（包含第 7 自由度 – Warping） |

### 构件位置·截面位置（Parts / Section Position）指定

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 11 | 单元位置编号 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array [String] | All | Optional |
| 12 | Section Position · Beam Stress - PSC / "Pos-1" ~ "Pos-10" / "Max" / "Min" / "All" | `"SECTION_POSITION"` | Array [String] | All | Optional |

> ⚠️ 2026-08-26 确认（article id `36011704177561`）：`PARTS`·`SECTION_POSITION` 在旧版文档中均缺失。`SECTION_POSITION` 在官方 Specifications 表中为 `"Pos-1"` ~ `"Pos-10"`，而 JSON Schema 的 `enum` 为 `"Pos-1"` ~ `"Pos-16"`。上表的说明照搬官方表。

### Response HEAD

- `BEAMSTRESSPSC`: `["Index", "Elem", "Load", "Part", "SectionPosition", "Sig-xx(Axial)", "Sig-xx(Moment-y)", "Sig-xx(Moment-z)", "Sig-xx(Bar)", "Sig-xx(Summation)", "Sig-zz", "Sig-xz(shear)", "Sig-xz(torsion)", "Sig-xz(bar)", "Sig-Is(shear)", "Sig-Is(shear+torsion)", "Sig-Ps(Max)", "Sig-Ps(Min)"]`
- `BEAMSTRESS7DOFPSC`：结构完全不同 — `["Index", "Elem", "Load", "Part", "SectionPosition", "Sax(Warping)", "Ssy(Mt)", "Ssy(Mw)", "Ssz(Mt)", "Ssz(Mw)", "Combined(Ssy)", "Combined(Ssz)"]`

> ⚠️ 2026-08-26 确认：`BEAMSTRESS7DOFPSC` 与第 10 节 `BEAMSTRESS7DOF` 概念相似（同为 Sax/Ssy/Ssz 结构），但最后两列的名称不是 `Cb(Ssy)`/`Cb(Ssz)`，而是 `Combined(Ssy)`/ `Combined(Ssz)`，写法不同 — 判断为原文中分别撰写的两篇文章之间命名不一致（与其说是错误，不如说是信息性记录）。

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

### Python 示例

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

## 13. Concurrent Joint Force（同时节点力）<a id="concurrent-joint-force"></a>

> **功能：** 针对指定反力节点（`NODE_KEY`）的反力分量达到极值（max/min）的时刻，将指定荷载工况列表的节点力作为同时（concurrent）值提取。主要与移动荷载（Moving Load）分析中 `(MV:max)` / `(MV:min)` 系列荷载工况一起使用。

### `TABLE_TYPE`

| 值 | 说明 |
| --- | --- |
| `"CONCURRENT_JOINT_FORCE"` | 同时节点力(Concurrent Joint Force) |

> ⚠️ 2026-08-26 确认（article id `59520540732185`）：该表格不使用通用参数表（上文“通用 Request 结构及参数”），而是拥有**自己独立的 Schema**，官方 JSON Schema 中设置了 `"additionalProperties": false`，因此通用项中的 `NODE_ELEMS`/`OPT_CS`/`STAGE_STEP` **在该表格中不存在，也无法使用**（发送时可能被拒绝）。允许的字段仅有 `TABLE_TYPE`/`LOAD_CASE_NAMES`/`TABLE_NAME`/`EXPORT_PATH`/`UNIT`/`STYLES`/`COMPONENTS`/ `ADDITIONAL` 8 个。此外，与其他 12 个表格不同（通用表中为 Optional，默认 All），`LOAD_CASE_NAMES` 包含在官方 Schema 的 `required` 中，因此为 **Required**。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Load Case Names | `"LOAD_CASE_NAMES"` | Array [String] | — | **Required** |
| 2 | [General] ADDITIONAL | `"ADDITIONAL"` | Object | — | **Required** |
| 2-1 | └ 反力节点基准设置 | `ADDITIONAL.SET_REACTION_PARAMS` | Object | — | **Required** |
| 2-1-1 | 　└ 反力节点 ID | `SET_REACTION_PARAMS.NODE_KEY` | Integer | — | **Required** |
| 2-1-2 | 　└ 是否使用反力分量，6 位数字(0/1)，顺序 Fx·Fy·Fz·Mx·My·Mz | `SET_REACTION_PARAMS.COMPONENT` | String | — | **Required** |

### Response HEAD

响应 `HEAD` 在默认的 `"Index"`/`"Elem."`/`"Load"` 3 列之后，依次拼接 13 列的块：`"Elem./Component"` + `9[J]/Fx`~ `10[I]/Mz`（反力节点两侧相邻的两个单元 × 6 个分量 = 12 列），该块**按反力分量的个数（Fx/Fy/Fz/Mx/My/Mz 最多 6 个）**重复。

`DATA` **按单元每个单元一行**（与旧版文档相反）— 节点两侧的两个单元（`9[J]`、`10[I]`）各占一行，每行中上述 13 列的块按反力分量（Fx/Fy/Fz/Mx/My/Mz）的个数重复（每个块的第一格为 `"Fx"`~`"Mz"` 标签，其余 12 格为该分量达到极值时刻的同时节点力）。

> ⚠️ 2026-08-26 确认：旧版文档对该结构的说明是反的（“每个分量一行，按单元重复块”）— 实际如上所述，是每个单元一行，按分量重复块。下方示例直接照搬官方示例（选择 1 个荷载工况 × 6 个反力分量时为 81 列：`Index`/`Elem.`/`Load` 3 列 + 13 列 × 6 个块）。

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

> ⚠️ 2026-08-26 确认：官方 Response Example 虽然与上述请求（`TABLE_NAME: "Concurrent Joint Forces"`）配对，但响应最上层的键不是请求的 `TABLE_NAME`，而是字面值 `"empty"`（`{"empty": {...}}`）。这与本章其他所有表格及通用 Response 结构（`{"<TABLE_NAME>": {...}}`）的惯例不符，无法判断这是原文撰写时未替换为实际值的复制粘贴失误，还是仅该端点的特殊意图，因此上述示例按惯例保留了 `"Concurrent Joint Forces"` 键。

### Python 示例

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

## 14. Castellated Beam Force（蜂窝梁构件内力）<a id="castellated-beam-force"></a>

> **功能：** 按构件位置（I 端、腹板开孔、J 端）提取蜂窝梁（Castellated）单元的剪力（Shear-z）·弯矩（Moment-y）。（2026-11-30 官方新增，[Castellated Beam Force - Analysis Result Table ↗](https://support.midasuser.com/hc/en-us/articles/64860454342425)）

### `TABLE_TYPE`

| 值 | 说明 |
| --- | --- |
| `"CASTELLATEDBEAMFORCE"` | Castellated Beam - Beam Force |

> 该表格的官方 Schema 中没有 `ADDITIONAL`，且 `PARTS` 值（`"Part i"`/`"Part n"`/`"Part j"`）和 `NODE_ELEMS` 默认值（All castellated elements）与其他梁表格不同，因此不使用上方的通用表，而是照搬下方的官方 Specifications 表。截面组通过 [`/db/CSGR`](.././103_DB_Properties.md#db-csgr) 定义。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 请求对象。其字段列于下表。 | `"Argument"` | object | - | **Required** |
| 1 | 表格名称 | `"TABLE_NAME"` | string | "empty" | Optional |
| 2 | 结果表格类型 · Castellated Beam - Beam Force: "CASTELLATEDBEAMFORCE" | `"TABLE_TYPE"` | string (enum) | - | **Required** |
| 3 | 结果表格保存路径 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | 响应单位设置 | `"UNIT"` | object | Model unit | Optional |
| (1) | └ 力 匹配: 不区分大小写 · kgf: "KGF" · tonf: "TONF" · N: "N" · kN: "KN" · lbf: "LBF" · kips: "KIPS" | `"FORCE"` | string (enum) | - | Optional |
| (2) | └ 长度 匹配: 不区分大小写 · mm: "MM" · cm: "CM" · m: "M" · in: "IN" · ft: "FT" | `"DIST"` | string (enum) | - | Optional |
| (3) | └ 热量 匹配: 不区分大小写 · cal: "CAL" · kcal: "KCAL" · J: "J" · Btu: "BTU" · kJ: "KJ" | `"HEAT"` | string (enum) | - | Optional |
| (4) | └ 温度 匹配: 不区分大小写 · 摄氏: "C" · 华氏: "F" | `"TEMP"` | string (enum) | - | Optional |
| 5 | 响应数字格式 | `"STYLES"` | object | - | Optional |
| (1) | └ 数字格式 匹配: 不区分大小写 · 默认: "Default" · 固定: "Fixed" · 科学: "Scientific" · 通用: "General" | `"FORMAT"` | string (enum) | - | Optional |
| (2) | └ 小数位数 | `"PLACE"` | integer | - | Optional |
| 6 | 结果表格成分 匹配: 不区分大小写，忽略空格 · 蜂窝梁截面组: "Section Group" · 单元: "Elem" · 荷载: "Load" · 施工阶段: "Stage" 当 OPT_CS = true 时 · 步骤: "Step" 当 OPT_CS = true，或存在非线性、Pushover 或时程结果时 · 位置(I, n/m, J): "Part" · 距构件 i 端的距离: "Distance" · 剪力-z: "Shear-z" · 弯矩-y: "Moment-y" | `"COMPONENTS"` | array [string] | All | Optional |
| 7 | 单元号输入 | `"NODE_ELEMS"` | object | All castellated elements | Optional |
| (1) | └ 逐个指定 ID 当未发送 TO 和 STRUCTURE_GROUP_NAME 时 | `"KEYS"` | array [integer] | - | Optional |
| (2) | └ 指定 ID 范围 格式: \<first\>to\<last\>（例: "1to5"） 当未发送 KEYS 和 STRUCTURE_GROUP_NAME 时 | `"TO"` | string | - | Optional |
| (3) | └ 指定结构组名称 当未发送 KEYS 和 TO 时 | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |
| 8 | 荷载名称与类型 匹配: 不区分大小写，忽略空格 · 静力荷载工况: "\<Name\>(ST)" 当 OPT_CS 不为 true 时 · 施工阶段荷载工况: "\<Name\>(CS)" 当 OPT_CS = true 时 · 反应谱荷载工况: "\<Name\>(RS)" · 时程荷载工况(全部): "\<Name\>(TH:all)" · 时程荷载工况(最大): "\<Name\>(TH:max)" · 时程荷载工况(最小): "\<Name\>(TH:min)" · 移动荷载工况(全部): "\<Name\>(MV:all)" · 移动荷载工况(最大): "\<Name\>(MV:max)" · 移动荷载工况(最小): "\<Name\>(MV:min)" · 沉降荷载工况(全部): "\<Name\>(SM:all)" · 沉降荷载工况(最大): "\<Name\>(SM:max)" · 沉降荷载工况(最小): "\<Name\>(SM:min)" · 荷载组合: "\<Name\>(CB)" 当 OPT_CS 不为 true 时 · 荷载组合(全部): "\<Name\>(CB:all)" 当 OPT_CS 不为 true 时 · 荷载组合(最大): "\<Name\>(CB:max)" 当 OPT_CS 不为 true 时 · 荷载组合(最小): "\<Name\>(CB:min)" 当 OPT_CS 不为 true 时 · 包络(全部): "\<Name\>(EN:all)" 当 OPT_CS 不为 true 时 · 包络(最大): "\<Name\>(EN:max)" 当 OPT_CS 不为 true 时 · 包络(最小): "\<Name\>(EN:min)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBS)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBC)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBR)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBF)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBA)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBSC)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBCFS)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBSM)" 当 OPT_CS 不为 true 时 · "\<Name\>(CBLN)" 当 OPT_CS 不为 true 时 · "\<Name\>(BF)" · "\<Name\>(ES)" 当 OPT_CS 不为 true 时 · "\<Name\>(NES)" 当 OPT_CS 不为 true 时 · "\<Name\>(GI)" · "\<Name\>(GI:all)" · "\<Name\>(GI:max)" · "\<Name\>(GI:min)" | `"LOAD_CASE_NAMES"` | array [string] | All | Optional |
| 9 | 位置 匹配: 不区分大小写，忽略空格 · 构件 I 端: "Part i" · 腹板开孔: "Part n" · 构件 J 端: "Part j" | `"PARTS"` | array [string] | All | Optional |
| 10 | 激活 - 施工阶段步骤 · 第一个施工阶段(施工阶段结果): true · 最终阶段(施工完成后结果): false | `"OPT_CS"` | boolean (enum) | Current stage | Optional |
| 11 | 施工阶段步骤名称 格式: \<Stage Name\>:\<Step Name\>（例: "CS3:001(first)", "Min/Max:max"） 匹配: 不区分大小写，忽略空格 当 OPT_CS = true 时 | `"STAGE_STEP"` | array [string] | All | Optional |

### Response HEAD

`["Index", "Section Group", "Elem", "Load", "Part", "Distance", "Shear-z", "Moment-y"]`

### Request / Response JSON

**POST Request Body — 单元、荷载工况和位置**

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

**POST Response Body — 单元、荷载工况和位置**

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

**POST Request Body — 全部蜂窝梁单元和组**

```json
{
  "Argument": {
    "TABLE_TYPE": "CASTELLATEDBEAMFORCE",
    "LOAD_CASE_NAMES": ["DEAD(ST)"],
    "PARTS": ["Part i", "Part j"]
  }
}
```

**POST Request Body — 选定列**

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

**POST Request Body — 施工阶段步骤**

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

### Python 示例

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

以下是在分析执行后批量提取反力·位移·构件内力·应力的工作流。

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
