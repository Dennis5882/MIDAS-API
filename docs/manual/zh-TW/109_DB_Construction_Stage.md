# 109. DB – Construction Stage / Heat of Hydration（施工階段 / 水化熱）

> **非官方參考譯文**，原文為 [109_DB_Construction_Stage.md](../109_DB_Construction_Stage.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

與施工階段 (Construction Stage) 及水化熱 (Heat of Hydration) 相關的資料庫 API。

> **Base URL**
> - MIDAS CIVIL NX : `https://moa-engineers.midasit.com:443/civil`
> - MIDAS GEN NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **認證** : 所有請求頭都要包含 `MAPI-Key: <your-api-key>`

---

## 目錄<a id="contents"></a>

### Construction Stage Loads（施工階段載重）

| # | Endpoint | 說明 |
|---|----------|------|
| 1 | [/db/STAG](#db-stag) | 施工階段定義 |
| 2 | [/db/CSCS](#db-cscs) | 施工階段組合斷面 |
| 3 | [/db/TMLD](#db-tmld) | 施工階段時間載重 |
| 4 | [/db/STBK](#db-stbk) | 非線性施工階段 Set-Back 載重 |
| 5 | [/db/CMCS](#db-cmcs) | 施工階段預拱度 |
| 6 | [/db/CRPC](#db-crpc) | 施工階段潛變係數 |

### Heat of Hydration Loads（水化熱載重）

| # | Endpoint | 說明 |
|---|----------|------|
| 7 | [/db/ETFC](#db-etfc) | 環境溫度函數 |
| 8 | [/db/CCFC](#db-ccfc) | 對流係數函數 |
| 9 | [/db/HECB](#db-hecb) | 單元對流邊界 |
| 10 | [/db/HSPT](#db-hspt) | 指定溫度 |
| 11 | [/db/HSFC](#db-hsfc) | 熱源函數 |
| 12 | [/db/HAHS](#db-hahs) | 熱源分配 |
| 13 | [/db/HPCE](#db-hpce) | 管冷 |
| 14 | [/db/HSTG](#db-hstg) | 水化熱施工階段定義 |
| 15 | [/db/SLER](#db-sler) | 施工階段樓板長期彈性模量比 |

---

## 1. /db/STAG – Define Construction Stage（定義施工階段）<a id="db-stag"></a>

定義施工階段。按階段設置結構群組、邊界群組、載重群組的啟用/鈍化。

### 1-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/STAG` | 查詢全部施工階段 |
| `GET` | `{base_url}/db/STAG/{id}` | 查詢指定 ID 的施工階段 |
| `POST` | `{base_url}/db/STAG` | 創建施工階段 |
| `PUT` | `{base_url}/db/STAG` | 整體修改施工階段 |
| `PUT` | `{base_url}/db/STAG/{id}` | 修改指定 ID 的施工階段 |
| `DELETE` | `{base_url}/db/STAG` | 刪除全部施工階段 |
| `DELETE` | `{base_url}/db/STAG/{id}` | 刪除指定 ID 的施工階段 |

### 1-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 施工階段名稱 | `NAME` | String | - | Required |
| 2 | 施工階段持續時間（天） | `DURATION` | Number | - | Required |
| 3 | 保存結果 – 階段 | `bSV_RSLT` | Boolean | false | Optional |
| 4 | 保存結果 – 追加步 | `bSV_STEP` | Boolean | false | Optional |
| 5 | 是否為材料非線性分析使用載重增量步 | `bLOAD_STEP` | Boolean | false | Optional |
| 6 | 載重增量步數 (bLOAD_STEP=true 時) | `INCRE_STEP` | Integer | - | Required |
| 7 | 追加步列表 | `ADD_STEP` | Array[Number] | Empty | Optional |
| 8 | 結構群組啟用列表 | `ACT_ELEM` | Array[Object] | Empty | Optional |
| (1) | 待啟用的結構群組名稱 | `GRUP_NAME` | String | - | Required |
| (2) | 材齡（天） | `AGE` | Number | 0 | Optional |
| 9 | 結構群組鈍化列表 | `DACT_ELEM` | Array[Object] | Empty | Optional |
| (1) | 待鈍化的結構群組名稱 | `GRUP_NAME` | String | - | Required |
| (2) | 單元力重分配 (%) | `REDIST` | Number | 0 | Optional |
| 10 | 邊界群組啟用列表 | `ACT_BNGR` | Array[Object] | Empty | Optional |
| (1) | 待啟用的邊界群組名稱 | `BNGR_NAME` | String | - | Required |
| (2) | 支承/彈簧位置 (`"DEFORMED"` / `"ORIGINAL"`) | `POS` | String | - | Required |
| 11 | 待鈍化的邊界群組名稱列表 | `DACT_BNGR` | Array[String] | Empty | Optional |
| 12 | 載重群組啟用列表 | `ACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 待啟用的載重群組名稱 | `LOAD_NAME` | String | - | Required |
| (2) | 啟用天數 (`"FIRST"` / `"LAST"` / 數字字符串) | `DAY` | String | `"FIRST"` | Optional |
| 13 | 載重群組鈍化列表 | `DACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 待鈍化的載重群組名稱 | `LOAD_NAME` | String | - | Required |
| (2) | 鈍化天數 (`"FIRST"` / `"LAST"` / 數字字符串) | `DAY` | String | `"FIRST"` | Optional |

### 1-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "CS01",
      "DURATION": 10,
      "bSV_RSLT": true,
      "bSV_STEP": true,
      "bLOAD_STEP": true,
      "INCRE_STEP": 5,
      "ADD_STEP": [5, 8],
      "ACT_ELEM": [
        {"GRUP_NAME": "SG_01", "AGE": 10}
      ],
      "ACT_BNGR": [
        {"BNGR_NAME": "BG_01", "POS": "DEFORMED"}
      ],
      "ACT_LOAD": [
        {"LOAD_NAME": "LG_01", "DAY": "5.000000"}
      ]
    },
    "2": {
      "NAME": "CS02",
      "DURATION": 20,
      "bSV_RSLT": true,
      "bSV_STEP": false,
      "bLOAD_STEP": false,
      "ADD_STEP": [],
      "ACT_ELEM": [
        {"GRUP_NAME": "SG_02", "AGE": 20}
      ],
      "ACT_BNGR": [
        {"BNGR_NAME": "BG_02", "POS": "DEFORMED"}
      ],
      "ACT_LOAD": [
        {"LOAD_NAME": "LG_02", "DAY": "FIRST"}
      ]
    },
    "3": {
      "NAME": "CS03",
      "DURATION": 10,
      "bSV_RSLT": true,
      "bSV_STEP": false,
      "bLOAD_STEP": false,
      "ADD_STEP": [],
      "DACT_ELEM": [
        {"GRUP_NAME": "SG_02", "REDIST": 100}
      ],
      "DACT_BNGR": ["BG_02"],
      "DACT_LOAD": [
        {"LOAD_NAME": "LG_02", "DAY": "FIRST"}
      ]
    }
  }
}
```

### 1-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 3단계 생성 ──────────────────────────────────────────────────────
stages = {
    "Assign": {
        "1": {
            "NAME": "CS01",
            "DURATION": 14,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "PIER_01", "AGE": 14}],
            "ACT_BNGR": [{"BNGR_NAME": "FND_01", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_01", "DAY": "FIRST"}]
        },
        "2": {
            "NAME": "CS02",
            "DURATION": 28,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "GIRDER_01", "AGE": 28}],
            "ACT_BNGR": [{"BNGR_NAME": "BRG_01", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_02", "DAY": "FIRST"}]
        },
        "3": {
            "NAME": "CS03",
            "DURATION": 60,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_LOAD": [{"LOAD_NAME": "SDL", "DAY": "FIRST"}]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/STAG", json=stages, headers=HEADERS)
print("STAG POST:", resp.status_code)

# ── 전체 시공단계 조회 ───────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/STAG", headers=HEADERS)
print("STAG GET:", resp.status_code)

# ── 특정 단계 수정 ───────────────────────────────────────────────────────────
update = {
    "Assign": {
        "1": {
            "NAME": "CS01",
            "DURATION": 21,    # 14일 → 21일로 변경
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "PIER_01", "AGE": 21}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_01", "DAY": "FIRST"}]
        }
    }
}
resp = requests.put(f"{BASE_URL}/db/STAG/1", json=update, headers=HEADERS)
print("STAG PUT/1:", resp.status_code)
```

---

## 2. /db/CSCS – Composite Section for Construction Stage（施工階段組合斷面）<a id="db-cscs"></a>

定義各施工階段的組合斷面。設置各部分的材料、材齡、勁度資訊。

### 2-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CSCS` | 全部查詢 |
| `GET` | `{base_url}/db/CSCS/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/CSCS` | 創建 |
| `PUT` | `{base_url}/db/CSCS` | 全部修改 |
| `PUT` | `{base_url}/db/CSCS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CSCS` | 全部刪除 |
| `DELETE` | `{base_url}/db/CSCS/{id}` | 刪除指定 ID |

### 2-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 斷面 ID | `SEC` | Integer | - | Required |
| 2 | 啟用施工階段名稱 | `ASTAGE` | String | - | Required |
| 3 | 組合類型 (`"GENERAL"` / `"USER"`) | `TYPE` | String | - | Required |
| 4 | 是否為變斷面類型 | `bTAP` | Boolean | false | Optional |
| 5 | 各部分資訊列表 | `vPARTINFO` | Array[Object] | - | Required |
| (1) | 組合斷面部分編號 | `PART` | Integer | - | Required |
| (2) | 材料類型 (`"ELEM"` / `"MATL"`) | `MTYPE` | String | - | Required |
| (3) | 材料 ID (MATL 類型: 材料編號字符串, ELEM 類型: 空字符串) | `MAT` | String | - | Optional |
| (4) | 組合階段 (啟用階段: 空字符串, 目標階段: 施工階段名稱) | `CSTAGE` | String | Blank | Optional |
| (5) | 材齡（天） | `AGE` | Number | 0 | Optional |
| (6) | 構件的名義尺寸 (h) | `PARTINFO_H` | Number | AUTO | Optional |
| (7) | 體積-表面積比 (v/s) | `PARTINFO_VS` | Number | 0 | Optional |
| (8) | 暴露表面的模數 (M) | `PARTINFO_M` | Number | 0 | Optional |
| (9) | 斷面面積勁度縮放係數 | `AREA` | Number | 1 | Optional |
| (10) | 有效剪切面積 (y 軸) 勁度縮放係數 | `ASY` | Number | 1 | Optional |
| (11) | 有效剪切面積 (z 軸) 勁度縮放係數 | `ASZ` | Number | 1 | Optional |
| (12) | 抗扭勁度縮放係數 | `IXX` | Number | 1 | Optional |
| (13) | 慣性矩 (y 軸) 勁度縮放係數 | `IYY` | Number | 1 | Optional |
| (14) | 慣性矩 (z 軸) 勁度縮放係數 | `IZZ` | Number | 1 | Optional |
| (15) | 自重勁度縮放係數 | `WAREA` | Number | 1 | Optional |
| (16) | 翹曲常數勁度縮放係數 | `IW` | Number | 1 | Optional |
| 6 | 名義尺寸 (h) 自動計算選項 | `OPT_UPDATE_ALL_H` | Boolean | - | Optional |

> ⚠️ **2026-08-25 確認：** `WAREA`（自重縮放係數）在原文 Specifications 表格中，(14) `IZZ` 之後直接接 (15) `IW`，所以完全缺失，但 JSON Schema 和 Request Example（下方 2-3 範例的每個部分中都有 `"WAREA": 1`）中明確位于 `IZZ` 與 `IW` 之間——這是原文表格本身的遺漏，且範例優先于表格（CLAUDE.md 原則），故已采納（文章 id `35987625234201`）。`OPT_UPDATE_ALL_H` 在原文表格和範例中均沒有，僅存在于 JSON Schema——特此說明這是未經範例確認、僅見于 Schema 的字段。

`vPARTINFO` 的每個部分中，另有下列僅存在于 JSON Schema、原文表格和範例中均未出現的字段。其用途（推測：到中和軸的距離為 GET 回應時的計算結果，`STIFF_USER*` 3 種為 `TYPE="USER"` 時的使用者自定義勁度輸入）是根據字段名和說明推測的，官方文檔中沒有說明，因此並非確定內容。

| 說明 | Key | 值類型 | 備註 |
| --- | --- | --- | --- |
| 到 Y 軸中和軸的距離 | `CY` | Number | （推測）查詢結果時的值 |
| 到 Z 軸中和軸的距離 | `CZ` | Number | （推測）查詢結果時的值 |
| 到 Y 軸中和軸的距離 – I 端 (變斷面) | `CYI` | Number | （推測）查詢結果時的值 |
| 到 Z 軸中和軸的距離 – I 端 (變斷面) | `CZI` | Number | （推測）查詢結果時的值 |
| 到 Y 軸中和軸的距離 – J 端 (變斷面) | `CYJ` | Number | （推測）查詢結果時的值 |
| 到 Z 軸中和軸的距離 – J 端 (變斷面) | `CZJ` | Number | （推測）查詢結果時的值 |
| 使用者自定義勁度 (一般) | `STIFF_USER` | Object | （推測）`TYPE="USER"` 時使用 |
| 使用者自定義勁度 – I 端 (變斷面) | `STIFF_USER_TAPERED_I` | Object | （推測）`TYPE="USER"`+變斷面時使用 |
| 使用者自定義勁度 – J 端 (變斷面) | `STIFF_USER_TAPERED_J` | Object | （推測）`TYPE="USER"`+變斷面時使用 |

`STIFF_USER`/`STIFF_USER_TAPERED_I`/`STIFF_USER_TAPERED_J` 3 種的子結構完全相同（`AREA`/`ASY`/`ASZ`/`IXX`/`IYY`/`IZZ`/`CYP`/`CYM`/`CZP`/`CZM`/`QYB`/`QZB`/`X1`~`X4`/`Y1`~`Y4`/`IW`，均為 Number，Schema 中說明僅寫作 "Partial stiffness"）。

### 2-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "SEC": 1,
      "ASTAGE": "CS01",
      "TYPE": "GENERAL",
      "bTAP": false,
      "vPARTINFO": [
        {
          "PART": 1,
          "MTYPE": "ELEM",
          "MAT": "",
          "CSTAGE": "",
          "AGE": 2,
          "PARTINFO_H": 1.5,
          "PARTINFO_VS": 1.5,
          "PARTINFO_M": 1.5,
          "AREA": 1,
          "ASY": 1,
          "ASZ": 1,
          "IXX": 1,
          "IYY": 1,
          "IZZ": 1,
          "WAREA": 1,
          "IW": 1
        },
        {
          "PART": 2,
          "MTYPE": "MATL",
          "MAT": "3",
          "CSTAGE": "CS02",
          "AGE": 5,
          "PARTINFO_H": 0.245,
          "PARTINFO_VS": 0,
          "PARTINFO_M": 0,
          "AREA": 1,
          "ASY": 1,
          "ASZ": 1,
          "IXX": 1,
          "IYY": 1,
          "IZZ": 1,
          "WAREA": 1,
          "IW": 1
        }
      ]
    }
  }
}
```

### 2-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 합성 단면 생성 ──────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "SEC": 1,
            "ASTAGE": "CS01",
            "TYPE": "GENERAL",
            "bTAP": False,
            "vPARTINFO": [
                {
                    "PART": 1,
                    "MTYPE": "ELEM",     # 요소 재료 사용
                    "MAT": "",
                    "CSTAGE": "",        # 활성 단계
                    "AGE": 3,
                    "PARTINFO_H": 1.2,
                    "PARTINFO_VS": 1.0,
                    "PARTINFO_M": 0.0,
                    "AREA": 1, "ASY": 1, "ASZ": 1,
                    "IXX": 1, "IYY": 1, "IZZ": 1,
                    "WAREA": 1, "IW": 1
                },
                {
                    "PART": 2,
                    "MTYPE": "MATL",     # 특정 재료 사용
                    "MAT": "2",          # 재료 번호 2번
                    "CSTAGE": "CS02",    # CS02 단계에서 합성
                    "AGE": 7,
                    "PARTINFO_H": 0.3,
                    "PARTINFO_VS": 0.0,
                    "PARTINFO_M": 0.0,
                    "AREA": 1, "ASY": 1, "ASZ": 1,
                    "IXX": 1, "IYY": 1, "IZZ": 1,
                    "WAREA": 1, "IW": 1
                }
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/CSCS", json=payload, headers=HEADERS)
print("CSCS POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CSCS", headers=HEADERS)
print("CSCS GET:", resp.status_code)
```

<!-- om-fields:35987625234201 -->
**OM 原文補充字段 — Composite Section for Construction Stage ([35987625234201](https://support.midasuser.com/hc/en-us/articles/35987625234201))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`X2`, `X3`, `Y2`, `Y3`

<!-- /om-fields -->


---

## 3. /db/TMLD – Time Loads for Construction Stage（施工階段時間載重）<a id="db-tmld"></a>

定義施工階段中的時間載重。為指定施工階段 (ID) 指定載重群組和施加天數。

### 3-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/TMLD` | 全部查詢 |
| `GET` | `{base_url}/db/TMLD/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/TMLD` | 創建 |
| `PUT` | `{base_url}/db/TMLD` | 全部修改 |
| `PUT` | `{base_url}/db/TMLD/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/TMLD` | 全部刪除 |
| `DELETE` | `{base_url}/db/TMLD/{id}` | 刪除指定 ID |

### 3-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 施工階段時間載重列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序號 | `ID` | Integer | 0 | Optional |
| (2) | 載重群組名稱 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 時間載重（天） | `DAY` | Number | - | Required |

> **注意**：Assign 的鍵 (ID) 為施工階段編號。時間載重將施加到對應的施工階段。

### 3-3. Request Body 範例

```json
{
  "Assign": {
    "10": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "DL_BC_2", "DAY": 35}
      ]
    },
    "11": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "DL_BC_2", "DAY": 25}
      ]
    }
  }
}
```

### 3-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 시간 하중 생성 ──────────────────────────────────────────────────
# Assign 키는 시공단계 번호 (STAG의 ID)
payload = {
    "Assign": {
        "1": {    # 시공단계 1번에 적용
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SDL", "DAY": 30}
            ]
        },
        "2": {    # 시공단계 2번에 적용
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SDL",  "DAY": 45},
                {"ID": 2, "GROUP_NAME": "LIVE", "DAY": 60}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/TMLD", json=payload, headers=HEADERS)
print("TMLD POST:", resp.status_code)

# ── 특정 시공단계 시간 하중 조회 ─────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/TMLD/1", headers=HEADERS)
print("TMLD GET/1:", resp.json())
```

---

## 4. /db/STBK – Set-Back Loads for Nonlinear Construction Stage（非線性施工階段 Set-Back 載重）<a id="db-stbk"></a>

定義非線性施工階段分析中的 Set-Back 載重（基于節點位移）。

### 4-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/STBK` | 全部查詢 |
| `GET` | `{base_url}/db/STBK/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/STBK` | 創建 |
| `PUT` | `{base_url}/db/STBK` | 全部修改 |
| `PUT` | `{base_url}/db/STBK/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/STBK` | 全部刪除 |
| `DELETE` | `{base_url}/db/STBK/{id}` | 刪除指定 ID |

### 4-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 節點 1 | `NODE1` | Integer | - | Required |
| 2 | 節點 2 | `NODE2` | Integer | - | Required |
| 3 | X 方向位移 | `DX` | Number | 0 | Optional |
| 4 | Y 方向位移 | `DY` | Number | 0 | Optional |
| 5 | Z 方向位移 | `DZ` | Number | 0 | Optional |
| 6 | 載重狀況名稱 | `LCNAME` | String | - | Required |
| 7 | 載重群組名稱 | `GROUP_NAME` | String | Blank | Optional |

### 4-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NODE1": 39,
      "NODE2": 22,
      "DX": 0.1,
      "DY": 0.2,
      "DZ": 0.3,
      "LCNAME": "LiveLoad",
      "GROUP_NAME": ""
    },
    "2": {
      "NODE1": 28,
      "NODE2": 21,
      "DX": 0.6,
      "DY": 0.1,
      "DZ": 0.1,
      "LCNAME": "DeadLoad",
      "GROUP_NAME": ""
    }
  }
}
```

### 4-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── Set-Back 하중 생성 ───────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NODE1": 10,
            "NODE2": 20,
            "DX": 0.0,
            "DY": 0.005,   # Y 방향 5mm 변위
            "DZ": 0.0,
            "LCNAME": "DL",
            "GROUP_NAME": "LG_CS01"
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/STBK", json=payload, headers=HEADERS)
print("STBK POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/STBK", headers=HEADERS)
print("STBK GET:", resp.status_code)
```

---

## 5. /db/CMCS – Camber for Construction Stage（施工階段預拱度）<a id="db-cmcs"></a>

定義各施工階段的節點預拱度（初始變形）。

### 5-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CMCS` | 全部查詢 |
| `GET` | `{base_url}/db/CMCS/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/CMCS` | 創建 |
| `PUT` | `{base_url}/db/CMCS` | 全部修改 |
| `PUT` | `{base_url}/db/CMCS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CMCS` | 全部刪除 |
| `DELETE` | `{base_url}/db/CMCS/{id}` | 刪除指定 ID |

### 5-2. 參數

> Assign 的鍵 (ID) 為節點號。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 變形預拱度 | `DEFORM` | Number | - | Required |
| 2 | 使用者自定義預拱度 | `USER` | Number | - | Required |

### 5-3. Request Body 範例

```json
{
  "Assign": {
    "23": {"DEFORM": 0.0,  "USER": 0.00 },
    "25": {"DEFORM": 0.1,  "USER": 0.17 },
    "27": {"DEFORM": 0.0,  "USER": 0.28 },
    "28": {"DEFORM": 0.0,  "USER": 0.34 },
    "29": {"DEFORM": 0.0,  "USER": 0.39 },
    "31": {"DEFORM": 0.0,  "USER": 0.46 },
    "33": {"DEFORM": 0.0,  "USER": 0.49 }
  }
}
```

### 5-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 절점 캠버 생성 ───────────────────────────────────────────────────────────
# Assign 키는 절점 번호
camber_data = {}
node_cambers = {
    25: (0.10, 0.17),
    27: (0.00, 0.28),
    29: (0.00, 0.39),
    31: (0.00, 0.46),
    33: (0.00, 0.49),
}
for node_id, (deform, user) in node_cambers.items():
    camber_data[str(node_id)] = {"DEFORM": deform, "USER": user}

payload = {"Assign": camber_data}

resp = requests.post(f"{BASE_URL}/db/CMCS", json=payload, headers=HEADERS)
print("CMCS POST:", resp.status_code)

# ── 특정 절점 캠버 조회 ──────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/CMCS/25", headers=HEADERS)
print("CMCS GET/25:", resp.json())
```

---

## 6. /db/CRPC – Creep Coefficient for Construction Stage（施工階段潛變係數）<a id="db-crpc"></a>

定義各施工階段的潛變係數。

### 6-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CRPC` | 全部查詢 |
| `GET` | `{base_url}/db/CRPC/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/CRPC` | 創建 |
| `PUT` | `{base_url}/db/CRPC` | 全部修改 |
| `PUT` | `{base_url}/db/CRPC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CRPC` | 全部刪除 |
| `DELETE` | `{base_url}/db/CRPC/{id}` | 刪除指定 ID |

### 6-2. 參數

> Assign 的鍵 (ID) 為施工階段編號。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 潛變係數列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序號 | `ID` | Integer | 0 | Optional |
| (2) | 載重群組名稱 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 潛變係數 | `CREEP` | Number | - | Required |

### 6-3. Request Body 範例

```json
{
  "Assign": {
    "25": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "2ndDeadLoad", "CREEP": 1.2}
      ]
    },
    "26": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "Selfweight", "CREEP": 1.5}
      ]
    }
  }
}
```

### 6-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시공단계 크리프 계수 생성 ────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SW",  "CREEP": 1.5},
                {"ID": 2, "GROUP_NAME": "SDL", "CREEP": 1.2}
            ]
        },
        "2": {    # 시공단계 2번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SW",  "CREEP": 2.0}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/CRPC", json=payload, headers=HEADERS)
print("CRPC POST:", resp.status_code)
```

---

## 7. /db/ETFC – Ambient Temperature Functions（環境溫度函數）<a id="db-etfc"></a>

定義水化熱分析中使用的環境溫度函數。

### 7-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/ETFC` | 全部查詢 |
| `GET` | `{base_url}/db/ETFC/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/ETFC` | 創建 |
| `PUT` | `{base_url}/db/ETFC` | 全部修改 |
| `PUT` | `{base_url}/db/ETFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/ETFC` | 全部刪除 |
| `DELETE` | `{base_url}/db/ETFC/{id}` | 刪除指定 ID |

### 7-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函數名稱 | `NAME` | String | - | Required |
| 2 | 函數類型 (`"CONST"` / `"SINE"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant 類型 (TYPE="CONST") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 溫度 | `TEMP` | Number | 0 | Optional |

**Sine Function 類型 (TYPE="SINE") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 最高溫度 (T) | `MAX_TEMP` | Number | 0 | Optional |
| 平均溫度 (To) | `MEAN_TEMP` | Number | 0 | Optional |
| 延遲時間 (to) | `DELAY_TIME` | Number | 0 | Optional |

**User 類型 (TYPE="USER") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 比例係數 | `SCALE_FACTOR` | Number | - | Required |
| 函數資料列表 | `ITEM` | Array[Object] | - | Required |
| - 時間 | `TIME` | Number | - | Required |
| - 溫度 | `VALUE` | Number | - | Required |

### 7-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "AmbientTemp_Const",
      "TYPE": "CONST",
      "TEMP": 30
    },
    "2": {
      "NAME": "AmbientTemp_User",
      "TYPE": "USER",
      "SCALE_FACTOR": 1,
      "ITEM": [
        {"TIME": 0, "VALUE": 20},
        {"TIME": 1, "VALUE": 30},
        {"TIME": 2, "VALUE": 40}
      ]
    },
    "3": {
      "NAME": "AmbientTemp_Sine",
      "TYPE": "SINE",
      "MAX_TEMP": 20,
      "MEAN_TEMP": 0,
      "DELAY_TIME": 1
    }
  }
}
```

### 7-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 외기 온도 함수 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "AT_Summer",
            "TYPE": "SINE",
            "MAX_TEMP": 35.0,    # 최대 온도 35°C
            "MEAN_TEMP": 20.0,   # 평균 온도 20°C
            "DELAY_TIME": 6.0    # 지연 시간 6시간
        },
        "2": {
            "NAME": "AT_Winter",
            "TYPE": "CONST",
            "TEMP": 5.0          # 일정 온도 5°C
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/ETFC", json=payload, headers=HEADERS)
print("ETFC POST:", resp.status_code)
```

---

## 8. /db/CCFC – Convection Coefficient Functions（對流係數函數）<a id="db-ccfc"></a>

定義水化熱分析中使用的對流係數函數。

### 8-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/CCFC` | 全部查詢 |
| `GET` | `{base_url}/db/CCFC/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/CCFC` | 創建 |
| `PUT` | `{base_url}/db/CCFC` | 全部修改 |
| `PUT` | `{base_url}/db/CCFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/CCFC` | 全部刪除 |
| `DELETE` | `{base_url}/db/CCFC/{id}` | 刪除指定 ID |

### 8-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函數名稱 | `NAME` | String | - | Required |
| 2 | 函數類型 (`"CONST"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant 類型 (TYPE="CONST") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 對流係數 | `COEF` | Number | - | Required |

**User 類型 (TYPE="USER") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 比例係數 | `SCALE_FACTOR` | Number | - | Required |
| 函數資料列表 | `ITEM` | Array[Object] | - | Required |
| - 時間 | `TIME` | Number | - | Required |
| - 對流係數 | `VALUE` | Number | - | Required |

### 8-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "CC_Const",
      "TYPE": "CONST",
      "COEF": 15
    },
    "2": {
      "NAME": "CC_User",
      "TYPE": "USER",
      "SCALE_FACTOR": 1.2,
      "ITEM": [
        {"TIME": 0, "VALUE": 25},
        {"TIME": 1, "VALUE": 35}
      ]
    }
  }
}
```

### 8-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 대류 계수 함수 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "CC_Standard",
            "TYPE": "CONST",
            "COEF": 12.0    # 대류 계수 12 W/(m²·K)
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/CCFC", json=payload, headers=HEADERS)
print("CCFC POST:", resp.status_code)
```

---

## 9. /db/HECB – Element Convection Boundary（單元對流邊界）<a id="db-hecb"></a>

定義水化熱分析中單元的對流邊界條件。

### 9-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HECB` | 全部查詢 |
| `GET` | `{base_url}/db/HECB/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/HECB` | 創建 |
| `PUT` | `{base_url}/db/HECB` | 全部修改 |
| `PUT` | `{base_url}/db/HECB/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HECB` | 全部刪除 |
| `DELETE` | `{base_url}/db/HECB/{id}` | 刪除指定 ID |

### 9-2. 參數

> Assign 的鍵 (ID) 為施工階段編號。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 單元對流邊界列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序號 | `ID` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 面號 (Face#1 ~ Face#6) | `FACE_NO` | Integer | - | Required |
| (4) | 對流係數函數名稱 | `CCFC_NAME` | String | - | Required |
| (5) | 環境溫度函數名稱 | `ETFC_NAME` | String | - | Required |

### 9-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "GROUP_NAME": "",
          "FACE_NO": 1,
          "CCFC_NAME": "CC_Standard",
          "ETFC_NAME": "AT_Summer"
        },
        {
          "ID": 2,
          "GROUP_NAME": "",
          "FACE_NO": 2,
          "CCFC_NAME": "CC_Standard",
          "ETFC_NAME": "AT_Summer"
        }
      ]
    }
  }
}
```

### 9-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 요소 대류 경계 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {
                    "ID": 1,
                    "GROUP_NAME": "BG_SURF",
                    "FACE_NO": 1,              # 상면 (Face #1)
                    "CCFC_NAME": "CC_Standard",
                    "ETFC_NAME": "AT_Summer"
                },
                {
                    "ID": 2,
                    "GROUP_NAME": "BG_SIDE",
                    "FACE_NO": 2,              # 측면 (Face #2)
                    "CCFC_NAME": "CC_Standard",
                    "ETFC_NAME": "AT_Summer"
                }
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HECB", json=payload, headers=HEADERS)
print("HECB POST:", resp.status_code)
```

---

## 10. /db/HSPT – Prescribed Temperature（指定溫度）<a id="db-hspt"></a>

定義水化熱分析中節點的指定溫度。

### 10-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HSPT` | 全部查詢 |
| `GET` | `{base_url}/db/HSPT/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/HSPT` | 創建 |
| `PUT` | `{base_url}/db/HSPT` | 全部修改 |
| `PUT` | `{base_url}/db/HSPT/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HSPT` | 全部刪除 |
| `DELETE` | `{base_url}/db/HSPT/{id}` | 刪除指定 ID |

### 10-2. 參數

> Assign 的鍵 (ID) 為施工階段編號。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 指定溫度列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序號 | `ID` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `GROUP_NAME` | String | Blank | Optional |
| (3) | 溫度 | `TEMPER` | Number | - | Required |

### 10-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "", "TEMPER": 25}
      ]
    },
    "2": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "", "TEMPER": 25}
      ]
    },
    "3": {
      "ITEMS": [
        {"ID": 1, "GROUP_NAME": "", "TEMPER": 20}
      ]
    }
  }
}
```

### 10-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 지정 온도 생성 ───────────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "BG_BASE", "TEMPER": 15.0}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HSPT", json=payload, headers=HEADERS)
print("HSPT POST:", resp.status_code)
```

---

## 11. /db/HSFC – Heat Source Functions（熱源函數）<a id="db-hsfc"></a>

定義水化熱分析中使用的熱源函數。支持 Constant、Code（函數）、User 類型。

### 11-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HSFC` | 全部查詢 |
| `GET` | `{base_url}/db/HSFC/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/HSFC` | 創建 |
| `PUT` | `{base_url}/db/HSFC` | 全部修改 |
| `PUT` | `{base_url}/db/HSFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HSFC` | 全部刪除 |
| `DELETE` | `{base_url}/db/HSFC/{id}` | 刪除指定 ID |

### 11-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函數名稱 | `NAME` | String | - | Required |
| 2 | 函數類型 (`"CONST"` / `"FUNC"` / `"USER"`) | `TYPE` | String | - | Required |

**Constant 類型 (TYPE="CONST") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 熱源溫度 | `TEMP_CONST` | Number | 0 | Optional |

**Code 類型 (TYPE="FUNC") – 不使用混凝土資料時的追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 是否使用混凝土資料 (`false`) | `OPT_USE_CONC_DATA` | Boolean | false | Optional |
| 最大絕熱溫升 (K) | `K` | Number | 0 | Optional |
| 反應速率係數 (a) | `ALPHA` | Number | 0 | Optional |

**Code 類型 (TYPE="FUNC") – 使用混凝土資料時的追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 是否使用混凝土資料 (`true`) | `OPT_USE_CONC_DATA` | Boolean | false | Optional |
| 水泥類型 (0=普通, 1=中熱, 2=早強, 3=高爐礦渣, 4=粉煤灰) | `CEMENT_TYPE` | Integer | 0 | Optional |
| 溫度 (0=10°C, 1=20°C, 2=30°C) | `TEMP_FUNC` | Integer | 0 | Optional |
| 水泥含量 | `CEMENT_CONT` | Number | 0 | Optional |

**User 類型 (TYPE="USER") 追加參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 資料類型 (false=熱源, true=溫度) | `IS_ADIABATIC_TEMP` | Boolean | true | Optional |
| 比例係數 | `SCALE_FACTOR` | Number | - | Required |
| 函數資料列表 | `ITEM` | Array[Object] | - | Required |
| - 時間 | `TIME` | Number | - | Required |
| - 值（溫度或熱源） | `VALUE` | Number | - | Required |

### 11-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "HS_User",
      "TYPE": "USER",
      "IS_ADIABATIC_TEMP": false,
      "SCALE_FACTOR": 1,
      "ITEM": [
        {"TIME": 0, "VALUE": 0},
        {"TIME": 1, "VALUE": 5},
        {"TIME": 2, "VALUE": 10}
      ]
    },
    "2": {
      "NAME": "HS_Const",
      "TYPE": "CONST",
      "TEMP_CONST": 10
    },
    "3": {
      "NAME": "HS_Code_NoConc",
      "TYPE": "FUNC",
      "OPT_USE_CONC_DATA": false,
      "K": 20,
      "ALPHA": 0
    },
    "4": {
      "NAME": "HS_Code_Conc",
      "TYPE": "FUNC",
      "OPT_USE_CONC_DATA": true,
      "CEMENT_TYPE": 0,
      "TEMP_FUNC": 1,
      "CEMENT_CONT": 2400
    }
  }
}
```

### 11-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 열원 함수 생성 (3가지 타입) ──────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "HSF_Adiabatic",
            "TYPE": "FUNC",
            "OPT_USE_CONC_DATA": True,
            "CEMENT_TYPE": 0,   # 보통 포틀랜드 시멘트
            "TEMP_FUNC": 1,     # 20°C
            "CEMENT_CONT": 300  # 시멘트 함유량 300 kg/m³
        },
        "2": {
            "NAME": "HSF_UserDefined",
            "TYPE": "USER",
            "IS_ADIABATIC_TEMP": True,   # 단열 온도 데이터
            "SCALE_FACTOR": 1.0,
            "ITEM": [
                {"TIME": 0,  "VALUE":  0.0},
                {"TIME": 1,  "VALUE":  8.5},
                {"TIME": 3,  "VALUE": 18.2},
                {"TIME": 7,  "VALUE": 25.6},
                {"TIME": 14, "VALUE": 30.1},
                {"TIME": 28, "VALUE": 33.5}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HSFC", json=payload, headers=HEADERS)
print("HSFC POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/HSFC", headers=HEADERS)
print("HSFC GET:", resp.status_code)
```

