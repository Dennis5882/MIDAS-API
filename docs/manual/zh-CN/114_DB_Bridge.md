# 114. DB – Bridge Specialization Results（桥梁专用结果）

> **非官方参考译文**，原文为 [114_DB_Bridge.md](../114_DB_Bridge.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX（桥梁专用）  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **认证请求头：** `MAPI-Key: <발급된 키>`  
> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涉及桥梁专用结果设置。与官方目录的 **Bridge Specialization Results** 分组相同，包括主梁图（Girder Diagram）定义、预拱度控制（General / FCM Camber）、拉索未知荷载系数约束（Unknown Load Factor Constraints）、时程智能图表（`db/THR*`）、水化热结果图表（`db/HHND`）。

---

## Endpoint 列表<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/GSBG`](#db-gsbg) | 桥梁主梁图 | POST, GET, PUT, DELETE |
| 2 | [`/db/GCMB`](#db-gcmb) | 一般预拱度控制 | POST, GET, PUT, DELETE |
| 3 | [`/db/CAMB`](#db-camb) | FCM 预拱度控制 | POST, GET, PUT, DELETE |
| 4 | [`/db/ULFC`](#db-ulfc) | 拉索控制 – 未知荷载系数约束 | POST, GET, PUT, DELETE |
| 5 | [`/db/THRE`](#db-thre) | 时程智能图表 – 单元内力 | POST, GET, PUT, DELETE |
| 6 | [`/db/THRG`](#db-thrg) | 时程智能图表 – 一般连接 | POST, GET, PUT, DELETE |
| 7 | [`/db/THRI`](#db-thri) | 时程智能图表 – 非弹性铰 | POST, GET, PUT, DELETE |
| 8 | [`/db/THRS`](#db-thrs) | 时程智能图表 – 抗震装置 | POST, GET, PUT, DELETE |
| 9 | [`/db/HHND`](#db-hhnd) | 水化热分析结果图表 | POST, GET, PUT, DELETE |

> 主梁图**图像生成**命令 `/ope/GSBG` 是 OPE 端点，因此位于 [201 章第 19 节](.././201_OPE.md#ope-gsbg)。

---

## 1. `/db/GSBG` — Bridge Girder Diagrams（桥梁主梁图）<a id="db-gsbg"></a>

> **功能：** 为桥梁主梁（Bridge Girder）单元组定义结果图（梁应力或梁内力/弯矩）。根据结果类型指定应力分量（`BSTRSCOMP`）或内力分量（`MOMENT_COMP`）。

### Input URI

```
{base url}/db/GSBG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "GSBG": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "Name", "type": "string" },
      "BATCH": { "description": "Is Batch Boolean", "type": "boolean" },
      "BODY_ELEM_GRUP_K": { "description": "Body Element Group_K", "type": "integer" },
      "ALLSTAGE": { "description": "Is All Stage Boolean", "type": "boolean" },
      "BSTRSCOMP": { "description": "TODO: BSTRSCOMP", "type": "integer" },
      "BSTRSCOMP_SUB": { "description": "TODO: BSTRSCOMP_SUB", "type": "integer" },
      "MOMENT_COMP": { "description": "TODO: MOMENT_COMP", "type": "integer" },
      "_7TH_DOF_TYPE": { "description": "TODO: 7TH_DOF_TYPE", "type": "integer" },
      "DGRM_TYPE": { "description": "TODO: DGRM_TYPE", "type": "integer" },
      "SCALEFACTOR": { "description": "Scale", "type": "number" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 组名称 | `"NAME"` | String | — | **Required** |
| 2 | 批量 | `"BATCH"` | Boolean | `true` | **Required** |
| 3 | 桥梁主梁单元组 | `"BODY_ELEM_GRUP_K"` | Integer | — | **Required** |
| 4 | 生成选项 · 当前阶段-步骤：false · 各阶段（最后步骤）：true | `"ALLSTAGE"` | Boolean | `false` | Optional |
| 5 | 结果类型 · 梁应力：0 · 梁内力/弯矩：1 | `"DGRM_TYPE"` | Integer | `0` | Optional |
| 6 | [结果类型为梁应力时] 梁应力分量 · Sax: 0 · +Sby: 1 · -Sby: 2 · +Sbz: 3 · -Sbz: 4 · Combined: 5 · 7th DOF: 6 | `"BSTRSCOMP"` | Integer | `0` | Optional |
| 7 | [结果类型为梁应力时] 应力显示位置 · 梁应力分量为 7th DOF 时 · Maximum: 0 · 1(-y, +z): 1 · 2(+y, +z): 2 · 3(+y, -z): 3 · 4(-y, -z): 4 | `"BSTRSCOMP_SUB"` | Integer | `0` | Optional |
| 8 | [结果类型为梁应力时] 7th DOF 类型 · 梁应力分量为 7th DOF 时 · Sax(Warping): 0 · Ssy(Mt): 1 · Ssy(Mw): 2 · Ssz(Mt): 3 · Ssz(Mw): 4 · Combined(Ssy): 5 · Combined(Ssz): 6 | `"_7TH_DOF_TYPE"` | Integer | `0` | Optional |
| 9 | [结果类型为梁内力/弯矩时] 梁内力/弯矩分量 · Fx: 0 · Fy: 1 · Fz: 2 · Mx: 3 · My: 4 · Mz: 5 · Mb: 6 · Mt: 7 · Mw: 8 | `"MOMENT_COMP"` | Integer | `0` | Optional |
| 10 | [结果类型为梁内力/弯矩时] 比例 | `"SCALEFACTOR"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT 请求体 — 梁应力（Beam Stresses）**

```json
{
  "Assign": {
    "1": {
      "NAME": "Dgrm Group1",
      "BATCH": true,
      "BODY_ELEM_GRUP_K": 1,
      "ALLSTAGE": false,
      "DGRM_TYPE": 0,
      "BSTRSCOMP": 6,
      "BSTRSCOMP_SUB": 3,
      "_7TH_DOF_TYPE": 0,
      "SCALEFACTOR": 1
    }
  }
}
```

**POST / PUT 请求体 — 梁内力/弯矩（Beam Forces/Moments）**

```json
{
  "Assign": {
    "2": {
      "NAME": "Dgrm Group2",
      "BATCH": true,
      "BODY_ELEM_GRUP_K": 2,
      "ALLSTAGE": true,
      "DGRM_TYPE": 1,
      "MOMENT_COMP": 4,
      "SCALEFACTOR": 1
    }
  }
}
```

**GET Response Body**

```json
{
  "GSBG": {
    "1": {
      "NAME": "Dgrm Group1",
      "BATCH": true,
      "BODY_ELEM_GRUP_K": 1,
      "ALLSTAGE": false,
      "DGRM_TYPE": 0,
      "BSTRSCOMP": 6,
      "BSTRSCOMP_SUB": 3,
      "_7TH_DOF_TYPE": 0,
      "SCALEFACTOR": 1
    }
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

# ── POST: 거더 다이어그램 2종 생성 (응력 / 부재력) ─────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "Dgrm Group1",
            "BATCH": True,
            "BODY_ELEM_GRUP_K": 1,
            "ALLSTAGE": False,
            "DGRM_TYPE": 0,          # 보 응력
            "BSTRSCOMP": 6,          # 7th DOF
            "BSTRSCOMP_SUB": 3,      # 응력 위치 3(+y,-z)
            "_7TH_DOF_TYPE": 0,      # Sax(Warping)
            "SCALEFACTOR": 1
        },
        "2": {
            "NAME": "Dgrm Group2",
            "BATCH": True,
            "BODY_ELEM_GRUP_K": 2,
            "ALLSTAGE": True,        # 전체 단계(마지막 스텝)
            "DGRM_TYPE": 1,          # 보 부재력/모멘트
            "MOMENT_COMP": 4,        # My
            "SCALEFACTOR": 1
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/GSBG", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 거더 다이어그램 조회 ──────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/GSBG", headers=HEADERS)
for key, val in resp.json().get("GSBG", {}).items():
    dtype = "응력" if val["DGRM_TYPE"] == 0 else "부재력"
    print(f"  [{key}] {val['NAME']} ({dtype})")
```

---

## 2. `/db/GCMB` — General Camber Control（一般预拱度控制）<a id="db-gcmb"></a>

> **功能：** 按施工阶段组定义预拱度（Camber）基准。为各结构组指定预拱度方向（±DX/±DY），并提供将起点设为 0 的选项。

### Input URI

```
{base url}/db/GCMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "GCMB": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "bSTART_PT_ZERO": { "description": "StartPtZero", "type": "boolean" },
      "GCMB_BASE_ITEMS": {
        "description": "GcmbBaseItems",
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "GRUP_NAME": { "description": "GroupName", "type": "string" },
            "DIRECTION": { "description": "Dir", "type": "string" }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 将起点设为零 | `"bSTART_PT_ZERO"` | Boolean | `true` | Optional |
| 2 | 一般预拱度基准项 · 以对象形式输入数据 | `"GCMB_BASE_ITEMS"` | Array [Object] | — | **Required** |
| 2-1 | └ 结构组名称 | `GCMB_BASE_ITEMS[].GRUP_NAME` | String | — | **Required** |
| 2-2 | └ 方向 · `"+DX"` / `"-DX"` / `"+DY"` / `"-DY"` | `GCMB_BASE_ITEMS[].DIRECTION` | String | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "bSTART_PT_ZERO": true,
      "GCMB_BASE_ITEMS": [
        { "GRUP_NAME": "CS_0", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_1", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_2", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_3", "DIRECTION": "+DX" }
      ]
    }
  }
}
```

**GET Response Body**

```json
{
  "GCMB": {
    "1": {
      "bSTART_PT_ZERO": true,
      "GCMB_BASE_ITEMS": [
        { "GRUP_NAME": "CS_0", "DIRECTION": "+DX" },
        { "GRUP_NAME": "CS_1", "DIRECTION": "+DX" }
      ]
    }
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

# ── POST: 시공단계 그룹별 캠버 방향 일괄 설정 ──────────────────────
stage_groups = [f"CS_{i}" for i in range(19)]   # CS_0 ~ CS_18
payload = {
    "Assign": {
        "1": {
            "bSTART_PT_ZERO": True,
            "GCMB_BASE_ITEMS": [
                {"GRUP_NAME": g, "DIRECTION": "+DX"} for g in stage_groups
            ]
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/GCMB", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 캠버 기준 조회 ────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/GCMB", headers=HEADERS)
data = resp.json().get("GCMB", {})
for key, val in data.items():
    print(f"  [{key}] StartPtZero={val['bSTART_PT_ZERO']}, 항목수={len(val['GCMB_BASE_ITEMS'])}")
```

---

## 3. `/db/CAMB` — FCM Camber Control（FCM 预拱度控制）<a id="db-camb"></a>

> **功能：** 控制 FCM（Free Cantilever Method，悬臂施工法）桥梁的预拱度。指定主梁单元组、支承节点组、合龙段（Key Segment）单元组。

### Input URI

```
{base url}/db/CAMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "CAMB": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "BODY_GROUP_NAME": { "description": "BodyElementGroupName", "type": "string" },
      "SUPP_GROUP_NAME": { "description": "SupportNodeGroup_KName", "type": "string" },
      "KEYSEG_GROUP_NAME": { "description": "KeySegGroupName", "type": "string" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 桥梁主梁单元组 | `"BODY_GROUP_NAME"` | String | — | **Required** |
| 2 | 支承节点组 | `"SUPP_GROUP_NAME"` | String | — | **Required** |
| 3 | 合龙段单元组 | `"KEYSEG_GROUP_NAME"` | String | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "BODY_GROUP_NAME": "FSM",
      "SUPP_GROUP_NAME": "PSC-BN",
      "KEYSEG_GROUP_NAME": "Key-SegK1~K5"
    }
  }
}
```

**GET Response Body**

```json
{
  "CAMB": {
    "1": {
      "BODY_GROUP_NAME": "FSM",
      "SUPP_GROUP_NAME": "PSC-BN",
      "KEYSEG_GROUP_NAME": "Key-SegK1~K5"
    }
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

# ── POST: FCM 캠버 제어 설정 ───────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "BODY_GROUP_NAME": "FSM",              # 거더 요소 그룹
            "SUPP_GROUP_NAME": "PSC-BN",           # 지점 노드 그룹
            "KEYSEG_GROUP_NAME": "Key-SegK1~K5"    # 키 세그먼트 그룹
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/CAMB", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: FCM 캠버 제어 조회 ────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CAMB", headers=HEADERS)
print("GET:", resp.json())
```

---

## 4. `/db/ULFC` — Cable Control – Unknown Load Factor Constraints（拉索控制 – 未知荷载系数约束）<a id="db-ulfc"></a>

> **功能：** 定义用于斜拉桥等拉索桥未知荷载系数（Unknown Load Factor）分析的约束条件。针对反力、位移、桁架力、梁力，指定等式（Equality）或不等式（Inequality，上下限）条件。

### Input URI

```
{base url}/db/ULFC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "ULFC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "NAME": { "description": "ConstraintName", "type": "string" },
      "TYPE": { "description": "ConstraintType", "type": "string" },
      "OBJ_ID": { "description": "ObjectID", "type": "integer" },
      "POINT": { "description": "nPoint", "type": "integer" },
      "COMP": { "description": "Component", "type": "integer" },
      "EQ": { "description": "EqualityConditionBoolean", "type": "boolean" },
      "bVALUE": { "description": "ValueBoolean", "type": "boolean" },
      "VALUE": { "description": "ValueDouble", "type": "number" },
      "OtherObject": { "description": "OtherObject", "type": "integer" },
      "bUB": { "description": "UpperBoundBoolean", "type": "boolean" },
      "UB_VALUE": { "description": "UpperBoundValue", "type": "number" },
      "bLB": { "description": "LowerBoundBoolean", "type": "boolean" },
      "LB_VALUE": { "description": "LowerBoundValue", "type": "number" }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 约束名称 | `"NAME"` | String | — | **Required** |
| 2 | 约束类型 · 反力："REAC" · 位移："DISP" · 桁架力："TRUSS" · 梁力："BEAM" | `"TYPE"` | String | — | **Required** |
| 3 | 单元/节点 ID | `"OBJ_ID"` | Integer | — | **Required** |
| 4 | 位置 · "TYPE" 为梁力时 / I 端: 0 / 1/4: 1 / 2/4: 2 / 3/4: 3 / J 端: 4 | `"POINT"` | Integer | — | **Required** |
| 5 | 分量 · 反力及梁力/位移/桁架 / FX/DX/I 端: 0 / FY/DY/J 端: 1 / FZ/DZ: 2 / MX/RX: 3 / MY/RY: 4 / MZ/RZ: 5 | `"COMP"` | Integer | — | **Required** |
| 6 | 等式/不等式条件 · 等式：true · 不等式：false | `"EQ"` | Boolean | `false` | Optional |
| **等式（Equality）条件 (`EQ=true`)** |
| 7 | [等式条件] 检查值 | `"bVALUE"` | Boolean | `false` | Optional |
| 8 | [等式条件] 数值（Double） | `"VALUE"` | Number | — | **Required** |
| 9 | [等式条件] 其他对象 · "bValue" 为 False 时 | `"OtherObject"` | Integer | `0` | Optional |
| **不等式（Inequality）条件 (`EQ=false`)** |
| 7 | [不等式条件] 检查上限 | `"bUB"` | Boolean | `false` | Optional |
| 8 | [不等式条件] 上限值 | `"UB_VALUE"` | Number | — | **Required** |
| 9 | [不等式条件] 检查下限 | `"bLB"` | Boolean | `false` | Optional |
| 10 | [不等式条件] 下限值 | `"LB_VALUE"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "2": {
      "NAME": "Ele-03",
      "TYPE": "BEAM",
      "OBJ_ID": 3,
      "POINT": 1,
      "COMP": 4,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": -220,
      "bLB": true,
      "LB_VALUE": -230
    },
    "3": {
      "NAME": "Node-07",
      "TYPE": "REAC",
      "OBJ_ID": 7,
      "POINT": 4,
      "COMP": 1,
      "EQ": true,
      "bVALUE": true,
      "VALUE": 500,
      "OtherObject": 0
    },
    "4": {
      "NAME": "Ele-11",
      "TYPE": "DISP",
      "OBJ_ID": 11,
      "POINT": 4,
      "COMP": 2,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": -0.05,
      "bLB": true,
      "LB_VALUE": 0.05
    },
    "7": {
      "NAME": "Node106",
      "TYPE": "DISP",
      "OBJ_ID": 106,
      "POINT": 0,
      "COMP": 0,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": 0.0001,
      "bLB": true,
      "LB_VALUE": -0.0001
    }
  }
}
```

**GET Response Body**

```json
{
  "ULFC": {
    "2": {
      "NAME": "Ele-03",
      "TYPE": "BEAM",
      "OBJ_ID": 3,
      "POINT": 1,
      "COMP": 4,
      "EQ": false,
      "bUB": true,
      "UB_VALUE": -220,
      "bLB": true,
      "LB_VALUE": -230
    }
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

# ── POST: 미지하중계수 제약조건 정의 (부등호 + 등호 혼합) ──────────
payload = {
    "Assign": {
        # 부등호: 보 요소 3번 I단 부근 My를 -230 ~ -220 범위로 제약
        "2": {
            "NAME": "Ele-03", "TYPE": "BEAM", "OBJ_ID": 3,
            "POINT": 1, "COMP": 4, "EQ": False,
            "bUB": True, "UB_VALUE": -220,
            "bLB": True, "LB_VALUE": -230
        },
        # 등호: 노드 7번 반력 FY를 500으로 제약
        "3": {
            "NAME": "Node-07", "TYPE": "REAC", "OBJ_ID": 7,
            "POINT": 4, "COMP": 1, "EQ": True,
            "bVALUE": True, "VALUE": 500, "OtherObject": 0
        }
    }
}
resp = requests.post(f"{BASE_URL}/db/ULFC", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())

# ── GET: 제약조건 조회 ─────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/ULFC", headers=HEADERS)
for key, val in resp.json().get("ULFC", {}).items():
    cond = "등호" if val.get("EQ") else "부등호"
    print(f"  [{key}] {val['NAME']} ({val['TYPE']}) {cond} 제약")
```

---

## 时程智能图表通用事项（5~8 节）<a id="th-smart-graph-common"></a>

这是用于创建/查询/修改/删除将时程结果提取为**智能图表（Smart Graph）**的定义记录的 **CRUD DB 端点**。与 [405 章](.././405_POST_TH_HY_Pushover.md)的结果文本、表格不同，5~8 节的端点在数据库中注册"要将哪些单元、分量绘制成图表"。

### 通用事项

| 方法 | 操作 | URL |
|--------|------|-----|
| `POST` | 创建/更新（`"Assign"` 请求体，ID 键） | `{base url}/db/THR*` |
| `GET` | 全部查询 | `{base url}/db/THR*` |
| `GET` | 查询指定 ID | `{base url}/db/THR*/{id}` |
| `PUT` | 修改（`"Assign"` 请求体，ID 键） | `{base url}/db/THR*` |
| `DELETE` | 删除（指定 ID） | `{base url}/db/THR*/{id}` |

> **参考**
> - 请求体在 `"Assign"` 对象下，以**记录 ID（字符串键）**定义各项目。
> - `GET` 响应以 URI 名称（`THRE`/`THRG`/`THRI`/`THRS`）为顶层键，按 ID 返回记录。
> - `GET` 可在 URL 路径后附加 ID 进行单条查询，`DELETE` 删除指定 ID。
> - `THIS_NAME` 是目标**时程荷载工况（Time History Load Case）**的名称。

---

## 5. `/db/THRE` — Element Force Smart Graph（单元内力智能图表）<a id="db-thre"></a>

> **功能：** 定义用于将单元内力（Element Force）提取为时程智能图表的记录。

### Input URI

```
{base url}/db/THRE
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 属性

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 时程荷载工况 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 单元类型 · 梁：0 · 桁架：1 · 墙：2 | `"TYPE_ELEMENT"` | Integer | — | **Required** |
| 3 | 单元号 | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | 楼层名称 · "THIS_ELEMENT" 为 2 (墙) 时 | `"STORY_NAME"` | String | Blank | Optional |
| 5 | 结果类型 · 内力：0 | `"TYPE_RES"` | Integer | `0` | Optional |
| 6 | 位置 · I 端/顶部：0 · J 端/底部：1 | `"LOCATION"` | Integer | `0` | Optional |
| 7 | 分量 · 轴向：0 · Shear-y：1 · Shear-z：2 · 扭矩：3 · Moment-y：4 · Moment-z：5 | `"COMP"` | Integer | `0` | Optional |

> ⚠️ 2026-12-17 确认（article id `39236753314073`，en-us、ko 正文相同）：官方 Specifications 表在第 2 个 Key 和第 4 项说明的条件中写作 `"THIS_ELEMENT"`，但同一篇文章的 JSON Schema 和请求示例使用的是 `"TYPE_ELEMENT"`。按示例优先原则，Key 写作 `TYPE_ELEMENT`，说明保持原文措辞。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 102,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    }
  }
}
```

**GET Response Body**

```json
{
  "THRE": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 102,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 보 요소 102번의 축력(Axial, I단) 스마트 그래프 정의 ──────
payload = {
    "Assign": {
        "1": {
            "THIS_NAME": "HIST1",      # 시간이력 하중케이스명
            "TYPE_ELEMENT": 0,          # 0=Beam
            "PROPERTY_KEY": 102,        # 요소 번호
            "STORY_NAME": "",
            "TYPE_RES": 0,              # 0=Force
            "LOCATION": 0,              # 0=I-end/Top
            "COMP": 0,                  # 0=Axial
        }
    }
}
requests.post(f"{BASE_URL}/db/THRE", json=payload, headers=HEADERS)

# ── GET: 정의된 요소 부재력 스마트 그래프 전체 조회 ───────────────
res = requests.get(f"{BASE_URL}/db/THRE", headers=HEADERS).json()
for gid, rec in res.get("THRE", {}).items():
    print(f"  [{gid}] elem {rec['PROPERTY_KEY']} COMP={rec['COMP']}")

# ── DELETE: 1번 레코드 삭제 ───────────────────────────────────────
requests.delete(f"{BASE_URL}/db/THRE/1", headers=HEADERS)
```

---

## 6. `/db/THRG` — General Link Smart Graph（一般连接智能图表）<a id="db-thrg"></a>

> **功能：** 定义用于将一般连接（General Link）结果提取为时程智能图表的记录。

### Input URI

```
{base url}/db/THRG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 属性

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 名称 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 结果类型 · 力-变形：0 · 力：1 · 变形：2 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | 位置 · i 端：0 · j 端：1 | `"LOCATION"` | Integer | `0` | Optional |
| 4 | 分量 · Force-Deformation/Force/Deformation / Fx-Dx / Fx / Dx: 0 / Fy-Dy / Fy / Dy: 1 / Fz-Dz / Fz / Dz: 2 / Mx-Rx / Mx / Rx: 3 / My-Ry / My / Ry: 4 / Mz-Rz / Mz / Rz: 5 | `"COMP"` | Integer | `0` | Optional |
| 5 | 一般连接编号 | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ 2026-08-26 确认（article id `35992341376025`）：官方 Specifications 表仅记载 `COMP` enum 的 `Fx(NL): 0 / Fy: 1 / Fz: 2` 3 项（似乎是表本身的遗漏），而使用相同结构的 [7 节 Inelastic Hinge Smart Graph](#db-thri) 的官方 Specifications 表完整记载了 `Mx-Rx/Mx/Rx: 3`·`My-Ry/My/Ry: 4`·`Mz-Rz/Mz/Rz: 5` 共 6 项，且 7 节的 Request 示例实际也使用了 `COMP: 4`。通过同级端点交叉确认，保留全部 6 项。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 4
    }
  }
}
```

**GET Response Body**

```json
{
  "THRG": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0,
      "GENERAL_LINK": 4
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 일반링크 1,4번의 힘-변형(Fx-Dx) 스마트 그래프 정의 ───────
payload = {
    "Assign": {
        "1": {"THIS_NAME": "HIST1", "TYPE_RES": 0, "LOCATION": 0, "COMP": 0, "GENERAL_LINK": 1},
        "2": {"THIS_NAME": "HIST1", "TYPE_RES": 0, "LOCATION": 0, "COMP": 0, "GENERAL_LINK": 4},
    }
}
requests.post(f"{BASE_URL}/db/THRG", json=payload, headers=HEADERS)

# ── PUT: 2번 레코드를 Deformation(Dy)으로 수정 ────────────────────
requests.put(f"{BASE_URL}/db/THRG", headers=HEADERS, json={
    "Assign": {"2": {"THIS_NAME": "HIST1", "TYPE_RES": 2, "LOCATION": 0, "COMP": 1, "GENERAL_LINK": 4}}
})

# ── GET: 특정 ID(1번) 조회 ────────────────────────────────────────
print(requests.get(f"{BASE_URL}/db/THRG/1", headers=HEADERS).json())
```

---

## 7. `/db/THRI` — Inelastic Hinge Smart Graph（非弹性铰智能图表）<a id="db-thri"></a>

> **功能：** 定义用于将非弹性铰（Inelastic Hinge）结果提取为时程智能图表的记录。

### Input URI

```
{base url}/db/THRI
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 属性

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 名称 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 单元类型 · 梁：0 · 桁架：1 · 一般连接：3 | `"TYPE_ELEMENT"` | Integer | `0` | Optional |
| 3 | 选择单元 | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | 楼层名称 | `"STORY_NAME"` | String | Blank | Optional |
| 5 | 结果类型 · 力-变形：0 · 力：1 · 变形：2 | `"TYPE_RES"` | Integer | `0` | Optional |
| 6 | 位置 · 1-Pos: 0 · 2-Pos: 1 · 3-Pos: 2 | `"LOCATION"` | Integer | `0` | Optional |
| 7 | 分量 · Force-Deformation/Force/Deformation / Fx-Dx / Fx / Dx: 0 / Fy-Dy / Fy / Dy: 1 / Fz-Dz / Fz / Dz: 2 / Mx-Rx / Mx / Rx: 3 / My-Ry / My / Ry: 4 / Mz-Rz / Mz / Rz: 5 | `"COMP"` | Integer | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2101,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2137,
      "STORY_NAME": "",
      "TYPE_RES": 1,
      "LOCATION": 1,
      "COMP": 0
    },
    "3": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2184,
      "STORY_NAME": "",
      "TYPE_RES": 2,
      "LOCATION": 1,
      "COMP": 4
    }
  }
}
```

**GET Response Body**

```json
{
  "THRI": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_ELEMENT": 0,
      "PROPERTY_KEY": 2101,
      "STORY_NAME": "",
      "TYPE_RES": 0,
      "LOCATION": 0,
      "COMP": 0
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 비탄성 힌지 3개(힘-변형/힘/변형) 스마트 그래프 정의 ──────
payload = {
    "Assign": {
        "1": {"THIS_NAME": "HIST1", "TYPE_ELEMENT": 0, "PROPERTY_KEY": 2101,
              "STORY_NAME": "", "TYPE_RES": 0, "LOCATION": 0, "COMP": 0},
        "2": {"THIS_NAME": "HIST1", "TYPE_ELEMENT": 0, "PROPERTY_KEY": 2137,
              "STORY_NAME": "", "TYPE_RES": 1, "LOCATION": 1, "COMP": 0},
        "3": {"THIS_NAME": "HIST1", "TYPE_ELEMENT": 0, "PROPERTY_KEY": 2184,
              "STORY_NAME": "", "TYPE_RES": 2, "LOCATION": 1, "COMP": 4},
    }
}
requests.post(f"{BASE_URL}/db/THRI", json=payload, headers=HEADERS)

# ── GET: 전체 조회 ────────────────────────────────────────────────
res = requests.get(f"{BASE_URL}/db/THRI", headers=HEADERS).json()
print("정의된 힌지 그래프 개수:", len(res.get("THRI", {})))
```

---

## 8. `/db/THRS` — Seismic Devices Smart Graph（抗震装置智能图表）<a id="db-thrs"></a>

> **功能：** 定义用于将抗震保护装置（Seismic Devices，阻尼器/隔震装置等）的结果提取为时程智能图表的记录。

### Input URI

```
{base url}/db/THRS
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 属性

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 名称 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 结果类型 · 力-变形：0 · 力：2 · 变形：3 · 延性系数：5 · 能量：7 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | 分量 | `"COMP"` | Integer | `0` | Optional |
| 4 | 一般连接编号 | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ 2026-08-26 确认（article id `35992460196121`）：官方 Request 示例的第 3 条记录使用 `"TYPE_RES": 4`，但该值不在官方 Specifications 表的 `TYPE_RES` enum（`0`/`2`/`3`/`5`/`7`）中（似乎是官方原文本身的遗漏/矛盾）。本仓库按示例的实际值（`4`）原样保留。

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    },
    "2": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 2,
      "COMP": 1,
      "GENERAL_LINK": 4
    },
    "3": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 4,
      "COMP": 2,
      "GENERAL_LINK": 4
    }
  }
}
```

**GET Response Body**

```json
{
  "THRS": {
    "1": {
      "THIS_NAME": "HIST1",
      "TYPE_RES": 0,
      "COMP": 0,
      "GENERAL_LINK": 1
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

# ── POST: 지진 장치(일반링크 1,4번) 스마트 그래프 정의 ────────────
payload = {
    "Assign": {
        "1": {"THIS_NAME": "HIST1", "TYPE_RES": 0, "COMP": 0, "GENERAL_LINK": 1},  # 힘-변형
        "2": {"THIS_NAME": "HIST1", "TYPE_RES": 2, "COMP": 1, "GENERAL_LINK": 4},  # 힘
        "3": {"THIS_NAME": "HIST1", "TYPE_RES": 4, "COMP": 2, "GENERAL_LINK": 4},  # 공식 예제 원문 그대로(TYPE_RES enum 표에 없는 값, 위 ⚠️ 참고)
    }
}
requests.post(f"{BASE_URL}/db/THRS", json=payload, headers=HEADERS)

# ── GET: 전체 조회 후 DELETE로 3번 삭제 ──────────────────────────
res = requests.get(f"{BASE_URL}/db/THRS", headers=HEADERS).json()
print("정의된 장치 그래프:", list(res.get("THRS", {}).keys()))
requests.delete(f"{BASE_URL}/db/THRS/3", headers=HEADERS)
```

---

## 9. `/db/HHND` — Heat of Hydration Result Graph（水化热结果图表）<a id="db-hhnd"></a>

> **功能：** 定义要提取为水化热分析结果图表的对象（节点或单元）和应力分量。**原文：** [Heat of Hydaration Result Graph ↗](https://support.midasuser.com/hc/en-us/articles/35992577650841)
>
> ⚠️ 2026-11-26 确认（article id `35992577650841`，en-us、ko 正文相同）：官方文章标题和示例名称为 "Heat of **Hydaration** Result Graph"（Hydration 的拼写错误），本文档已规范化书写。其他原文不一致之处如下，值均保持原文。
>
> - 示例第 1 条记录的 `"COMP": 100` 是表中 `COMP` enum（`0`~`6`）里没有的值。
> - `NODE_KEY` 和 `ELEM_KEY` 均为 Required，而 `TYPE = 0`（节点）的示例发送了 `"ELEM_KEY": 0`。
> - JSON Schema 中 `COMP` 的说明仍保留为 `"TODO:Comp"`。

### Input URI

```
{base url}/db/HHND
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 名称 | `"NAME"` | String | - | **Required** |
| 2 | 类型 · 选择节点：0 · 选择单元：1 | `"TYPE"` | Integer | `0` | Optional |
| 3 | 节点编号 | `"NODE_KEY"` | Integer | - | **Required** |
| 4 | 单元编号 | `"ELEM_KEY"` | Integer | - | **Required** |
| 5 | 应力分量 · Sig-xx: 0 · Sig-yy: 1 · Sig-zz: 2 · Max(P1,P2,P3): 3 · Sig-P1: 4 · Sig-P2: 5 · Sig-P3: 6 | `"COMP"` | Integer | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {"NAME": "N1476-X", "NODE_KEY": 1476, "COMP": 100, "TYPE": 0, "ELEM_KEY": 0},
    "2": {"NAME": "N1988-X", "NODE_KEY": 1988, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0},
    "3": {"NAME": "N2308-X", "NODE_KEY": 2308, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0},
    "4": {"NAME": "N2818-X", "NODE_KEY": 2818, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0}
  }
}
```

> GET 响应的顶层键按官方 JSON Schema 为 `"HHND"`。

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"Content-Type": "application/json", "MAPI-Key": "YOUR_MAPI_KEY"}

payload = {
    "Assign": {
        "1": {"NAME": "N1988-X", "NODE_KEY": 1988, "COMP": 0, "TYPE": 0, "ELEM_KEY": 0}
    }
}
requests.post(f"{BASE_URL}/db/HHND", json=payload, headers=HEADERS)
print(requests.get(f"{BASE_URL}/db/HHND", headers=HEADERS).json())
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下是在斜拉桥施工阶段分析后设置桥梁专用结果（预拱度、主梁图、未知荷载系数）的流程。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── STEP 1: 미지하중계수 제약조건 정의 (케이블 장력 최적화용) ──────
ulfc_payload = {
    "Assign": {
        "1": {
            "NAME": "Deck-Level", "TYPE": "DISP", "OBJ_ID": 106,
            "POINT": 0, "COMP": 2, "EQ": False,
            "bUB": True, "UB_VALUE": 0.01,
            "bLB": True, "LB_VALUE": -0.01
        }
    }
}
r1 = requests.post(f"{BASE_URL}/db/ULFC", json=ulfc_payload, headers=HEADERS)
print(f"STEP1 ULFC: {r1.status_code}")

# ── STEP 2: 일반 캠버 기준 설정 (시공단계 그룹별) ──────────────────
gcmb_payload = {
    "Assign": {
        "1": {
            "bSTART_PT_ZERO": True,
            "GCMB_BASE_ITEMS": [
                {"GRUP_NAME": f"CS_{i}", "DIRECTION": "+DX"} for i in range(10)
            ]
        }
    }
}
r2 = requests.post(f"{BASE_URL}/db/GCMB", json=gcmb_payload, headers=HEADERS)
print(f"STEP2 GCMB: {r2.status_code}")

# ── STEP 3: FCM 캠버 제어 설정 ─────────────────────────────────────
camb_payload = {
    "Assign": {
        "1": {
            "BODY_GROUP_NAME": "FSM",
            "SUPP_GROUP_NAME": "PSC-BN",
            "KEYSEG_GROUP_NAME": "Key-SegK1~K5"
        }
    }
}
r3 = requests.post(f"{BASE_URL}/db/CAMB", json=camb_payload, headers=HEADERS)
print(f"STEP3 CAMB: {r3.status_code}")

# ── STEP 4: 거더 다이어그램 설정 (부재력 My) ───────────────────────
gsbg_payload = {
    "Assign": {
        "1": {
            "NAME": "Girder_My", "BATCH": True, "BODY_ELEM_GRUP_K": 1,
            "ALLSTAGE": True, "DGRM_TYPE": 1, "MOMENT_COMP": 4, "SCALEFACTOR": 1
        }
    }
}
r4 = requests.post(f"{BASE_URL}/db/GSBG", json=gsbg_payload, headers=HEADERS)
print(f"STEP4 GSBG: {r4.status_code}")

# ── 전체 설정 확인 ─────────────────────────────────────────────────
print("\n=== 교량 특화 결과 설정 확인 ===")
for ep in ["ULFC", "GCMB", "CAMB", "GSBG"]:
    r = requests.get(f"{BASE_URL}/db/{ep}", headers=HEADERS)
    data = r.json().get(ep, {})
    print(f"  {ep}: {len(data)}개")
```
