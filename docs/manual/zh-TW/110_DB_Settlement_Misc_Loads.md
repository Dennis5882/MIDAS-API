# 110. DB – Settlement / Miscellaneous Loads（沉陷 / 其他載重）

> **非官方參考譯文**，原文為 [110_DB_Settlement_Misc_Loads.md](../110_DB_Settlement_Misc_Loads.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

沉陷載重（Settlement Loads）及其他載重（Miscellaneous Loads）相關的資料庫 API。

> **Base URL**
> - Civil NX : `https://moa-engineers.midasit.com:443/civil`
> - Gen NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **認證請求頭** : 所有請求都必須包含 `MAPI-Key: <your_api_key>` 請求頭。

---

## 目錄<a id="contents"></a>

### Settlement Loads（2 個）

| No. | Endpoint | 說明 |
|-----|----------|------|
| 1 | [/db/SMPT](#db-smpt) | Settlement Group（沉陷組） |
| 2 | [/db/SMLC](#db-smlc) | Settlement Load Cases（沉陷載重狀況） |

### Miscellaneous Loads（7 個）

| No. | Endpoint | 說明 |
|-----|----------|------|
| 3 | [/db/PLCB](#db-plcb) | Pre-composite Section（組合前斷面） |
| 4 | [/db/LDSQ](#db-ldsq) | Load Sequence for Nonlinear（非線性載重順序） |
| 5 | [/db/WVLD](#db-wvld) | Wave Loads（波浪載重） |
| 6 | [/db/IELC](#db-ielc) | Ignore Elements for Load Cases（載重狀況忽略單元） |
| 7 | [/db/IFGS](#db-ifgs) | Large Displacement – Initial Forces for Geometric Stiffness（大位移 – 幾何勁度初始力） |
| 8 | [/db/EFCT](#db-efct) | Small Displacement – Initial Force Control Data（小位移 – 初始力控制資料） |
| 9 | [/db/INMF](#db-inmf) | Small Displacement – Initial Element Force（小位移 – 初始單元內力） |

### Grid Model Analysis Loads（1 個）

| No. | Endpoint | 說明 |
| --- | --- | --- |
| 10 | [/db/GALD](#db-gald) | Grid Analysis Load（格柵分析載重）ᴶ⁾（僅限 Civil NX JP 版本） |

---

## 1. /db/SMPT — Settlement Group（沉陷組）<a id="db-smpt"></a>

定義支承沉陷組。保存施加沉陷位移的節點列表和沉陷量。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/SMPT` | 創建沉陷組 |
| GET | `{base_url}/db/SMPT` | 查詢全部沉陷組 |
| GET | `{base_url}/db/SMPT/{id}` | 查詢指定沉陷組 |
| PUT | `{base_url}/db/SMPT/{id}` | 修改沉陷組 |
| DELETE | `{base_url}/db/SMPT/{id}` | 刪除沉陷組 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 沉陷組名稱 | `"NAME"` | String | - | Required |
| 2 | 沉陷位移 | `"SETTLE"` | Number | - | Required |
| 3 | 節點列表 | `"ITEMS"` | Array [Integer] | - | Required |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "NAME": "SG1",
      "SETTLE": 25,
      "ITEMS": [100, 101]
    },
    "2": {
      "NAME": "SG2",
      "SETTLE": 15,
      "ITEMS": [102, 103]
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# 침하 그룹 생성
def create_settlement_groups():
    payload = {
        "Assign": {
            "1": {
                "NAME": "SG1",   # 침하 그룹 이름
                "SETTLE": 25,    # 침하량 (mm)
                "ITEMS": [100, 101]  # 적용 노드 목록
            },
            "2": {
                "NAME": "SG2",
                "SETTLE": 15,
                "ITEMS": [102, 103]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/SMPT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Settlement Groups created:", resp.json())

# 전체 침하 그룹 조회
def get_all_settlement_groups():
    resp = requests.get(f"{BASE_URL}/db/SMPT", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()

create_settlement_groups()
```

---

## 2. /db/SMLC — Settlement Load Cases（沉陷載重狀況）<a id="db-smlc"></a>

定義沉陷載重狀況（Settlement Load Cases）。引用沉陷組，設置最小值/最大值組數和比例係數。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/SMLC` | 創建沉陷載重狀況 |
| GET | `{base_url}/db/SMLC` | 全部查詢 |
| GET | `{base_url}/db/SMLC/{id}` | 查詢指定工況 |
| PUT | `{base_url}/db/SMLC/{id}` | 修改 |
| DELETE | `{base_url}/db/SMLC/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 沉陷載重狀況編號 | `"KEY"` | Integer | - | **Required** |
| 2 | 沉陷載重狀況名稱 | `"NAME"` | String | - | Required |
| 3 | 說明 | `"DESC"` | String | - | Required |
| 4 | 沉陷比例係數 | `"FACTOR"` | Number | - | Required |
| 5 | 沉陷 - 最小組數 | `"MIN"` | Integer | - | **Required** |
| 6 | 沉陷 - 最大組數 | `"MAX"` | Integer | - | **Required** |
| 7 | 所選沉陷組名稱 | `"ST_GROUPS"` | Array [String] | - | **Required** |

> **參考**：`MIN` / `MAX` 表示載重狀況中所含沉陷組的最小/最大數量。

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "NAME": "SMLC1",
      "DESC": "",
      "FACTOR": 1.2,
      "MIN": 1,
      "MAX": 1,
      "ST_GROUPS": ["SG1", "SG2"]
    },
    "2": {
      "NAME": "SMLC2",
      "DESC": "",
      "FACTOR": 1.0,
      "MIN": 1,
      "MAX": 1,
      "ST_GROUPS": ["SG1", "SG2"]
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# 침하 하중 케이스 생성
def create_settlement_load_cases():
    payload = {
        "Assign": {
            "1": {
                "NAME": "SMLC1",
                "DESC": "Settlement Load Case 1",
                "FACTOR": 1.2,      # 스케일 팩터
                "MIN": 1,           # 최소 그룹 수
                "MAX": 1,           # 최대 그룹 수
                "ST_GROUPS": ["SG1", "SG2"]  # 참조 침하 그룹 목록
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/SMLC", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Settlement Load Cases created:", resp.json())

create_settlement_load_cases()
```

---

## 3. /db/PLCB — Pre-composite Section（組合前斷面）<a id="db-plcb"></a>

指定在組合前（Pre-composite）階段作用的靜力載重狀況列表。用于組合結構分析時，設置在澆築樓板前僅由主梁承擔的載重狀況。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/PLCB` | 設置 Pre-composite 載重狀況 |
| GET | `{base_url}/db/PLCB` | 全部查詢 |
| GET | `{base_url}/db/PLCB/{id}` | 查詢指定項 |
| PUT | `{base_url}/db/PLCB/{id}` | 修改 |
| DELETE | `{base_url}/db/PLCB/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 靜力載重狀況名稱 | `"LCNAME_ITEM"` | Array [String] | - | **Required** |

> **參考**：Assign Key `"1"` 是唯一的記錄，整個系統只有一個 Pre-composite 列表。

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "LCNAME_ITEM": ["DL(BC)1", "DL(BC)3"]
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# Pre-composite 하중 케이스 설정
def set_precomposite_load_cases():
    payload = {
        "Assign": {
            "1": {
                # 합성 이전 단계 정적 하중 케이스 목록
                "LCNAME_ITEM": ["DL(BC)1", "DL(BC)3"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/PLCB", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Pre-composite Load Cases set:", resp.json())

# 수정 (PUT)
def update_precomposite_load_cases():
    payload = {
        "LCNAME_ITEM": ["DL(BC)1", "DL(BC)2", "DL(BC)3"]
    }
    resp = requests.put(f"{BASE_URL}/db/PLCB/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Updated:", resp.json())

set_precomposite_load_cases()
```

---

## 4. /db/LDSQ — Load Sequence for Nonlinear（非線性載重順序）<a id="db-ldsq"></a>

定義非線性分析中使用的載重順序（Load Sequence）。控制非線性分析中載重的施加順序。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/LDSQ` | 創建非線性載重順序 |
| GET | `{base_url}/db/LDSQ` | 全部查詢 |
| GET | `{base_url}/db/LDSQ/{id}` | 查詢指定項 |
| PUT | `{base_url}/db/LDSQ/{id}` | 修改 |
| DELETE | `{base_url}/db/LDSQ/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME_ITEM"` | Array [String] | - | **Required** |

> **參考**：Assign Key 為載重順序集編號。`LCNAME_ITEM` 陣列的順序即為非線性分析中載重的施加順序。

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "LCNAME_ITEM": ["DL(BC)4", "DL(AC)"]
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# 비선형 하중 순서 생성
def create_load_sequence():
    payload = {
        "Assign": {
            "1": {
                # 비선형 해석 하중 적용 순서 (배열 순서대로 적용)
                "LCNAME_ITEM": ["DL(BC)4", "DL(AC)"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/LDSQ", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Load Sequence created:", resp.json())

create_load_sequence()
```

---

## 5. /db/WVLD — Wave Loads（波浪載重）<a id="db-wvld"></a>

定義作用于海洋結構物的波浪載重（Wave Loads）。基于 Morison 方程，包含阻力·慣性力係數、波浪特性、海流剖面、海生物附著等。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/WVLD` | 創建波浪載重 |
| GET | `{base_url}/db/WVLD` | 全部查詢 |
| GET | `{base_url}/db/WVLD/{id}` | 查詢指定波浪載重 |
| PUT | `{base_url}/db/WVLD/{id}` | 修改 |
| DELETE | `{base_url}/db/WVLD/{id}` | 刪除 |

### 參數 — 基本設置

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 波浪載重名稱 | `"NAME"` | String | - | Required |
| 2 | 說明 | `"DESC"` | String | Blank | Optional |
| 3 | 使用靜力載重生成 | `"bSTLD"` | Boolean | - | - |
| 4 | 使用時程載重生成 | `"bTHIS"` | Boolean | - | - |
| 5 | 時程載重狀況名稱 | `"NAME_THIS"` | String | - | - |
| 6 | 豎向座標 · 整體 Y: "GLOBAL_Y" · 整體 Z: "GLOBAL_Z" | `"VERT_COORD"` | String | - | - |
| 7 | 水容重 | `"DENSITY"` | Number | - | - |
| 8 | 水深 | `"DEPTH"` | Number | - | - |
| 9 | 使用自重 | `"bSELFW"` | Boolean | - | - |
| 10 | 使用浮力載重 | `"bBUOYANT"` | Boolean | - | - |

> ⚠️ **2026-08-25 確認：** 原文 Specifications 表僅以項目符號給出 `VERT_COORD` 的 `"GLOBAL_Y"`/`"GLOBAL_Z"` 2 個選項（JSON Schema·範例中也沒有 enum 列表），`"GLOBAL_X"` 在原文任何位置都沒有依據。自 2026-12-12 起，表中的說明按原文只寫這兩個值（文章 id `35988728179097`）。

### 參數 — COEF 物件（阻力·慣性力係數）

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 類型（`"CONST"`（Constant）/ ⚠️未確認（Linear Interpolation，字面值原文未公開）） | `"TYPE"` | String | - |
| 2 | 係數 – 細長單元陣列（Slender Element Array） | `"COEF_S"` | Array [Object] | - |
| 3 | 係數 – 剛性單元陣列（Rigid Element Array） | `"COEF_R"` | Array [Object] | - |
| 4 | 用結構群組覆蓋係數 | `"bOVER"` | Boolean | - |
| 5 | 覆蓋細長單元陣列 | `"OVER_S"` | Array [Object] | - |
| 6 | 覆蓋剛性單元陣列 | `"OVER_R"` | Array [Object] | - |

> ⚠️ **2026-08-25 確認：** 原文 Specifications 表僅用“Constant”/“Linear Interpolation”描述 `TYPE` 的兩個選項，表和 JSON Schema 中都沒有字面字符串。範例中可確認的值僅有 `"CONST"` 一個，因此刪除了此前文檔中的 `"GROUP"` 寫法（推測是與按結構群組覆蓋的功能 `bOVER` 混淆），更正為未確認（文章 id `35988728179097`）。

**COEF_S / COEF_R / OVER_S / OVER_R 項結構：**

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"GRUP"` | String | 結構群組名稱 |
| `"DIA"` | Number | 直徑 |
| `"DRAG_COEF_X"` | Number | 阻力係數 X |
| `"DRAG_COEF_Y"` | Number | 阻力係數 Y |
| `"DRAG_COEF_Z"` | Number | 阻力係數 Z |
| `"INER_COEF_X"` | Number | 慣性力係數 X |
| `"INER_COEF_Y"` | Number | 慣性力係數 Y |
| `"INER_COEF_Z"` | Number | 慣性力係數 Z |

### 參數 — CHAR 物件（波浪特性）

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 理論類型（`"AIRY"` / `"STOKES"` / `"STREAM"`） | `"THEORY"` | String | - |
| 2 | 函數階數（Stokes/Stream 理論中使用） | `"FUNC"` | Integer | - |
| 3 | 波浪方向（度） | `"DIR"` | Number | - |
| 4 | 波高 | `"HEIGHT"` | Number | - |
| 5 | 選擇波長 / 波周期（`"LENGTH"` / `"PERIOD"`） | `"CHAR_TYPE"` | String | - |
| 6 | 波長 | `"LENGTH"` | Number | - |
| 7 | 波周期 | `"PERIOD"` | Number | - |
| 8 | 運動學係數 | `"K_FACTOR"` | Number | - |
| 9 | 海流表面流速 | `"SURFACE_V"` | Number | - |
| 10 | 海流底部流速 | `"BOTTOM_Y"` | Number | - |

### 參數 — PROF 物件（海流剖面）

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 海流方向（度） | `"CUR_DIR"` | Number | - |
| 2 | 海流阻塞係數 | `"CUR_FACTOR"` | Number | - |
| 3 | 網格資料（標高 × 流速點） | `"GRID_DATA"` | Array [Object] | - |

**GRID_DATA 項結構：**

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"D"` | Number | 標高 |
| `"V"` | Number | 速度 |

### 參數 — 其他設置

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|------------|----------|
| 1 | 洪水條件（結構群組名稱） | `"FLOOD_GRUP"` | Array [String] | - |
| 2 | 海生物附著資料（Marine Growth Data） | `"GROWTH"` | Array [Object] | - |
| 3 | 網格 X 尺寸 | `"GRID_X"` | Integer | - |
| 4 | 網格 Y 尺寸 | `"GRID_Z"` | Integer | - |
| 5 | 使用者自訂網格資料（2D 陣列） | `"USERGRID"` | Array [Array [Object]] | - |
| 6 | 軌跡網格資料（2D 陣列） | `"TRAJ"` | Array [Array [Object]] | Optional |
| 7 | 波峰臨界位置（字面值原文未公開，範例中確認的值為 `"MXM"`） | `"CREST"` | String | - |
| 8 | 波峰位置單位（字面值原文未公開，範例中確認的值為 `"PHASE"`） | `"UNIT"` | String | - |
| 9 | 初始位置 | `"INITAL_POS"` | Number | - |
| 10 | 增加步長 | `"STEP"` | Number | - |
| 11 | 位置數 | `"POS"` | Integer | - |

> ⚠️ **2026-08-25 確認：** Key `"GRID_Z"` 的說明在原文 Specifications 表和 JSON Schema 中都一致寫作“Grid Y Size”（並非筆誤，而是原文本身就這樣命名），故予以更正。`"CREST"`/ `"UNIT"` 在原文表中沒有選項項目符號，因此確認此前文檔中的 `"MAX"`/`"MANUAL"`/`"m"` 寫法是無依據的推測 — 已改為官方 Request Example 中實際確認的值（`"MXM"`/`"PHASE"`），下方範例·Python 代碼也一併更正（文章 id `35988728179097`）。

**GROWTH 項結構：**

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"Z"` | Number | 標高 |
| `"T"` | Number | 厚度 |

**USERGRID / TRAJ 項結構（各網格點）：**

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"X"` | Number | X 座標 |
| `"Z"` | Number | Z 座標 |
| `"ELEV"` | Number | 標高 |
| `"VX"` | Number | 速度 X |
| `"VCX"` | Number | 海流速度 X |
| `"VT"` | Number | 總速度 |
| `"VZ"` | Number | 速度 Z |
| `"AX"` | Number | 加速度 X |
| `"AZ"` | Number | 加速度 Z |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "NAME": "WV_100Y",
      "DESC": "100-year return period wave",
      "bSTLD": true,
      "bTHIS": false,
      "NAME_THIS": "",
      "VERT_COORD": "GLOBAL_Z",
      "DENSITY": 10.05,
      "DEPTH": 30.0,
      "COEF": {
        "TYPE": "CONST",
        "COEF_S": [
          {
            "GRUP": "",
            "DIA": 0.5,
            "DRAG_COEF_X": 0.0,
            "DRAG_COEF_Y": 0.65,
            "DRAG_COEF_Z": 0.65,
            "INER_COEF_X": 0.0,
            "INER_COEF_Y": 2.0,
            "INER_COEF_Z": 2.0
          }
        ],
        "COEF_R": [],
        "bOVER": false,
        "OVER_S": [],
        "OVER_R": []
      },
      "CHAR": {
        "THEORY": "STOKES",
        "FUNC": 5,
        "DIR": 0.0,
        "HEIGHT": 12.5,
        "CHAR_TYPE": "PERIOD",
        "LENGTH": 0.0,
        "PERIOD": 14.0,
        "K_FACTOR": 1.0,
        "SURFACE_V": 0.5,
        "BOTTOM_Y": 0.1
      },
      "PROF": {
        "CUR_DIR": 0.0,
        "CUR_FACTOR": 0.9,
        "GRID_DATA": [
          {"D": 0.0,   "V": 0.5},
          {"D": -15.0, "V": 0.3},
          {"D": -30.0, "V": 0.1}
        ]
      },
      "FLOOD_GRUP": [],
      "GROWTH": [
        {"Z": 0.0,   "T": 0.05},
        {"Z": -10.0, "T": 0.08}
      ],
      "GRID_X": 10,
      "GRID_Z": 10,
      "bSELFW": true,
      "bBUOYANT": true,
      "CREST": "MXM",
      "UNIT": "PHASE",
      "INITAL_POS": 0.0,
      "STEP": 1.0,
      "POS": 10
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def create_wave_load():
    payload = {
        "Assign": {
            "1": {
                "NAME": "WV_100Y",
                "DESC": "100-year return period wave load",
                "bSTLD": True,          # 정적 하중 생성 사용
                "bTHIS": False,         # 시간이력 하중 생성 미사용
                "NAME_THIS": "",
                "VERT_COORD": "GLOBAL_Z",  # 수직 좌표축
                "DENSITY": 10.05,       # 물 단위중량 (kN/m³)
                "DEPTH": 30.0,          # 수심 (m)
                # 항력·관성력 계수
                "COEF": {
                    "TYPE": "CONST",    # 일정 계수 (CONST) 또는 구조그룹별 (GROUP)
                    "COEF_S": [
                        {
                            "GRUP": "",
                            "DIA": 0.5,           # 부재 직경
                            "DRAG_COEF_X": 0.0,
                            "DRAG_COEF_Y": 0.65,  # 항력 계수 Y
                            "DRAG_COEF_Z": 0.65,  # 항력 계수 Z
                            "INER_COEF_X": 0.0,
                            "INER_COEF_Y": 2.0,   # 관성력 계수 Y
                            "INER_COEF_Z": 2.0    # 관성력 계수 Z
                        }
                    ],
                    "COEF_R": [],
                    "bOVER": False,
                    "OVER_S": [],
                    "OVER_R": []
                },
                # 파랑 특성
                "CHAR": {
                    "THEORY": "STOKES",  # Airy / Stokes / Stream
                    "FUNC": 5,           # Stokes 5차
                    "DIR": 0.0,          # 파랑 진행 방향 (°)
                    "HEIGHT": 12.5,      # 파고 (m)
                    "CHAR_TYPE": "PERIOD",
                    "LENGTH": 0.0,
                    "PERIOD": 14.0,      # 파주기 (s)
                    "K_FACTOR": 1.0,     # 운동학적 계수
                    "SURFACE_V": 0.5,    # 표면 유속
                    "BOTTOM_Y": 0.1      # 저면 유속
                },
                # 조류 프로파일
                "PROF": {
                    "CUR_DIR": 0.0,
                    "CUR_FACTOR": 0.9,
                    "GRID_DATA": [
                        {"D": 0.0,   "V": 0.5},
                        {"D": -15.0, "V": 0.3},
                        {"D": -30.0, "V": 0.1}
                    ]
                },
                "FLOOD_GRUP": [],
                # 해양 성장 (Marine Growth)
                "GROWTH": [
                    {"Z": 0.0,   "T": 0.05},
                    {"Z": -10.0, "T": 0.08}
                ],
                "GRID_X": 10,
                "GRID_Z": 10,
                "bSELFW": True,      # 자중 포함
                "bBUOYANT": True,    # 부력 포함
                "CREST": "MXM",      # Crest Critical Position (원문 예제 확인값)
                "UNIT": "PHASE",     # Crest Position Unit (원문 예제 확인값)
                "INITAL_POS": 0.0,
                "STEP": 1.0,
                "POS": 10
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/WVLD", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Wave Load created:", resp.json())

create_wave_load()
```

---

## 6. /db/IELC — Ignore Elements for Load Cases（載重狀況忽略單元）<a id="db-ielc"></a>

設置在指定的載重狀況中忽略特定單元。用于在非線性分析等中控制特定單元不參與載重傳遞。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/IELC` | 創建忽略單元設置 |
| GET | `{base_url}/db/IELC` | 全部查詢 |
| GET | `{base_url}/db/IELC/{id}` | 查詢指定項 |
| PUT | `{base_url}/db/IELC/{id}` | 修改 |
| DELETE | `{base_url}/db/IELC/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 單元 | `"ELEMENT"` | Integer | - | **Required** |
| 2 | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| 3 | 忽略選項 | `"OPT_IGNORE"` | Boolean | - | Required |

> **參考**：每條記錄表示一個（單元，載重狀況）組合。若要對同一單元忽略多個載重狀況，請註冊多條記錄。

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ELEMENT": 5,
      "LCNAME": "DL",
      "OPT_IGNORE": true
    },
    "2": {
      "ELEMENT": 5,
      "LCNAME": "LL",
      "OPT_IGNORE": true
    },
    "3": {
      "ELEMENT": 18,
      "LCNAME": "DL",
      "OPT_IGNORE": false
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_ignore_elements():
    payload = {
        "Assign": {
            "1": {
                "ELEMENT": 5,          # 요소 ID
                "LCNAME": "DL",        # 하중 케이스 이름
                "OPT_IGNORE": True     # true: 이 하중케이스에서 해당 요소 무시
            },
            "2": {
                "ELEMENT": 5,
                "LCNAME": "LL",
                "OPT_IGNORE": True
            },
            "3": {
                "ELEMENT": 18,
                "LCNAME": "DL",
                "OPT_IGNORE": False    # false: 무시 해제
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/IELC", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Ignore Elements set:", resp.json())

set_ignore_elements()
```

---

## 7. /db/IFGS — Large Displacement – Initial Forces for Geometric Stiffness（大位移 – 幾何勁度初始力）<a id="db-ifgs"></a>

按單元定義大位移（Large Displacement）分析中計算幾何勁度矩陣所用的初始力（Initial Force）。Assign Key 為單元（Element）ID。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/IFGS` | 創建初始力 |
| GET | `{base_url}/db/IFGS` | 全部查詢 |
| GET | `{base_url}/db/IFGS/{element_id}` | 查詢指定單元 |
| PUT | `{base_url}/db/IFGS/{element_id}` | 修改 |
| DELETE | `{base_url}/db/IFGS/{element_id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 方向 | `"DIR"` | String | - | **Required** |
| 2 | 初始力 | `"INIT_FORCE"` | Number | - | Required |

> **參考**：Assign Key 為單元編號（Element ID）。`"DIR"` 為初始力的作用方向，`"AXIAL"` 表示軸向。

### Request Body (POST)

```json
{
  "Assign": {
    "9": {
      "DIR": "GY",
      "INIT_FORCE": 200
    },
    "16": {
      "DIR": "AXIAL",
      "INIT_FORCE": 10
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_initial_forces_geometric_stiffness():
    payload = {
        "Assign": {
            # Key = Element ID
            "9": {
                "DIR": "GY",         # 전체 좌표계 Y 방향
                "INIT_FORCE": 200    # 초기 힘 (kN)
            },
            "16": {
                "DIR": "AXIAL",      # 부재 축방향
                "INIT_FORCE": 10
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/IFGS", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Initial Forces (Geometric Stiffness) set:", resp.json())

set_initial_forces_geometric_stiffness()
```

---

## 8. /db/EFCT — Small Displacement – Initial Force Control Data（小位移 – 初始力控制資料）<a id="db-efct"></a>

定義小位移（Small Displacement）分析中的初始力控制資料。將載重狀況或載重組合設為初始力，並控制是否反映到幾何勁度中。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/EFCT` | 創建初始力控制資料 |
| GET | `{base_url}/db/EFCT` | 全部查詢 |
| GET | `{base_url}/db/EFCT/{id}` | 查詢指定項 |
| PUT | `{base_url}/db/EFCT/{id}` | 修改 |
| DELETE | `{base_url}/db/EFCT/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 使用將初始力疊加到單元內力 | `"bADDLC"` | Boolean | false | Optional |
| 2 | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| 3 | 使用初始力組合 | `"bUSECOMB"` | Boolean | false | Optional |
| 4 | 載重狀況 · 以物件形式輸入資料 | `"COMB_LIST"` | Array [Object] | - | **Required** |
| (1) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (2) | 比例係數 | `"FACTOR"` | Number | - | Required |
| 5 | 勾選後將初始軸力反映到幾何勁度中 | `"bCHECK_GEOM_STIFF"` | Boolean | false | Optional |

> **參考**：
> - `bADDLC = true`：將初始力疊加到單元內力上。
> - `bUSECOMB = true`：不使用單個載重狀況（`LCNAME`），而使用 `COMB_LIST` 中的組合作為初始力。
> - `bCHECK_GEOM_STIFF = true`：將初始軸力反映到幾何勁度矩陣中。

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "bADDLC": false,
      "LCNAME": "DL",
      "bUSECOMB": true,
      "COMB_LIST": [
        {
          "LCNAME": "DL",
          "FACTOR": 1.2
        },
        {
          "LCNAME": "LL",
          "FACTOR": 1.0
        }
      ],
      "bCHECK_GEOM_STIFF": false
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_initial_force_control():
    payload = {
        "Assign": {
            "1": {
                "bADDLC": False,        # 요소 힘에 초기 힘 추가 여부
                "LCNAME": "DL",         # 기준 하중 케이스
                "bUSECOMB": True,       # 조합 사용 여부
                "COMB_LIST": [
                    {
                        "LCNAME": "DL",
                        "FACTOR": 1.2   # 하중케이스 스케일 팩터
                    },
                    {
                        "LCNAME": "LL",
                        "FACTOR": 1.0
                    }
                ],
                # 초기 축력을 기하학적 강성에 반영
                "bCHECK_GEOM_STIFF": False
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/EFCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Initial Force Control Data set:", resp.json())

set_initial_force_control()
```

---

## 9. /db/INMF — Small Displacement – Initial Element Force（小位移 – 初始單元內力）<a id="db-inmf"></a>

在小位移分析中按單元直接指定初始單元內力（Initial Element Force）。內力陣列的大小隨單元類型而不同。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/INMF` | 創建初始單元內力 |
| GET | `{base_url}/db/INMF` | 全部查詢 |
| GET | `{base_url}/db/INMF/{id}` | 查詢指定項 |
| PUT | `{base_url}/db/INMF/{id}` | 修改 |
| DELETE | `{base_url}/db/INMF/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 單元類型 | `"ELEM_TYPE"` | String | - | Required |
| 2 | 單元 ID | `"ELEM_KEY"` | Integer | - | Required |
| 3 | 單元內力 | `"ELEMENT_FORCES"` | Array [Number] | - | Required |

**ELEM_TYPE 值：**

| 值 | 說明 |
|-------|-------------|
| `"BEAM"` | 梁（Beam）單元 |
| `"TRUSS"` | 桁架（Truss）單元 |
| `"E-LINK"` | Elastic Link 單元 |
| `"G-LINK"` | General Link 單元 |

**ELEMENT_FORCES 陣列結構（按單元類型）：**

| ELEM_TYPE | 陣列大小 | 順序 |
|-----------|-----------|------|
| `"BEAM"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |
| `"TRUSS"` | 2 | Axial-i, Axial-j |
| `"E-LINK"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |
| `"G-LINK"` | 12 | Axial-i, Vy-i, Vz-i, Torsion-i, My-i, Mz-i, Axial-j, Vy-j, Vz-j, Torsion-j, My-j, Mz-j |

> ⚠️ **類型標註依據（2026-09-06 確認）。** 原文 Specifications 表第 3 項將 `"ELEMENT_FORCES"` 寫作 `Array [Number, 12]`（長度固定為 12），但同一原文的第二個範例對 `"ELEM_TYPE": "TRUSS"` 發送的是 `"ELEMENT_FORCES": [1, 2]`（2 個），兩者相互矛盾。按照範例優先于表的原則，上表中寫作無長度限制的 `Array [Number]`，實際大小已按單元類型整理在此表中 — 請勿還原。（TRUSS 的 `Axial-i, Axial-j` 順序因原文只說明瞭 12 個分量的順序，屬于我們的推測。）

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ELEM_TYPE": "BEAM",
      "ELEM_KEY": 15,
      "ELEMENT_FORCES": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    },
    "2": {
      "ELEM_TYPE": "TRUSS",
      "ELEM_KEY": 112,
      "ELEMENT_FORCES": [1, 2]
    },
    "3": {
      "ELEM_TYPE": "E-LINK",
      "ELEM_KEY": 1,
      "ELEMENT_FORCES": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    },
    "4": {
      "ELEM_TYPE": "G-LINK",
      "ELEM_KEY": 1,
      "ELEMENT_FORCES": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    }
  }
}
```

### Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def set_initial_element_forces():
    payload = {
        "Assign": {
            # Assign Key: 레코드 순번 (요소 ID가 아님)
            "1": {
                "ELEM_TYPE": "BEAM",  # 보 요소
                "ELEM_KEY": 15,       # 요소 ID
                # [Axial-i, Vy-i, Vz-i, T-i, My-i, Mz-i,
                #  Axial-j, Vy-j, Vz-j, T-j, My-j, Mz-j]
                "ELEMENT_FORCES": [100, 0, 50, 0, 200, 0, -100, 0, -50, 0, -200, 0]
            },
            "2": {
                "ELEM_TYPE": "TRUSS",  # 트러스 요소
                "ELEM_KEY": 112,
                # [Axial-i, Axial-j]
                "ELEMENT_FORCES": [150, -150]
            },
            "3": {
                "ELEM_TYPE": "E-LINK",  # Elastic Link
                "ELEM_KEY": 1,
                "ELEMENT_FORCES": [10, 0, 0, 0, 0, 0, -10, 0, 0, 0, 0, 0]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/INMF", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Initial Element Forces set:", resp.json())

# 특정 요소 초기 힘 조회
def get_initial_element_force(record_id: int):
    resp = requests.get(f"{BASE_URL}/db/INMF/{record_id}", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()

set_initial_element_forces()
```

---

## 10. /db/GALD — Grid Analysis Load（格柵分析載重）<a id="db-gald"></a>

> **僅限 MIDAS Civil NX JP 版本**（官方目錄中的 `ᴶ⁾` 標記）。定義格柵分析（Grid Model）用的載重。

- **URL**：`{base url}/db/GALD`
- **Methods**: `POST`, `GET`, `PUT`, `DELETE`
- **Source**：[Grid Analysis Load ↗](https://support.midasuser.com/hc/en-us/articles/39236719728281)

> ⚠️ 2026-11-26 確認（article id `39236719728281`，僅存在 en-us·ja，沒有 ko 譯本）。官方原文存在以下不一致，因此保持原文寫法不變。
>
> - `SUBTYPE` 在表中為 Required，但 enum 說明僅在 `LCTYPE = "VLL"` 時才有，Dead Load（`DL`）·Other Live Load（`OLL`）範例中沒有該鍵。
> - Crowd Live Load（`CLL`）範例中的 `"SUBTYPE": "JAPANHW"` 不在表的 enum 中。
> - `LOAD` 的說明在 4 種載重類型中均寫作“Define Dead Load”。

### Specifications

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 載重狀況名稱 | `"LCNAME"` | String | - | **Required** |
| 2 | 載重狀況類型 · 恆載 : "DL" · 車輛活載 : "VLL" · 人群活載 : "CLL" · 其他活載 : "OLL" | `"LCTYPE"` | String | - | **Required** |
| 3 | 載重子類型 <strong>· </strong>載重狀況類型 = "VLL" 時 / L 載重 A 型（載重範圍 6m）: "L-LOAD-A" / L 載重 B 型（載重範圍 10m）: "L-LOAD-B" / T 載重 A 型 : "T-LOAD-A" / T 載重 B 型 : "T-LOAD-B" | `"SUBTYPE"` | String | - | **Required**（參見上方 ⚠️） |
| 4 | 定義恆載 · 以物件形式輸入資料 | `"LOAD"` | Array[Object] | - | **Required** |

#### `LOAD` 項 — Dead Load（`LCTYPE = "DL"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 恆載類型 · 點 : "POINT" · 線 : "LINE" · 面 : "AREA" | `"LTYPE"` | String | - | **Required** |
| (2) | └ 中心線 | `"CLINE"` | String | - | **Required** |
| (3) | └ 主線類型 - 起點 · 主梁 : "G" · 載重線 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (4) | └ 主線類型 - 終點 · 主梁 : "G" · 載重線 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (5) | └ 主線 - 起點 | `"SMLINE"` | String | - | **Required** |
| (6) | └ 主線 - 終點 | `"EMLINE"` | String | - | **Required** |
| (7) | └ 橫梁 - 起點 | `"SCROSS"` | String | - | **Required** |
| (8) | └ 橫線 - 終點 | `"ECROSS"` | String | - | **Required** |
| (9) | └ 載重值 - 起點 | `"SLOAD"` | Number | - | **Required** |
| (10) | └ 載重值 - 終點 | `"ELOAD"` | Number | - | **Required** |

#### `LOAD` 項 — Vehicle Live Load（`LCTYPE = "VLL"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 中心線 | `"CLINE"` | String | - | **Required** |
| (2) | └ 主線類型 - 起點 · 主梁 : "G" · 載重線 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ 主線類型 - 終點 · 主梁 : "G" · 載重線 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ 主線 - 起點 | `"SMLINE"` | String | - | **Required** |
| (5) | └ 主線 - 終點 | `"EMLINE"` | String | - | **Required** |
| (6) | └ 橫梁 - 起點 | `"SCROSS"` | String | - | **Required** |
| (7) | └ 橫線 - 終點 | `"ECROSS"` | String | - | **Required** |
| (8) | └ 中央分隔帶 - 起點 · 無 : "None" · 載重線 : 載重線名稱 | `"SMEDIAN"` | String | - | **Required** |
| (9) | └ 中央分隔帶 - 終點 · 無 : "None" · 載重線 : 載重線名稱 | `"EMEDIAN"` | String | - | **Required** |
| (10) | └ 主載重寬度 · 載重子類型為 L 載重 A 型（載重範圍 6m）或 L 載重 B 型（載重範圍 10m）時 | `"MLRANGE"` | Number | 0 | Optional |

#### `LOAD` 項 — Crowd Live Load（`LCTYPE = "CLL"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 中心線 | `"CLINE"` | String | - | **Required** |
| (2) | └ 主線類型 - 起點 · 主梁 : "G" · 載重線 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ 主線類型 - 終點 · 主梁 : "G" · 載重線 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ 主線 - 起點 | `"SMLINE"` | String | - | **Required** |
| (5) | └ 主線 - 終點 | `"EMLINE"` | String | - | **Required** |
| (6) | └ 橫梁 - 起點 | `"SCROSS"` | String | - | **Required** |
| (7) | └ 橫線 - 終點 | `"ECROSS"` | String | - | **Required** |

#### `LOAD` 項 — Other Live Load（`LCTYPE = "OLL"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | └ 中心線 | `"CLINE"` | String | - | **Required** |
| (2) | └ 主線類型 - 起點 · 主梁 : "G" · 載重線 : "L" | `"SMLTYPE"` | String | - | **Required** |
| (3) | └ 主線類型 - 終點 · 主梁 : "G" · 載重線 : "L" | `"EMLTYPE"` | String | - | **Required** |
| (4) | └ 主線 - 起點 | `"SMLINE"` | String | - | **Required** |
| (5) | └ 主線 - 終點 | `"EMLINE"` | String | - | **Required** |
| (6) | └ 橫梁 - 起點 | `"SCROSS"` | String | - | **Required** |
| (7) | └ 橫線 - 終點 | `"ECROSS"` | String | - | **Required** |
| (8) | └ 載重值 | `"LLOAD"` | Number | - | **Required** |

### Request / Response JSON

**Dead Load Type**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "DL",
      "LCTYPE": "DL",
      "LOAD": [
        {
          "LTYPE": "POINT",
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G1",
          "EMLINE": "G1",
          "SCROSS": "C1",
          "ECROSS": "C1",
          "SLOAD": 12,
          "ELOAD": 0
        },
        {
          "LTYPE": "LINE",
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G1",
          "EMLINE": "G2",
          "SCROSS": "C1",
          "ECROSS": "C1",
          "SLOAD": 13,
          "ELOAD": 11
        },
        {
          "LTYPE": "AREA",
          "CLINE": "L1",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L3",
          "SCROSS": "C14",
          "ECROSS": "C18",
          "SLOAD": 21,
          "ELOAD": 24
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_L-Load Type-A (Load Range 6m)**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL01",
      "LCTYPE": "VLL",
      "SUBTYPE": "L-LOAD-A",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "L",
          "SMLINE": "G1",
          "EMLINE": "L2",
          "SCROSS": "C2",
          "ECROSS": "C3",
          "SMEDIAN": "L1",
          "EMEDIAN": "L1",
          "MLRANGE": 5.5
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "G",
          "EMLTYPE": "L",
          "SMLINE": "G2",
          "EMLINE": "L2",
          "SCROSS": "C3",
          "ECROSS": "C4",
          "SMEDIAN": "L2",
          "EMEDIAN": "L2",
          "MLRANGE": 5.5
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_L-Load Type-B (Load Range 10m)**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL02",
      "LCTYPE": "VLL",
      "SUBTYPE": "L-LOAD-B",
      "LOAD": [
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C10",
          "ECROSS": "C12",
          "SMEDIAN": "L1",
          "EMEDIAN": "L3",
          "MLRANGE": 5.5
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C12",
          "ECROSS": "C13",
          "SMEDIAN": "L1",
          "EMEDIAN": "L3",
          "MLRANGE": 5.5
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_T-Load Type-A**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL03",
      "LCTYPE": "VLL",
      "SUBTYPE": "T-LOAD-A",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G1",
          "EMLINE": "G2",
          "SCROSS": "C13",
          "ECROSS": "C11",
          "SMEDIAN": "L1",
          "EMEDIAN": "L2"
        }
      ]
    }
  }
}
```

**Vehicle Live Load Type_T-Load Type-B**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "VL04",
      "LCTYPE": "VLL",
      "SUBTYPE": "T-LOAD-B",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G2",
          "EMLINE": "G3",
          "SCROSS": "C10",
          "ECROSS": "C11",
          "SMEDIAN": "L1",
          "EMEDIAN": "L1"
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G3",
          "EMLINE": "G4",
          "SCROSS": "C11",
          "ECROSS": "C12",
          "SMEDIAN": "L2",
          "EMEDIAN": "L2"
        }
      ]
    }
  }
}
```

**Crowd Live Load Type**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "CL",
      "LCTYPE": "CLL",
      "SUBTYPE": "JAPANHW",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "L",
          "EMLTYPE": "G",
          "SMLINE": "L2",
          "EMLINE": "G2",
          "SCROSS": "C15",
          "ECROSS": "C10"
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C10",
          "ECROSS": "C12"
        }
      ]
    }
  }
}
```

**Other Live Load Type**

```json
{
  "Assign": {
    "1": {
      "LCNAME": "OL",
      "LCTYPE": "OLL",
      "LOAD": [
        {
          "CLINE": "L1",
          "SMLTYPE": "G",
          "EMLTYPE": "G",
          "SMLINE": "G2",
          "EMLINE": "G3",
          "SCROSS": "C7",
          "ECROSS": "C9",
          "LLOAD": 12
        },
        {
          "CLINE": "L2",
          "SMLTYPE": "L",
          "EMLTYPE": "L",
          "SMLINE": "L1",
          "EMLINE": "L2",
          "SCROSS": "C11",
          "ECROSS": "C12",
          "LLOAD": 23
        }
      ]
    }
  }
}
```

### Python 範例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<your_api_key>", "Content-Type": "application/json"}

payload = {
    "Assign": {
        "1": {
            "LCNAME": "OL",
            "LCTYPE": "OLL",
            "LOAD": [
                {
                    "CLINE": "L1", "SMLTYPE": "G", "EMLTYPE": "G",
                    "SMLINE": "G2", "EMLINE": "G3",
                    "SCROSS": "C7", "ECROSS": "C9", "LLOAD": 12
                }
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/db/GALD", headers=HEADERS, json=payload)
print(res.status_code, res.json())
```

---

## End-to-End 工作流範例<a id="workflow-example"></a>

沉陷分析及其他載重設置的整體流程：**SMPT → SMLC → PLCB → LDSQ → WVLD → IELC → EFCT → INMF**

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

def post(endpoint, payload):
    resp = requests.post(f"{BASE_URL}{endpoint}", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print(f"[OK] POST {endpoint}")
    return resp.json()

# Step 1: 침하 그룹 정의
post("/db/SMPT", {"Assign": {
    "1": {"NAME": "SG1", "SETTLE": 25, "ITEMS": [100, 101]},
    "2": {"NAME": "SG2", "SETTLE": 15, "ITEMS": [102, 103]}
}})

# Step 2: 침하 하중 케이스 정의
post("/db/SMLC", {"Assign": {
    "1": {
        "NAME": "SLC1",
        "DESC": "",
        "FACTOR": 1.0,
        "MIN": 1,
        "MAX": 2,
        "ST_GROUPS": ["SG1", "SG2"]
    }
}})

# Step 3: Pre-composite 하중 케이스 설정
post("/db/PLCB", {"Assign": {
    "1": {"LCNAME_ITEM": ["DL(BC)1", "DL(BC)2"]}
}})

# Step 4: 비선형 하중 순서 설정
post("/db/LDSQ", {"Assign": {
    "1": {"LCNAME_ITEM": ["DL", "LL", "SLC1"]}
}})

# Step 5: 파랑 하중 정의
post("/db/WVLD", {"Assign": {
    "1": {
        "NAME": "WV_OPE",
        "DESC": "Operating wave",
        "bSTLD": True,
        "bTHIS": False,
        "NAME_THIS": "",
        "VERT_COORD": "GLOBAL_Z",
        "DENSITY": 10.05,
        "DEPTH": 30.0,
        "COEF": {
            "TYPE": "CONST",
            "COEF_S": [{"GRUP": "", "DIA": 0.5,
                        "DRAG_COEF_X": 0.0, "DRAG_COEF_Y": 0.65, "DRAG_COEF_Z": 0.65,
                        "INER_COEF_X": 0.0, "INER_COEF_Y": 2.0, "INER_COEF_Z": 2.0}],
            "COEF_R": [], "bOVER": False, "OVER_S": [], "OVER_R": []
        },
        "CHAR": {
            "THEORY": "AIRY", "FUNC": 1,
            "DIR": 0.0, "HEIGHT": 5.0,
            "CHAR_TYPE": "PERIOD", "LENGTH": 0.0, "PERIOD": 8.0,
            "K_FACTOR": 1.0, "SURFACE_V": 0.3, "BOTTOM_Y": 0.05
        },
        "PROF": {"CUR_DIR": 0.0, "CUR_FACTOR": 1.0, "GRID_DATA": []},
        "FLOOD_GRUP": [], "GROWTH": [],
        "GRID_X": 5, "GRID_Z": 5,
        "bSELFW": True, "bBUOYANT": True,
        "CREST": "MXM", "UNIT": "PHASE",
        "INITAL_POS": 0.0, "STEP": 1.0, "POS": 5
    }
}})

# Step 6: 특정 요소 하중케이스 무시 설정
post("/db/IELC", {"Assign": {
    "1": {"ELEMENT": 5, "LCNAME": "WV_OPE", "OPT_IGNORE": True}
}})

# Step 7: 소변위 초기 힘 제어 설정
post("/db/EFCT", {"Assign": {
    "1": {
        "bADDLC": False,
        "LCNAME": "DL",
        "bUSECOMB": False,
        "COMB_LIST": [],
        "bCHECK_GEOM_STIFF": True
    }
}})

# Step 8: 초기 요소 힘 지정
post("/db/INMF", {"Assign": {
    "1": {
        "ELEM_TYPE": "BEAM",
        "ELEM_KEY": 15,
        "ELEMENT_FORCES": [100, 0, 50, 0, 200, 0, -100, 0, -50, 0, -200, 0]
    }
}})

print("\nAll Settlement & Miscellaneous Load settings applied successfully.")
```

---

*下一部分：[111_DB_Analysis_Control.md](111_DB_Analysis_Control.md)*
