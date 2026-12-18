# 114. DB – Bridge Specialization Results（橋梁專用結果）

> **非官方參考譯文**，原文為 [114_DB_Bridge.md](../114_DB_Bridge.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX（橋梁專用）  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涉及橋梁專用結果設置。與官方目錄的 **Bridge Specialization Results** 分組相同，包括主梁圖（Girder Diagram）定義、預拱度控制（General / FCM Camber）、拉索未知載重係數約束（Unknown Load Factor Constraints）、時程智能圖表（`db/THR*`）、水化熱結果圖表（`db/HHND`）。

---

## Endpoint 列表<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/db/GSBG`](#db-gsbg) | 橋梁主梁圖 | POST, GET, PUT, DELETE |
| 2 | [`/db/GCMB`](#db-gcmb) | 一般預拱度控制 | POST, GET, PUT, DELETE |
| 3 | [`/db/CAMB`](#db-camb) | FCM 預拱度控制 | POST, GET, PUT, DELETE |
| 4 | [`/db/ULFC`](#db-ulfc) | 拉索控制 – 未知載重係數約束 | POST, GET, PUT, DELETE |
| 5 | [`/db/THRE`](#db-thre) | 時程智能圖表 – 單元內力 | POST, GET, PUT, DELETE |
| 6 | [`/db/THRG`](#db-thrg) | 時程智能圖表 – 一般連接 | POST, GET, PUT, DELETE |
| 7 | [`/db/THRI`](#db-thri) | 時程智能圖表 – 非彈性鉸 | POST, GET, PUT, DELETE |
| 8 | [`/db/THRS`](#db-thrs) | 時程智能圖表 – 耐震裝置 | POST, GET, PUT, DELETE |
| 9 | [`/db/HHND`](#db-hhnd) | 水化熱分析結果圖表 | POST, GET, PUT, DELETE |

> 主梁圖**圖像生成**命令 `/ope/GSBG` 是 OPE 端點，因此位于 [201 章第 19 節](.././201_OPE.md#ope-gsbg)。

---

## 1. `/db/GSBG` — Bridge Girder Diagrams（橋梁主梁圖）<a id="db-gsbg"></a>

> **功能：** 為橋梁主梁（Bridge Girder）單元組定義結果圖（梁應力或梁內力/彎矩）。根據結果類型指定應力分量（`BSTRSCOMP`）或內力分量（`MOMENT_COMP`）。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 組名稱 | `"NAME"` | String | — | **Required** |
| 2 | 批量 | `"BATCH"` | Boolean | `true` | **Required** |
| 3 | 橋梁主梁單元組 | `"BODY_ELEM_GRUP_K"` | Integer | — | **Required** |
| 4 | 生成選項 · 目前階段-步驟：false · 各階段（最後步驟）：true | `"ALLSTAGE"` | Boolean | `false` | Optional |
| 5 | 結果類型 · 梁應力：0 · 梁內力/彎矩：1 | `"DGRM_TYPE"` | Integer | `0` | Optional |
| 6 | [結果類型為梁應力時] 梁應力分量 · Sax: 0 · +Sby: 1 · -Sby: 2 · +Sbz: 3 · -Sbz: 4 · Combined: 5 · 7th DOF: 6 | `"BSTRSCOMP"` | Integer | `0` | Optional |
| 7 | [結果類型為梁應力時] 應力顯示位置 · 梁應力分量為 7th DOF 時 · Maximum: 0 · 1(-y, +z): 1 · 2(+y, +z): 2 · 3(+y, -z): 3 · 4(-y, -z): 4 | `"BSTRSCOMP_SUB"` | Integer | `0` | Optional |
| 8 | [結果類型為梁應力時] 7th DOF 類型 · 梁應力分量為 7th DOF 時 · Sax(Warping): 0 · Ssy(Mt): 1 · Ssy(Mw): 2 · Ssz(Mt): 3 · Ssz(Mw): 4 · Combined(Ssy): 5 · Combined(Ssz): 6 | `"_7TH_DOF_TYPE"` | Integer | `0` | Optional |
| 9 | [結果類型為梁內力/彎矩時] 梁內力/彎矩分量 · Fx: 0 · Fy: 1 · Fz: 2 · Mx: 3 · My: 4 · Mz: 5 · Mb: 6 · Mt: 7 · Mw: 8 | `"MOMENT_COMP"` | Integer | `0` | Optional |
| 10 | [結果類型為梁內力/彎矩時] 比例 | `"SCALEFACTOR"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT 請求本文 — 梁應力（Beam Stresses）**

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

**POST / PUT 請求本文 — 梁內力/彎矩（Beam Forces/Moments）**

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

### Python 範例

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

## 2. `/db/GCMB` — General Camber Control（一般預拱度控制）<a id="db-gcmb"></a>

> **功能：** 按施工階段組定義預拱度（Camber）基准。為各結構群組指定預拱度方向（±DX/±DY），並提供將起點設為 0 的選項。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 將起點設為零 | `"bSTART_PT_ZERO"` | Boolean | `true` | Optional |
| 2 | 一般預拱度基准項 · 以物件形式輸入資料 | `"GCMB_BASE_ITEMS"` | Array [Object] | — | **Required** |
| 2-1 | └ 結構群組名稱 | `GCMB_BASE_ITEMS[].GRUP_NAME` | String | — | **Required** |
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

### Python 範例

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

## 3. `/db/CAMB` — FCM Camber Control（FCM 預拱度控制）<a id="db-camb"></a>

> **功能：** 控制 FCM（Free Cantilever Method，懸臂施工法）橋梁的預拱度。指定主梁單元組、支承節點組、合龍段（Key Segment）單元組。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 橋梁主梁單元組 | `"BODY_GROUP_NAME"` | String | — | **Required** |
| 2 | 支承節點組 | `"SUPP_GROUP_NAME"` | String | — | **Required** |
| 3 | 合龍段單元組 | `"KEYSEG_GROUP_NAME"` | String | — | **Required** |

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

### Python 範例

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

## 4. `/db/ULFC` — Cable Control – Unknown Load Factor Constraints（拉索控制 – 未知載重係數約束）<a id="db-ulfc"></a>

> **功能：** 定義用于斜拉橋等拉索橋未知載重係數（Unknown Load Factor）分析的約束條件。針對反力、位移、桁架力、梁力，指定等式（Equality）或不等式（Inequality，上下限）條件。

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

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 約束名稱 | `"NAME"` | String | — | **Required** |
| 2 | 約束類型 · 反力："REAC" · 位移："DISP" · 桁架力："TRUSS" · 梁力："BEAM" | `"TYPE"` | String | — | **Required** |
| 3 | 單元/節點 ID | `"OBJ_ID"` | Integer | — | **Required** |
| 4 | 位置 · "TYPE" 為梁力時 / I 端: 0 / 1/4: 1 / 2/4: 2 / 3/4: 3 / J 端: 4 | `"POINT"` | Integer | — | **Required** |
| 5 | 分量 · 反力及梁力/位移/桁架 / FX/DX/I 端: 0 / FY/DY/J 端: 1 / FZ/DZ: 2 / MX/RX: 3 / MY/RY: 4 / MZ/RZ: 5 | `"COMP"` | Integer | — | **Required** |
| 6 | 等式/不等式條件 · 等式：true · 不等式：false | `"EQ"` | Boolean | `false` | Optional |
| **等式（Equality）條件 (`EQ=true`)** |
| 7 | [等式條件] 檢查值 | `"bVALUE"` | Boolean | `false` | Optional |
| 8 | [等式條件] 數值（Double） | `"VALUE"` | Number | — | **Required** |
| 9 | [等式條件] 其他物件 · "bValue" 為 False 時 | `"OtherObject"` | Integer | `0` | Optional |
| **不等式（Inequality）條件 (`EQ=false`)** |
| 7 | [不等式條件] 檢查上限 | `"bUB"` | Boolean | `false` | Optional |
| 8 | [不等式條件] 上限值 | `"UB_VALUE"` | Number | — | **Required** |
| 9 | [不等式條件] 檢查下限 | `"bLB"` | Boolean | `false` | Optional |
| 10 | [不等式條件] 下限值 | `"LB_VALUE"` | Number | — | **Required** |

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

### Python 範例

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

## 時程智能圖表通用事項（5~8 節）<a id="th-smart-graph-common"></a>

這是用于創建/查詢/修改/刪除將時程結果提取為**智能圖表（Smart Graph）**的定義記錄的 **CRUD DB 端點**。與 [405 章](.././405_POST_TH_HY_Pushover.md)的結果文本、表格不同，5~8 節的端點在資料庫中註冊"要將哪些單元、分量繪製成圖表"。

### 通用事項

| 方法 | 操作 | URL |
|--------|------|-----|
| `POST` | 創建/更新（`"Assign"` 請求本文，ID 鍵） | `{base url}/db/THR*` |
| `GET` | 全部查詢 | `{base url}/db/THR*` |
| `GET` | 查詢指定 ID | `{base url}/db/THR*/{id}` |
| `PUT` | 修改（`"Assign"` 請求本文，ID 鍵） | `{base url}/db/THR*` |
| `DELETE` | 刪除（指定 ID） | `{base url}/db/THR*/{id}` |

> **參考**
> - 請求本文在 `"Assign"` 物件下，以**記錄 ID（字符串鍵）**定義各項目。
> - `GET` 回應以 URI 名稱（`THRE`/`THRG`/`THRI`/`THRS`）為頂層鍵，按 ID 返回記錄。
> - `GET` 可在 URL 路徑後附加 ID 進行單條查詢，`DELETE` 刪除指定 ID。
> - `THIS_NAME` 是目標**時程載重狀況（Time History Load Case）**的名稱。

---

## 5. `/db/THRE` — Element Force Smart Graph（單元內力智能圖表）<a id="db-thre"></a>

> **功能：** 定義用于將單元內力（Element Force）提取為時程智能圖表的記錄。

### Input URI

```
{base url}/db/THRE
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 屬性

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 時程載重狀況 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 單元類型 · 梁：0 · 桁架：1 · 牆：2 | `"TYPE_ELEMENT"` | Integer | — | **Required** |
| 3 | 單元號 | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | 樓層名稱 · "THIS_ELEMENT" 為 2 (牆) 時 | `"STORY_NAME"` | String | Blank | Optional |
| 5 | 結果類型 · 內力：0 | `"TYPE_RES"` | Integer | `0` | Optional |
| 6 | 位置 · I 端/頂部：0 · J 端/底部：1 | `"LOCATION"` | Integer | `0` | Optional |
| 7 | 分量 · 軸向：0 · Shear-y：1 · Shear-z：2 · 扭矩：3 · Moment-y：4 · Moment-z：5 | `"COMP"` | Integer | `0` | Optional |

> ⚠️ 2026-12-17 確認（article id `39236753314073`，en-us、ko 正文相同）：官方 Specifications 表在第 2 個 Key 和第 4 項說明的條件中寫作 `"THIS_ELEMENT"`，但同一篇文章的 JSON Schema 和請求範例使用的是 `"TYPE_ELEMENT"`。按範例優先原則，Key 寫作 `TYPE_ELEMENT`，說明保持原文措辭。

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

### Python 範例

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

## 6. `/db/THRG` — General Link Smart Graph（一般連接智能圖表）<a id="db-thrg"></a>

> **功能：** 定義用于將一般連接（General Link）結果提取為時程智能圖表的記錄。

### Input URI

```
{base url}/db/THRG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 屬性

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 名稱 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 結果類型 · 力-變形：0 · 力：1 · 變形：2 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | 位置 · i 端：0 · j 端：1 | `"LOCATION"` | Integer | `0` | Optional |
| 4 | 分量 · Force-Deformation/Force/Deformation / Fx-Dx / Fx / Dx: 0 / Fy-Dy / Fy / Dy: 1 / Fz-Dz / Fz / Dz: 2 / Mx-Rx / Mx / Rx: 3 / My-Ry / My / Ry: 4 / Mz-Rz / Mz / Rz: 5 | `"COMP"` | Integer | `0` | Optional |
| 5 | 一般連接編號 | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ 2026-08-26 確認（article id `35992341376025`）：官方 Specifications 表僅記載 `COMP` enum 的 `Fx(NL): 0 / Fy: 1 / Fz: 2` 3 項（似乎是表本身的遺漏），而使用相同結構的 [7 節 Inelastic Hinge Smart Graph](#db-thri) 的官方 Specifications 表完整記載了 `Mx-Rx/Mx/Rx: 3`·`My-Ry/My/Ry: 4`·`Mz-Rz/Mz/Rz: 5` 共 6 項，且 7 節的 Request 範例實際也使用了 `COMP: 4`。通過同級端點交叉確認，保留全部 6 項。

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

### Python 範例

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

## 7. `/db/THRI` — Inelastic Hinge Smart Graph（非彈性鉸智能圖表）<a id="db-thri"></a>

> **功能：** 定義用于將非彈性鉸（Inelastic Hinge）結果提取為時程智能圖表的記錄。

### Input URI

```
{base url}/db/THRI
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 屬性

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 名稱 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 單元類型 · 梁：0 · 桁架：1 · 一般連接：3 | `"TYPE_ELEMENT"` | Integer | `0` | Optional |
| 3 | 選擇單元 | `"PROPERTY_KEY"` | Integer | — | **Required** |
| 4 | 樓層名稱 | `"STORY_NAME"` | String | Blank | Optional |
| 5 | 結果類型 · 力-變形：0 · 力：1 · 變形：2 | `"TYPE_RES"` | Integer | `0` | Optional |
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

### Python 範例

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

## 8. `/db/THRS` — Seismic Devices Smart Graph（耐震裝置智能圖表）<a id="db-thrs"></a>

> **功能：** 定義用于將耐震保護裝置（Seismic Devices，阻尼器/隔震裝置等）的結果提取為時程智能圖表的記錄。

### Input URI

```
{base url}/db/THRS
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema 屬性

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 名稱 | `"THIS_NAME"` | String | — | **Required** |
| 2 | 結果類型 · 力-變形：0 · 力：2 · 變形：3 · 延性係數：5 · 能量：7 | `"TYPE_RES"` | Integer | `0` | Optional |
| 3 | 分量 | `"COMP"` | Integer | `0` | Optional |
| 4 | 一般連接編號 | `"GENERAL_LINK"` | Integer | — | **Required** |

> ⚠️ 2026-08-26 確認（article id `35992460196121`）：官方 Request 範例的第 3 條記錄使用 `"TYPE_RES": 4`，但該值不在官方 Specifications 表的 `TYPE_RES` enum（`0`/`2`/`3`/`5`/`7`）中（似乎是官方原文本身的遺漏/矛盾）。本倉庫按範例的實際值（`4`）原樣保留。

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

### Python 範例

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

## 9. `/db/HHND` — Heat of Hydration Result Graph（水化熱結果圖表）<a id="db-hhnd"></a>

> **功能：** 定義要提取為水化熱分析結果圖表的物件（節點或單元）和應力分量。**原文：** [Heat of Hydaration Result Graph ↗](https://support.midasuser.com/hc/en-us/articles/35992577650841)
>
> ⚠️ 2026-11-26 確認（article id `35992577650841`，en-us、ko 正文相同）：官方文章標題和範例名稱為 "Heat of **Hydaration** Result Graph"（Hydration 的拼寫錯誤），本文檔已規範化書寫。其他原文不一致之處如下，值均保持原文。
>
> - 範例第 1 條記錄的 `"COMP": 100` 是表中 `COMP` enum（`0`~`6`）里沒有的值。
> - `NODE_KEY` 和 `ELEM_KEY` 均為 Required，而 `TYPE = 0`（節點）的範例發送了 `"ELEM_KEY": 0`。
> - JSON Schema 中 `COMP` 的說明仍保留為 `"TODO:Comp"`。

### Input URI

```
{base url}/db/HHND
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 名稱 | `"NAME"` | String | - | **Required** |
| 2 | 類型 · 選擇節點：0 · 選擇單元：1 | `"TYPE"` | Integer | `0` | Optional |
| 3 | 節點編號 | `"NODE_KEY"` | Integer | - | **Required** |
| 4 | 單元編號 | `"ELEM_KEY"` | Integer | - | **Required** |
| 5 | 應力分量 · Sig-xx: 0 · Sig-yy: 1 · Sig-zz: 2 · Max(P1,P2,P3): 3 · Sig-P1: 4 · Sig-P2: 5 · Sig-P3: 6 | `"COMP"` | Integer | `0` | Optional |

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

> GET 回應的頂層鍵按官方 JSON Schema 為 `"HHND"`。

### Python 範例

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

以下是在斜拉橋施工階段分析後設置橋梁專用結果（預拱度、主梁圖、未知載重係數）的流程。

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