---

## 12. /db/HAHS – Assign Heat Source（分配熱源）<a id="db-hahs"></a>

為單元指定熱源函數。

### 12-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HAHS` | 全部查詢 |
| `GET` | `{base_url}/db/HAHS/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/HAHS` | 創建 |
| `PUT` | `{base_url}/db/HAHS` | 全部修改 |
| `PUT` | `{base_url}/db/HAHS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HAHS` | 全部刪除 |
| `DELETE` | `{base_url}/db/HAHS/{id}` | 刪除指定 ID |

### 12-2. 參數

> Assign 的鍵 (ID) 為單元號。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 熱源函數名稱 | `FUNC_NAME` | String | - | Required |

### 12-3. Request Body 範例

```json
{
  "Assign": {
    "358": {"FUNC_NAME": "HSF_Adiabatic"},
    "359": {"FUNC_NAME": "HSF_Adiabatic"},
    "360": {"FUNC_NAME": "HSF_UserDefined"}
  }
}
```

### 12-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 요소에 열원 함수 지정 ────────────────────────────────────────────────────
# Assign 키는 요소 번호
elem_ids = list(range(100, 150))  # 요소 100 ~ 149번
payload = {
    "Assign": {
        str(eid): {"FUNC_NAME": "HSF_Adiabatic"}
        for eid in elem_ids
    }
}

