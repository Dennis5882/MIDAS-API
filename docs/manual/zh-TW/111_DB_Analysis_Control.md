# 111. DB – Analysis Control（分析控制）

> **非官方參考譯文**，原文為 [111_DB_Analysis_Control.md](../111_DB_Analysis_Control.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

分析控制（Analysis Control）相關的資料庫 API。定義主控制、P-Delta、挫屈、特徵值、水化熱、移動載重、沉陷、非線性、施工階段、邊界變更等分析選項。

> **Base URL**
> - Civil NX : `https://moa-engineers.midasit.com:443/civil`
> - Gen NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **認證請求頭** : 所有請求都必須包含 `MAPI-Key: <your_api_key>` 請求頭。
>
> **Hyper-S (`-M1`) 端點**：用于基于 MIDAS Engineering Core（MEC）的新一代求解器的控制資料。使用嵌套物件結構和基于 `enum` 的字符串值，部分端點僅支持 `GET, PUT, DELETE`（不支援 POST）。

---

## 目錄<a id="contents"></a>

| No. | Endpoint | 說明 | 備註 |
|-----|----------|------|------|
| 1 | [/db/ACTL](#db-actl) | Main Control Data（主控制資料） | |
| 2 | [/db/ACTL-M1](#db-actl-m1) | Main Control Data（主控制資料） | Hyper-S |
| 3 | [/db/PDEL](#db-pdel) | P-Delta Analysis Control（P-Delta 分析控制） | |
| 4 | [/db/BUCK](#db-buck) | Buckling Analysis Control（挫屈分析控制） | |
| 5 | [/db/EIGV](#db-eigv) | Eigenvalue Analysis Control（特徵值分析控制） | |
| 6 | [/db/EIGV-M1](#db-eigv-m1) | Eigenvalue Analysis Control（特徵值分析控制） | Hyper-S |
| 7 | [/db/HHCT](#db-hhct) | Heat of Hydration Analysis Control（水化熱分析控制） | |
| 8 | [/db/HHCT-M1](#db-hhct-m1) | Heat of Hydration Analysis Control（水化熱分析控制） | Hyper-S |
| 9 | [/db/MVCT](#db-mvct) | Moving Load Analysis Control（移動載重分析控制） | |
| 10 | [/db/MVCTch](#db-mvctch) | Moving Load Analysis Control – China（移動載重分析控制 – 中國） | |
| 11 | [/db/MVCTid](#db-mvctid) | Moving Load Analysis Control – India（移動載重分析控制 – 印度） | |
| 12 | [/db/MVCTbs](#db-mvctbs) | Moving Load Analysis Control – BS（移動載重分析控制 – BS） | |
| 13 | [/db/MVCTtr](#db-mvcttr) | Moving Load Analysis Control – Transverse（移動載重分析控制 – 橫向） | |
| 14 | [/db/SMCT](#db-smct) | Settlement Analysis Control Data（沉陷分析控制資料） | |
| 15 | [/db/NLCT](#db-nlct) | Nonlinear Analysis Control Data（非線性分析控制資料） | |
| 16 | [/db/NLCT-M1](#db-nlct-m1) | Nonlinear Analysis Control（非線性分析控制） | Hyper-S |
| 17 | [/db/STCT](#db-stct) | Construction Stage Analysis Control Data（施工階段分析控制資料） | |
| 18 | [/db/STCT-M1](#db-stct-m1) | Construction Stage Analysis Control Data（施工階段分析控制資料） | Hyper-S |
| 19 | [/db/BCCT](#db-bcct) | Boundary Change Assignment（邊界變更分配） | |
| 20 | [/db/BCGD-M1](#db-bcgd-m1) | Define Boundary Combination（定義邊界群組合） | Hyper-S |
| 21 | [/db/BCGA-M1](#db-bcga-m1) | Assign Boundary Combination（分配邊界群組合） | Hyper-S |

---

## 1. /db/ACTL — Main Control Data（主控制資料）<a id="db-actl"></a>

定義分析的基本控制資料。設置自動約束、疊代次數、收斂容差等。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/ACTL` | 創建主控制資料 |
| GET | `{base_url}/db/ACTL` | 查詢 |
| PUT | `{base_url}/db/ACTL/{id}` | 修改 |
| DELETE | `{base_url}/db/ACTL/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 桁架/平面應力/實體單元的自動轉動自由度約束 | `"ARDC"` | Boolean | false | Optional |
| 2 | 板單元的自動法向轉動約束 | `"ANRC"` | Boolean | false | Optional |
| 3 | 應力計算時考慮斷面勁度折減係數 | `"CSECF"` | Boolean | false | Optional |
| 4 | 將從節點的反力傳遞給主節點 | `"TRS"` | Boolean | false | Optional |
| 5 | 計算等效梁應力（Von-Mises 和最大剪應力） | `"BMSTRESS"` | Boolean | false | Optional |
| 6 | 計算斷面勁度時考慮鋼筋 | `"CRBAR"` | Boolean | false | Optional |
| 7 | 為計算內力/應力而變更變斷面的局部座標軸 | `"CLATS"` | Boolean | false | Optional |
| 8 | 疊代次數 / 載重狀況 | `"ITER"` | Number | - | Required |
| 9 | 收斂容差 | `"TOL"` | Number | - | Required |

> ⚠️ **僅 ja 語言版本中存在的第 10 個字段 `ACWC` — 尚未收錄（2026-09-24 確認）。** 原文文章（id `35409287717657`）的**日文譯本于 2026-09-24 更新**，新增了 `| 5 | Auto Constraint for Wall Elements Connectivity | "ACWC" | Boolean | false | Optional |` 行（ja 10 行 / en-us·ko 9 行）。在 ja 中該行插入到第 5 位，原來的第 5~9 項順延為第 6~10 項。
>
> | 語言版本 | 最後編輯 | 表格行數 | `ACWC` |
> | --- | --- | --- | --- |
> | ja | 2026-09-24 | 10 | 有（第 5 行） |
> | en-us | 2025-11-04 | 9 | 無 |
> | ko | 2025-09-17 | 9 | 無 |
>
> 本倉庫以 en-us 為准，因此**上表保持 9 行不變。**
>
> en-us·ko 表中沒有的字段究竟是遺漏，還是僅適用于 ja 的字段，僅憑官方文檔無法判斷，因此只在此註釋中記錄。

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ARDC": true,
      "ANRC": true,
      "ITER": 20,
      "TOL": 0.001,
      "CSECF": false,
      "TRS": true,
      "CRBAR": false,
      "BMSTRESS": false,
      "CLATS": false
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

def set_main_control():
    payload = {
        "Assign": {
            "1": {
                "ARDC": True,      # 트러스/평면응력/솔리드 요소 자동 회전 구속
                "ANRC": True,      # 판 요소 자동 법선 회전 구속
                "ITER": 20,        # 하중케이스당 반복 횟수
                "TOL": 0.001,      # 수렴 허용오차
                "CSECF": False,    # 응력계산 시 단면강성 스케일계수 고려
                "TRS": True,       # 종속절점 반력을 주절점으로 전달
                "CRBAR": False,    # 단면강성 계산 시 철근 고려
                "BMSTRESS": False, # 등가 보 응력 계산
                "CLATS": False     # 변단면 국부축 변경
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/ACTL", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Main Control Data set:", resp.json())

set_main_control()
```

---

## 2. /db/ACTL-M1 — Main Control Data (Hyper-S)（主控制資料 (Hyper-S)）<a id="db-actl-m1"></a>

用于 Hyper-S (MEC) 求解器的主控制資料。以嵌套物件形式包含拉/壓桁架單元（Tension/Compression Truss）的高級非線性參數（`TCELEM`）。

> **Active Methods**：`GET, PUT, DELETE`（不支援 POST）。原文中沒有說明為何沒有 POST — ⚠️ 2026-08-30 確認：此前曾以“自動創建預設記錄”為依據添加說明，但原文任何位置都沒有這樣的說明，確認為無依據的推測，故予以刪除。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| GET | `{base_url}/db/ACTL-M1` | 查詢 |
| PUT | `{base_url}/db/ACTL-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/ACTL-M1/{id}` | 刪除 |

### 參數 — 基本設置

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 自動轉動自由度約束 | `"ARCD"` | Boolean | true | Optional |
| 2 | 自動法向轉動約束 | `"ANRC"` | Boolean | true | Optional |
| 3 | 考慮斷面勁度折減係數 | `"CSECF"` | Boolean | false | Optional |
| 4 | 斷面勁度考慮鋼筋 | `"CRBAR"` | Boolean | false | Optional |
| 5 | 將反力傳遞給主節點 | `"TRS"` | Boolean | true | Optional |
| 6 | 變更變斷面的局部座標軸 | `"CLATS"` | Boolean | false | Optional |
| 7 | 計算等效梁應力 | `"BMSTRESS"` | Boolean | false | Optional |
| 8 | 實體單元經典公式 | `"CLFORM"` | Boolean | false | Optional |
| 9 | 梁斷面特性變化 · 常數: CONSTANT · 變化: CHANGE | `"BSCHG"` | String (enum) | "CHANGE" | Optional |
| 10 | 考慮索單元的初始拉力 | `"CABINIT"` | Boolean | true | Optional |
| 11 | 拉/壓桁架單元 | `"TCELEM"` | Object | - | Optional |

### 參數 — TCELEM 物件（拉/壓桁架）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 增量數 | `"NUMINC"` | Integer | 1 | Optional |
| 2 | 中間輸出請求 · 每個增量: EVERY · 最後一個增量: LAST | `"INTOUT"` | String (enum) | "LAST" | Optional |
| 3 | 位移 | `"CONVERGENCE"` | Object | - | Optional |

**CONVERGENCE 物件** — `DISPL`（位移 U）/ `LOAD`（載重 P）/ `WORK`（功 W），各自包含：

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"OPT_USE"` | Boolean | 是否使用該准則 |
| `"VALUE"` | Number | 容差（OPT_USE = true 時必填） |

### Request Body (PUT)

```json
{
  "Assign": {
    "1": {
      "ARCD": true,
      "ANRC": true,
      "CSECF": false,
      "CRBAR": false,
      "TRS": true,
      "CLATS": false,
      "BMSTRESS": false,
      "CLFORM": false,
      "BSCHG": "CHANGE",
      "CABINIT": true,
      "TCELEM": {
        "NUMINC": 10,
        "INTOUT": "LAST",
        "CONVERGENCE": {
          "DISPL": { "OPT_USE": true, "VALUE": 0.001 },
          "LOAD":  { "OPT_USE": false },
          "WORK":  { "OPT_USE": false }
        }
      }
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

def update_main_control_m1():
    payload = {
        "Assign": {
            "1": {
                "ARCD": True,
                "ANRC": True,
                "CSECF": False,
                "CRBAR": False,
                "TRS": True,
                "CLATS": False,
                "BMSTRESS": False,
                "CLFORM": False,
                "BSCHG": "CHANGE",       # 보 단면 물성 변경 방식
                "CABINIT": True,         # 케이블 초기 장력 고려
                "TCELEM": {              # 인장/압축 트러스 요소 제어
                    "NUMINC": 10,        # 증분 수
                    "INTOUT": "LAST",    # 중간 출력: 마지막만
                    "CONVERGENCE": {
                        "DISPL": {"OPT_USE": True, "VALUE": 0.001},
                        "LOAD":  {"OPT_USE": False},
                        "WORK":  {"OPT_USE": False}
                    }
                }
            }
        }
    }
    # Hyper-S 엔드포인트는 PUT으로 수정
    resp = requests.put(f"{BASE_URL}/db/ACTL-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Main Control (Hyper-S) updated:", resp.json())

update_main_control_m1()
```

---

## 3. /db/PDEL — P-Delta Analysis Control（P-Delta 分析控制）<a id="db-pdel"></a>

定義 P-Delta（2 階效應）分析控制資料。設置疊代次數、收斂容差和目標載重狀況。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/PDEL` | 創建 P-Delta 控制 |
| GET | `{base_url}/db/PDEL` | 查詢 |
| PUT | `{base_url}/db/PDEL/{id}` | 修改 |
| DELETE | `{base_url}/db/PDEL/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 疊代次數 | `"ITER"` | Number | - | Required |
| 2 | 收斂容差 | `"TOL"` | Number | 0 | Optional |
| 3 | 載重狀況 · 以物件形式輸入資料 | `"PDEL_CASES"` | Array [Object] | - | **Required** |
| (1) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (2) | 比例係數 | `"FACTOR"` | Number | - | Required |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "ITER": 5,
      "TOL": 1e-05,
      "PDEL_CASES": [
        { "LCNAME": "A", "FACTOR": 1 },
        { "LCNAME": "B", "FACTOR": 1 }
      ]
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

def set_pdelta_control():
    payload = {
        "Assign": {
            "1": {
                "ITER": 5,           # 반복 횟수
                "TOL": 1e-05,        # 수렴 허용오차
                "PDEL_CASES": [      # P-Delta 적용 하중 케이스
                    {"LCNAME": "DL", "FACTOR": 1.0},
                    {"LCNAME": "LL", "FACTOR": 1.0}
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/PDEL", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("P-Delta Control set:", resp.json())

set_pdelta_control()
```

---

## 4. /db/BUCK — Buckling Analysis Control（挫屈分析控制）<a id="db-buck"></a>

定義挫屈（Buckling）分析控制資料。設置模態數、載重係數範圍、Sturm Sequence 檢查和挫屈組合。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/BUCK` | 創建挫屈控制 |
| GET | `{base_url}/db/BUCK` | 查詢 |
| PUT | `{base_url}/db/BUCK/{id}` | 修改 |
| DELETE | `{base_url}/db/BUCK/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 模態數 | `"MODE_NUM"` | Integer | - | Required |
| 2 | 載重係數範圍類型 · 僅正值: true · 搜索: false | `"OPT_POSITIVE"` | Boolean | false | Optional |
| 3 | 搜索起點 · "OPT_POSITIVE" 為 false 時 | `"LOAD_FACTOR_FROM"` | Number | 0 | Optional |
| 4 | 搜索終點 · "OPT_POSITIVE" 為 false 時 | `"LOAD_FACTOR_TO"` | Number | 0 | Optional |
| 5 | 檢查 Sturm Sequence | `"OPT_STURM_SEQ"` | Boolean | false | Optional |
| 6 | 框架幾何勁度選項 · 僅考慮軸向 | `"OPT_CONSIDER_AXIAL_ONLY"` | Boolean | false | Optional |
| 7 | 載重狀況 · 以物件形式輸入資料 | `"ITEMS"` | Array [Object] | - | **Required** |
| (1) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (2) | 比例係數 | `"FACTOR"` | Number | 0 | Optional |
| (3) | 載重類型 · 變量: 0 · 常量: 1 | `"LOAD_TYPE"` | Integer | 0 | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "MODE_NUM": 12,
      "OPT_POSITIVE": true,
      "OPT_CONSIDER_AXIAL_ONLY": true,
      "LOAD_FACTOR_FROM": 0,
      "LOAD_FACTOR_TO": 0,
      "OPT_STURM_SEQ": true,
      "ITEMS": [
        { "LCNAME": "A", "FACTOR": 1, "LOAD_TYPE": 0 },
        { "LCNAME": "B", "FACTOR": 1, "LOAD_TYPE": 1 }
      ]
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

def set_buckling_control():
    payload = {
        "Assign": {
            "1": {
                "MODE_NUM": 12,                    # 좌굴 모드 수
                "OPT_POSITIVE": True,              # 양수 하중계수만 사용
                "OPT_CONSIDER_AXIAL_ONLY": True,   # 축력만 고려
                "LOAD_FACTOR_FROM": 0,
                "LOAD_FACTOR_TO": 0,
                "OPT_STURM_SEQ": True,             # Sturm Sequence 체크
                "ITEMS": [
                    {"LCNAME": "DL", "FACTOR": 1, "LOAD_TYPE": 1},  # Constant
                    {"LCNAME": "LL", "FACTOR": 1, "LOAD_TYPE": 0}   # Variable
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BUCK", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Buckling Control set:", resp.json())

set_buckling_control()
```

---

## 5. /db/EIGV — Eigenvalue Analysis Control（特徵值分析控制）<a id="db-eigv"></a>

定義特徵值（Eigenvalue）分析控制資料。參數隨分析類型（`TYPE`）而異：Subspace Iteration（`EIGEN`）、Lanczos（`LANCZOS`）、Ritz Vectors（`RITZ`）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/EIGV` | 創建特徵值控制 |
| GET | `{base_url}/db/EIGV` | 查詢 |
| PUT | `{base_url}/db/EIGV/{id}` | 修改 |
| DELETE | `{base_url}/db/EIGV/{id}` | 刪除 |

### 參數 — 通用

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 分析類型（Subspace Iteration: `"EIGEN"` / Lanczos: `"LANCZOS"` / Ritz Vectors: `"RITZ"`） | `"TYPE"` | String | - | Required |

### 參數 — Eigen Vectors（Subspace Iteration，`TYPE = "EIGEN"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 頻率數 | `"iFREQ"` | Integer | - | Required |
| 3 | 疊代次數 | `"iITER"` | Integer | - | Required |
| 4 | 子空間維數 | `"iDIM"` | Integer | 0 | Optional |
| 5 | 收斂容差 | `"TOL"` | Number | 0 | Optional |

### 參數 — Eigen Vectors（Lanczos，`TYPE = "LANCZOS"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 頻率數 | `"iFREQ"` | Integer | - | Required |
| 3 | 關注的頻率範圍 | `"bMINMAX"` | Boolean | false | Optional |
| 4 | [Eigen Vectors - Lanczos] 搜索起點 [cps] · "bMINMAX" 為 true 時 · "FRMIN" < "FRMAX" | `"FRMIN"` | Number | - | **Required** |
| 5 | [Eigen Vectors - Lanczos] 搜索終點 [cps] · "bMINMAX" 為 true 時 · "FRMIN" < "FRMAX" | `"FRMAX"` | Number | - | **Required** |
| 6 | Sturm Sequence 檢查 | `"bSTRUM"` | Boolean | false | Optional |

### 參數 — Ritz Vectors（`TYPE = "RITZ"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 包含 GL-link 力向量 | `"bINCNL"` | Boolean | false | Optional |
| 3 | 每個 GL-link 力的生成數 | `"iGNUM"` | Integer | - | Required |
| 4 | [Ritz Vectors] 載重狀況 · 以物件形式輸入資料 | `"vRITZ"` | Array [Object] | - | **Required** |
| (1) | [Ritz Vectors] 載重狀況類型 · 地面加速度: "GROUND" · 一般: "CASE" | `"KIND"` | String | - | **Required** |
| (2) | [Ritz Vectors] 載重狀況名稱 · 一般: 已定義的載重狀況名稱 | `"CASE"` | String | - | Required |
| (3) | [Ritz Vectors] 載重狀況名稱 · 地面加速度 X: "ACCX" · 地面加速度 Y: "ACCY" · 地面加速度 Z: "ACCZ" | `"GROUND"` | String | - | Required |
| (4) | 生成數 | `"iNOG"` | Integer | Blank | Optional |

> ⚠️ **2026-08-25 確認：** 原文 Specifications 表將第 (2) 項的 Key 僅寫作 `"CASE"` 一個，把 General/Ground Acc. 兩個分支混為一談，但 JSON Schema 將 `CASE` 和 `GROUND` 聲明為各自獨立的屬性，且原文範例和下方本地範例中的 Ground Acc. 項均使用 `"GROUND"` 鍵（表與其自身範例也相互矛盾）。按照範例·Schema 優先原則，將表拆分後予以更正（文章 id `35989224565273`）。

### Request Body — Subspace Iteration

```json
{
  "Assign": {
    "1": {
      "TYPE": "EIGEN",
      "iFREQ": 100,
      "iITER": 20,
      "iDIM": 1,
      "TOL": 1e-10,
      "bMINMAX": false,
      "FRMIN": 0,
      "FRMAX": 1600,
      "bSTRUM": false
    }
  }
}
```

### Request Body — Lanczos

```json
{
  "Assign": {
    "1": {
      "TYPE": "LANCZOS",
      "iFREQ": 100,
      "bMINMAX": false,
      "FRMIN": 0,
      "FRMAX": 0,
      "bSTRUM": false
    }
  }
}
```

> ⚠️ **2026-08-25 確認：** 此前的範例中錯誤混入了 Subspace Iteration（`TYPE="EIGEN"`）專用字段 `iITER`/ `iDIM`/`TOL`（上方 Lanczos 參數表中也沒有這些字段）。由于原文 Lanczos 範例中沒有這些字段，故予以刪除（文章 id `35989224565273`）。

### Request Body — Ritz Vectors

```json
{
  "Assign": {
    "1": {
      "TYPE": "RITZ",
      "bINCNL": false,
      "iGNUM": 1,
      "vRITZ": [
        { "KIND": "GROUND", "GROUND": "ACCX", "iNOG": 30 },
        { "KIND": "GROUND", "GROUND": "ACCY", "iNOG": 30 },
        { "KIND": "GROUND", "GROUND": "ACCZ", "iNOG": 30 }
      ]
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

# Lanczos 방식 고유치 해석 제어
def set_eigenvalue_lanczos():
    payload = {
        "Assign": {
            "1": {
                "TYPE": "LANCZOS",   # Lanczos 방식
                "iFREQ": 30,         # 고유진동수 개수
                "bMINMAX": True,     # 관심 주파수 범위 사용
                "FRMIN": 0.1,        # 검색 시작 [cps]
                "FRMAX": 50,         # 검색 끝 [cps]
                "bSTRUM": True       # Sturm Sequence 체크
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/EIGV", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Eigenvalue (Lanczos) set:", resp.json())

# Ritz Vector 방식 (지반 가속도 기반)
def set_eigenvalue_ritz():
    payload = {
        "Assign": {
            "1": {
                "TYPE": "RITZ",
                "bINCNL": False,
                "iGNUM": 1,
                "vRITZ": [
                    {"KIND": "GROUND", "GROUND": "ACCX", "iNOG": 30},
                    {"KIND": "GROUND", "GROUND": "ACCY", "iNOG": 30},
                    {"KIND": "GROUND", "GROUND": "ACCZ", "iNOG": 30}
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/EIGV", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Eigenvalue (Ritz) set:", resp.json())

set_eigenvalue_lanczos()
```

---

## 6. /db/EIGV-M1 — Eigenvalue Analysis Control (Hyper-S)（特徵值分析控制 (Hyper-S)）<a id="db-eigv-m1"></a>

用于 Hyper-S (MEC) 求解器的特徵值分析控制。UI 中的 Subspace Iteration 在 MEC 中已併入 Lanczos。分析類型為 `LANCZOS` 或 `RITZ`，並使用嵌套物件（`FREQ_RANGE`、`GLINK_VECTOR`、`RITZ_LOAD`）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| GET | `{base_url}/db/EIGV-M1` | 查詢 |
| PUT | `{base_url}/db/EIGV-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/EIGV-M1/{id}` | 刪除 |

### 參數 — 通用

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 特徵向量 · 特徵向量 (Lanczos): LANCZOS · Ritz 向量: RITZ | `"ANAL_TYPE"` | String (enum) | - | **Required** |

### 參數 — Lanczos（`ANAL_TYPE = "LANCZOS"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | [ANAL_TYPE = "LANCZOS" 時] 頻率數 | `"FREQ_NO"` | Integer | - | **Required** |
| 3 | 關注的頻率範圍 | `"FREQ_RANGE"` | Object | - | Optional |
| (1) | 使用選項 | `"OPT_USE"` | Boolean | false | Required |
| (2) | [ANAL_TYPE = "LANCZOS" 時] 搜索起點 OPT_USE = true 時 | `"FREQ_MIN"` | Number | - | Optional |
| (3) | [ANAL_TYPE = "LANCZOS" 時] 搜索終點 OPT_USE = true 時 | `"FREQ_MAX"` | Number | - | Optional |
| 4 | Sturm Sequence 檢查 | `"STURM_SEQ"` | Boolean | false | Optional |

> 官方 JSON Schema 約束：`FREQ_NO` 為 `"minimum": 1`、`"maximum": 1000`。

### 參數 — Ritz Vectors（`ANAL_TYPE = "RITZ"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 2 | 包含 GL-link 力向量 | `"GLINK_VECTOR"` | Object | - | Optional |
| (1) | 使用選項 | `"OPT_USE"` | Boolean | - | Required |
| (2) | 每個 GL-link 力向量的生成數 OPT_USE = true 時 | `"GLINK_NUMBER"` | Integer | - | Optional |
| 3 | [ANAL_TYPE = "RITZ" 時] 載重狀況 / 生成數 / 起始載重向量 | `"RITZ_LOAD"` | Array [Object] | - | **Required** |
| (1) | [ANAL_TYPE = "RITZ" 時] 載重狀況類型 · 靜力載重狀況 : LOAD · 地面加速度 : GROUND | `"TYPE"` | String (enum) | - | **Required** |
| (2) | [ANAL_TYPE = "RITZ" 時] 載重狀況名稱 | `"LOAD_NAME"` | String | - | **Required** |
| (3) | 生成數 | `"NUM_OF_GEN"` | Integer | - | Required |

### Request Body — Lanczos

```json
{
  "Assign": {
    "1": {
      "ANAL_TYPE": "LANCZOS",
      "FREQ_NO": 30,
      "FREQ_RANGE": {
        "OPT_USE": true,
        "FREQ_MIN": 0.1,
        "FREQ_MAX": 50
      },
      "STURM_SEQ": true
    }
  }
}
```

### Request Body — Ritz Vectors

```json
{
  "Assign": {
    "1": {
      "ANAL_TYPE": "RITZ",
      "GLINK_VECTOR": {
        "OPT_USE": true,
        "GLINK_NUMBER": 3
      },
      "RITZ_LOAD": [
        { "TYPE": "GROUND", "LOAD_NAME": "ACCX", "NUM_OF_GEN": 5 },
        { "TYPE": "GROUND", "LOAD_NAME": "ACCY", "NUM_OF_GEN": 5 },
        { "TYPE": "GROUND", "LOAD_NAME": "ACCZ", "NUM_OF_GEN": 5 },
        { "TYPE": "LOAD", "LOAD_NAME": "DL", "NUM_OF_GEN": 3 },
        { "TYPE": "LOAD", "LOAD_NAME": "LL", "NUM_OF_GEN": 3 }
      ]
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

def update_eigenvalue_m1_ritz():
    payload = {
        "Assign": {
            "1": {
                "ANAL_TYPE": "RITZ",
                "GLINK_VECTOR": {
                    "OPT_USE": True,
                    "GLINK_NUMBER": 3
                },
                "RITZ_LOAD": [
                    {"TYPE": "GROUND", "LOAD_NAME": "ACCX", "NUM_OF_GEN": 5},
                    {"TYPE": "GROUND", "LOAD_NAME": "ACCY", "NUM_OF_GEN": 5},
                    {"TYPE": "GROUND", "LOAD_NAME": "ACCZ", "NUM_OF_GEN": 5},
                    {"TYPE": "LOAD", "LOAD_NAME": "DL", "NUM_OF_GEN": 3}
                ]
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/EIGV-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Eigenvalue (Hyper-S, Ritz) updated:", resp.json())

update_eigenvalue_m1_ritz()
```

---

## 7. /db/HHCT — Heat of Hydration Analysis Control（水化熱分析控制）<a id="db-hhct"></a>

定義水化熱（Heat of Hydration）分析控制資料。設置積分係數、初始溫度、應力評估位置、潛變·乾縮選項。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/HHCT` | 創建水化熱控制 |
| GET | `{base_url}/db/HHCT` | 查詢 |
| PUT | `{base_url}/db/HHCT/{id}` | 修改 |
| DELETE | `{base_url}/db/HHCT/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最終階段 · 最後階段: true · 其他階段: false | `"FINAL_STAGE"` | Boolean | false | Optional |
| 2 | 水化熱對應的施工階段 · "FINAL_STAGE" 為 false 時 | `"STAGE_NAME"` | String | - | **Required** |
| 3 | 積分係數 | `"THETA"` | Number | 0 | Optional |
| 4 | 初始溫度 | `"INIT_TEMP"` | Number | 0 | Optional |
| 5 | 單元應力評估 · 中心: "CENTER" · 高斯點: "GAUSS" · 節點: "NODAL" | `"EVAL"` | String | "CENTER" | Optional |
| 6 | 潛變與乾縮選項 | `"OPT_IS_CREEP_SHRINKAGE"` | Boolean | false | Optional |
| 7 | 潛變與乾縮 · 以物件形式輸入資料 | `"ITEM"` | Object | - | Optional |
| (1) | 類型 · 潛變: "CREEP" · 乾縮: "SHRINK" · 潛變與乾縮: "BOTH" | `"TYPE"` | String | "CREEP" | Optional |
| (2) | 潛變計算方法 · 一般: 0 · 有效模量: 1 | `"CREEP_CALC_METHOD"` | Integer | 0 | Optional |
| (3) | [潛變計算方法 - 一般] 一般資料 | `"M_GENERAL"` | Object | - | Optional |
| i | 疊代次數 | `"ITER"` | Integer | 0 | Optional |
| ii | 容差 | `"TOL"` | Number | 0 | Optional |
| (3) | [潛變計算方法 - 有效模量] 有效模量資料 | `"M_EFF_MOD"` | Object | - | **Required** |
| i | Phi1 | `"PHI1"` | Number | - | Required |
| ii | Day1 | `"DAY1"` | Integer | - | Required |
| iii | Phi2 | `"PHI2"` | Number | - | Required |
| iv | Day2 | `"DAY2"` | Integer | - | Required |
| 8 | 使用時間與溫度等效齡期 | `"OPT_USE_EQUI_AGE"` | Boolean | false | Optional |
| 9 | 包含自重載重 | `"OPT_INCL_SELF_WEIGHT"` | Boolean | false | Optional |
| 10 | 自重係數 | `"SELF_WEIGHT_FACTOR"` | Number | 0 | Optional |

### Request Body — General

```json
{
  "Assign": {
    "1": {
      "FINAL_STAGE": true,
      "STAGE_NAME": "",
      "THETA": 1,
      "INIT_TEMP": 20,
      "EVAL": "GAUSS",
      "OPT_USE_EQUI_AGE": true,
      "OPT_INCL_SELF_WEIGHT": false,
      "SELF_WEIGHT_FACTOR": -1,
      "OPT_IS_CREEP_SHRINKAGE": true,
      "ITEM": {
        "TYPE": "BOTH",
        "CREEP_CALC_METHOD": 0,
        "M_GENERAL": { "ITER": 20, "TOL": 0.001 }
      }
    }
  }
}
```

### Request Body — Effective Modulus

```json
{
  "Assign": {
    "1": {
      "FINAL_STAGE": true,
      "STAGE_NAME": "",
      "THETA": 1,
      "INIT_TEMP": 20,
      "EVAL": "GAUSS",
      "OPT_USE_EQUI_AGE": true,
      "OPT_INCL_SELF_WEIGHT": false,
      "SELF_WEIGHT_FACTOR": -1,
      "OPT_IS_CREEP_SHRINKAGE": true,
      "ITEM": {
        "TYPE": "BOTH",
        "CREEP_CALC_METHOD": 1,
        "M_EFF_MOD": { "PHI1": 0.73, "DAY1": 3, "PHI2": 1, "DAY2": 5 }
      }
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

def set_hydration_control():
    payload = {
        "Assign": {
            "1": {
                "FINAL_STAGE": True,          # 마지막 단계
                "STAGE_NAME": "",
                "THETA": 1,                   # 적분계수
                "INIT_TEMP": 20,              # 초기온도 (°C)
                "EVAL": "GAUSS",              # 응력 평가: Gauss point
                "OPT_USE_EQUI_AGE": True,     # 등가재령 사용
                "OPT_INCL_SELF_WEIGHT": False,
                "SELF_WEIGHT_FACTOR": -1,
                "OPT_IS_CREEP_SHRINKAGE": True,
                "ITEM": {
                    "TYPE": "BOTH",            # 크리프 + 건조수축
                    "CREEP_CALC_METHOD": 0,    # General 방식
                    "M_GENERAL": {"ITER": 20, "TOL": 0.001}
                }
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/HHCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Heat of Hydration Control set:", resp.json())

set_hydration_control()
```

<!-- om-fields:35989317531417 -->
**OM 原文新增字段 — Heat of Hydration Analysis Control ([35989317531417](https://support.midasuser.com/hc/en-us/articles/35989317531417))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅存在于 Schema·請求範例中的 Key（可能包含原文筆誤）：`OPT_USE_CREEP_SHRINKAGE`

<!-- /om-fields -->


---

## 8. /db/HHCT-M1 — Heat of Hydration Analysis Control (Hyper-S)（水化熱分析控制 (Hyper-S)）<a id="db-hhct-m1"></a>

用于 Hyper-S (MEC) 求解器的水化熱分析控制。新增了疊代次數（`ITER`）和收斂准則（`CONVERGENCE`）物件。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| GET | `{base_url}/db/HHCT-M1` | 查詢 |
| PUT | `{base_url}/db/HHCT-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/HHCT-M1/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最終階段 · 最後階段: true · 其他階段: false | `"FINAL_STAGE"` | boolean (enum) | true | Optional |
| 2 | [FINAL_STAGE = false 時] 階段名稱 | `"STAGE_NAME"` | String | - | **Required** |
| 3 | 初始溫度 | `"INIT_TEMP"` | Number | 20 | Optional |
| 4 | [FINAL_STAGE = false 時] 單元應力評估 · 中心: CENTER · 高斯點: GAUSS · 節點: NODAL | `"EVAL"` | String (enum) | "GAUSS" | Optional |
| 5 | 潛變與乾縮 | `"OPT_IS_CREEP_SHRINKAGE"` | Boolean | true | Optional |
| 6 | [OPT_IS_CREEP_SHRINKAGE = true 時] 潛變與乾縮設置 | `"ITEM"` | Object | - | **Required** |
| (1) | [OPT_IS_CREEP_SHRINKAGE = true 時] 潛變與乾縮類型 · 潛變: CREEP · 乾縮: SHRINKAGE · 潛變與乾縮: BOTH | `"TYPE"` | String (enum) | "BOTH" | Optional |
| (2) | [OPT_IS_CREEP_SHRINKAGE = true 時] 潛變計算方法 · 一般: 0 · 有效模量: 1 | `"CREEP_CALC_METHOD"` | Integer (enum) | 0 | Optional |
| (3) | [OPT_IS_CREEP_SHRINKAGE = true 時] 有效模量輸入參數 CREEP_CALC_METHOD = 1 時 | `"M_EFF_MOD"` | Object | - | **Required** |
| a | phi 1 | `"PHI1"` | Number | - | Required |
| b | day 1 | `"DAY1"` | Integer | - | Required |
| c | phi 2 | `"PHI2"` | Number | - | Required |
| d | day 2 | `"DAY2"` | Integer | - | Required |
| 7 | 使用時間與溫度等效齡期 | `"OPT_USE_EQUI_AGE"` | Boolean | true | Optional |
| 8 | 包含自重載重 | `"OPT_INCL_SELF_WEIGHT"` | Boolean | false | Optional |
| 9 | [OPT_INCL_SELF_WEIGHT = true 時] 自重係數 | `"SELF_WEIGHT_FACTOR"` | Number | - | **Required** |
| 10 | 每個增量的最大疊代次數 | `"ITER"` | Integer | 50 | Optional |
| 11 | [OPT_INCL_SELF_WEIGHT = true 時] 收斂准則 / 誤差容差 DISP、LOAD、WORK 中至少需要一個。 | `"CONVERGENCE"` | Object | - | Optional |
| (1) | 位移 (U) | `"DISP"` | Object | - | Optional |
| (2) | 載重 (P) | `"LOAD"` | Object | - | Optional |
| (3) | 功 (W) | `"WORK"` | Object | - | Optional |
| a | 使用選項 | `"OPT_CHECK"` | Boolean | - | Required |
| b | 容差（`OPT_CHECK` 為 true 時） | `"VALUE"` | Number | - | Required |

### Request Body (PUT)

```json
{
  "Assign": {
    "1": {
      "FINAL_STAGE": false,
      "STAGE_NAME": "Stage 1",
      "INIT_TEMP": 20,
      "EVAL": "GAUSS",
      "OPT_IS_CREEP_SHRINKAGE": true,
      "ITEM": {
        "TYPE": "BOTH",
        "CREEP_CALC_METHOD": 1,
        "M_EFF_MOD": { "PHI1": 1, "DAY1": 3, "PHI2": 2, "DAY2": 28 }
      },
      "OPT_USE_EQUI_AGE": true,
      "OPT_INCL_SELF_WEIGHT": true,
      "SELF_WEIGHT_FACTOR": 1,
      "ITER": 50,
      "CONVERGENCE": {
        "DISP": { "OPT_CHECK": true, "VALUE": 0.001 },
        "LOAD": { "OPT_CHECK": true, "VALUE": 0.001 },
        "WORK": { "OPT_CHECK": true, "VALUE": 0.001 }
      }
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

def update_hydration_control_m1():
    payload = {
        "Assign": {
            "1": {
                "FINAL_STAGE": False,
                "STAGE_NAME": "Stage 1",
                "INIT_TEMP": 20,
                "EVAL": "GAUSS",
                "OPT_IS_CREEP_SHRINKAGE": True,
                "ITEM": {
                    "TYPE": "BOTH",
                    "CREEP_CALC_METHOD": 1,             # Effective Modulus
                    "M_EFF_MOD": {"PHI1": 1, "DAY1": 3, "PHI2": 2, "DAY2": 28}
                },
                "OPT_USE_EQUI_AGE": True,
                "OPT_INCL_SELF_WEIGHT": True,
                "SELF_WEIGHT_FACTOR": 1,
                "ITER": 50,                             # 증분당 최대 반복 횟수
                "CONVERGENCE": {                        # 수렴 기준 (최소 1개)
                    "DISP": {"OPT_CHECK": True, "VALUE": 0.001},
                    "LOAD": {"OPT_CHECK": True, "VALUE": 0.001},
                    "WORK": {"OPT_CHECK": True, "VALUE": 0.001}
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/HHCT-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Heat of Hydration (Hyper-S) updated:", resp.json())

update_hydration_control_m1()
```

---

## 9. /db/MVCT — Moving Load Analysis Control（移動載重分析控制）<a id="db-mvct"></a>

定義移動載重（Moving Load）分析控制資料。設置分析方法、影響線生成點、板/框架/連接的結果選項，以及計算過濾器（反力/位移/構件內力/連接）。

> **¹⁾** `METHOD`（Analysis Method）為 MIDAS Civil NX 專用項。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCT` | 創建移動載重控制 |
| GET | `{base_url}/db/MVCT` | 查詢 |
| PUT | `{base_url}/db/MVCT/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCT/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 分析方法 ¹⁾ · 精確: "EXACT" · 樞軸: "PIVOT" · 快速: "QUICK" | `"METHOD"` | String | "EXACT" | Optional |
| 2 | 載重點選擇 ¹⁾ · 與影響線相關的點: "INF" · 所有點: "ALL" | `"POINT"` | String | - | **Required** |
| 3 | 影響線生成點 · 數量/線單元: 0 · 點間距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 4 | 數量/線單元 · "iIGP" 為 0 時 | `"iIGPN"` | Integer | - | **Required** |
| 5 | 點間距 · "iIGP" 為 1 時 | `"DIST"` | Number | - | **Required** |
| 6 | [分析結果 - 板] 選項 · 中心: "CENTER" · 中心 + 節點: "NODAL" | `"PLATE"` | String | - | **Required** |
| 7 | [分析結果 - 板] 應力 · 啟用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 8 | [分析結果 - 板] 同時內力 · 啟用/禁用 | `"bCONCURRENT"` | Boolean | false | Optional |
| 9 | [分析結果 - 框架] 選項 · 一般: "NORMAL" · 一般 + 同時內力/應力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 10 | [分析結果 - 框架] 組合應力 · 啟用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 11 | [分析結果 - 連接] 連接選項 · 彈性/一般連接的同時內力 | `"bCONCLINK"` | Boolean | false | Optional |
| 12 | [計算過濾器 - 反力] 反力 · 啟用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 13 | [計算過濾器 - 反力] 選項 · 全部: false · 結構群組: true | `"bRG"` | Boolean | false | Optional |
| 14 | [計算過濾器 - 反力] 結構群組名稱 · "bRG" 為 true 時 | `"RGN"` | String | - | **Required** |
| 15 | [計算過濾器 - 位移] 位移 · 啟用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 16 | [計算過濾器 - 位移] 選項 · 全部: false · 結構群組: true | `"bDG"` | Boolean | false | Optional |
| 17 | [計算過濾器 - 位移] 結構群組名稱 · "bDG" 為 true 時 | `"DGN"` | String | - | **Required** |
| 18 | [計算過濾器 - 內力/彎矩] 內力/彎矩 · 啟用/禁用 | `"bFM"` | Boolean | false | Optional |
| 19 | [計算過濾器 - 內力/彎矩] 選項 · 全部: false · 結構群組: true | `"bFG"` | Boolean | false | Optional |
| 20 | [計算過濾器 - 內力/彎矩] 結構群組名稱 · "bFG" 為 true 時 | `"FGN"` | String | - | **Required** |
| 21 | [計算過濾器 - 彈性/一般連接] 彈性/一般連接 · 啟用/禁用 | `"bL"` | Boolean | false | Optional |
| 22 | [計算過濾器 - 彈性/一般連接] 選項 · 全部: false · 邊界群組: true | `"bLG"` | Boolean | false | Optional |
| 23 | [計算過濾器 - 彈性/一般連接] 邊界群組名稱 · "bLG" 為 true 時 | `"LGN"` | String | - | **Required** |

> 應用 **Russia 規範**時的附加參數：`MATTYPE`、`BRIDGETYPE`、`AKMATTYPE`、`AKBRIDGETYPE`（Integer）、`MINFACTS2`（Number，最小係數）、`MAXV`（Integer，最大連續車輛數）、`INCV`（Integer，車輛增量）、`MAXSPACE`（Number，列車最大間距）。

### Request Body — General

```json
{
  "Assign": {
    "1": {
      "METHOD": "EXACT",
      "POINT": "INF",
      "iIGP": 0,
      "iIGPN": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "bCONCURRENT": true,
      "bCONCLINK": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true,
      "bRG": false,
      "RGN": "",
      "bDISP": true,
      "bDG": false,
      "DGN": "",
      "bFM": true,
      "bFG": false,
      "FGN": "",
      "bL": true,
      "bLG": false,
      "LGN": ""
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

def set_moving_load_control():
    payload = {
        "Assign": {
            "1": {
                "METHOD": "EXACT",       # 정밀 해석법
                "POINT": "INF",          # 영향선 종속점
                "iIGP": 0,               # Number/Line Element 방식
                "iIGPN": 3,              # 부재당 분할 수
                "PLATE": "NODAL",        # 판: 중심+절점
                "bSTRCALC": True,        # 판 응력 계산
                "bCONCURRENT": True,     # 판 동시력
                "bCONCLINK": True,       # 링크 동시력
                "FRAME": "AXIAL",        # 프레임: Normal+동시력
                "bCSTRCALC": True,       # 조합 응력
                "bREAC": True,  "bRG": False, "RGN": "",   # 반력 (전체)
                "bDISP": True,  "bDG": False, "DGN": "",   # 변위 (전체)
                "bFM": True,    "bFG": False, "FGN": "",   # 부재력 (전체)
                "bL": True,     "bLG": False, "LGN": ""    # 링크 (전체)
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control set:", resp.json())

set_moving_load_control()
```

---

## 10. /db/MVCTch — Moving Load Analysis Control – China（移動載重分析控制 – 中國）<a id="db-mvctch"></a>

中國規範（JTG 等）專用的移動載重分析控制。包含衝擊係數（`bIF`）、規範類型、自振頻率方法、頻率資料（`FREQ`）、橋梁資料（`BRIDGE1`）等。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTch` | 創建 |
| GET | `{base_url}/db/MVCTch` | 查詢 |
| PUT | `{base_url}/db/MVCTch/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTch/{id}` | 刪除 |

### 參數 — 基本（與 MVCT 通用的結果選項）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 載重點選擇 · 與影響線相關的點: "INF" · 所有點: "ALL" | `"POINT"` | String | - | **Required** |
| 2 | 影響線生成點 · 數量/線單元: 0 · 點間距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 3 | 數量/線單元 · "iIGP" 為 0 時 | `"UNUMT"` | Integer | - | **Required** |
| 4 | 點間距 · "iIGP" 為 1 時 | `"DIST"` | Number | - | **Required** |
| 5 | [分析結果 - 板] 選項 · 中心: "CENTER" · 中心 + 節點: "NODAL" | `"PLATE"` | String | - | **Required** |
| 6 | [分析結果 - 板] 應力 · 啟用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 7 | [分析結果 - 框架] 選項 · 一般: "NORMAL" · 一般 + 同時內力/應力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 8 | [分析結果 - 框架] 組合應力 · 啟用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 9 | [計算過濾器 - 反力] 反力 · 啟用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 10 | [計算過濾器 - 反力] 選項 · 全部: false · 結構群組: true | `"bRG"` | Boolean | false | Optional |
| 11 | [計算過濾器 - 反力] 結構群組名稱 · "bRG" 為 true 時 | `"RGN"` | String | - | **Required** |
| 12 | [計算過濾器 - 位移] 位移 · 啟用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 13 | [計算過濾器 - 位移] 選項 · 全部: false · 結構群組: true | `"bDG"` | Boolean | false | Optional |
| 14 | [計算過濾器 - 位移] 結構群組名稱 · "bDG" 為 true 時 | `"DGN"` | String | - | **Required** |
| 15 | [計算過濾器 - 內力/彎矩] 彈性/一般連接 · 啟用/禁用 | `"bFM"` | Boolean | false | Optional |
| 16 | [計算過濾器 - 內力/彎矩] 選項 · 全部: false · 邊界群組: true | `"bFG"` | Boolean | false | Optional |
| 17 | [計算過濾器 - 內力/彎矩] 邊界群組名稱 · "bLG" 為 true 時 | `"FGN"` | String | - | **Required** |
| 18 | [計算過濾器 - 彈性/一般連接] 彈性/一般連接 · 啟用/禁用 | `"bL"` | Boolean | false | Optional |
| 19 | [計算過濾器 - 彈性/一般連接] 選項 · 全部: false · 邊界群組: true | `"bLG"` | Boolean | false | Optional |
| 20 | [計算過濾器 - 彈性/一般連接] 邊界群組名稱 · "bLG" 為 true 時 | `"LGN"` | String | - | **Required** |

### 參數 — 衝擊係數（Impact Factor）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 21 | 衝擊係數 · 啟用/禁用 | `"bIF"` | Boolean | false | Optional |
| 22 | 規範類型（`0`=JTG D60-2015/JTG04 / `1`=其他規範 / `2`=TB 10002-2017 / `3`=Q/CR 9300-2018） | `"iCODETYPE"` | Integer | - | Required |
| 23 | [規範類型為 JTG D60-2015/JTG04 時] 自振頻率方法 · 使用者輸入: 0 · 簡支梁: 1 · 連續梁: 2 · 拱橋: 3 · 斜拉橋: 4 · 懸索橋: 5 | `"iNFM"` | Integer | - | **Required** |
| 24 | 跨度（`0`=按車道輸入的跨度 / `1`=按影響線的加載長度） | `"iSLCM"` | Integer | - | Required |
| 25 | 車輛載重等級 · 啟用/禁用 | `"bBC"` | Boolean | false | Optional |
| 26 | 車輛載重等級類型（`0`=I 級 / `1`=II 級） | `"iBC"` | Integer | 0 | Required |
| 27 | [規範類型為 JTG D60-2015/JTG04 時] 自振頻率資料 | `"FREQ"` | Object | - | **Required** |
| 28 | [規範類型為其他規範時] 橋梁資料 | `"BRIDGE1"` | Object | - | **Required** |
| 29 | [規範類型為 TB 10002-2017 或 Q/CR 8200-2018 時] 橋梁資料 | `"BRIDGE2"` | Object | - | **Required** |

> ⚠️ **2026-08-25 確認：** `iCODETYPE`/`iNFM`/`iSLCM`/`iBC` 這 4 個字段在原文 Specifications 表中均有 enum 值列表，但此前文檔中遺漏了；Required 與否實際上也是（有條件的）Required，卻被錯誤地記為 Optional。`BRIDGE2` 物件（僅適用于 TB 10002-2017/Q·CR 9300-2018 規範）整體遺漏，已在下方新增單獨的表格（文章 id `35989644995609`）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `RC_bCASE2` 類型（文檔 `Boolean (기본 false)`，官方表 `Boolean`）— 該表中沒有填寫 false 預設值的欄，若從類型中去掉預設值標註，資訊就會丟失。
> - `STL_bCASE2` 類型（文檔 `Boolean (기본 false)`，官方表 `Boolean`）— 該表中沒有填寫 false 預設值的欄，若從類型中去掉預設值標註，資訊就會丟失。
> - `bCHECK` 類型（文檔 `Boolean (기본 false)`，官方表 `Boolean`）— 該表中沒有填寫 false 預設值的欄，若從類型中去掉預設值標註，資訊就會丟失。
> - `bLFAI` 類型（文檔 `Boolean (기본 false)`，官方表 `Boolean`）— 該表中沒有填寫 false 預設值的欄，若從類型中去掉預設值標註，資訊就會丟失。
> - `bLENGTH` 類型（文檔 `Boolean (기본 false)`，官方表 `Boolean`）— 該表中沒有填寫 false 預設值的欄，若從類型中去掉預設值標註，資訊就會丟失。

**FREQ 物件主要鍵**（按橋型的頻率計算參數）：

| Key | 說明 | Key | 說明 |
|-----|------|-----|------|
| `"USER_F"` | f [Hz] | `"SBEM_L"`/`"SBEM_E"`/`"SBEM_IC"`/`"SBEM_MC"` | 簡支梁 L/E/Ic/mc |
| `"CBEM_A"`/`"CBEM_B"`/`"CBEM_L"`/`"CBEM_E"`/`"CBEM_IC"`/`"CBEM_MC"` | 連續梁 a/b/L/E/Ic/mc | `"iARCH_TYPE"` | 拱橋形式 |
| `"ARCH_N"`/`"ARCH_F"`/`"ARCH_L"`/`"ARCH_E"`/`"ARCH_IC"`/`"ARCH_MC"` | 拱橋 n/f/L/E/Ic/mc | `"CABL_A"`/`"CABL_L"` | 斜拉橋 a/L |
| `"SUSP_L"`/`"SUSP_E"`/`"SUSP_I"`/`"SUSP_HG"`/`"SUSP_M"` | 懸索橋 L/E/I/Hg/m | | |

**BRIDGE1 物件 — 按 `"BTYPE"`（Bridge Type：`"RC"` / `"STEEL"` / `"MBRG"`（Old Urban Bridge）/ `"TRAIN"`（Train·Subway））劃分的字段：**

| Key | 說明 | 值類型 |
| --- | --- | --- |
| `"RC_C1L1"`/`"RC_C1F1"`/`"RC_C1L2"`/`"RC_C1F2"` | RC — Case 1 L1/F1/L2/F2 | Number |
| `"RC_bCASE2"` | RC — 是否使用 Case 2 | Boolean (기본 false) |
| `"RC_C2L1"`/`"RC_C2F1"`/`"RC_C2L2"`/`"RC_C2F2"` | RC — Case 2 L1/F1/L2/F2（`RC_bCASE2`=true 時） | Number |
| `"RC_GROUP"` | RC — 結構群組名稱 | String |
| `"STL_C1V1"`/`"STL_C1V2"` | Steel — Case 1 V1/V2 | Number |
| `"STL_bCASE2"` | Steel — 是否使用 Case 2 | Boolean (기본 false) |
| `"STL_C2V1"`/`"STL_C2V2"` | Steel — Case 2 V1/V2（`STL_bCASE2`=true 時） | Number |
| `"STL_GROUP"` | Steel — 結構群組名稱 | String |
| `"MBRG_RL1"`/`"MBRG_RF1"`/`"MBRG_RL2"`/`"MBRG_RF2"`/`"MBRG_RF3"`/`"MBRG_RF4"` | Old Urban Bridge — 車道載重衝擊係數 L1/F1/L2/F2/F3/F4 | Number |
| `"MBRG_CF1"`/`"MBRG_CF2"`/`"MBRG_CF3"` | Old Urban Bridge — 車輛載重衝擊係數 F1/F2/F3 | Number |
| `"TRAIN_SUB_TYPE"` | Train — Sub-Type（`"SIMPLE"`/`"COMPOSITE"`/`"RCCONC"`/`"RCARCH"`） | String |
| `"TRAIN_NUMERATOR"`/`"TRAIN_DENOMINATOR"` | Train — Value 1 / Value 2 | Number |
| `"TRAIN_H"` | Train — Surcharge Thickness（僅限 `TRAIN_SUB_TYPE="RCCONC"`） | Number |
| `"TRAIN_bCLSL"` | Train — Apply Loaded Span Length（僅限 `RCCONC`，`0`=不考慮/`1`=考慮） | Integer |
| `"TRAIN_LAMBDA"`/`"TRAIN_F"` | Train — Lambda / f（僅限 `RCARCH`） | Number |
| `"TRAIN_bALSL"` | Train — Apply Loaded Span Length（僅限 `RCARCH`，`0`=不考慮/`1`=考慮） | Integer |
| `"TRAIN_GROUP"` | Train — 結構群組名稱 | String |

**BRIDGE2 物件**（僅適用于 `iCODETYPE`=2 TB 10002-2017 / 3 Q·CR 9300-2018）— 按 `"BTYPE"`（Bridge Type：`"RAILWAY"`（Passenger-Freight Mixed Line·Heavy Haul Railway Bridge）/ `"RAILBRG"`（High Speed· Intercity Railway Bridge）/ `"RAILCUL"`（High Speed·Intercity Railway Culvert））劃分的字段：

| Key | 說明 | 值類型 |
| --- | --- | --- |
| `"METHOD"` | RAILWAY — Sub-Type（`"SIMPLE"`/`"COMPOSITE"`/`"RCCONC"`/`"RCARCH"`） | String |
| `"SIMPLE_U"`/`"SIMPLE_L"` | RAILWAY（`METHOD="SIMPLE"`）— Value 1/2 | Number |
| `"COMPO_U"`/`"COMPO_L"` | RAILWAY（`METHOD="COMPOSITE"`）— Value 1/2 | Number |
| `"CONC_U"`/`"CONC_L"`/`"CONC_H"` | RAILWAY（`METHOD="RCCONC"`）— Value 1/2，Surcharge Thickness | Number |
| `"ARCH_U"`/`"ARCH_L"`/`"ARCH_LAMBDA"`/`"ARCH_F"` | RAILWAY（`METHOD="RCARCH"`）— Value 1/2，Lambda，f | Number |
| `"bCHECK"` | RAILWAY（`RCCONC`/`RCARCH`）— 是否 Apply Loaded Span Length | Boolean (기본 false) |
| `"GROUP"` | RAILWAY（`RCCONC`/`RCARCH`）— 結構群組名稱 | String |
| `"MU1"`/`"MU2"`/`"MU3"` | RAILBRG·RAILCUL 通用 — 用于計算 mu 的 Value 1/2/3 | Number |
| `"bLFAI"` | RAILBRG·RAILCUL 通用 — 是否 Apply Loaded Span Length | Boolean (기본 false) |
| `"LFAI"` | RAILBRG·RAILCUL 通用 — Lfai（`bLFAI`=false 時） | Number |
| `"bCHECK"` | 僅限 RAILBRG — Apply Loaded Span Length（`bLFAI`=true 時） | Boolean (기본 false) |
| `"bLENGTH"` | 僅限 RAILCUL — Apply Loaded Span Length（`bLFAI`=true 時） | Boolean (기본 false) |
| `"MUR1"`/`"MUR2"`/`"MUR3"` | 僅限 RAILCUL — 用于計算 mu Reduction 的 Value 1/2/3 | Number |
| `"HC"` | 僅限 RAILCUL — Surcharge Thickness | Number |
| `"GROUP"` | RAILBRG·RAILCUL 通用 — 結構群組名稱 | String |

> `BRIDGE2.bCHECK`/`GROUP` 鍵在 RAILWAY 分支與 RAILBRG 分支中同名（原文表中也以相同 Key 重複使用）— 請通過 `BTYPE` 區分分支後再解讀。

### Request Body（摘要範例）

```json
{
  "Assign": {
    "1": {
      "POINT": "INF",
      "iIGP": 0,
      "UNUMT": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true, "bRG": false, "RGN": "",
      "bDISP": true, "bDG": false, "DGN": "",
      "bFM": true, "bFG": false, "FGN": "",
      "bL": true, "bLG": false, "LGN": "",
      "bIF": true,
      "iCODETYPE": 0,
      "iNFM": 0,
      "bBC": false,
      "FREQ": {
        "USER_F": 0,
        "SBEM_L": 30, "SBEM_E": 3.0e10, "SBEM_IC": 0.5, "SBEM_MC": 2500
      }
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

def set_moving_load_china():
    payload = {
        "Assign": {
            "1": {
                "POINT": "INF", "iIGP": 0, "UNUMT": 3,
                "PLATE": "NODAL", "bSTRCALC": True,
                "FRAME": "AXIAL", "bCSTRCALC": True,
                "bREAC": True, "bRG": False, "RGN": "",
                "bDISP": True, "bDG": False, "DGN": "",
                "bFM": True,  "bFG": False, "FGN": "",
                "bL": True,   "bLG": False, "LGN": "",
                "bIF": True,           # 충격계수 사용
                "iCODETYPE": 0,        # 코드 타입
                "iNFM": 0,             # 고유진동수 산정법
                "bBC": False,          # 차량하중등급 미사용
                "FREQ": {              # 단순보 진동수 데이터
                    "USER_F": 0,
                    "SBEM_L": 30, "SBEM_E": 3.0e10,
                    "SBEM_IC": 0.5, "SBEM_MC": 2500
                }
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTch", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (China) set:", resp.json())

set_moving_load_china()
```

---

## 11. /db/MVCTid — Moving Load Analysis Control – India（移動載重分析控制 – 印度）<a id="db-mvctid"></a>

印度規範（IRC/IRS）專用的移動載重分析控制。包含衝擊/CDA 計算用的橋梁類型、鐵路橋資訊（軌道、軌枕寬度、填土深度）等。計算過濾器的組鍵使用 `*GP` 後綴。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTid` | 創建 |
| GET | `{base_url}/db/MVCTid` | 查詢 |
| PUT | `{base_url}/db/MVCTid/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTid/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 影響線生成點 · 數量/線單元: 0 · 點間距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 2 | 數量/線單元 · "iIGP" 為 0 時 | `"UNUMT"` | Integer | - | **Required** |
| 3 | 點間距 · "iIGP" 為 1 時 | `"DIST"` | Number | - | **Required** |
| 4 | [分析結果 - 板] 選項 · 中心: "CENTER" · 中心 + 節點: "NODAL" | `"PLATE"` | String | - | **Required** |
| 5 | [分析結果 - 板] 應力 · 啟用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 6 | [分析結果 - 框架] 選項 · 一般: "NORMAL" · 一般 + 同時內力/應力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 7 | [分析結果 - 框架] 組合應力 · 啟用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 8 | [計算過濾器 - 反力] 反力 · 啟用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 9 | 反力選項（全部/組） | `"bRGP"` | Boolean | false | Optional |
| 10 | 反力組名稱 | `"RGP"` | String | - | Required |
| 11 | [計算過濾器 - 位移] 位移 · 啟用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 12 | 位移選項（全部/組） | `"bDGP"` | Boolean | false | Optional |
| 13 | 位移組名稱 | `"DGP"` | String | - | Required |
| 14 | [計算過濾器 - 內力/彎矩] 內力/彎矩 · 啟用/禁用 | `"bFM"` | Boolean | false | Optional |
| 15 | [計算過濾器 - 內力/彎矩] 選項 · 全部: false · 結構群組: true | `"bFGP"` | Boolean | false | Optional |
| 16 | [計算過濾器 - 內力/彎矩] 結構群組名稱 · "bFG" 為 true 時 | `"FGP"` | String | - | **Required** |
| 17 | [計算過濾器 - 彈性/一般連接] 彈性/一般連接 · 啟用/禁用 | `"bL"` | Boolean | false | Optional |
| 18 | [計算過濾器 - 彈性/一般連接] 選項 · 全部: false · 邊界群組: true | `"bLG"` | Boolean | false | Optional |
| 19 | [計算過濾器 - 彈性/一般連接] 邊界群組名稱 · "bLG" 為 true 時 | `"LGP"` | String | - | **Required** |
| 20 | [衝擊/CDA 計算] 橋梁類型 · 鋼: 0 · RC: 1 | `"BRIDGE"` | Integer | 0 | Optional |
| 21 | [鐵路橋資訊] 軌道 · 單線: 0 · 雙線: 1 · 多線: 2 | `"TRACKS"` | Integer | 0 | Optional |
| 22 | [鐵路橋資訊] 軌枕寬度類型 · 類型 1: 0 · 類型 2: 1 · 使用者: 2 | `"WIDTHTYPE"` | Integer | 0 | Optional |
| 23 | 使用者自訂的軌枕寬度 | `"WIDTH"` | Number | 0 | Optional |
| 24 | 填土深度 | `"DEPTH"` | Number | 0 | Optional |
| 25 | 最大連續車輛數 | `"VHMAX"` | Integer | - | Required |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "iIGP": 0,
      "UNUMT": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true, "bRGP": false, "RGP": "",
      "bDISP": true, "bDGP": false, "DGP": "",
      "bFM": true, "bFGP": false, "FGP": "",
      "bL": true, "bLG": false, "LGP": "",
      "BRIDGE": 0,
      "TRACKS": 0,
      "WIDTHTYPE": 0,
      "WIDTH": 0,
      "DEPTH": 10,
      "VHMAX": 10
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

def set_moving_load_india():
    payload = {
        "Assign": {
            "1": {
                "iIGP": 0, "UNUMT": 3,
                "PLATE": "NODAL", "bSTRCALC": True,
                "FRAME": "AXIAL", "bCSTRCALC": True,
                "bREAC": True, "bRGP": False, "RGP": "",
                "bDISP": True, "bDGP": False, "DGP": "",
                "bFM": True,  "bFGP": False, "FGP": "",
                "bL": True,   "bLG": False, "LGP": "",
                "BRIDGE": 0,        # Steel bridge
                "TRACKS": 0,        # Single track
                "WIDTHTYPE": 0,     # Type 1
                "WIDTH": 0,
                "DEPTH": 10,        # 성토 깊이
                "VHMAX": 10         # 최대 연속 차량 수
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTid", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (India) set:", resp.json())

set_moving_load_india()
```

---

## 12. /db/MVCTbs — Moving Load Analysis Control – BS（移動載重分析控制 – BS）<a id="db-mvctbs"></a>

英國規範（BS 5400 / BD 37/01 / CS 454）專用的移動載重分析控制。另外還需指定標准車道（Notional Lanes）數。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTbs` | 創建 |
| GET | `{base_url}/db/MVCTbs` | 查詢 |
| PUT | `{base_url}/db/MVCTbs/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTbs/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 影響線生成點 · 數量/線單元: 0 · 點間距: 1 | `"iIGP"` | Integer | 0 | Optional |
| 2 | 數量/線單元 · "iIGP" 為 0 時 | `"UNUMT"` | Integer | - | **Required** |
| 3 | 點間距 · "iIGP" 為 1 時 | `"DIST"` | Number | - | **Required** |
| 4 | [分析結果 - 板] 選項 · 中心: "CENTER" · 中心 + 節點: "NODAL" | `"PLATE"` | String | - | **Required** |
| 5 | [分析結果 - 板] 應力 · 啟用/禁用 | `"bSTRCALC"` | Boolean | false | Optional |
| 6 | [分析結果 - 板] 同時內力 · 啟用/禁用 | `"bCONCURRENT"` | Boolean | false | Optional |
| 7 | [分析結果 - 框架] 選項 · 一般: "NORMAL" · 一般 + 同時內力/應力: "AXIAL" | `"FRAME"` | String | - | **Required** |
| 8 | [分析結果 - 框架] 組合應力 · 啟用/禁用 | `"bCSTRCALC"` | Boolean | false | Optional |
| 9 | [計算過濾器 - 反力] 反力 · 啟用/禁用 | `"bREAC"` | Boolean | false | Optional |
| 10 | [計算過濾器 - 反力] 選項 · 全部: false · 結構群組: true | `"bRGP"` | Boolean | false | Optional |
| 11 | [計算過濾器 - 反力] 結構群組名稱 · "bRG" 為 true 時 | `"RGP"` | String | - | **Required** |
| 12 | [計算過濾器 - 位移] 位移 · 啟用/禁用 | `"bDISP"` | Boolean | false | Optional |
| 13 | 位移選項（全部/組） | `"bDGP"` | Boolean | false | Optional |
| 14 | 位移組名稱 | `"DGP"` | String | - | Required |
| 15 | [計算過濾器 - 內力/彎矩] 內力/彎矩 · 啟用/禁用 | `"bFM"` | Boolean | false | Optional |
| 16 | [計算過濾器 - 內力/彎矩] 選項 · 全部: false · 結構群組: true | `"bFGP"` | Boolean | false | Optional |
| 17 | [計算過濾器 - 內力/彎矩] 結構群組名稱 · "bFG" 為 true 時 | `"FGP"` | String | - | **Required** |
| 18 | [計算過濾器 - 彈性/一般連接] 彈性/一般連接 · 啟用/禁用 | `"bL"` | Boolean | false | Optional |
| 19 | [計算過濾器 - 彈性/一般連接] 選項 · 全部: false · 邊界群組: true | `"bLG"` | Boolean | false | Optional |
| 20 | [計算過濾器 - 彈性/一般連接] 邊界群組名稱 · "bLG" 為 true 時 | `"LGP"` | String | - | **Required** |
| 21 | [標准車道數] HA 車道係數 (BD/37/01) 或 ALL Model 2 (CS 454) 的 N · N < 6: 0 · N >= 6: 1 | `"NUMLANE"` | Integer | 0 | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "iIGP": 0,
      "UNUMT": 3,
      "PLATE": "NODAL",
      "bSTRCALC": true,
      "bCONCURRENT": true,
      "FRAME": "AXIAL",
      "bCSTRCALC": true,
      "bREAC": true, "bRGP": false, "RGP": "",
      "bDISP": true, "bDGP": false, "DGP": "",
      "bFM": true, "bFGP": false, "FGP": "",
      "bL": true, "bLG": false, "LGP": "",
      "NUMLANE": 0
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

def set_moving_load_bs():
    payload = {
        "Assign": {
            "1": {
                "iIGP": 0, "UNUMT": 3,
                "PLATE": "NODAL", "bSTRCALC": True, "bCONCURRENT": True,
                "FRAME": "AXIAL", "bCSTRCALC": True,
                "bREAC": True, "bRGP": False, "RGP": "",
                "bDISP": True, "bDGP": False, "DGP": "",
                "bFM": True,  "bFGP": False, "FGP": "",
                "bL": True,   "bLG": False, "LGP": "",
                "NUMLANE": 0     # N < 6
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTbs", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (BS) set:", resp.json())

set_moving_load_bs()
```

<!-- om-fields:35989838706969 -->
**OM 原文新增字段 — Moving Load Analysis Control - BS ([35989838706969](https://support.midasuser.com/hc/en-us/articles/35989838706969))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 13 | [Calculation Fiters - Displacements] Option · All: false · Structure Group: true | `"bDP"` | Boolean | false | Optional |

<!-- /om-fields -->


---

## 13. /db/MVCTtr — Moving Load Analysis Control – Transverse（移動載重分析控制 – 橫向）<a id="db-mvcttr"></a>

橫向（Transverse）移動載重分析控制。設置單位載重數、分析結果類型和結果選項（組合應力/反力/位移/構件內力）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/MVCTtr` | 創建 |
| GET | `{base_url}/db/MVCTtr` | 查詢 |
| PUT | `{base_url}/db/MVCTtr/{id}` | 修改 |
| DELETE | `{base_url}/db/MVCTtr/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 載重點選擇 · 與影響線相關的點: 1 · 所有點: 2 | `"LOAD_POINT_SEL"` | Integer | - | **Required** |
| 2 | 影響線生成方法 · 數量/線單元: 0 · 點間距: 1 | `"INFL_GEN_POINT"` | Integer | 0 | Optional |
| 3 | 數量/線單元 · "INFL_GEN_POINT" 為 0 時 | `"NUM_UNIT_LOAD"` | Integer | - | **Required** |
| 4 | 點間距 · "INFL_GEN_POINT" 為 1 時 | `"DISTANCE"` | Number | - | **Required** |
| 5 | 分析結果類型 · 一般: 1 · 一般 + 同時內力/應力: 2 | `"ANALYSIS_RESULT"` | Integer | - | **Required** |
| 6 | 組合應力 · 啟用/禁用 | `"OPT_COMBINED_STR"` | Boolean | false | Optional |
| 7 | 反力 · 啟用/禁用 | `"OPT_REACTIONS"` | Boolean | false | Optional |
| 8 | 位移 · 啟用/禁用 | `"OPT_DISPLACEMENTS"` | Boolean | false | Optional |
| 9 | 內力/彎矩 · 啟用/禁用 | `"OPT_FORCE"` | Boolean | false | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "LOAD_POINT_SEL": 1,
      "INFL_GEN_POINT": 0,
      "NUM_UNIT_LOAD": 3,
      "ANALYSIS_RESULT": 2,
      "OPT_COMBINED_STR": true,
      "OPT_REACTIONS": true,
      "OPT_DISPLACEMENTS": true,
      "OPT_FORCE": false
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

def set_moving_load_transverse():
    payload = {
        "Assign": {
            "1": {
                "LOAD_POINT_SEL": 1,       # 영향선 종속점
                "INFL_GEN_POINT": 0,       # Number/Line Element
                "NUM_UNIT_LOAD": 3,        # 단위하중 분할 수
                "ANALYSIS_RESULT": 2,      # Normal + 동시력/응력
                "OPT_COMBINED_STR": True,  # 조합 응력
                "OPT_REACTIONS": True,     # 반력
                "OPT_DISPLACEMENTS": True, # 변위
                "OPT_FORCE": False         # 부재력/모멘트
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/MVCTtr", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Moving Load Control (Transverse) set:", resp.json())

set_moving_load_transverse()
```

---

## 14. /db/SMCT — Settlement Analysis Control Data（沉陷分析控制資料）<a id="db-smct"></a>

定義沉陷（Settlement）分析控制資料。設置是否啟用板/連接單元的同時內力（Concurrent Force）計算。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/SMCT` | 創建 |
| GET | `{base_url}/db/SMCT` | 查詢 |
| PUT | `{base_url}/db/SMCT/{id}` | 修改 |
| DELETE | `{base_url}/db/SMCT/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 板同時內力 · 啟用: true · 禁用: false | `"CONCURRENT_CALC"` | Boolean | false | Optional |
| 2 | 彈性/一般連接同時內力 · 啟用: true · 禁用: false | `"CONCURRENT_LINK"` | Boolean | false | Optional |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "CONCURRENT_CALC": true,
      "CONCURRENT_LINK": false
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

def set_settlement_control():
    payload = {
        "Assign": {
            "1": {
                "CONCURRENT_CALC": True,   # 판 요소 동시력 계산
                "CONCURRENT_LINK": False   # 링크 요소 동시력 계산
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/SMCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Settlement Control set:", resp.json())

set_settlement_control()
```

---

## 15. /db/NLCT — Nonlinear Analysis Control Data（非線性分析控制資料）<a id="db-nlct"></a>

定義非線性（Nonlinear）分析控制資料。根據非線性類型和疊代方法（Newton-Raphson/Arc-Length/Displacement-Control），使用按載重狀況劃分的控制項（`NEWTON_ITEMS`/`ARCLEN_ITEMS`/`DISPCT_ITEMS`）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/NLCT` | 創建 |
| GET | `{base_url}/db/NLCT` | 查詢 |
| PUT | `{base_url}/db/NLCT/{id}` | 修改 |
| DELETE | `{base_url}/db/NLCT/{id}` | 刪除 |

### 參數 — 通用

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 非線性類型 · 幾何非線性: "GEOM" · 材料非線性: "MATL" · 幾何/材料非線性: "GEOM+MATL" | `"NONLINEAR_TYPE"` | String | "GEOM" | Optional |
| 2 | 疊代方法 · Newton-Raphson: "NEWTON" · Arc-Length: "ARC" · Displacement-Control: "DISP" | `"ITERATION_METHOD"` | String | "NEWTON" | Optional |
| 3 | 能量範數 · 啟用/禁用 | `"OPT_ENERGY_NORM"` | Boolean | false | Optional |
| 4 | 能量範數 | `"ENERGY_NORM"` | Number | - | Required |
| 5 | 位移範數 · 啟用/禁用 | `"OPT_DISPLACEMENT_NORM"` | Boolean | false | Optional |
| 6 | 位移範數 | `"DISPLACEMENT_NORM"` | Number | - | Required |
| 7 | 力範數 · 啟用/禁用 | `"OPT_FORCE_NORM"` | Boolean | false | Optional |
| 8 | 力範數 | `"FORCE_NORM"` | Number | - | Required |

### 參數 — Newton-Raphson（`ITERATION_METHOD = "NEWTON"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 9 | 載重步數 | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | 每個載重步的最大疊代次數 | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | [疊代方法: Newton-Raphson] 按載重狀況的非線性分析控制資料 - Newton-Raphson · 以物件形式輸入資料 | `"NEWTON_ITEMS"` | Array [Object] | - | **Required** |
| (1) | 疊代方法（`"NEWTON"`） | `"ITERATION_METHOD"` | String | "NEWTON" | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 載重步數 | `"NUMBER_STEPS"` | Number | - | Required |
| (4) | 每個載重步的最大疊代次數 | `"MAX_ITERATIONS"` | Integer | - | Required |
| (5) | 載重係數（索引: 步） | `"LOAD_FACTORS"` | Array [Number] | 1 | Optional |

### 參數 — Arc-Length（`ITERATION_METHOD = "ARC"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 9 | 載重步數 | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | 每個載重步的最大疊代次數 | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | 單位弧長的初始力比 | `"INITIAL_FORCE_RATIO_ARC_LEN"` | Number | - | Required |
| 12 | 最大位移界限 | `"MAXIMUM_DISPLACEMENT"` | Number | 0 | Optional |
| 13 | 按載重狀況的資料 | `"ARCLEN_ITEMS"` | Array [Object] | - | Required |
| (1) | 疊代方法（`"ARC"`） | `"ITERATION_METHOD"` | String | "ARC" | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 單位弧長的初始力比 | `"INITIAL_FORCE_RATIO_ARC_LEN"` | Number | - | Required |
| (4) | 步數 | `"NUMBER_STEPS"` | Number | - | Required |
| (5) | 每個增量步的最大疊代次數 | `"MAX_ITERATIONS"` | Integer | - | Required |
| (6) | 最大位移 | `"MAXIMUM_DISPLACEMENT"` | Number | 0 | Optional |

> ⚠️ **2026-08-25 確認：** `MAXIMUM_DISPLACEMENT`（上方第 12 項，`ARCLEN_ITEMS`(6) 全部）在原文 Specifications 表和範例中預設值均為 `0`/Optional，但此前被錯誤記為 Required（文章 id `35990229420441`）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `INITIAL_FORCE_RATIO_ARC_LEN` 類型（文檔 `Number`，官方表 `Integer`）— 官方文章 35990229420441 的 JSON Schema 中 `NLCT.INITIAL_FORCE_RATIO_ARC_LEN` 明確為 `type: number`。

### 參數 — Displacement-Control（`ITERATION_METHOD = "DISP"`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 9 | 步數 | `"NUMBER_STEPS"` | Integer | - | Required |
| 10 | 每個載重步的最大疊代次數 | `"MAX_ITERATIONS"` | Integer | - | Required |
| 11 | [疊代方法: Displacement-Control] 主節點 ID 編號 | `"MASTER_NODE"` | Integer | - | **Required** |
| 12 | [疊代方法: Displacement-Control] 方向 · Dx: 0 · Dy: 1 · Dz: 2 | `"DIRECTION"` | Integer | 0 | Optional |
| 13 | 最大位移 | `"MAXIMUM_DISPLACEMENT"` | Number | - | Required |
| 14 | 按載重狀況的資料 | `"DISPCT_ITEMS"` | Array [Object] | - | Required |
| (1) | 疊代方法（`"DISP"`） | `"ITERATION_METHOD"` | String | "DISP" | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 步數 | `"NUMBER_STEPS"` | Integer | - | Required |
| (4) | 每個載重步的最大疊代次數 | `"MAX_ITERATIONS"` | Number | - | Required |
| (5) | 主節點 ID | `"MASTER_NODE"` | Integer | - | Required |
| (6) | 方向（Dx: 0 / Dy: 1 / Dz: 2） | `"DIRECTION"` | Integer | 0 | Optional |
| (7) | 最大位移 | `"MAXIMUM_DISPLACEMENT"` | Number | - | Required |
| (8) | 主節點位移（索引: 步） | `"LOAD_FACTORS"` | Array [Number] | 1 | Optional |

### Request Body — Newton-Raphson

```json
{
  "Assign": {
    "1": {
      "NONLINEAR_TYPE": "GEOM+MATL",
      "ITERATION_METHOD": "NEWTON",
      "NUMBER_STEPS": 1,
      "MAX_ITERATIONS": 30,
      "OPT_ENERGY_NORM": true,
      "ENERGY_NORM": 0.001,
      "OPT_DISPLACEMENT_NORM": true,
      "DISPLACEMENT_NORM": 0.001,
      "OPT_FORCE_NORM": true,
      "FORCE_NORM": 0.001,
      "NEWTON_ITEMS": [
        {
          "ITERATION_METHOD": "NEWTON",
          "LCNAME": "A",
          "NUMBER_STEPS": 1,
          "MAX_ITERATIONS": 30,
          "LOAD_FACTORS": [1]
        }
      ],
      "DISPCT_ITEMS": [
        {
          "ITERATION_METHOD": "DISP",
          "LCNAME": "B",
          "NUMBER_STEPS": 1,
          "MAX_ITERATIONS": 10,
          "MASTER_NODE": 1,
          "DIRECTION": 0,
          "MAXIMUM_DISPLACEMENT": 0.1,
          "LOAD_FACTORS": [1]
        }
      ]
    }
  }
}
```

### Request Body — Arc-Length

```json
{
  "Assign": {
    "1": {
      "NONLINEAR_TYPE": "GEOM+MATL",
      "ITERATION_METHOD": "ARC",
      "NUMBER_STEPS": 100,
      "MAX_ITERATIONS": 10,
      "INITIAL_FORCE_RATIO_ARC_LEN": 5,
      "MAXIMUM_DISPLACEMENT": 0,
      "OPT_ENERGY_NORM": true,
      "ENERGY_NORM": 0.001,
      "OPT_DISPLACEMENT_NORM": true,
      "DISPLACEMENT_NORM": 0.001,
      "OPT_FORCE_NORM": true,
      "FORCE_NORM": 0.001,
      "ARCLEN_ITEMS": [
        {
          "ITERATION_METHOD": "ARC",
          "LCNAME": "A",
          "INITIAL_FORCE_RATIO_ARC_LEN": 5,
          "NUMBER_STEPS": 100,
          "MAX_ITERATIONS": 10,
          "MAXIMUM_DISPLACEMENT": 1
        }
      ]
    }
  }
}
```

### Request Body — Displacement-Control

```json
{
  "Assign": {
    "1": {
      "NONLINEAR_TYPE": "GEOM+MATL",
      "ITERATION_METHOD": "DISP",
      "NUMBER_STEPS": 1,
      "MAX_ITERATIONS": 10,
      "MASTER_NODE": 1,
      "DIRECTION": 0,
      "MAXIMUM_DISPLACEMENT": 0.1,
      "OPT_ENERGY_NORM": true,
      "ENERGY_NORM": 0.001,
      "OPT_DISPLACEMENT_NORM": true,
      "DISPLACEMENT_NORM": 0.001,
      "OPT_FORCE_NORM": true,
      "FORCE_NORM": 0.001,
      "DISPCT_ITEMS": [
        {
          "ITERATION_METHOD": "DISP",
          "LCNAME": "B",
          "NUMBER_STEPS": 1,
          "MAX_ITERATIONS": 10,
          "MASTER_NODE": 1,
          "DIRECTION": 0,
          "MAXIMUM_DISPLACEMENT": 0.1,
          "LOAD_FACTORS": [1]
        }
      ]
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

def set_nonlinear_control_newton():
    payload = {
        "Assign": {
            "1": {
                "NONLINEAR_TYPE": "GEOM+MATL",     # 기하+재료 비선형
                "ITERATION_METHOD": "NEWTON",      # Newton-Raphson
                "NUMBER_STEPS": 1,
                "MAX_ITERATIONS": 30,
                "OPT_ENERGY_NORM": True,  "ENERGY_NORM": 0.001,
                "OPT_DISPLACEMENT_NORM": True, "DISPLACEMENT_NORM": 0.001,
                "OPT_FORCE_NORM": True,   "FORCE_NORM": 0.001,
                "NEWTON_ITEMS": [
                    {
                        "ITERATION_METHOD": "NEWTON",
                        "LCNAME": "PUSH",
                        "NUMBER_STEPS": 10,
                        "MAX_ITERATIONS": 30,
                        "LOAD_FACTORS": [0.1, 0.2, 0.3, 0.4, 0.5,
                                         0.6, 0.7, 0.8, 0.9, 1.0]
                    }
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/NLCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Nonlinear Control (Newton-Raphson) set:", resp.json())

set_nonlinear_control_newton()
```

---

## 16. /db/NLCT-M1 — Nonlinear Analysis Control (Hyper-S)（非線性分析控制 (Hyper-S)）<a id="db-nlct-m1"></a>

用于 Hyper-S (MEC) 求解器的非線性分析控制。通過 `LC_SCOPE` 指定適用範圍，並以嵌套物件形式使用 `LOAD_STEPS`（步模式/輸出）和 `CONV_CRITERIA`（收斂准則）。疊代方法支持 Force Control（`FORCE`）、Arc Length（`ARC`）、Displacement Control（`DISP`）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| GET | `{base_url}/db/NLCT-M1` | 查詢 |
| PUT | `{base_url}/db/NLCT-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/NLCT-M1/{id}` | 刪除 |

### 參數 — 通用

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 非線性分析類型 · 全局: ALL · 載重狀況: SELECT | `"LC_SCOPE"` | String (enum) | "ALL" | Optional |
| 6 | [LC_SCOPE = "SELECT" 時] 載重狀況名稱 | `"LOAD_CASE"` | String | - | **Required** |
| 2 | [LC_SCOPE = "SELECT" 時] 幾何非線性 · 幾何: GEOM · 材料: MATL · 幾何 + 材料: GEOM_MATL | `"NONLINEAR_TYPE"` | String (enum) | - | **Required** |
| 3 | [LC_SCOPE = "SELECT" 時] 疊代方法 · Force Control: FORCE · Arc-Length: ARC · Displacement Control: DISP | `"ITER_METHOD"` | String (enum) | - | **Required** |
| 4 | 載重步配置 | `"LOAD_STEPS"` | Object | - | Required |
| 5 | 收斂准則 | `"CONV_CRITERIA"` | Object | - | **Required** |
| 7 | 高級非線性設置 | `"ADVANCED"` | Object | - | Optional |

> ⚠️ **2026-08-25 確認：** `LOAD_CASE`（第 6 項）此前文檔中完全沒有 — 這是以 `LC_SCOPE="SELECT"` 新建項時必填的字段。`ADVANCED`（第 7 項）物件也整體遺漏（文章 id `56506850582425`）。原文 JSON Schema 中附有異常詳細的實現註釋，據此予以收錄。根據 Schema 註釋，修改已有項時若不指定 `LOAD_CASE`，則保留原值。

### 參數 — LOAD_STEPS 物件（按 `ITER_METHOD` 使用的字段不同）

| Key | 值類型 | 預設值 | 說明 |
| --- | --- | --- | --- |
| `"STEP_MODE"` | string (enum) | - | 步模式（Required）。`ITER_METHOD="ARC"` 時 UI 上固定為 `"AUTO"` |
| `"NUMBER_STEPS"` | integer | 1 | 步數（`STEP_MODE="AUTO"` 時必填） |
| `"OUTPUT"` | string (enum) | "EVERY" | 中間輸出（`STEP_MODE="AUTO"` 時必填） |
| `"MANUAL_STEPS"` | array | - | 使用者自訂的步列表（`STEP_MODE="MANUAL"` 時） |
| `"MIN_ARC_RATIO"` | number | - | （`ITER_METHOD="ARC"`）最小弧長調整比例 |
| `"MAX_ARC_RATIO"` | number | - | （`ITER_METHOD="ARC"`）最大弧長調整比例 |
| `"MAX_ARC_INCREMENTS"` | integer | - | （`ITER_METHOD="ARC"`）最大弧長增量數 |
| `"MASTER_NODE"` | Integer | - | （`ITER_METHOD="DISP"`）主節點 ID |
| `"MAX_DISP"` | number | - | （`ITER_METHOD="DISP"`）最大位移 — 若由伺服器填充 0 則驗證失敗，因此必須顯式指定值 |
| `"DIRECTION"` | string (enum) | "DX" | （`ITER_METHOD="DISP"`）方向 |
| `"REF_NODE"` | Object | - | （`ITER_METHOD="DISP"`）基准（相對）節點 — 下級 `OPT_USE`（Boolean，Required）/`NODE`（Integer，`OPT_USE=false` 時預設 0） |

### 參數 — CONV_CRITERIA 物件

`DISP`（位移）/ `LOAD`（載重）/ `WORK`（功）各自 — 至少 1 個須為 `OPT_USE=true`：

| Key | 值類型 | 預設值 | 說明 |
| --- | --- | --- | --- |
| `"OPT_USE"` | Boolean | - | 是否使用該准則（Required） |
| `"VALUE"` | number | - | 容差（`OPT_USE=true` 時必填） |

### 參數 — ADVANCED 物件（高級非線性設置，全部 Optional — 未指定時使用伺服器預設值）

| Key | 值類型 | 預設值 | 說明 |
| --- | --- | --- | --- |
| `"OPT_USE_DEFAULT"` | Boolean | - | 是否使用預設設置（Required — 為 true 時可不指定以下所有字段） |
| `"STIFF_UPDATE_SCHEME"` | string (enum) | - | 勁度更新方式 |
| `"ITER_BEFORE_STIFF_UPDATE"` | Integer | - | 勁度更新前的疊代次數（非 `CUSTOM` 時按方式由伺服器自動取值） |
| `"OPT_TERMINATE_ON_FAILED_CONV"` | Boolean | - | 收斂失敗時是否終止分析 |
| `"MAX_ITER_PER_INCREMENT"` | Integer | - | 每個增量的最大疊代次數 |
| `"MAX_BISECTION_LEVEL"` | integer | - | 最大二分（Bisection）級數 |
| `"OPT_SMART_BISECTION"` | Boolean | - | 是否使用 Smart Bisection |
| `"DIVERGENCE_THRESHOLD"` | Number | - | 發散判定閾值 |
| `"OPT_ENABLE_LINE_SEARCH"` | Boolean | - | 是否使用 Line Search |
| `"LINE_SEARCH_OPTION"` | string (enum) | - | Line Search 方式 |
| `"MAX_LINE_SEARCH_PER_ITER"` | Integer | - | 每次疊代的最大 Line Search 次數 |
| `"LINE_SEARCH_TOL"` | Number | - | Line Search 容差 |

### Request Body — Force Control

```json
{
  "Assign": {
    "1": {
      "LC_SCOPE": "ALL",
      "NONLINEAR_TYPE": "GEOM",
      "ITER_METHOD": "FORCE",
      "LOAD_STEPS": {
        "STEP_MODE": "AUTO",
        "NUMBER_STEPS": 10,
        "OUTPUT": "EVERY"
      },
      "CONV_CRITERIA": {
        "DISP": { "OPT_USE": true, "VALUE": 0.001 }
      }
    }
  }
}
```

### Request Body — Arc Length

```json
{
  "Assign": {
    "1": {
      "LC_SCOPE": "ALL",
      "NONLINEAR_TYPE": "GEOM_MATL",
      "ITER_METHOD": "ARC",
      "LOAD_STEPS": {
        "STEP_MODE": "AUTO",
        "NUMBER_STEPS": 20,
        "OUTPUT": "LAST",
        "MIN_ARC_RATIO": 0.25,
        "MAX_ARC_RATIO": 4,
        "MAX_ARC_INCREMENTS": 100
      },
      "CONV_CRITERIA": {
        "DISP": { "OPT_USE": true, "VALUE": 0.001 },
        "LOAD": { "OPT_USE": true, "VALUE": 0.001 }
      }
    }
  }
}
```

### Request Body — Displacement Control

```json
{
  "Assign": {
    "1": {
      "LC_SCOPE": "ALL",
      "NONLINEAR_TYPE": "MATL",
      "ITER_METHOD": "DISP",
      "LOAD_STEPS": {
        "STEP_MODE": "AUTO",
        "NUMBER_STEPS": 15,
        "OUTPUT": "EVERY",
        "MASTER_NODE": 101,
        "MAX_DISP": 0.05,
        "DIRECTION": "DX",
        "REF_NODE": { "OPT_USE": false }
      },
      "CONV_CRITERIA": {
        "WORK": { "OPT_USE": true, "VALUE": 0.001 }
      }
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

def update_nonlinear_control_m1_arc():
    payload = {
        "Assign": {
            "1": {
                "LC_SCOPE": "ALL",
                "NONLINEAR_TYPE": "GEOM_MATL",
                "ITER_METHOD": "ARC",           # Arc Length 방식
                "LOAD_STEPS": {
                    "STEP_MODE": "AUTO",
                    "NUMBER_STEPS": 20,
                    "OUTPUT": "LAST",
                    "MIN_ARC_RATIO": 0.25,
                    "MAX_ARC_RATIO": 4,
                    "MAX_ARC_INCREMENTS": 100
                },
                "CONV_CRITERIA": {
                    "DISP": {"OPT_USE": True, "VALUE": 0.001},
                    "LOAD": {"OPT_USE": True, "VALUE": 0.001}
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/NLCT-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Nonlinear Control (Hyper-S, Arc) updated:", resp.json())

update_nonlinear_control_m1_arc()
```

---

## 17. /db/STCT — Construction Stage Analysis Control Data（施工階段分析控制資料）<a id="db-stct"></a>

定義施工階段（Construction Stage）分析控制資料。所用參數隨分析類型（`iINC_NLA`：線性/非線性/材料非線性）和階段選項（`iNLA_TYPE`：獨立/累加）而不同。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/STCT` | 創建 |
| GET | `{base_url}/db/STCT` | 查詢 |
| PUT | `{base_url}/db/STCT/{id}` | 修改 |
| DELETE | `{base_url}/db/STCT/{id}` | 刪除 |

### 參數 — 通用 / 核心

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最終階段選項 · 最後階段: true · 其他階段: false | `"bLAST_FINAL"` | Boolean | false | Optional |
| 2 | 施工階段名稱 · "bLAST_FINAL" 為 false 時 | `"FINAL_STAGE"` | String | - | **Required** |
| 3 | 分析類型 · 線性分析: 0 · 非線性分析 ¹⁾: 1 · 材料非線性分析 ¹⁾: 2 | `"iINC_NLA"` | Integer | 0 | Optional |
| 4 | 階段選項 · 獨立階段: 0 · 累加階段: 1 | `"iNLA_TYPE"` | Integer | 0 | Optional |

> **¹⁾** 非線性/材料非線性分析為 MIDAS Civil NX 專用。

### 參數 — Erection Load（C.S. 輸出用恆載分類）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 6 | 施工階段的架設載重（Erection Load） | `"vEREC"` | Array [Object] | Empty | Optional |
| (1) | 架設載重狀況名稱 | `"LTYPECC"` | String | - | Required |
| (2) | C.S 載重類型 ⁴⁾ | `"EREC"` | String | - | Required |
| (3) | 載重狀況名稱列表 | `"vLCNAME"` | Array [String] | - | Required |
| 8 | 格柵模型的二次恆載效應 ᴶ⁾ | `"bSDLE"` | Boolean | false | Optional |
| 9 | 載重狀況名稱列表（格柵分析載重）ᴶ⁾ | `"vSDLE"` | Array [String] | - | Required |

> ᴶ⁾ = 僅限 MIDAS Civil NX JP 版本 ([jp_only.json](.././jp_only.json))

> **⁴⁾ `EREC` 值列表**（Erection Load Type for C.S.）：Dead Load: `"D"` / Dead Load of Component and Attachments: `"DC"` / Dead Load of Wearing Surfaces and Utilities: `"DW"` / Earth Pressure: `"EP"` / Live Load: `"L"` / Wind Load on Structure: `"W"` / Temperature: `"T"` / Temperature Gradient: `"TPG"` / Earthquake: `"E"` / Erection Load: `"ER"`。
>
> ⚠️ **2026-08-25 確認：** `bSDLE`/`vSDLE`（第 9 項）以及 `EREC` 的值列表（腳註 ⁴⁾）此前文檔中沒有 — `bSDLE`/`vSDLE` 在 STCT-M1 一節中已有，但 STCT 正文一節中遺漏了（文章 id `35990281053465`）。

### 參數 — Cable-Pretension / Initial Force Control

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 7 | [- 索預張力控制] 索預張力類型 · 內力: "INTERNAL" · 外力: "EXTERNAL" | `"CPFC"` | String | "INTERNAL" | Optional |
| - | [- 索預張力控制] 外力類型 · 疊加: false · 替換: true | `"bEXT_REPL"` | Boolean | false | Optional |
| 8 | 將最終階段構件內力轉換為後續 C.S 的初始內力 | `"bCONV"` | Boolean | false | Optional |
| 9 | 桁架（`bCONV` 為 true 時） | `"bTRUSS"` | Boolean | false | Optional |
| 10 | 梁（`bCONV` 為 true 時） | `"bBEAM"` | Boolean | false | Optional |
| 11 | 將索單元轉換為後續 C.S 的等效桁架 | `"bCHANGE_CABLE"` | Boolean | false | Optional |
| 12 | 對 C.S 施加初始構件內力 | `"bAPPLY_IMF"` | Boolean | false | Optional |

### 參數 — Initial Displacement / Camber / 其他

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| - | [- C.S. 初始位移] 已架設結構的初始切向位移 | `"bITD"` | Boolean | false | Optional |
| - | 初始切向位移類型（全部: `"ALL"` / 結構群組: `"GROUP"`） | `"ITD"` | String | "ALL" | Optional |
| - | [- C.S. 初始位移] 初始切向位移的結構群組名稱 · "ITD" 為 "GROUP" 時 | `"GROUP"` | String | - | **Required** |
| - | [- C.S. 初始位移] 強制安裝力控制（Lack-of-Fit Force Control） | `"bLFFC"` | Boolean | false | Optional |
| - | [- C.S. 初始位移] 結構群組名稱 · "bLFFC" 為 True 時 | `"LFFGR"` | String | - | **Required** |
| - | 對 C.S. 施加預拱度位移 | `"bCAMBER"` | Boolean | false | Optional |
| - | 計算框架的同時內力 | `"bCALC_CFF"` | Boolean | false | Optional |
| - | 計算組合斷面各部分的輸出 | `"bCALC_CSP"` | Boolean | false | Optional |
| - | 自約束內力與應力 | `"bSELFCONS"` | Boolean | false | Optional |
| - | 保存施工階段輸出 | `"bSAVE_OCS"` | Boolean | false | Optional |
| - | [- 後張法傳遞長度區應力折減] 後張法傳遞長度區應力折減 | `"bSD"` | Boolean | false | Optional |
| - | [- 後張法傳遞長度區應力折減] 應力折減方法 · 線性插值: 0 · 常應力: 1 | `"iSDOPT"` | Integer | 0 | Optional |
| - | [- 後張法傳遞長度區應力折減] 常數類型的比值 · "iSDOPT" 為 1 時 | `"SDCONST"` | Number | 0 | Optional |
| - | 梁斷面特性選項（常數: 0 / 隨鋼束變化: 1） | `"iBSC"` | Integer | 0 | Optional |

> ⚠️ **2026-08-25 確認：** `iBSC` 此前文檔中被錯誤標註為“Bi-Section Control”（二分法疊代控制），但原文表中為“Beam Section Property Option”（梁斷面特性變更方式，0=Constant/1=Change with Tendon），是完全不同的概念 — 與二分法相關的控制由另外的 `BSSTEP`/`ADSTEP`（下方 Nonlinear Analysis 一節）負責。`ITD` 預設值也由 `-` 更正為 `"ALL"`，`GROUP`/`LFFGR` 分别更正為有條件的 Required（文章 id `35990281053465`）。

### 參數 — 線性與獨立階段

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 5 | 包含 P-Delta 效應 ²⁾ | `"bINC_PDL"` | Boolean | false | Optional |
| - | 疊代次數 | `"iITER"` | Integer | - | **Required** |
| - | 收斂容差 | `"TOL"` | Number | - | **Required** |

### 參數 — 非線性分析（`iINC_NLA` = 1 或 2）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| - | 載重步數 | `"iLSTEP"` | Integer | - | **Required** |
| - | 每個載重步的最大疊代次數 | `"iMAXITER"` | Integer | - | **Required** |
| - | 收斂失敗 | `"CF"` | Boolean | - | - |
| - | 單個載重步的最大二分級數 | `"BSSTEP"` | Integer | - | - |
| - | 最大允許發散步數 | `"ADSTEP"` | Integer | - | - |
| - | 考慮能量範數 | `"bENEG"` | Boolean | false | Optional |
| - | 能量範數 | `"EV"` | Number | - | **Required** |
| - | 考慮位移範數 | `"bDISP"` | Boolean | false | Optional |
| - | 位移範數 | `"DV"` | Number | - | **Required** |
| - | 考慮力範數 | `"bFORC"` | Boolean | false | Optional |
| - | 力範數 | `"FV"` | Number | - | **Required** |
| - | 包含平衡單元節點力 | `"bIEMF"` | Boolean | false | Optional |

### 參數 — 時間相關效應（累加階段，`iNLA_TYPE` = 1）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| - | 包含時間相關效應 | `"bINC_TDE"` | Boolean | false | Optional |
| - | 潛變與乾縮 | `"bCNS"` | Boolean | false | Optional |
| - | 類型 · 潛變: "CREEP" · 乾縮: "SHRINK" · 潛變與乾縮: "BOTH" | `"TYPE"` | String | - | **Required** |
| - | 疊代次數 | `"iITER_CR"` | Integer | - | **Required** |
| - | 潛變容差 | `"TOL_CR"` | Number | 0 | Optional |
| - | 僅使用使用者潛變係數 | `"bOUCC"` | Boolean | false | Optional |
| - | 潛變內部時間步 | `"bITS"` | Boolean | false | Optional |
| - | 時間步 | `"iITS"` | Integer | - | Required |
| - | 大時間間隔時自動生成時間步 | `"bATS"` | Boolean | false | Optional |
| - | 時間間隔步數（T>10 / >100 / >1000 / >5000 / >10000） | `"iT10"` / `"iT100"` / `"iT1K"` / `"iT5K"` / `"iT10K"` | Integer | - | Optional |
| - | 鋼束張拉損失效應（潛變與乾縮） | `"bTTLE_CS"` | Boolean | false | Optional |
| - | 考慮鋼筋約束效應 | `"bRCE"` | Boolean | false | Optional |
| - | 抗壓強度變化 | `"bVAR"` | Boolean | false | Optional |
| - | 鋼束張拉載重效應（彈性縮短） | `"bTTLE_ES"` | Boolean | false | Optional |
| - | 損失選項 · 隨鋼束力變化: 0 · 常數: 1 | `"iTTLE_ES"` | Integer | 0 | Optional |
| - | 對後續 C.S 應用時間相關效應彈性模量 | `"bAPPLY_ELA"` | Boolean | false | Optional |

> ⚠️ **2026-08-25 確認：** `TOL_CR` 預設值由 `-` 更正為 `0`；`iITS` 在原文表中是與 `bITS` 分開的獨立行並標為 Required（此前將 `bITS`/`iITS` 合併成一行並錯誤記為 `-`/Optional），已予更正（文章 id `35990281053465`）。

### Request Body — Linear Analysis and Independent Stage

```json
{
  "Assign": {
    "1": {
      "bLAST_FINAL": false,
      "FINAL_STAGE": "CS1",
      "iINC_NLA": 0,
      "iNLA_TYPE": 0,
      "bINC_PDL": true,
      "iITER": 30,
      "TOL": 0.01,
      "vEREC": [
        { "LTYPECC": "Erection Load 1", "EREC": "D", "vLCNAME": ["A", "B"] },
        { "LTYPECC": "Erection Load 2", "EREC": "DC", "vLCNAME": ["C"] }
      ],
      "CPFC": "EXTERNAL",
      "bCONV": true,
      "bTRUSS": true,
      "bBEAM": true,
      "bCHANGE_CABLE": true,
      "bAPPLY_IMF": true,
      "bCAMBER": true,
      "bSD": true,
      "iSDOPT": 1,
      "SDCONST": 1,
      "iBSC": 0
    }
  }
}
```

### Request Body — Nonlinear Analysis and Accumulative Stage

```json
{
  "Assign": {
    "1": {
      "bLAST_FINAL": false,
      "FINAL_STAGE": "CS1",
      "iINC_NLA": 1,
      "iNLA_TYPE": 1,
      "iLSTEP": 1,
      "iMAXITER": 30,
      "CF": false,
      "BSSTEP": 5,
      "ADSTEP": 3,
      "bENEG": false, "EV": 0.01,
      "bDISP": true, "DV": 0.01,
      "bFORC": false, "FV": 0.01,
      "bINC_TDE": true,
      "bCNS": true,
      "TYPE": "BOTH",
      "iITER_CR": 5,
      "TOL_CR": 0.01,
      "bTTLE_CS": true,
      "bRCE": false,
      "bVAR": true,
      "bTTLE_ES": true,
      "iTTLE_ES": 0,
      "bAPPLY_ELA": false,
      "bOUCC": false,
      "bITS": false,
      "iITS": 2,
      "bATS": true,
      "iT10": 2, "iT100": 5, "iT1K": 7, "iT5K": 10, "iT10K": 20,
      "CPFC": "EXTERNAL",
      "bEXT_REPL": true,
      "bCONV": true,
      "bTRUSS": true,
      "bBEAM": true,
      "bCHANGE_CABLE": true,
      "bITD": true,
      "ITD": "GROUP",
      "GROUP": "Strt Group 1",
      "bLFFC": true,
      "LFFGR": "Strt Group 1",
      "bCAMBER": true,
      "iBSC": 1,
      "bCALC_CFF": true,
      "bCALC_CSP": true,
      "bSELFCONS": true,
      "bSAVE_OCS": false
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

def set_construction_stage_control():
    payload = {
        "Assign": {
            "1": {
                "bLAST_FINAL": False,
                "FINAL_STAGE": "CS1",   # 대상 시공단계
                "iINC_NLA": 0,          # 선형 해석
                "iNLA_TYPE": 1,         # 누가 단계 (시간의존효과 고려)
                "bINC_PDL": True,
                "iITER": 30,
                "TOL": 0.01,
                "bINC_TDE": True,       # 시간의존효과 포함
                "bCNS": True,           # 크리프 & 건조수축
                "TYPE": "BOTH",
                "iITER_CR": 5,
                "TOL_CR": 0.01,
                "CPFC": "EXTERNAL",     # 케이블 프리텐션: 외력
                "bCONV": True, "bTRUSS": True, "bBEAM": True,
                "bCHANGE_CABLE": True,
                "bCAMBER": True
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/STCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Construction Stage Control set:", resp.json())

set_construction_stage_control()
```

---

## 18. /db/STCT-M1 — Construction Stage Analysis Control Data (Hyper-S)（施工階段分析控制資料 (Hyper-S)）<a id="db-stct-m1"></a>

用于 Hyper-S (MEC) 求解器的施工階段分析控制。按功能重構為嵌套物件（`ANAL_TYPE`、`RESTART_CS_ANAL`、`ERECTION_LOAD`、`TIME_DEP_CONTROL`、`CABLE_CONTROL`、`INITIAL_CONTROL`、`INITIAL_DISP`、`STRESS_DECREASE`）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| GET | `{base_url}/db/STCT-M1` | 查詢 |
| PUT | `{base_url}/db/STCT-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/STCT-M1/{id}` | 刪除 |

### 參數 — 頂層

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 最終階段 | `"bLAST_FINAL"` | Boolean | true | **Required** |
| 2 | 分析類型物件 | `"ANAL_TYPE"` | Object | - | Optional |
| 3 | [bLAST_FINAL = false 時] 重啟施工階段分析 | `"RESTART_CS_ANAL"` | Object | - | Optional |
| 4 | C.S. 輸出中需與恆載區分的載重狀況 | `"ERECTION_LOAD"` | Array [Object] | - | Optional |
| 5 | 格柵模型的二次恆載效應 / 載重狀況名稱列表 | `"bSDLE"` / `"vSDLE"` | Boolean / Array [String] | false / - | Optional（`vSDLE` 在 `bSDLE` 為 true 時為 **Required**） |
| 6 | 時間相關控制 | `"TIME_DEP_CONTROL"` | Object | - | Optional |
| 7 | 索預張力控制 | `"CABLE_CONTROL"` | Object | - | Optional |
| 8 | 初始內力控制 | `"INITIAL_CONTROL"` | Object | - | Optional |
| 9 | C.S. 初始位移 | `"INITIAL_DISP"` | Object | - | Optional |
| 10 | 考慮後張法傳遞長度區的應力折減 | `"STRESS_DECREASE"` | Object | - | Optional |
| 11 | 梁斷面特性選項（常數: 0 / 隨鋼束變化: 1） | `"iBSC"` | integer (enum) | 1 | Optional |
| 12 | 框架輸出 | `"FRAME_OUTPUT"` | Object | - | Optional |
| 13 | 保存目前階段輸出（梁/桁架） | `"bSAVE_OCS"` | Boolean | false | Optional |
| 14 | NONL_CONTROL | `"NONL_CONTROL"` | Object | - | Optional |

> ⚠️ **2026-08-25 確認：** `iBSC`/`FRAME_OUTPUT`/`bSAVE_OCS`/`NONL_CONTROL` 這 4 個字段整體遺漏。尤其是 `iBSC` 雖與舊版 `STCT`（第 17 節）同名，但**預設值不同**（STCT 為 0，STCT-M1 為 1）（文章 id `57053813627673`）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `NONL_CONTROL` 預設值（文檔 `-`，官方表 `[object Object]`）— 官方表預設值欄將物件值顯示為 `[object Object]`。

### 參數 — ANAL_TYPE 物件

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"iINC_NLA"` | integer (enum) | 分析類型（Linear: 0 / Geometric Nonlinear: 1 / Material Nonlinear: 2 / Geometric+Material Nonlinear: 3） |
| `"iNLA_TYPE"` | integer (enum) | 階段選項（Independent: 0 / Accumulative: 1）— `iINC_NLA`=2 或 3 時僅允許 `iNLA_TYPE`=1 |
| `"bIEMF"` | Boolean | Include Equilibrium Element Nodal Forces（僅當 `iINC_NLA`=1 且 `iNLA_TYPE`=0 時） |
| `"bINC_PDL"` | Boolean | Include P-Delta Effect（僅當 `iINC_NLA`=0 時） |
| `"bINC_TDE"` | Boolean | Include Time Dependent Effect（僅當 `iNLA_TYPE`=1 且 `iINC_NLA`∈{0,1} 時） |

> ⚠️ **2026-08-25 確認：** `iINC_NLA` 新增了第 4 個值（3 = 同時考慮 Geometric+Material Nonlinear），`bIEMF` 也整體遺漏（文章 id `57053813627673`）。

### 參數 — RESTART_CS_ANAL 物件

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"OPT_USE"` | Boolean | 是否使用 Restart 分析 |
| `"RESTART_STAGE"` | array | Restart 目標施工階段列表 |

### 參數 — ERECTION_LOAD 項

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"LTYPECC"` | String | 架設載重狀況名稱 |
| `"EREC"` | string (enum) | Load Type for C.S（`"D"`、`"W"` 等） |
| `"vLCNAME"` | array | 載重狀況名稱列表 |

### 參數 — TIME_DEP_CONTROL 物件

| Key | 值類型 | 說明 |
|-----|------------|-------------|
| `"CREEP_SHRINKAGE"` | Object | 潛變·乾縮設置 |
| `"CREEP_SHRINKAGE.OPT_USE"` | Boolean | 是否使用 |
| `"CREEP_SHRINKAGE.TYPE"` | string (enum) | (`"CREEP"`/`"SHRINKAGE"`/`"BOTH"`) |
| `"CREEP_SHRINKAGE.bOUCC"` | Boolean | 僅使用使用者潛變係數 |
| `"CREEP_SHRINKAGE.INTERNAL_STEP"` | Object | `{ "OPT_USE": bool, "iITS": int }` |
| `"CREEP_SHRINKAGE.AUTO_TIME_STEP"` | Object | `{ "OPT_USE": bool, "iT10","iT100","iT1K","iT5K","iT10K": int }` |
| `"CREEP_SHRINKAGE.bTTLE_CS"` | Boolean | 鋼束張拉損失效應 |
| `"CREEP_SHRINKAGE.bRCE"` | Boolean | 鋼筋約束效應 |
| `"bVAR"` | Boolean | 抗壓強度變化 |
| `"bAPPLY_ELA"` | Boolean | 對後續 C.S 應用時間相關彈性模量 |
| `"bTTLE_ES"` / `"iTTLE_ES"` | Boolean / Integer | 鋼束張拉損失（彈性縮短）/ 類型 |

> ⚠️ **2026-08-25 確認：** `CREEP_SHRINKAGE.TYPE` 的第二個 enum 值與舊版 `STCT`（第 17 節）中的 `"SHRINK"` 不同，在 STCT-M1 中寫作 **`"SHRINKAGE"`** — 原文 JSON Schema 和 Specifications 表兩處均一致確認（文章 id `57053813627673`）。此前文檔與 STCT 相同，被錯誤地寫成 `"SHRINK"`。

### 參數 — NONL_CONTROL 物件（`iINC_NLA` ≠ 0 時使用 — 對應舊版 `NLCT`/`NLCT-M1`）

| Key | 值類型 | 預設值 | 說明 |
| --- | --- | --- | --- |
| `"iLSTEP"` | integer | - | 增量步數 |
| `"INTOUT"` | string (enum) | "LAST" | 中間輸出請求 |
| `"ADVANCED"` | Object | - | 高級設置 — 下級 `USE_DEF_SETTINGS`（Boolean，Required，預設 true）/`STIFF_UPD_SCHEME`（Integer enum 0=Custom·1=Full Newton-Raphson·2=Initial Stiffness，`USE_DEF_SETTINGS=false` 時）/`ITER_BEF_UPDATE`（Integer，僅 `STIFF_UPD_SCHEME=0` 時）/`TERMINATE_ON_FAIL_CONV`（Boolean）/`MAX_ITER_INCREMENT`（Integer）/`MAX_BISECT_LEVEL`（Integer）/`SMART_BISECT`（Boolean）/`DIVERG_THRESH`（Number）/`ENABLE_LINE_SEARCH`（Boolean，預設 true）/`LINE_SEARCH`（Object，`ENABLE_LINE_SEARCH=true` 時必填 — 下級 `OPT_USE`（Boolean,Required）/`LINE_SEARCH_TYPE`（enum `"AUTO"`/`"USER"`，預設 AUTO）/`MAX_LN_SRCH_ITER`（Integer，`LINE_SEARCH_TYPE="USER"` 時）/`LN_SEARCH_TOL`（Number，同上）） |
| `"DISP"`/`"LOAD"`/`"WORK"` | Object | - | 位移/載重/功收斂准則 — 各自下級 `OPT_USE`（Boolean，Required，預設 false）/`VALUE`（Number >0，`OPT_USE=true` 時必填） |

> `ADVANCED` 的 Key 名稱與 §16 `NLCT-M1` 的 `ADVANCED` 物件（`STIFF_UPDATE_SCHEME`/`ITER_BEFORE_STIFF_UPDATE`/…，字符串 enum）相似，但**名稱和類型都不同**（STCT-M1 為 `STIFF_UPD_SCHEME`/`ITER_BEF_UPDATE`/… 及整數 enum，`LINE_SEARCH` 也是嵌套物件）— 即使是同一概念，各端點的序列化方式也不同，請勿混用（文章 id `57053813627673`）。

### 參數 — 其餘物件

| Object | Key | 值類型 | 說明 |
|--------|-----|------------|-------------|
| `CABLE_CONTROL` | `"CPFC"` | string (enum) | 索預張力類型（`"INTERNAL"`/`"EXTERNAL"`） |
| `CABLE_CONTROL` | `"bEXT_REPL"` | Boolean | External Force Replace |
| `INITIAL_CONTROL` | `"bCONV"` | Boolean | Convert Final Stage Forces to Initial Forces |
| `INITIAL_CONTROL` | `"bTRUSS"` / `"bBEAM"` | Boolean | 桁架 / 梁 |
| `INITIAL_CONTROL` | `"bCHANGE_CABLE"` | Boolean | Change Cable to Equivalent Truss |
| `INITIAL_CONTROL` | `"bAPPLY_IMF"` | Boolean | 對 C.S 施加初始構件內力 |
| `INITIAL_DISP` | `"ITD_CONTROL"` | Object | `{ "OPT_USE", "ITD", "GROUP", "LFFC_OPT_USE", "LFFGR" }` |
| `INITIAL_DISP` | `"bCAMBER"` | Boolean | Apply Camber Displacement |
| `STRESS_DECREASE` | `"OPT_USE"` / `"iSDOPT"` / `"SDCONST"` | Boolean / Integer / Number | Stress Decrease 使用 / 選項 / 常數 |

### Request Body (PUT)

```json
{
  "Assign": {
    "1": {
      "bLAST_FINAL": true,
      "ANAL_TYPE": {
        "iINC_NLA": 0,
        "iNLA_TYPE": 1,
        "bINC_PDL": true,
        "bINC_TDE": true
      },
      "RESTART_CS_ANAL": {
        "OPT_USE": true,
        "RESTART_STAGE": ["CS1", "CS2"]
      },
      "ERECTION_LOAD": [
        { "LTYPECC": "Erection Dead Load", "EREC": "D", "vLCNAME": ["Self Weight", "Deck Concrete"] },
        { "LTYPECC": "Erection Wind Load", "EREC": "W", "vLCNAME": ["Wind Load"] }
      ],
      "bSDLE": true,
      "vSDLE": ["Grid Dead Load", "Grid Wearing Surface"],
      "TIME_DEP_CONTROL": {
        "CREEP_SHRINKAGE": {
          "OPT_USE": true,
          "TYPE": "BOTH",
          "bOUCC": false,
          "INTERNAL_STEP": { "OPT_USE": true, "iITS": 5 },
          "AUTO_TIME_STEP": {
            "OPT_USE": true,
            "iT10": 2, "iT100": 5, "iT1K": 10, "iT5K": 20, "iT10K": 30
          },
          "bTTLE_CS": true,
          "bRCE": true
        },
        "bVAR": true,
        "bAPPLY_ELA": true,
        "bTTLE_ES": true,
        "iTTLE_ES": 0
      },
      "CABLE_CONTROL": {
        "CPFC": "EXTERNAL",
        "bEXT_REPL": true
      },
      "INITIAL_CONTROL": {
        "bCONV": true,
        "bTRUSS": true,
        "bBEAM": true,
        "bCHANGE_CABLE": true,
        "bAPPLY_IMF": true
      },
      "INITIAL_DISP": {
        "ITD_CONTROL": {
          "OPT_USE": true,
          "ITD": "GROUP",
          "GROUP": "Erected Structure Group",
          "LFFC_OPT_USE": true,
          "LFFGR": "Lack of Fit Group"
        },
        "bCAMBER": true
      },
      "STRESS_DECREASE": {
        "OPT_USE": true,
        "iSDOPT": 1,
        "SDCONST": 1
      },
      "iBSC": 1,
      "FRAME_OUTPUT": {
        "bCALC_CFF": true,
        "bCALC_CSP": true,
        "bSELFCONS": true
      },
      "bSAVE_OCS": true,
      "NONL_CONTROL": {
        "iLSTEP": 10,
        "INTOUT": "EVERY",
        "ADVANCED": {
          "USE_DEF_SETTINGS": false,
          "STIFF_UPD_SCHEME": 0,
          "ITER_BEF_UPDATE": 3,
          "TERMINATE_ON_FAIL_CONV": true,
          "MAX_ITER_INCREMENT": 30,
          "MAX_BISECT_LEVEL": 5,
          "SMART_BISECT": true,
          "DIVERG_THRESH": 10,
          "ENABLE_LINE_SEARCH": true,
          "LINE_SEARCH": {
            "OPT_USE": true,
            "LINE_SEARCH_TYPE": "USER",
            "MAX_LN_SRCH_ITER": 5,
            "LN_SEARCH_TOL": 0.8
          }
        },
        "DISP": { "OPT_USE": true, "VALUE": 0.001 },
        "LOAD": { "OPT_USE": true, "VALUE": 0.001 },
        "WORK": { "OPT_USE": true, "VALUE": 0.000001 }
      }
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

def update_construction_stage_control_m1():
    payload = {
        "Assign": {
            "1": {
                "bLAST_FINAL": True,
                "ANAL_TYPE": {
                    "iINC_NLA": 0,       # 선형
                    "iNLA_TYPE": 1,      # 누가 단계
                    "bINC_PDL": True,
                    "bINC_TDE": True     # 시간의존효과
                },
                "ERECTION_LOAD": [
                    {"LTYPECC": "Erection Dead Load", "EREC": "D",
                     "vLCNAME": ["Self Weight", "Deck Concrete"]}
                ],
                "TIME_DEP_CONTROL": {
                    "CREEP_SHRINKAGE": {
                        "OPT_USE": True,
                        "TYPE": "BOTH",
                        "bOUCC": False,
                        "INTERNAL_STEP": {"OPT_USE": True, "iITS": 5},
                        "AUTO_TIME_STEP": {
                            "OPT_USE": True,
                            "iT10": 2, "iT100": 5, "iT1K": 10,
                            "iT5K": 20, "iT10K": 30
                        },
                        "bTTLE_CS": True,
                        "bRCE": True
                    },
                    "bVAR": True,
                    "bAPPLY_ELA": True,
                    "bTTLE_ES": True,
                    "iTTLE_ES": 0
                },
                "CABLE_CONTROL": {"CPFC": "EXTERNAL", "bEXT_REPL": True},
                "INITIAL_CONTROL": {
                    "bCONV": True, "bTRUSS": True, "bBEAM": True,
                    "bCHANGE_CABLE": True, "bAPPLY_IMF": True
                },
                "iBSC": 1,               # Change with Tendon
                "FRAME_OUTPUT": {
                    "bCALC_CFF": True,
                    "bCALC_CSP": True,
                    "bSELFCONS": True
                },
                "bSAVE_OCS": True,
                "NONL_CONTROL": {        # iINC_NLA != 0 일 때 사용 (레거시 NLCT/NLCT-M1 대응)
                    "iLSTEP": 10,
                    "INTOUT": "EVERY",
                    "ADVANCED": {
                        "USE_DEF_SETTINGS": False,
                        "STIFF_UPD_SCHEME": 0,       # Custom
                        "ITER_BEF_UPDATE": 3,
                        "TERMINATE_ON_FAIL_CONV": True,
                        "MAX_ITER_INCREMENT": 30,
                        "MAX_BISECT_LEVEL": 5,
                        "SMART_BISECT": True,
                        "DIVERG_THRESH": 10,
                        "ENABLE_LINE_SEARCH": True,
                        "LINE_SEARCH": {
                            "OPT_USE": True,
                            "LINE_SEARCH_TYPE": "USER",
                            "MAX_LN_SRCH_ITER": 5,
                            "LN_SEARCH_TOL": 0.8
                        }
                    },
                    "DISP": {"OPT_USE": True, "VALUE": 0.001},
                    "LOAD": {"OPT_USE": True, "VALUE": 0.001},
                    "WORK": {"OPT_USE": True, "VALUE": 0.000001}
                }
            }
        }
    }
    resp = requests.put(f"{BASE_URL}/db/STCT-M1/1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Construction Stage Control (Hyper-S) updated:", resp.json())

update_construction_stage_control_m1()
```

---

## 19. /db/BCCT — Boundary Change Assignment（邊界變更分配）<a id="db-bcct"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `vBG` 類型（文檔 `Array [String]`，官方表 `String`）— 官方文章 35736960800281 請求範例「Boundary Change Assignment」中的 `Assign.1.vBOUNDARY.vBG` 使用 `["BG1","BG2"]`（array）。

定義邊界變更（Boundary Change）分配資料。選擇要變更的邊界資料種類（支承/彈簧/連接/勁度係數/端部釋放等），並指定邊界群組組合（`vBOUNDARY`）以及按分析/載重狀況的應用（`vLOADANAL`）。

> `bWSSF`、`bESSF` 等部分項目可能僅適用于 Civil NX 或 Gen NX。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/BCCT` | 創建 |
| GET | `{base_url}/db/BCCT` | 查詢 |
| PUT | `{base_url}/db/BCCT/{id}` | 修改 |
| DELETE | `{base_url}/db/BCCT/{id}` | 刪除 |

### 參數 — 資料選擇標誌

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 支承 | `"bSPT"` | Boolean | false | Optional |
| 2 | 點彈簧支承 | `"bSPR"` | Boolean | false | Optional |
| 3 | 一般彈簧支承 | `"bGSPR"` | Boolean | false | Optional |
| 4 | 更改一般連接特性 | `"bCGLINK"` | Boolean | false | Optional |
| 5 | 斷面勁度折減係數 | `"bSSSF"` | Boolean | false | Optional |
| 6 | 板勁度折減係數 | `"bPSSF"` | Boolean | false | Optional |
| 7 | 梁端釋放 | `"bRLS"` | Boolean | false | Optional |
| 8 | 牆勁度折減係數 | `"bWSSF"` | Boolean | false | Optional |
| 9 | 單元勁度比例係數 | `"bESSF"` | Boolean | false | Optional |
| 12 | 按邊界群組組合約束與指定位移 / 沉陷相關的自由度 | `"bCDOF"` | Boolean | false | Optional |

### 參數 — Boundary List（`vBOUNDARY`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 10 | 邊界列表 · 以物件形式輸入資料 | `"vBOUNDARY"` | Array [Object] | - | **Required** |
| (1) | 邊界群組組合名稱 | `"BGCNAME"` | String | - | Required |
| (2) | 邊界群組列表 | `"vBG"` | Array [String] | - | Required |

### 參數 — Load Cases & Analysis List（`vLOADANAL`）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 11 | 載重狀況與分析列表 | `"vLOADANAL"` | Array [Object] | - | Optional |
| (1) | 載重狀況與分析 · 靜力載重狀況: "ST" · 未列出的分析類型: "ULAT" · 時程/反應譜分析/特徵值: "THRSEV" · 時程非線性靜力分析: "THNS" · Pushover 分析: "PO" · 移動載重分析: "MV" · 沉陷分析: "SM" | `"TYPE"` | String | - | **Required** |
| (2) | 邊界群組組合名稱 | `"BGCNAME"` | String | - | **Required** |
| (3) | 靜力載重狀況 | `"LCNAME"` | String | - | Required |

**`vLOADANAL.TYPE` 值：**

| 值 | 說明 |
|-------|-------------|
| `"ST"` | 靜力載重狀況 |
| `"ULAT"` | 未列出的分析類型 |
| `"THRSEV"` | 時程 / 反應譜分析 / 特徵值 |
| `"THNS"` | 時程非線性靜力分析 |
| `"PO"` | Pushover 分析 |
| `"MV"` | 移動載重分析 |
| `"SM"` | 沉陷分析 |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "bSPT": true,
      "bSPR": true,
      "bGSPR": false,
      "bCGLINK": false,
      "bSSSF": true,
      "bPSSF": false,
      "bRLS": true,
      "bCDOF": false,
      "vBOUNDARY": [
        { "BGCNAME": "BGL1", "vBG": ["BG1", "BG2"] }
      ],
      "vLOADANAL": [
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC1" },
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC2" },
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC3" },
        { "TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC4" }
      ]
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

def set_boundary_change():
    payload = {
        "Assign": {
            "1": {
                "bSPT": True,      # 지점
                "bSPR": True,      # 점 스프링
                "bGSPR": False,
                "bCGLINK": False,
                "bSSSF": True,     # 단면강성 스케일계수
                "bPSSF": False,
                "bRLS": True,      # 보 단부해제
                "bCDOF": False,
                "vBOUNDARY": [
                    {"BGCNAME": "BGL1", "vBG": ["BG1", "BG2"]}
                ],
                "vLOADANAL": [
                    {"TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC1"},
                    {"TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "LC2"}
                ]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BCCT", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Boundary Change Assignment set:", resp.json())

set_boundary_change()
```

---

## 20. /db/BCGD-M1 — Define Boundary Combination (Hyper-S)（定義邊界群組合 (Hyper-S)）<a id="db-bcgd-m1"></a>

用于 Hyper-S (MEC) 求解器，定義邊界群組組合（Boundary Group Combination）。指定組合名稱和要包含的邊界群組列表。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/BCGD-M1` | 創建邊界群組合 |
| GET | `{base_url}/db/BCGD-M1` | 查詢 |
| PUT | `{base_url}/db/BCGD-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/BCGD-M1/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 邊界群組合名稱 | `"BCG_NAME"` | String | - | **Required** |
| 2 | 邊界群組列表 | `"GROUP_LIST"` | array | - | **Required** |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "BCG_NAME": "Support_BCG",
      "GROUP_LIST": ["Fixed_Support", "Elastic_Link"]
    },
    "2": {
      "BCG_NAME": "Stage_BCG",
      "GROUP_LIST": ["Stage1_Boundary", "Stage2_Boundary", "Stage3_Boundary"]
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

def define_boundary_combination():
    payload = {
        "Assign": {
            "1": {
                "BCG_NAME": "Support_BCG",   # 조합 이름 (1~20자)
                "GROUP_LIST": ["Fixed_Support", "Elastic_Link"]
            },
            "2": {
                "BCG_NAME": "Stage_BCG",
                "GROUP_LIST": ["Stage1_Boundary", "Stage2_Boundary", "Stage3_Boundary"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BCGD-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Boundary Combination defined:", resp.json())

define_boundary_combination()
```

---

## 21. /db/BCGA-M1 — Assign Boundary Combination (Hyper-S)（分配邊界群組合 (Hyper-S)）<a id="db-bcga-m1"></a>

用于 Hyper-S (MEC) 求解器的邊界群組合分配資料。將邊界群組合（BCGD）分配給分析類型·載重狀況（`BC_ASSIGN`），並指定要應用的邊界變更項（`BC_SELECT`）。

### HTTP 方法

| 方法 | URL | 說明 |
|--------|-----|------|
| POST | `{base_url}/db/BCGA-M1` | 創建邊界群組合分配 |
| GET | `{base_url}/db/BCGA-M1` | 查詢 |
| PUT | `{base_url}/db/BCGA-M1/{id}` | 修改 |
| DELETE | `{base_url}/db/BCGA-M1/{id}` | 刪除 |

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|------------|---------|----------|
| 1 | 將邊界群組合分配給分析與載重狀況 | `"BC_ASSIGN"` | Array [Object] | - | Required |
| (1) | ANAL_TYPE · 靜力載重狀況: ST · 移動載重 (): MV · 靜力模態 (): SM · 特徵值 (): EIGV · 反應譜 (): RS · 線性時程 (): LTH · 非線性時程 (載重狀況 ): NLTH · Pushover (載重狀況 ): PO | `"ANAL_TYPE"` | String (enum) | - | **Required** |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | **Required** |
| (3) | 邊界群組合名稱 | `"BGCNAME"` | String | "" | Optional |
| 2 | 選擇邊界變更所用的邊界條件 | `"BC_SELECT"` | array | - | **Required** |

**`BC_ASSIGN.ANAL_TYPE` 值（enum）：**

| 值 | 說明 |
|-------|-------------|
| `"ST"` | 靜力 |
| `"MV"` | 移動載重 |
| `"SM"` | 沉陷 |
| `"EIGV"` | 特徵值 |
| `"RS"` | 反應譜 |
| `"LTH"` | 線性時程 |
| `"NLTH"` | 非線性時程 |
| `"PO"` | Pushover |

> **有條件必填**：`ANAL_TYPE` 為 `ST`、`NLTH`、`PO` 時，`LCNAME` 為必填。其他分析類型為單一集合分析，因此不需要 `LCNAME`。

**`BC_SELECT` 值（enum）— 要應用的邊界變更項：**

| 值 | 說明 | 值 | 說明 |
|-------|-------------|-------|-------------|
| `"SECF"` | 斷面勁度折減係數 | `"ESSF"` | 單元勁度比例係數 |
| `"EWSF"` | （單元）牆勁度折減係數 | `"PSSF"` | 板勁度折減係數 |
| `"WSSF"` | 牆勁度折減係數 | `"CONS"` | 約束 |
| `"NSPR"` | 點（節點）彈簧支承 | `"GSPR"` | 一般彈簧支承 |
| `"SSPS"` | 面彈簧支承 | `"ELNK"` | 彈性連結 |
| `"RIGD"` | 剛性連結 | `"NLNK"` | 非線性連接 |
| `"CGLP"` | 更改一般連接特性 | `"FRLS"` | 框架（梁）端釋放 |
| `"OFFS"` | 梁偏移 | `"PRLS"` | 板端釋放 |
| `"MCON"` | 多重約束 | | |

### Request Body (POST)

```json
{
  "Assign": {
    "1": {
      "BC_ASSIGN": [
        { "ANAL_TYPE": "ST", "LCNAME": "DL", "BGCNAME": "Support_BCG" },
        { "ANAL_TYPE": "ST", "LCNAME": "LL", "BGCNAME": "Support_BCG" },
        { "ANAL_TYPE": "EIGV", "BGCNAME": "Stage_BCG" }
      ],
      "BC_SELECT": ["SECF", "NSPR", "ELNK", "FRLS"]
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

def assign_boundary_combination():
    payload = {
        "Assign": {
            "1": {
                "BC_ASSIGN": [
                    # Static 해석: LCNAME 필수
                    {"ANAL_TYPE": "ST", "LCNAME": "DL", "BGCNAME": "Support_BCG"},
                    {"ANAL_TYPE": "ST", "LCNAME": "LL", "BGCNAME": "Support_BCG"},
                    # Eigenvalue: LCNAME 불필요
                    {"ANAL_TYPE": "EIGV", "BGCNAME": "Stage_BCG"}
                ],
                # 적용할 경계 변경 항목
                "BC_SELECT": ["SECF", "NSPR", "ELNK", "FRLS"]
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/db/BCGA-M1", json=payload, headers=HEADERS)
    resp.raise_for_status()
    print("Boundary Combination assigned:", resp.json())

assign_boundary_combination()
```

---

## End-to-End 工作流範例<a id="workflow-example"></a>

分析控制資料設置的整體流程：**ACTL → EIGV → PDEL → BUCK → MVCT → NLCT → STCT → BCCT**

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

# Step 1: 메인 제어 데이터
post("/db/ACTL", {"Assign": {
    "1": {"ARDC": True, "ANRC": True, "ITER": 20, "TOL": 0.001,
          "CSECF": False, "TRS": True, "CRBAR": False,
          "BMSTRESS": False, "CLATS": False}
}})

# Step 2: 고유치 해석 (Lanczos)
post("/db/EIGV", {"Assign": {
    "1": {"TYPE": "LANCZOS", "iFREQ": 30, "bMINMAX": False,
          "FRMIN": 0, "FRMAX": 0, "bSTRUM": True}
}})

# Step 3: P-Delta 해석
post("/db/PDEL", {"Assign": {
    "1": {"ITER": 5, "TOL": 1e-05,
          "PDEL_CASES": [{"LCNAME": "DL", "FACTOR": 1.0}]}
}})

# Step 4: 좌굴 해석
post("/db/BUCK", {"Assign": {
    "1": {"MODE_NUM": 5, "OPT_POSITIVE": True,
          "OPT_CONSIDER_AXIAL_ONLY": True,
          "LOAD_FACTOR_FROM": 0, "LOAD_FACTOR_TO": 0,
          "OPT_STURM_SEQ": True,
          "ITEMS": [{"LCNAME": "DL", "FACTOR": 1, "LOAD_TYPE": 1}]}
}})

# Step 5: 이동하중 해석 제어
post("/db/MVCT", {"Assign": {
    "1": {"METHOD": "EXACT", "POINT": "INF", "iIGP": 0, "iIGPN": 3,
          "PLATE": "NODAL", "bSTRCALC": True, "bCONCURRENT": True,
          "bCONCLINK": True, "FRAME": "AXIAL", "bCSTRCALC": True,
          "bREAC": True, "bRG": False, "RGN": "",
          "bDISP": True, "bDG": False, "DGN": "",
          "bFM": True, "bFG": False, "FGN": "",
          "bL": True, "bLG": False, "LGN": ""}
}})

# Step 6: 비선형 해석 제어 (Newton-Raphson)
post("/db/NLCT", {"Assign": {
    "1": {"NONLINEAR_TYPE": "GEOM+MATL", "ITERATION_METHOD": "NEWTON",
          "NUMBER_STEPS": 1, "MAX_ITERATIONS": 30,
          "OPT_ENERGY_NORM": True, "ENERGY_NORM": 0.001,
          "OPT_DISPLACEMENT_NORM": True, "DISPLACEMENT_NORM": 0.001,
          "OPT_FORCE_NORM": True, "FORCE_NORM": 0.001,
          "NEWTON_ITEMS": [{"ITERATION_METHOD": "NEWTON", "LCNAME": "DL",
                            "NUMBER_STEPS": 1, "MAX_ITERATIONS": 30,
                            "LOAD_FACTORS": [1]}]}
}})

# Step 7: 시공단계 해석 제어 (선형, 누가)
post("/db/STCT", {"Assign": {
    "1": {"bLAST_FINAL": True, "iINC_NLA": 0, "iNLA_TYPE": 1,
          "bINC_PDL": True, "iITER": 30, "TOL": 0.01,
          "bINC_TDE": True, "bCNS": True, "TYPE": "BOTH",
          "iITER_CR": 5, "TOL_CR": 0.01, "CPFC": "INTERNAL"}
}})

# Step 8: 경계 변경 할당
post("/db/BCCT", {"Assign": {
    "1": {"bSPT": True, "bSPR": True, "bSSSF": True, "bRLS": True,
          "vBOUNDARY": [{"BGCNAME": "BGL1", "vBG": ["BG1", "BG2"]}],
          "vLOADANAL": [{"TYPE": "ST", "BGCNAME": "BGL1", "LCNAME": "DL"}]}
}})

print("\nAll Analysis Control settings applied successfully.")
```

---

*下一部分：[112_DB_Load_Combinations.md](112_DB_Load_Combinations.md)*