resp = requests.post(f"{BASE_URL}/db/HAHS", json=payload, headers=HEADERS)
print("HAHS POST:", resp.status_code)

# ── 특정 요소 조회 ───────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/HAHS/100", headers=HEADERS)
print("HAHS GET/100:", resp.json())
```

---

## 13. /db/HPCE – Pipe Cooling（管冷）<a id="db-hpce"></a>

定義水化熱分析中的管冷系統。

### 13-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HPCE` | 全部查詢 |
| `GET` | `{base_url}/db/HPCE/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/HPCE` | 創建 |
| `PUT` | `{base_url}/db/HPCE` | 全部修改 |
| `PUT` | `{base_url}/db/HPCE/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HPCE` | 全部刪除 |
| `DELETE` | `{base_url}/db/HPCE/{id}` | 刪除指定 ID |

### 13-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 管冷名稱 | `NAME` | String | - | Required |
| 2 | 管道直徑 | `DIAMETER` | Number | 0 | Optional |
| 3 | 對流係數 | `COEF` | Number | 0 | Optional |
| 4 | 比熱 | `HEAT` | Number | 0 | Optional |
| 5 | 單位重量密度 | `DENSITY` | Number | 0 | Optional |
| 6 | 進水溫度 | `TEMPER` | Number | 0 | Optional |
| 7 | 流量 | `FLOW_RATE` | Number | 0 | Optional |
| 8 | 進水開始時間 | `START_TIME` | Integer | 0 | Optional |
| 9 | 進水結束時間 | `END_TIME` | Integer | 0 | Optional |
| 10 | 節點列表 | `ITEMS` | Array[Integer] | - | Required |

### 13-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "PC_Row1",
      "DIAMETER": 0.025,
      "COEF": 850,
      "HEAT": 4200,
      "DENSITY": 1000,
      "TEMPER": 15,
      "FLOW_RATE": 20,
      "START_TIME": 0,
      "END_TIME": 168,
      "ITEMS": [1, 2, 3, 4, 5, 6]
    }
  }
}
```

### 13-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 파이프 쿨링 생성 ─────────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "PC_Layer1",
            "DIAMETER": 0.025,    # 파이프 직경 25mm
            "COEF": 850,          # 대류 계수 850 W/(m²·K)
            "HEAT": 4200,         # 비열 4200 J/(kg·K) (물)
            "DENSITY": 1000,      # 밀도 1000 kg/m³ (물)
            "TEMPER": 15.0,       # 유입 온도 15°C
            "FLOW_RATE": 15.0,    # 유량 15 L/min
            "START_TIME": 0,      # 유입 시작 0시간
            "END_TIME": 168,      # 유입 종료 7일(168시간)
            "ITEMS": [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HPCE", json=payload, headers=HEADERS)
print("HPCE POST:", resp.status_code)
```

---

## 14. /db/HSTG – Define Construction Stage for Hydration（定義水化熱施工階段）<a id="db-hstg"></a>

定義水化熱分析專用的施工階段。

### 14-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/HSTG` | 全部查詢 |
| `GET` | `{base_url}/db/HSTG/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/HSTG` | 創建 |
| `PUT` | `{base_url}/db/HSTG` | 全部修改 |
| `PUT` | `{base_url}/db/HSTG/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/HSTG` | 全部刪除 |
| `DELETE` | `{base_url}/db/HSTG/{id}` | 刪除指定 ID |

### 14-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 水化熱階段名稱 | `NAME` | String | - | Required |
| 2 | 是否使用初始溫度 | `bINITAL_TEMP` | Boolean | false | Optional |
| 3 | 初始溫度 | `INITIAL_TEMP` | Number | - | Optional |
| 4 | 追加步列表 | `ADD_STEP` | Array[Number] | - | Required |
| 5 | 啟用結構群組列表 | `ACT_ELEM` | Array[String] | - | Required |
| 6 | 啟用邊界群組列表 | `ACT_BNGR` | Array[String] | - | Required |
| 7 | 鈍化邊界群組列表 | `DACT_BNGR` | Array[String] | - | Required |
| 8 | 啟用載重組列表 | `ACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 載重狀況名稱 | `LOAD_NAME` | String | - | Optional |
| (2) | 啟用天數 | `DAY` | String | - | Optional |
| 9 | 鈍化載重群組列表 | `DACT_LOAD` | Array[Object] | Empty | Optional |
| (1) | 載重狀況名稱 | `LOAD_NAME` | String | - | Optional |
| (2) | 鈍化天數 | `DAY` | String | - | Optional |

### 14-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "HY_CS01",
      "bINITAL_TEMP": true,
      "INITIAL_TEMP": 25,
      "ADD_STEP": [10, 20, 30, 45, 60, 80, 100, 130, 170, 250, 350, 500, 700, 1000],
      "ACT_ELEM": ["GR2", "GR1"],
      "ACT_BNGR": ["BNGR3", "BNGR2", "BNGR1"],
      "DACT_BNGR": ["BNGR4"],
      "ACT_LOAD": [
        {"LOAD_NAME": "LG01", "DAY": "10.000000"}
      ],
      "DACT_LOAD": [
        {"LOAD_NAME": "LG02", "DAY": "80.000000"}
      ]
    }
  }
}
```

### 14-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 수화열 시공단계 생성 ─────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "HY_Pour_01",
            "bINITAL_TEMP": True,
            "INITIAL_TEMP": 20.0,       # 초기 타설 온도 20°C
            "ADD_STEP": [
                1, 3, 7, 14, 28, 60, 90, 180, 365
            ],
            "ACT_ELEM": ["ConcGroup_01"],
            "ACT_BNGR": ["FormWork_01"],
            "DACT_BNGR": [],
            "ACT_LOAD": [
                {"LOAD_NAME": "HeatSrc_01", "DAY": "1.000000"}
            ],
            "DACT_LOAD": [
                {"LOAD_NAME": "FormWork_Load", "DAY": "14.000000"}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/HSTG", json=payload, headers=HEADERS)
print("HSTG POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/HSTG", headers=HEADERS)
print("HSTG GET:", resp.status_code)
```

---

## 15. /db/SLER – Slab Long-Term Elastic Modulus Ratio for Construction Stage（施工階段樓板長期彈性模量比）<a id="db-sler"></a>

以邊界群組 (Boundary Group) 為單位，定義各施工階段的樓板長期彈性模量比。（2026-11-30 官方新增）

**Source:** [Slab Long-Term Elastic Modulus Ratio for Construction Stage ↗](https://support.midasuser.com/hc/en-us/articles/64860357625113)

### 15-1. HTTP 方法及 URL

| 方法 | URL |
| --- | --- |
| `POST` | `{base_url}/db/SLER` |
| `GET` | `{base_url}/db/SLER` |
| `PUT` | `{base_url}/db/SLER` |
| `DELETE` | `{base_url}/db/SLER` |

### 15-2. 參數

> Assign 的鍵 (ID) 為組合斷面 (composite section) 編號。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary)。每個屬性名是以字符串表示的組合斷面編號（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | Slab Long-Term Elastic Modulus Ratio(CS) 範圍: 1 個以上的項 | `"ITEMS"` | array [object] | - | **Required** |
| (1) | └ 邊界群組名稱 | `"GROUP_NAME"` | string | - | Optional |
| (2) | └ 比值 範圍: \> 0 | `"RATIO"` | number | - | **Required** |

### 15-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        { "GROUP_NAME": "Slab ERatio_Short_Term", "RATIO": 1 },
        { "GROUP_NAME": "Slab ERatio_Creep_1", "RATIO": 0.35 }
      ]
    }
  }
}
```

**GET Response**

```json
{
  "SLER": {
    "1": {
      "ITEMS": [
        { "GROUP_NAME": "Slab ERatio_Short_Term", "RATIO": 1 },
        { "GROUP_NAME": "Slab ERatio_Creep_1", "RATIO": 0.35 }
      ]
    }
  }
}
```

### 15-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 합성 단면 1번: 경계 그룹별 슬래브 장기 탄성계수비 ─────────────────────────
payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {"GROUP_NAME": "Slab ERatio_Short_Term", "RATIO": 1},
                {"GROUP_NAME": "Slab ERatio_Creep_1",    "RATIO": 0.35}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/SLER", json=payload, headers=HEADERS)
print("SLER POST:", resp.status_code)
```

---

## End-to-End 工作流範例<a id="workflow-example"></a>

這是橋梁施工階段分析 + 水化熱分析的典型設置流程。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── STEP 1: 시공단계 정의 (STAG) ────────────────────────────────────────────
stag = {
    "Assign": {
        "1": {
            "NAME": "CS01_Pier",
            "DURATION": 14,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "PIER", "AGE": 14}],
            "ACT_BNGR": [{"BNGR_NAME": "FND", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_PIER", "DAY": "FIRST"}]
        },
        "2": {
            "NAME": "CS02_Girder",
            "DURATION": 28,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_ELEM": [{"GRUP_NAME": "GIRDER", "AGE": 28}],
            "ACT_BNGR": [{"BNGR_NAME": "BRG", "POS": "DEFORMED"}],
            "ACT_LOAD": [{"LOAD_NAME": "SW_GIRDER", "DAY": "FIRST"}]
        },
        "3": {
            "NAME": "CS03_SDL",
            "DURATION": 90,
            "bSV_RSLT": True,
            "bSV_STEP": False,
            "bLOAD_STEP": False,
            "ADD_STEP": [],
            "ACT_LOAD": [{"LOAD_NAME": "SDL", "DAY": "FIRST"}]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/STAG", json=stag, headers=HEADERS)
print("STEP 1 - STAG:", r.status_code)

# ── STEP 2: 시공단계별 크리프 계수 (CRPC) ───────────────────────────────────
crpc = {
    "Assign": {
        "2": {    # CS02 단계
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SW_PIER",   "CREEP": 1.5},
                {"ID": 2, "GROUP_NAME": "SW_GIRDER",  "CREEP": 1.2}
            ]
        },
        "3": {    # CS03 단계
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "SDL", "CREEP": 2.0}
            ]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/CRPC", json=crpc, headers=HEADERS)
print("STEP 2 - CRPC:", r.status_code)

# ── STEP 3: 수화열 외기 온도 함수 (ETFC) ────────────────────────────────────
etfc = {
    "Assign": {
        "1": {"NAME": "AT_25C", "TYPE": "CONST", "TEMP": 25}
    }
}
r = requests.post(f"{BASE_URL}/db/ETFC", json=etfc, headers=HEADERS)
print("STEP 3 - ETFC:", r.status_code)

# ── STEP 4: 수화열 대류 계수 함수 (CCFC) ────────────────────────────────────
ccfc = {
    "Assign": {
        "1": {"NAME": "CC_12", "TYPE": "CONST", "COEF": 12.0}
    }
}
r = requests.post(f"{BASE_URL}/db/CCFC", json=ccfc, headers=HEADERS)
print("STEP 4 - CCFC:", r.status_code)

# ── STEP 5: 열원 함수 (HSFC) ─────────────────────────────────────────────────
hsfc = {
    "Assign": {
        "1": {
            "NAME": "HS_OPC",
            "TYPE": "FUNC",
            "OPT_USE_CONC_DATA": True,
            "CEMENT_TYPE": 0,    # 보통 포틀랜드
            "TEMP_FUNC": 1,      # 20°C
            "CEMENT_CONT": 320
        }
    }
}
r = requests.post(f"{BASE_URL}/db/HSFC", json=hsfc, headers=HEADERS)
print("STEP 5 - HSFC:", r.status_code)

# ── STEP 6: 요소에 열원 지정 (HAHS) ─────────────────────────────────────────
hahs = {
    "Assign": {
        str(eid): {"FUNC_NAME": "HS_OPC"}
        for eid in range(1, 51)    # 요소 1~50번
    }
}
r = requests.post(f"{BASE_URL}/db/HAHS", json=hahs, headers=HEADERS)
print("STEP 6 - HAHS:", r.status_code)

# ── STEP 7: 요소 대류 경계 (HECB) ───────────────────────────────────────────
hecb = {
    "Assign": {
        "1": {    # 시공단계 1번
            "ITEMS": [
                {"ID": 1, "GROUP_NAME": "", "FACE_NO": 1, "CCFC_NAME": "CC_12", "ETFC_NAME": "AT_25C"},
                {"ID": 2, "GROUP_NAME": "", "FACE_NO": 2, "CCFC_NAME": "CC_12", "ETFC_NAME": "AT_25C"}
            ]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/HECB", json=hecb, headers=HEADERS)
print("STEP 7 - HECB:", r.status_code)

# ── STEP 8: 수화열 시공단계 정의 (HSTG) ─────────────────────────────────────
hstg = {
    "Assign": {
        "1": {
            "NAME": "HY_CS01",
            "bINITAL_TEMP": True,
            "INITIAL_TEMP": 25,
            "ADD_STEP": [1, 3, 7, 14, 28, 60, 90],
            "ACT_ELEM": ["PIER", "GIRDER"],
            "ACT_BNGR": ["FND", "BRG"],
            "DACT_BNGR": [],
            "ACT_LOAD":  [],
            "DACT_LOAD": []
        }
    }
}
r = requests.post(f"{BASE_URL}/db/HSTG", json=hstg, headers=HEADERS)
print("STEP 8 - HSTG:", r.status_code)

print("\n=== 시공단계 / 수화열 설정 완료 ===")
```

---

*下一部分：[110_DB_Settlement_Misc_Loads.md](110_DB_Settlement_Misc_Loads.md)*
