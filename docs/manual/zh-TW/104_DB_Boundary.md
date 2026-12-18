# 104. DB – Boundary（邊界條件）

> **非官方參考譯文**，原文為 [104_DB_Boundary.md](../104_DB_Boundary.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **認證：** 所有請求都必須帶有 `MAPI-Key: <your-key>` 請求頭  
> **出處：** [MIDAS API Online Manual – Boundary](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## 目錄<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [`/db/CONS`](#db-cons) | Constraint Support（節點支承條件） |
| 2 | [`/db/NSPR`](#db-nspr) | Point Spring（點彈簧） |
| 3 | [`/db/GSTP`](#db-gstp) | Define General Spring Type（定義一般彈簧類型） |
| 4 | [`/db/GSPR`](#db-gspr) | Assign General Spring Supports（分配一般彈簧支承） |
| 5 | [`/db/SSPS`](#db-ssps) | Surface Spring（面彈簧） |
| 6 | [`/db/ELNK`](#db-elnk) | 彈性連結 |
| 7 | [`/db/RIGD`](#db-rigd) | 剛性連結 |
| 8 | [`/db/NLLP`](#db-nllp) | General Link Properties（一般連接特性） |
| 9 | [`/db/NLNK`](#db-nlnk) | General Link（一般連接） |
| 10 | [`/db/NLNK-M1`](#db-nlnk-m1) | General Link – Hyper-S（一般連接 – Hyper-S） |
| 11 | [`/db/CGLP`](#db-cglp) | 更改一般連接特性 |
| 12 | [`/db/FRLS`](#db-frls) | Beam End Release（梁端部釋放） |
| 13 | [`/db/OFFS`](#db-offs) | Beam End Offsets（梁端部偏心） |
| 14 | [`/db/PRLS`](#db-prls) | Plate End Release（板端部釋放） |
| 15 | [`/db/MLFC`](#db-mlfc) | Force-Deformation Function（力-變形函數） |
| 16 | [`/db/SDVI`](#db-sdvi) | Seismic Device – Viscous/Oil Damper（耐震裝置 – 黏滯/油阻尼器） |
| 17 | [`/db/SDVE`](#db-sdve) | Seismic Device – Viscoelastic Damper（耐震裝置 – 黏彈性阻尼器） |
| 18 | [`/db/SDST`](#db-sdst) | Seismic Device – Steel Damper（耐震裝置 – 鋼阻尼器） |
| 19 | [`/db/SDHY`](#db-sdhy) | Seismic Device – Hysteretic Isolator (MSS)（耐震裝置 – 滯回型隔震支承 (MSS)） |
| 20 | [`/db/SDIS`](#db-sdis) | Seismic Device – Isolator (MSS)（耐震裝置 – 隔震支承 (MSS)） |
| 21 | [`/db/MCON`](#db-mcon) | Linear Constraints（線性約束） |
| 22 | [`/db/PZEF`](#db-pzef) | Panel Zone Effects（節點域效應） |
| 23 | [`/db/CLDR`](#db-cldr) | Define Constraints Label Direction（定義約束標籤方向） |
| 24 | [`/db/DRLS`](#db-drls) | Diaphragm Disconnect（解除剛性樓板） |

---

## 通用 Python 輔助函數<a id="python-helpers"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "your-mapi-key-here"

def midas_api(method: str, endpoint: str, body=None):
    """MIDAS NX API 호출 헬퍼"""
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. `/db/CONS` — Constraint Support（節點支承條件）<a id="db-cons"></a>

為節點分配支承條件（固定、鉸接、滾動等）。  
`CONSTRAINT` 字符串的 7 位按 `[DX, DY, DZ, RX, RY, RZ, RW]` 順序排列，`1` 表示約束，`0` 表示自由。  
RW 為翹曲扭轉自由度。

**Endpoint:** `{base url}/db/CONS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Constraint Supports · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Constraint · [DX, DY, DZ, RX, RY, RZ, RW] / 約束: 1 / 非約束: 0 / RW: 翹曲扭轉 | `"CONSTRAINT"` | String | — | **Required** |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        { "ID": 1, "GROUP_NAME": "Support", "CONSTRAINT": "1111111" }
      ]
    },
    "2": {
      "ITEMS": [
        { "ID": 2, "GROUP_NAME": "Support", "CONSTRAINT": "1110000" }
      ]
    },
    "5": {
      "ITEMS": [
        { "ID": 5, "GROUP_NAME": "Support", "CONSTRAINT": "1111000" }
      ]
    }
  }
}
```

### Python 範例

```python
# --- CONS: 절점 지지조건 설정 ---
# CONSTRAINT 코드표
# "1111111" → 완전 고정 (Fixed)
# "1110000" → 핀 지지 (Pin: DX DY DZ 구속, 회전 자유)
# "1111000" → 일반 힌지 (DX DY DZ RX 구속)
# "1010000" → 롤러 (DY만 구속)

cons_data = {
    "Assign": {
        # 절점 1: 완전 고정
        "1": {"ITEMS": [{"ID": 1, "GROUP_NAME": "Foundation", "CONSTRAINT": "1111111"}]},
        # 절점 5: 핀 지지
        "5": {"ITEMS": [{"ID": 5, "GROUP_NAME": "Foundation", "CONSTRAINT": "1110000"}]},
        # 절점 10: Y방향 롤러
        "10": {"ITEMS": [{"ID": 10, "GROUP_NAME": "Foundation", "CONSTRAINT": "0110000"}]},
    }
}

# 지지조건 입력
result = midas_api("POST", "/db/CONS", cons_data)

# 전체 조회
all_cons = midas_api("GET", "/db/CONS")

# 특정 절점(ID=5) 수정
update_data = {
    "Assign": {
        "5": {"ITEMS": [{"ID": 5, "GROUP_NAME": "Foundation", "CONSTRAINT": "1111000"}]}
    }
}
midas_api("PUT", "/db/CONS", update_data)

# 특정 절점(ID=10) 지지 해제
midas_api("DELETE", "/db/CONS", {"Assign": {"10": {}}})
```

---

## 2. `/db/NSPR` — Point Spring（點彈簧）<a id="db-nspr"></a>

為節點分配點彈簧。支持 Linear / Compression-Only / Tension-Only / Multi-Linear 四種類型。

**Endpoint:** `{base url}/db/NSPR`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後全面更正。** 舊版本把 COMP/TENS/MULTI 三種類型合併，錯誤地記為 `DIR`（1~4）、`DV` 以及並不存在的 `"SK"` 字段（文章 id `35945908301081`）。實際上 **COMP/TENS 使用 `STIFF`（單一勁度值）**，**MULTI 使用 `FUNCTION`（MLFC 函數 ID）**；`DIR` 是 0~6（含 Vector）的 enum，`DV` 是僅在 `DIR=6`（Vector）時使用的方向向量。LINEAR 類型的 `Cr`（阻尼係數陣列）也曾被遺漏。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `DV` 類型（文檔 `Array[Number,3]`，官方表格 `Array [Number,3)`）— 官方 Value 類型的拼寫和括號不一致。依據同一篇文章的 Schema 和請求範例采用現有寫法。
> - `DK` 類型（文檔 `Array[Number,3]`，官方表格 `Array [Number,3)`）— 官方 Value 類型的拼寫和括號不一致。依據同一篇文章的 Schema 和請求範例采用現有寫法。

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Point Spring · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | Spring Type · Linear: "LINEAR" · Compression-Only: "COMP" · Tension-Only: "TENS" · Multi-Linear: "MULTI" | `"TYPE"` | String | — | **Required** |
| (3) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Create Function Type · by Point Spring Function: 0 · by Surface Spring Function: 1 | `"FormType"` | Integer | 0 | Optional |

#### 僅限 LINEAR

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | 彈簧勁度 `[SDx, SDy, SDz, SRx, SRy, SRz]` | `"SDR"` | Array[Number,6] | — | Required |
| (6) | 固定選項 `[SDx, SDy, SDz, SRx, SRy, SRz]` | `"F_S"` | Array[Boolean,6] | false | Optional |
| (7) | [Linear 類型] 阻尼常數 | `"DAMPING"` | Boolean | false | Optional |
| (8) | 阻尼 `[Cx, Cy, Cz, CRx, CRy, CRz]` | `"Cr"` | Array[Number,6] | 0 | Optional |

#### 僅限 COMP(Compression-Only) / TENS(Tension-Only)

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | 勁度 | `"STIFF"` | Number | — | Required |
| (6) | 方向 · Dx(+):0 / Dx(–):1 / Dy(+):2 / Dy(–):3 / Dz(+):4 / Dz(–):5 / Vector:6 | `"DIR"` | Integer | — | Required |
| (7) | 法向量 · 當 "DIR" 為 6 時 | `"DV"` | Array[Number,3] | 0 | Optional |

#### 僅限 MULTI(Multi-Linear)

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | [Multi-Linear 類型] 已定義的力-變形函數 ID 編號 | `"FUNCTION"` | Integer | — | Required |
| (6) | 方向 · Dx(+):0 / Dx(–):1 / Dy(+):2 / Dy(–):3 / Dz(+):4 / Dz(–):5 / Vector:6 | `"DIR"` | Integer | — | Required |
| (7) | 法向量 · 當 "DIR" 為 6 時 | `"DV"` | Array[Number,3] | 0 | Optional |

#### 僅限 By Surface Spring Function（`FormType`=1 時統一追加）

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (9) | 框架寬度 | `"EFFAREA"` | Number | 0 | Optional |
| (10) | 地基反力係數 `[Kx, Ky, Kz]` | `"DK"` | Array[Number,3] | 0 | Optional |

### 請求本文範例

```json
{
  "Assign": {
    "2": {
      "ITEMS": [{
        "ID": 1, "TYPE": "LINEAR", "GROUP_NAME": "Service",
        "SDR": [33000, 34000, 35000, 33000000, 34000000, 35000000],
        "F_S": [false, false, false, false, false, false],
        "DAMPING": true,
        "Cr": [1, 2, 3, 4, 5, 6]
      }]
    },
    "4": {
      "ITEMS": [{
        "ID": 1, "TYPE": "COMP", "GROUP_NAME": "Service",
        "DIR": 4, "DV": [0, 0, 0], "STIFF": 1000000
      }]
    },
    "6": {
      "ITEMS": [{
        "ID": 1, "TYPE": "TENS", "GROUP_NAME": "Service",
        "DIR": 6, "DV": [0, -1, -1], "STIFF": 1000000
      }]
    },
    "8": {
      "ITEMS": [{
        "ID": 1, "TYPE": "MULTI", "GROUP_NAME": "Service",
        "DIR": 4, "DV": [0, 0, 0], "FUNCTION": 1
      }]
    }
  }
}
```

### Python 範例

```python
# --- NSPR: 점 스프링 배정 ---

# 절점 2: 선형 스프링 (수평 Kx=33000, Ky=34000, Kz=35000 kN/m)
nspr_linear = {
    "Assign": {
        "2": {
            "ITEMS": [{
                "ID": 2,
                "TYPE": "LINEAR",
                "GROUP_NAME": "Foundation_Spring",
                "SDR": [33000.0, 34000.0, 35000.0, 33000000.0, 34000000.0, 35000000.0],
                "F_S": [False, False, False, False, False, False]
            }]
        }
    }
}

# 절점 4: 압축 전용 스프링 — DIR=6(Vector), DV로 방향 지정 (토압 방향)
nspr_comp = {
    "Assign": {
        "4": {
            "ITEMS": [{
                "ID": 4,
                "TYPE": "COMP",
                "GROUP_NAME": "Soil_Spring",
                "DIR": 6,            # Vector 방식
                "DV": [0.0, -1.0, -1.0],
                "STIFF": 2000000.0
            }]
        }
    }
}

midas_api("POST", "/db/NSPR", nspr_linear)
midas_api("POST", "/db/NSPR", nspr_comp)

# 전체 조회
all_nspr = midas_api("GET", "/db/NSPR")
```

---

## 3. `/db/GSTP` — Define General Spring Type（定義一般彈簧類型）<a id="db-gstp"></a>

定義由使用者自定義完整 6×6 勁度、質量、阻尼矩陣的一般彈簧類型。  
`SPRING`、`MASS`、`DAMPING` 陣列由**上三角矩陣**的 21 個項組成。

**Endpoint:** `{base url}/db/GSTP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後更正。** 21 項陣列的索引與矩陣位置的對應關係，實際上是“先排 6 個對角項，再按行順序排列非對角項”（文章 id `35946004118169`，腳註 ¹⁾）。這與舊版本所寫的標准上三角（K11,K12,K13,...,K22,K23,...）順序不同，若按舊順序填充陣列，數值會落到完全不同的彈簧位置——該更正對實務影響很大，因此下方表格與範例已按原文整體替換。

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 一般彈簧名稱 | `"NAME"` | String | — | Required |
| 2 | 勁度矩陣選項 · True | `"OPT_STIFFNESS"` | Boolean | false | Optional |
| 3 | 勁度矩陣 ¹⁾ | `"SPRING"` | Array[Number,21] | 0 | Optional |
| 4 | 質量矩陣選項 | `"OPT_MASS"` | Boolean | false | Optional |
| 5 | 質量矩陣¹⁾ | `"MASS"` | Array[Number,21] | 0 | Optional |
| 6 | 阻尼矩陣選項 | `"OPT_DAMPING"` | Boolean | false | Optional |
| 7 | 阻尼矩陣¹⁾ | `"DAMPING"` | Array[Number,21] | 0 | Optional |

> **注意：** 只有當選項標誌為 `true` 時，`SPRING`/`MASS`/`DAMPING` 陣列才有效。

#### ¹⁾ 21 項陣列索引 ↔ 矩陣位置 (Row, Column) 對應關係（以 1 為起點）

| 索引（以 0 為起點） | 位置 | 索引 | 位置 | 索引 | 位置 |
| --- | --- | --- | --- | --- | --- |
| 0 | (1,1) | 7 | (1,3) | 14 | (2,6) |
| 1 | (2,2) | 8 | (1,4) | 15 | (3,4) |
| 2 | (3,3) | 9 | (1,5) | 16 | (3,5) |
| 3 | (4,4) | 10 | (1,6) | 17 | (3,6) |
| 4 | (5,5) | 11 | (2,3) | 18 | (4,5) |
| 5 | (6,6) | 12 | (2,4) | 19 | (4,6) |
| 6 | (1,2) | 13 | (2,5) | 20 | (5,6) |

先排對角項 (1,1)~(6,6) 共 6 個，之後從 (1,2) 開始按行順序排列非對角項。

### 請求本文範例

```json
{
  "Assign": {
    "3": {
      "NAME": "GS_Damping",
      "SPRING": [1, 7, 12, 16, 19, 21, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 17, 18, 20],
      "MASS": [1, 7, 12, 16, 19, 21, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 17, 18, 20]
    }
  }
}
```

> 上述範例與原文相同，數值本身只是表示其在陣列中位置的佔位符（placeholder），原文範例中沒有 `OPT_STIFFNESS`/`OPT_MASS`/`OPT_DAMPING` 選項標誌——實際使用時，需要同時將所用矩陣對應的選項設為 `true` 後發送。

### Python 範例

```python
# --- GSTP: 일반 스프링 타입 정의 ---
# 21항 순서(0-based): 0~5=대각항(1,1)~(6,6), 6~10=(1,2)~(1,6),
#                      11~14=(2,3)~(2,6), 15~17=(3,4)~(3,6),
#                      18~19=(4,5)~(4,6), 20=(5,6)

gstp_data = {
    "Assign": {
        "1": {
            "NAME": "Foundation_GS",
            "OPT_STIFFNESS": True,
            # 대각항만 값(비대각항 전부 0): idx0~5 = Kxx,Kyy,Kzz,Krxrx,Kryry,Krzrz
            "SPRING": [
                1000, 800, 800, 0, 0, 0,   # 대각항: Kx=1000, Ky=800, Kz=800, 회전 0
                0, 0, 0, 0, 0,              # (1,2)~(1,6)
                0, 0, 0, 0,                 # (2,3)~(2,6)
                0, 0, 0,                    # (3,4)~(3,6)
                0, 0,                       # (4,5)~(4,6)
                0                           # (5,6)
            ]
        }
    }
}

midas_api("POST", "/db/GSTP", gstp_data)
```

---

## 4. `/db/GSPR` — Assign General Spring Supports（分配一般彈簧支承）<a id="db-gspr"></a>

將 GSTP 中定義的一般彈簧類型分配給節點。

**Endpoint:** `{base url}/db/GSPR`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | General Spring · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 已定義的一般彈簧名稱 | `"TYPE_NAME"` | String | — | **Required** |

### 請求本文範例

```json
{
  "Assign": {
    "14": {
      "ITEMS": [
        { "ID": 14, "GROUP_NAME": "Service", "TYPE_NAME": "Foundation_GS" }
      ]
    }
  }
}
```

### Python 範例

```python
# --- GSPR: 일반 스프링 지지 배정 ---
# 사전조건: GSTP에 "Foundation_GS" 타입이 정의되어 있어야 함

gspr_data = {
    "Assign": {
        "10": {"ITEMS": [{"ID": 10, "GROUP_NAME": "Pile_Cap", "TYPE_NAME": "Foundation_GS"}]},
        "11": {"ITEMS": [{"ID": 11, "GROUP_NAME": "Pile_Cap", "TYPE_NAME": "Foundation_GS"}]},
        "12": {"ITEMS": [{"ID": 12, "GROUP_NAME": "Pile_Cap", "TYPE_NAME": "Foundation_GS"}]},
    }
}

midas_api("POST", "/db/GSPR", gspr_data)
```

---

## 5. `/db/SSPS` — Surface Spring（面彈簧）<a id="db-ssps"></a>

在單元（框架、板、實體）的面或邊上分配基于地基反力係數的彈簧。

**Endpoint:** `{base url}/db/SSPS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Surface Spring · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Element Type · Frame: "FRAME" · Planar(Face): "PLANAR(FACE)" · Planar(Edge): "PLANAR(EDGE)" · Solid(Face): "SOLID" | `"ELEM_TYPE"` | String | — | **Required** |
| (4) | Frame (局部軸) · 局部 x: 2 · 局部 y: 0 · 局部 z: 1 Planar & Solid (Edge Face) · Edge#1: 0 · Edge#2: 1 · Edge#3: 2 · Edge#4: 3 | `"EDGE_FACE"` | Integer | 0 | Optional |
| (5) | Spring Type · Linear: 0 · Comp. -only: 1 · Tens. -only: 2 | `"SPRING_TYPE"` | Integer | 0 | Optional |
| (6) | 地基反力係數 (Ks) | `"MODULUS"` | Number | — | **Required** |
| (7) | 寬度 · 僅適用于 Frame 類型 | `"WIDTH"` | Number | — | **Required** |

### 請求本文範例 (FRAME / PLANAR / SOLID)

```json
{
  "Assign": {
    "1": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Soil", "ELEM_TYPE": "FRAME",
        "EDGE_FACE": 1, "WIDTH": 1.2, "SPRING_TYPE": 0, "MODULUS": 500
      }]
    },
    "21": {
      "ITEMS": [{
        "ID": 21, "GROUP_NAME": "Soil", "ELEM_TYPE": "PLANAR(FACE)",
        "SPRING_TYPE": 0, "MODULUS": 500
      }]
    },
    "41": {
      "ITEMS": [{
        "ID": 41, "GROUP_NAME": "Soil", "ELEM_TYPE": "SOLID",
        "EDGE_FACE": 4, "SPRING_TYPE": 0, "MODULUS": 500
      }]
    }
  }
}
```

### Python 範例

```python
# --- SSPS: 면 스프링 배정 ---
# 판요소(PLANAR) 지반스프링 - 지하외벽/기초 슬래브 모델링에 활용

ssps_data = {
    "Assign": {
        # 판요소 ID 5: 기초 슬래브 면에 선형 지반 반력 스프링 Ks=30000 kN/m³
        "5": {
            "ITEMS": [{
                "ID": 5,
                "GROUP_NAME": "Foundation_Slab",
                "ELEM_TYPE": "PLANAR(FACE)",
                "SPRING_TYPE": 0,   # 0 = Linear
                "MODULUS": 30000.0  # Ks (kN/m³)
            }]
        },
        # 프레임요소 ID 3: 말뚝 측면에 압축 전용 수평 스프링
        "3": {
            "ITEMS": [{
                "ID": 3,
                "GROUP_NAME": "Pile_Side",
                "ELEM_TYPE": "FRAME",
                "EDGE_FACE": 0,     # Local y 방향
                "WIDTH": 1.0,
                "SPRING_TYPE": 1,   # 1 = Compression-Only
                "MODULUS": 10000.0  # Ks (kN/m³)
            }]
        }
    }
}

midas_api("POST", "/db/SSPS", ssps_data)
```

---

## 6. `/db/ELNK` — Elastic Link（彈性連結）<a id="db-elnk"></a>

在兩個節點之間分配彈性連結。連接類型通過 `LINK` 鍵區分，支持 7 種。

**Endpoint:** `{base url}/db/ELNK`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 通用參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 已分配的節點號 · [i 節點, j 節點] | `"NODE"` | Array[Integer,2] | — | **Required** |
| 2 | 邊界群組名稱 | `"BNGR_NAME"` | String | Blank | Optional |
| 3 | Beta 角 | `"ANGLE"` | Number | 0 | Optional |
| 4 | 連接類型 | `"LINK"` | String | — | Required |

### 按 LINK 類型的追加參數

> ⚠️ 原文 Specifications 表格將 `"LINK"` 值寫為 `"MULTI LINEAR"`、`"RAIL INTERACT"`（含空格），但 JSON Schema 和 Request Example 均使用不含空格的 `"MULTILINEAR"`、`"RAILINTERACT"`（範例優先于表格）。下方為正確寫法，請勿改回（文章 id `35946439146649`，2026-08-25 確認）。

| LINK 值 | 說明 | 追加鍵 |
|---------|------|---------|
| `"GEN"` | General（6 自由度彈簧） | `SDR[6]`, `R_S[6]`, `bSHEAR`, `DR[2]` |
| `"RIGID"` | 剛性連結 | （無） |
| `"SADDLE"` | 鞍座（橋梁支承專用） | （無） |
| `"TENS"` | Tension-Only | `SDR[6]`（僅 Dx 有效） |
| `"COMP"` | Compression-Only | `SDR[6]`（僅 Dx 有效） |
| `"MULTILINEAR"` | Multi-Linear | `DIR`(0=Dx/1=Dy/2=Dz/3=Rx/4=Ry/5=Rz)、`MLFC`(函數 ID)、`bSHEAR`、`DRENDI` |
| `"RAILINTERACT"` | Rail Track Interaction（軌道相互作用） | `DIR`(**僅 1=Dy/2=Dz 有效** — 與 Multi-Linear 的 enum 範圍不同)、`RLFC`(函數 ID)、`bSHEAR`、`DRENDI` |

`SDR` / `R_S` 陣列順序：`[SDx, SDy, SDz, SRx, SRy, SRz]`  
`DIR` 值：0=Dx, 1=Dy, 2=Dz, 3=Rx, 4=Ry, 5=Rz

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "NODE": [1, 2], "LINK": "GEN", "ANGLE": 0,
      "SDR": [1000, 500, 500, 0, 0, 0],
      "R_S": [false, false, false, false, false, false],
      "bSHEAR": false, "DR": [0, 0]
    },
    "3": { "NODE": [3, 4], "LINK": "RIGID", "ANGLE": 0, "BNGR_NAME": "Service" },
    "5": { "NODE": [5, 6], "LINK": "COMP", "ANGLE": 0, "SDR": [1100, 0, 0, 0, 0, 0] },
    "6": {
      "NODE": [6, 7], "LINK": "MULTILINEAR", "ANGLE": 0,
      "BNGR_NAME": "Service", "DIR": 1, "MLFC": 1, "DRENDI": 0.5
    }
  }
}
```

### Python 範例

```python
# --- ELNK: 탄성 링크 배정 ---

elnk_data = {
    "Assign": {
        # GEN 타입: 6 자유도 독립 스프링
        "1": {
            "NODE": [1, 2],
            "LINK": "GEN",
            "ANGLE": 0.0,
            "SDR": [5000.0, 3000.0, 3000.0, 0.0, 0.0, 0.0],  # kN/m
            "R_S": [False, False, False, False, False, False],
            "bSHEAR": False,
            "DR": [0.0, 0.0]
        },
        # RIGID 타입: 강체 링크
        "2": {
            "NODE": [3, 4],
            "LINK": "RIGID",
            "ANGLE": 0.0,
            "BNGR_NAME": "Seismic_Links"
        },
        # TENS 타입: 인장 전용
        "3": {
            "NODE": [5, 6],
            "LINK": "TENS",
            "ANGLE": 0.0,
            "SDR": [2000.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        },
        # MULTILINEAR 타입: 비선형 함수 참조 (MLFC ID=1 필요)
        "4": {
            "NODE": [7, 8],
            "LINK": "MULTILINEAR",
            "ANGLE": 0.0,
            "BNGR_NAME": "Nonlinear_Links",
            "DIR": 1,       # Dy 방향
            "MLFC": 1,      # Force-Deformation 함수 ID
            "DRENDI": 0.5   # 전단 스프링 위치 비율
        }
    }
}

midas_api("POST", "/db/ELNK", elnk_data)
```

---

## 7. `/db/RIGD` — Rigid Link（剛性連結）<a id="db-rigd"></a>

在主節點與多個從節點之間分配剛性連結。  
`DOF` 整數的每一位中，`1` 表示剛性，`0` 表示自由，位的順序為 DX↔第 6 位、DY↔第 5 位、DZ↔第 4 位、RX↔第 3 位、RY↔第 2 位、RZ↔第 1 位。

**Endpoint:** `{base url}/db/RIGD`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Rigid Link · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Degree of Freedom · 剛性: 1, 自由: 0 / 第 6 位: DX / 第 5 位: DY / 第 4 位: DZ / 第 3 位: RX / 第 2 位: RY / 第 1 位: RZ | `"DOF"` | Integer | — | **Required** |
| (4) | 從節點 ID 編號 | `"S_NODE"` | Array[Integer] | — | **Required** |

**DOF 範例：**  
`110001` → 約束 DX(=1)、DY(=1)、DZ(=0)、RX(=0)、RY(=0)、RZ(=1)

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Diaphragm",
        "DOF": 110001,
        "S_NODE": [2, 3, 4, 5, 6, 7, 8]
      }]
    }
  }
}
```

### Python 範例

```python
# --- RIGD: 강체 링크 (층 다이어프램 모델링에 사용) ---

rigd_data = {
    "Assign": {
        # 마스터 절점 1: DX, DY, RZ 구속 (평면 다이어프램)
        # DOF = 110001 → 6th(DX)=1, 5th(DY)=1, 4th(DZ)=0, 3rd(RX)=0, 2nd(RY)=0, 1st(RZ)=1
        "1": {
            "ITEMS": [{
                "ID": 1,
                "GROUP_NAME": "Floor_Diaphragm",
                "DOF": 110001,
                "S_NODE": [2, 3, 4, 5, 6, 7, 8, 9, 10]
            }]
        }
    }
}

midas_api("POST", "/db/RIGD", rigd_data)
```

---

## 8. `/db/NLLP` — General Link Properties（一般連接特性）<a id="db-nllp"></a>

定義一般連接 (General Link) 所使用的非線性特性。通過 `APPLICATION_TYPE` + `APPLICATION_TYPE_D` 的組合指定裝置類型。

**Endpoint:** `{base url}/db/NLLP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### APPLICATION_TYPE 組合表

| APPLICATION_TYPE | APPLICATION_TYPE_D | 說明 |
|------------------|--------------------|------|
| `"ELEMENT"` | `"SPG"` | Spring（彈簧） |
| `"ELEMENT"` | `"DSP"` | Linear Dashpot |
| `"ELEMENT"` | `"SLD"` | Spring & Linear Dashpot |
| `"ELEMENT2"` | `"VI"` | Viscous/Oil Damper → 引用內部 SDVI |
| `"ELEMENT2"` | `"VE"` | Viscoelastic Damper → 引用內部 SDVE |
| `"ELEMENT2"` | `"ST"` | Steel Damper → 引用內部 SDST |
| `"ELEMENT2"` | `"HY"` | Hysteretic Isolator → 引用內部 SDHY |
| `"ELEMENT2"` | `"IS"` | Isolator (MSS) → 引用內部 SDIS |
| `"FORCE"` | `"VD"` | Force-Type Viscoelastic Damper |
| `"FORCE"` | `"GAP"` | 間隙 |
| `"FORCE"` | `"HOOK"` | Hook |
| `"FORCE"` | `"HS"` | Hysteretic System |
| `"FORCE"` | `"LRBI"` | Lead Rubber Bearing Isolator |
| `"FORCE"` | `"FPSI"` | Friction Pendulum System Isolator |
| `"FORCE"` | `"TFPSI"` | Triple Friction Pendulum System Isolator |

### 請求參數（通用）

> ⚠️ **2026-08-25 複核後補充：** 通用字段之後遺漏了 `DIST_RATIO_DY`/`DIST_RATIO_DZ`/ `COUPLED_INPUT_METHOD` 3 項（文章 id `35946764618905`）。該原文篇幅龐大（6000 多行），`APPLICATION_TYPE`/`APPLICATION_TYPE_D` 的 14 種組合各自有單獨的參數集（各裝置的詳細物性），因此僅以上方“APPLICATION_TYPE 組合表”的概要程度來處理，不逐一記錄各組合的詳細字段（除 SDVI/SDVE/SDST/SDHY/SDIS 引用的內容之外，FORCE 系列的 GAP/HOOK/HS/LRBI/FPSI/TFPSI 等也不全部記錄）（與 SECT/TDMT 的原則相同）。

| No. | 說明 | 鍵 | 類型 | 必填 |
|-----|------|----|------|------|
| 1 | 一般連接特性名稱 | `"PROPERTY_NAME"` | String | - |
| 2 | 說明 | `"DESC"` | String | - |
| 3 | 應用類型 | `"APPLICATION_TYPE"` | String | - |
| 4 | 特性/裝置類型 | `"APPLICATION_TYPE_D"` | String | - |
| 5 | 自重 (總計) | `"TOTAL_WEIGHT"` | Number | - |
| 6 | 集中重量比 | `"L_WEIGHT_RATIO"` | Number | - |
| 7 | 使用質量選項 | `"OPT_USE_MASS"` | Boolean | - |
| 8 | 質量 (總計) | `"TOTAL_MASS"` | Number | - |
| 9 | 集中質量比 | `"L_MASS_RATIO"` | Number | - |
| 10 | 剪切彈簧位置選項 | `"OPT_SHEAR_SPR_LOC"` | Boolean | - |
| 11 | 距 I 端的距離比 (Dy) | `"DIST_RATIO_DY"` | Number | - |
| 12 | 距 I 端的距離比 (Dz) | `"DIST_RATIO_DZ"` | Number | - |
| 13 | 耦合輸入方式 | `"COUPLED_INPUT_METHOD"` | Integer | - |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "PROPERTY_NAME": "GL_Spring01", "APPLICATION_TYPE": "ELEMENT",
      "APPLICATION_TYPE_D": "SPG", "DESC": "Foundation Spring",
      "TOTAL_WEIGHT": 0, "OPT_USE_MASS": false
    },
    "11": {
      "PROPERTY_NAME": "GL_ViscousDamper01", "APPLICATION_TYPE": "ELEMENT2",
      "APPLICATION_TYPE_D": "VI", "DESC": "Seismic Viscous Damper"
    }
  }
}
```

### Python 範例

```python
# --- NLLP: 일반 링크 속성 정의 ---

nllp_data = {
    "Assign": {
        # 스프링 타입 일반 링크
        "1": {
            "PROPERTY_NAME": "GL_Isolator_Spring",
            "DESC": "Base Isolation Spring",
            "APPLICATION_TYPE": "ELEMENT",
            "APPLICATION_TYPE_D": "SPG",
            "TOTAL_WEIGHT": 0.0,
            "OPT_USE_MASS": False
        },
        # 지진격리장치 (납고무받침 - ELEMENT2 + IS)
        # 실제 장치 데이터는 SDIS에서 별도 정의
        "2": {
            "PROPERTY_NAME": "GL_LRB_01",
            "DESC": "Lead Rubber Bearing",
            "APPLICATION_TYPE": "ELEMENT2",
            "APPLICATION_TYPE_D": "IS"
        }
    }
}

midas_api("POST", "/db/NLLP", nllp_data)
```

<!-- om-fields:35946764618905 -->
**OM 原文補充字段 — General Link Properties ([35946764618905](https://support.midasuser.com/hc/en-us/articles/35946764618905))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 13 | [Element Type 1] Coupled Matrix for Stiffness ²⁾ · Except Linear Dashpot | `"LDP_EFF_STIFF_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| 14 | Coupled Matrix for Damping ²⁾ · Except Spring | `"LDP_EFF_DAMPING_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| 15 | Linear/Nonlinear Properties · Insert the data as an object / [Dx, Dy, Dz, Rx, Ry, Rz] | `"ITEMS"` | Array [Object, 6] | - | - |
| (1) | Activation Option - Linear Properties | `"LINEAR_PROP"` | Boolean | - | - |
| (2) | Stiffness · Except Linear Dashpot | `"EFF_STIFF"` | Number |  |  |
| (3) | Damping · Except Spring | `"EFF_DAMPING"` | Number |  |  |
| 13 | [Element Type 2: Seismic Control Devices] Seismic Control Devices Type ¹⁾ | `"SEIS_TYPE"` | String | - | - |
| 14 | Seismic Control Devices Properties | `"SEIS_PROP"` | String | - | - |
| 15 | Linear/Nonlinear Properties <strong> · </strong>Insert the data as an object / [Dx, Dy, Dz, Rx, Ry, Rz] | `"ITEMS"` | Array [Object, 6] | - | - |
| (2) | Stiffness | `"EFF_STIFF"` | Number |  |  |
| 13 | [Force Type: Boundary Nonlinear Analysis] Coupled Matrix for Stiffness ²⁾ | `"LDP_EFF_STIFF_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| 14 | Coupled Matrix for Damping ²⁾ | `"LDP_EFF_DAMPING_COUPLED_ITEMS"` | Array [Number, 15] | - | - |
| (3) | Damping | `"EFF_DAMPING"` | Number | - | - |
| (4) | Activation Option for Nonlinear Properties | `"NONLINEAR_PROP"` | Boolean | - | - |
| i. | [Viscoelastic Damper] Damper Type · Maxwell Model: 0 · Kelvin (Voigt) Model: 1 · Damper-Brace Assembly Model (Maxwell+Kelvin): 2 | `"DAMPER_TYPE"` | Integer | - | - |
| ii. | Damper Stiffness · Not use for Maxwell Model | `"DAMPER_STIFFNESS"` | Number | - | - |
| iii. | Reference Damping Force | `"DAMPING"` | Number | - | - |
| iv. | Damping Exponent | `"DAMPING_EXP"` | Number | - | - |
| v. | Bracing Stiffness · Not use for Kelvin Model | `"BRACING_STIFFNESS"` | Number | - | - |
| vi. | Reference Velocity | `"REF_VELOCITY"` | Number | - | - |
| i. | [Gap] Stiffness | `"STIFFNESS"` | Number | - | - |
| ii. | Open | `"OPN"` | Number | - | - |
| ii. | Yield Strength | `"YIELD_STRENGTH"` | Number | - | - |
| iii. | Post Yield Stiffness Ratio | `"POST_YIELD_STIFF_RATIO"` | Number | - | - |
| iv. | Yielding Exponent | `"YIELD_EXP"` | Number | - | - |
| v. | Hysteretic Loop Parameter Alpha | `"LOOP_PARAM_A"` | Number | - | - |
| vi. | Hysteretic Loop Parameter Beta | `"LOOP_PARAM_B"` | Number | - | - |
| iv. | Hysteretic Loop Parameter Alpha | `"LOOP_PARAM_A"` | Number | - | - |
| v. | Hysteretic Loop Parameter Beta | `"LOOP_PARAM_B"` | Number | - | - |
| ii. | Frictional Coefficient, Slow | `"FRIC_COEFF_SLOW"` | Number | - | - |
| iii. | Frictional Coefficient, Fast | `"FRIC_COEFF_FAST"` | Number | - | - |
| iv. | Rate Parameter | `"RATE_PARAMETER"` | Number | - | - |
| v. | Radius of Sliding Surface | `"RADIUS_OF_SLIDING_SURFACE"` | Number | - | - |
| vi. | Hysteretic Loop Parameter Alpha | `"LOOP_PARAM_A"` | Number | - | - |
| vii. | Hysteretic Loop Parameter Beta | `"LOOP_PARAM_B"` | Number | - | - |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AREA_PRESSURE`, `COEFF_UREF_ITEMS`, `DFPSI`, `FRIC_COEFF_FAST_ITEMS`, `FRIC_COEFF_SLOW_ITEMS`, `HEIGHT_IN`, `HEIGHT_OUT`, `INDEX`, `OPT_SYM_OUT`, `PARAM_COEFF_AP_ITEMS`, `PARAM_COEFF_HP_ITEMS`, `RADIUS_ITEMS`, `RADIUS_OF_SLIDING_SURFACE_ITEMS`, `RATE_PARAMETER_ITEMS`, `RATIO_COEFF_UP_ITEMS`, `RATIO_COEFF_UV_ITEMS`, `REF_AXIAL_PRESSURE`, `STIFFNESS_ITEMS`, `STOP_DISTANCE_ITEMS`

<!-- /om-fields -->


---

## 9. `/db/NLNK` — General Link（一般連接）<a id="db-nlnk"></a>

將 NLLP 中定義的一般連接特性分配到兩個節點之間。根據座標系（單元座標系/整體座標系）的不同，有三種方向指定方式。

**Endpoint:** `{base url}/db/NLNK`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 節點 1 ID 編號 | `"NODE1"` | Integer | — | **Required** |
| 2 | 節點 2 ID 編號 | `"NODE2"` | Integer | — | **Required** |
| 3 | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| 4 | 一般連接特性名稱 | `"PROP_NAME"` | String | — | Required |
| 5 | 非彈性鉸特性名稱 | `"IEHP_NAME"` | String | Blank | Optional |
| 6 | Reference Coordinate System · Element: 0 · Global: 1 | `"REF_SYSTEM"` | Integer | — | **Required** |
| — | **REF_SYSTEM=0（單元座標系）** | | | | |
| 7 | [Element] Beta 角 | `"BETA_ANGLE"` | Number | 0 | Optional |
| — | **REF_SYSTEM=1（整體座標系）– Angle 方式** | | | | |
| 7 | Input Method · 0=Angle | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | [Global - Angle] 角度 · 以物件形式輸入資料 | `"ANGLE_VALUES"` | Array[Object] | — | **Required** |
| — | **REF_SYSTEM=1（整體座標系）– 3Points 方式** | | | | |
| 7 | Input Method · 1=3 Points | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | 點值 `[P0[3], P1[3], P2[3]]` | `"POINT_VALUES"` | Array[Object,3] | — | Required |
| — | **REF_SYSTEM=1（整體座標系）– Vector 方式** | | | | |
| 7 | Input Method · 2=Vector | `"INPUT_METHOD"` | Integer | — | Required |
| 8 | 向量點 `[V1[3], V2[3]]` | `"VECTOR_VALUES"` | Array[Object,2] | — | Required |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "NODE1": 10, "NODE2": 11,
      "PROP_NAME": "GL_LRB_01", "REF_SYSTEM": 0, "BETA_ANGLE": 0,
      "GROUP_NAME": "Isolation_Layer"
    },
    "2": {
      "NODE1": 11, "NODE2": 12, "PROP_NAME": "GL_LRB_01",
      "REF_SYSTEM": 1, "INPUT_METHOD": 0,
      "ANGLE_VALUES": [{ "VALUE": [0, 0, 30] }]
    }
  }
}
```

### Python 範例

```python
# --- NLNK: 일반 링크 배정 ---
# 사전조건: NLLP에 "GL_LRB_01" 속성이 정의되어 있어야 함

nlnk_data = {
    "Assign": {
        # 요소 좌표계 기준, 베타각 0도
        "1": {
            "NODE1": 10, "NODE2": 11,
            "PROP_NAME": "GL_LRB_01",
            "IEHP_NAME": "",
            "REF_SYSTEM": 0,
            "BETA_ANGLE": 0.0,
            "GROUP_NAME": "Isolation_Level_1"
        },
        # 전역 좌표계 기준, 각도 방법
        "2": {
            "NODE1": 12, "NODE2": 13,
            "PROP_NAME": "GL_LRB_01",
            "REF_SYSTEM": 1,
            "INPUT_METHOD": 0,
            "ANGLE_VALUES": [{"VALUE": [0.0, 0.0, 0.0]}],
            "GROUP_NAME": "Isolation_Level_1"
        }
    }
}

midas_api("POST", "/db/NLNK", nlnk_data)
```

---

## 10. `/db/NLNK-M1` — General Link (Hyper-S)（一般連接 (Hyper-S)）<a id="db-nlnk-m1"></a>

用于 Hyper-S 求解器的一般連接分配端點。

> ⚠️ **2026-08-25 複核後全面補充。** 舊版本寫著“官方網站沒有 JSON Schema 範例”，僅保留了只有 3 個字段的佔位內容，但實際上文章 id `56511465190937`（928 行）中有完整的規格——這是本次定期檢查重新比對時發現的。其結構與第 9 節 `/db/NLNK` 幾乎相同（連座標系和輸入方式的分支也相同），只是缺少 `IEHP_NAME`（非線性鉸特性）。

**Endpoint:** `{base url}/db/NLNK-M1`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 一般連接特性名稱 | `"PROP_NAME"` | String | — | Required |
| 2 | 節點號 1 | `"NODE1"` | Integer | — | **Required** |
| 3 | 節點 2 ID | `"NODE2"` | Integer | — | Required |
| 4 | Reference Coordinate System · Element: 0 · Global: 1 | `"REF_SYSTEM"` | integer (enum) | — | **Required** |
| 5 (REF_SYSTEM=0) | Beta 角 | `"BETA_ANGLE"` | Number | 0 | Required |
| 6 (REF_SYSTEM=1) | [當 REF_SYSTEM = 1 時] Input Method · Angle: 0 · 3 Points: 1 · Vector: 2 | `"INPUT_METHOD"` | integer (enum) | — | **Required** |
| 7 (INPUT_METHOD=0) | [當 INPUT_METHOD = 0 時] 角度值 | `"ANGLE_VALUES"` | Array[Object] | — | **Required** |
| 8 (INPUT_METHOD=1) | [當 INPUT_METHOD = 1 時] 點值 | `"POINT_VALUES"` | Array[Object] | — | **Required** |
| 9 (INPUT_METHOD=2) | [當 INPUT_METHOD = 2 時] 向量值 | `"VECTOR_VALUES"` | Array[Object] | — | **Required** |
| 10 | 邊界群組名稱 | `"GROUP_NAME"` | String | — | Optional |

> ⚠️ 官方 Specifications 表格把 `NODE2` 的說明寫成與第一個節點行相同的 `Node Number 1`。因其是第二個節點，故保留了原有說明。

每個 `ANGLE_VALUES`/`POINT_VALUES`/`VECTOR_VALUES` 陣列元素均為 `{"VALUE": [x, y, z]}` 形式的 object（與 NLNK 相同）。

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "PROP_NAME": "NLL_PROP_1",
      "NODE1": 101,
      "NODE2": 102,
      "REF_SYSTEM": 0,
      "BETA_ANGLE": 0,
      "GROUP_NAME": "Boundary Group 1"
    },
    "2": {
      "PROP_NAME": "NLL_PROP_1",
      "NODE1": 101,
      "NODE2": 102,
      "REF_SYSTEM": 1,
      "INPUT_METHOD": 0,
      "ANGLE_VALUES": [{ "VALUE": [0, 0, 0] }],
      "GROUP_NAME": "Boundary Group 1"
    }
  }
}
```

### Python 範例

```python
# --- NLNK-M1: Hyper-S 전용 일반 링크 배정 ---
# Hyper-S 솔버 사용 시에만 유효, 구조는 /db/NLNK와 동일(IEHP_NAME 제외)

nlnk_m1_data = {
    "Assign": {
        "1": {
            "PROP_NAME": "GL_HyperS_Prop",
            "NODE1": 20,
            "NODE2": 21,
            "REF_SYSTEM": 0,
            "BETA_ANGLE": 0,
            "GROUP_NAME": "Isolation_Level_1"
        }
    }
}

midas_api("POST", "/db/NLNK-M1", nlnk_m1_data)
```

---

## 11. `/db/CGLP` — Change General Link Property（更改一般連接特性）<a id="db-cglp"></a>

將指定一般連接單元的特性更改為其他 NLLP 特性。

**Endpoint:** `{base url}/db/CGLP`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 一般連接 ID 編號 | `"GLINK_KEY"` | Integer | — | Required |
| 2 | 更改後的特性名稱 | `"CHANGE_PROPERTY_NAME"` | String | — | **Required** |
| 3 | 邊界群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |

### 請求本文範例

```json
{
  "Assign": {
    "1": { "GLINK_KEY": 1, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "Stage2" },
    "2": { "GLINK_KEY": 2, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "Stage2" }
  }
}
```

### Python 範例

```python
# --- CGLP: 일반 링크 속성 변경 (시공단계별 속성 교체에 사용) ---

cglp_data = {
    "Assign": {
        # 일반 링크 요소 1, 2의 속성을 "GL_LRB_02"로 교체
        "1": {"GLINK_KEY": 1, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "PostTension"},
        "2": {"GLINK_KEY": 2, "CHANGE_PROPERTY_NAME": "GL_LRB_02", "GROUP_NAME": "PostTension"},
    }
}

midas_api("POST", "/db/CGLP", cglp_data)
```

---

## 12. `/db/FRLS` — Beam End Release（梁端部釋放）<a id="db-frls"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `VALUE_I` 類型（文檔 `Array[Number,7]`，官方表格 `Number`）— 官方文章 35947184258585 的請求範例「Beam End Release」中，`Assign.9.ITEMS.VALUE_I` 使用 `[0.1,0.2,0.3,0.4,0.5,0.6,0.7]`（array）。
> - `VALUE_J` 類型（文檔 `Array[Number,7]`，官方表格 `Number`）— 官方文章 35947184258585 的請求範例「Beam End Release」中，`Assign.9.ITEMS.VALUE_J` 使用 `[0.1,0.2,0.3,0.4,0.5,0.6,0.7]`（array）。

釋放梁單元端部的自由度。`FLAG_I`/`FLAG_J` 為 7 位字符串 `[Fx, Fy, Fz, Mx, My, Mz, Mb]`，`1` 表示釋放，`0` 表示連接。  
當 `bVALUE=true` 時，在 `VALUE_I`/`VALUE_J` 中輸入部分固定度（Partial Fixity）值。

**Endpoint:** `{base url}/db/FRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Beam End Release · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Input Method · Relative: false · Value: true | `"bVALUE"` | Boolean | false | Optional |
| (4) | 釋放 i 節點 | `"FLAG_I"` | String | — | **Required** |
| (5) | i 節點的部分固定度 · [Fx, Fy, Fz, Mx, My, Mz, Mb ] | `"VALUE_I"` | Array[Number,7] | 0 | Optional |
| (6) | 釋放 j 節點 | `"FLAG_J"` | String | — | **Required** |
| (7) | j 節點的部分固定度 · [Fx, Fy, Fz, Mx, My, Mz, Mb ] | `"VALUE_J"` | Array[Number,7] | 0 | Optional |

### 請求本文範例

```json
{
  "Assign": {
    "9": {
      "ITEMS": [{
        "ID": 9, "GROUP_NAME": "Service", "bVALUE": false,
        "FLAG_I": "0000100", "VALUE_I": [0, 0, 0, 0, 0, 0, 0],
        "FLAG_J": "0000100", "VALUE_J": [0, 0, 0, 0, 0, 0, 0]
      }]
    }
  }
}
```

### Python 範例

```python
# --- FRLS: 보 단부 모멘트 해제 (핀 접합 모델링) ---
# FLAG 코드: "0000110" → My, Mz 해제 (핀 접합)
# FLAG 코드: "0000010" → Mz만 해제 (2D 핀)
# FLAG 코드: "0001110" → Mx, My, Mz 해제 (완전 힌지)

frls_data = {
    "Assign": {
        # 보 요소 9: 양단 My 해제 (단순보 수직 면내 핀 접합)
        "9": {
            "ITEMS": [{
                "ID": 9,
                "GROUP_NAME": "Pin_Beam",
                "bVALUE": False,
                "FLAG_I": "0000100",   # My 해제
                "VALUE_I": [0, 0, 0, 0, 0, 0, 0],
                "FLAG_J": "0000100",   # My 해제
                "VALUE_J": [0, 0, 0, 0, 0, 0, 0]
            }]
        },
        # 보 요소 12: i단 완전 핀, j단 모멘트 연속
        "12": {
            "ITEMS": [{
                "ID": 12,
                "GROUP_NAME": "Pin_Beam",
                "bVALUE": False,
                "FLAG_I": "0001110",   # Mx, My, Mz 해제
                "VALUE_I": [0, 0, 0, 0, 0, 0, 0],
                "FLAG_J": "0000000",   # 완전 연속
                "VALUE_J": [0, 0, 0, 0, 0, 0, 0]
            }]
        }
    }
}

midas_api("POST", "/db/FRLS", frls_data)
```

---

## 13. `/db/OFFS` — Beam End Offsets（梁端部偏心）<a id="db-offs"></a>

對梁單元端部施加偏心（偏移）。按整體座標系 (GLOBAL) 或單元座標系 (ELEMENT) 輸入。

**Endpoint:** `{base url}/db/OFFS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Beam End Offsets · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Reference Coordinate System · Global : "GLOBAL" · Element : "ELEMENT" | `"TYPE"` | String | — | **Required** |
| — | **僅限 GLOBAL** | | | | |
| (4) | [Global ¹⁾] N1 端沿 GCS X 方向的端部偏移距離向量 | `"RGDXi"` | Number | 0 | Optional |
| (5) | [Global ¹⁾] N1 端沿 GCS Y 方向的端部偏移距離向量 | `"RGDYi"` | Number | 0 | Optional |
| (6) | [Global ¹⁾] N1 端沿 GCS Z 方向的端部偏移距離向量 | `"RGDZi"` | Number | 0 | Optional |
| (7) | [Global ¹⁾] N2 端沿 GCS X 方向的端部偏移距離向量 | `"RGDXj"` | Number | 0 | Optional |
| (8) | [Global ¹⁾] N2 端沿 GCS Y 方向的端部偏移距離向量 | `"RGDYj"` | Number | 0 | Optional |
| (9) | [Global ¹⁾] N2 端沿 GCS Z 方向的端部偏移距離向量 | `"RGDZj"` | Number | 0 | Optional |
| — | **僅限 ELEMENT** | | | | |
| (4) | [Element ¹⁾] N1 端在單元局部 (+) X-Y 平面內的端部偏移距離 | `"RGDYi"` | Number | 0 | Optional |
| (5) | [Element ¹⁾] N1 端在單元局部 (+) X-Z 平面內的端部偏移距離 | `"RGDZi"` | Number | 0 | Optional |
| (6) | [Element ¹⁾] N2 端在單元局部 (+) X-Y 平面內的端部偏移距離 | `"RGDYj"` | Number | 0 | Optional |
| (7) | [Element ¹⁾] N2 端在單元局部 (+) X-Z 平面內的端部偏移距離 | `"RGDZj"` | Number | 0 | Optional |

### 請求本文範例

```json
{
  "Assign": {
    "8": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service", "TYPE": "GLOBAL",
        "RGDXi": 0.11, "RGDYi": 0.12, "RGDZi": 0.13,
        "RGDXj": 0.21, "RGDYj": 0.22, "RGDZj": 0.23
      }]
    },
    "7": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service", "TYPE": "ELEMENT",
        "RGDYi": 0.11, "RGDZi": 0.12, "RGDYj": 0.21, "RGDZj": 0.22
      }]
    }
  }
}
```

### Python 範例

```python
# --- OFFS: 보 단부 오프셋 (슬래브·거더 편심 모델링) ---

offs_data = {
    "Assign": {
        # 요소 5: 슬래브와 거더의 중립축 차이 반영 (요소 좌표계)
        # z방향 오프셋 0.15m (슬래브 상단 - 거더 중립축 거리)
        "5": {
            "ITEMS": [{
                "ID": 5,
                "GROUP_NAME": "Slab_Offset",
                "TYPE": "ELEMENT",
                "RGDYi": 0.0,
                "RGDZi": 0.15,  # m 단위, 슬래브-거더 편심
                "RGDYj": 0.0,
                "RGDZj": 0.15
            }]
        }
    }
}

midas_api("POST", "/db/OFFS", offs_data)
```

---

## 14. `/db/PRLS` — Plate End Release（板端部釋放）<a id="db-prls"></a>

釋放板單元各節點位置的自由度。N1∼N4 為板的各角點節點，陣列值 `1` 表示釋放，`0` 表示連接。  
陣列順序：`[Fx, Fy, Fz, Mx, My]`

**Endpoint:** `{base url}/db/PRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Plate End Release · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | Position - N1 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N1"` | Array[Integer,5] | — | **Required** |
| (4) | Position - N2 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N2"` | Array[Integer,5] | — | **Required** |
| (5) | Position - N3 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N3"` | Array[Integer,5] | — | **Required** |
| (6) | Position - N4 · Release: 1 · Connect: 0 · [Fx, Fy, Fz, Mx, My] | `"N4"` | Array[Integer,5] | — | **Required** |

### 請求本文範例

```json
{
  "Assign": {
    "21": {
      "ITEMS": [{
        "ID": 21, "GROUP_NAME": "Service",
        "N1": [1, 0, 1, 0, 1],
        "N2": [1, 0, 1, 0, 1],
        "N3": [1, 0, 1, 0, 1],
        "N4": [1, 0, 1, 0, 1]
      }]
    }
  }
}
```

### Python 範例

```python
# --- PRLS: 판 단부 해제 ---
# N1~N4: 판 요소의 4개 절점 순서대로 해제 조건 지정
# [Fx, Fy, Fz, Mx, My] = 1이면 해제

prls_data = {
    "Assign": {
        "21": {
            "ITEMS": [{
                "ID": 21,
                "GROUP_NAME": "Slab_Release",
                "N1": [0, 0, 0, 0, 0],  # 완전 연속
                "N2": [0, 0, 0, 0, 0],
                "N3": [0, 0, 0, 0, 1],  # My 해제
                "N4": [0, 0, 0, 0, 1]   # My 해제
            }]
        }
    }
}

midas_api("POST", "/db/PRLS", prls_data)
```

---

## 15. `/db/MLFC` — Force-Deformation Function（力-變形函數）<a id="db-mlfc"></a>

定義供 Elastic Link (MULTILINEAR) 或 General Link (FORCE 類型) 引用的非線性力-位移函數。

**Endpoint:** `{base url}/db/MLFC`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | 函數名稱 | `"NAME"` | String | — | Required |
| 2 | Type of Function · Force: "FORCE" · Moment: "MOMENT" | `"TYPE"` | String | `"MOMENT"` | Optional |
| 3 | Symmetric Boolean · Symmetric: true · Unsymmetric: false | `"SYMM"` | Boolean | false | Optional |
| 4 | 函數 ID | `"FUNC_ID"` | Integer | 0 | Optional |
| 5 | 函數資料 · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | X 軸 · Force: 位移 · Moment: 弧度 | `"X"` | Number | — | **Required** |
| (2) | Y 軸 | `"Y"` | Number | — | **Required** |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "NAME": "Force_Deform_Isolator",
      "TYPE": "FORCE", "SYMM": false, "FUNC_ID": 0,
      "ITEMS": [
        { "X": -0.20, "Y": -1200 },
        { "X": -0.05, "Y": -500 },
        { "X":  0.00, "Y":    0 },
        { "X":  0.05, "Y":  500 },
        { "X":  0.20, "Y": 1200 }
      ]
    },
    "2": {
      "NAME": "Moment_Radian_Hinge",
      "TYPE": "MOMENT", "SYMM": true, "FUNC_ID": 0,
      "ITEMS": [
        { "X": 0.00, "Y":    0 },
        { "X": 0.01, "Y":  500 },
        { "X": 0.03, "Y":  800 },
        { "X": 0.10, "Y":  900 }
      ]
    }
  }
}
```

### Python 範例

```python
# --- MLFC: 힘-변위 함수 정의 ---
# ELNK MULTILINEAR 타입 또는 NLLP FORCE 타입에서 MLFC ID를 참조

mlfc_data = {
    "Assign": {
        "1": {
            "NAME": "Bilinear_Isolator_FD",
            "TYPE": "FORCE",
            "SYMM": False,          # 비대칭 (인장/압축 다른 경우)
            "FUNC_ID": 0,
            "ITEMS": [
                {"X": -0.200, "Y": -1200.0},   # 최대 압축
                {"X": -0.050, "Y":  -300.0},   # 항복 전
                {"X":  0.000, "Y":     0.0},   # 원점
                {"X":  0.050, "Y":   300.0},   # 항복 후
                {"X":  0.200, "Y":  1200.0}    # 최대 인장
            ]
        }
    }
}

midas_api("POST", "/db/MLFC", mlfc_data)
```

---

## 16. `/db/SDVI` — Seismic Device – Viscous/Oil Damper（耐震裝置 – 黏滯/油阻尼器）<a id="db-sdvi"></a>

定義耐震用黏滯阻尼器 (Viscous Damper) 或油阻尼器 (Oil Damper) 的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="VI"` 引用。

**Endpoint:** `{base url}/db/SDVI`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用資料 | `"COMMON"` | Object | Required |
| (1) | 名稱 | `"NAME"` | String | Required |
| (2) | 說明 | `"DESC"` | String | Optional |
| (3) | Input Method · 0=使用者輸入, 1=參考 DB | `"INPUT_METHOD"` | Integer | Required |
| (4) | 廠商 | `"COMPANY"` | String | Required |
| (5) | 產品名稱 | `"PRODUCT_NAME"` | String | Required |
| (6) | 型號 | `"TYPE_NUMBER"` | String | Required |
| 2 | 裝置類型 | `"DEVICE_TYPE"` | String | Optional |
| 3 | 阻尼器模型 · 0=Single Dashpot, 1=Kelvin(Voigt), 2=Maxwell | `"DAMPER_TYPE"` | Integer | Required |
| 4 | Dashpot 類型 · 0=Linear Elastic, 1=Bilinear, 2=Exponential | `"DASHPOT_TYPE"` | Integer | Required |
| 5 | Input Type · 0=阻尼比 α₁, 1=阻尼常數 C₁ | `"INPUT_TYPE"` | Integer | Required |
| 6 | Input Type（用于 Exponential Function Type） | `"INPUT_TYPE_EXFN"` | Integer | Required |
| 7 | 特性資料（每個 DOF 6 項） | `"ITEM"` | Array[Object,6] | Required |
| (1) | 是否啟用 DOF | `"OPT_DOF"` | Boolean | Required |
| (2) | 初始阻尼係數 CE | `"CE"` | Number | Required |
| (3) | 最大阻尼力 P₁ | `"P1"` | Number | Required |
| (4) | 二次阻尼係數 C₁ | `"C1"` | Number | Required |
| (5) | 阻尼折減係數 α₁ | `"ALPHA1"` | Number | Required |
| (6) | 初始勁度 K₀ | `"K0"` | Number | Required |
| (7) | 阻尼力 (Exponential, Damping Force) | `"EXFN_PY"` | Number | Required |
| (8) | 參考速度 (Exponential, Reference Velocity) | `"EXFN_VY"` | Number | Required |
| (9) | 阻尼指數 (Exponential, Damping Exponent) | `"EXFN_DE"` | Number | Required |
| (10) | 阻尼係數 (Exponential, Damping Coefficient) | `"EXFN_DC"` | Number | Required |
| (11) | 是否使用 Exponential 初始阻尼係數 | `"OPT_EXFN_CE"` | Boolean | Required |
| (12) | Exponential 初始阻尼係數值 | `"EXFN_CE"` | Number | Required |

> ⚠️ **2026-08-25 複核後補充：** 遺漏了 `INPUT_TYPE_EXFN`（最上層）和 `ITEM[]` 中 (7)~(12) 共 6 個僅用于 Exponential Function Type（`DASHPOT_TYPE=2`）的字段。從原文 Request Example 來看，無論 `DASHPOT_TYPE` 取何值，`ITEM[]` 的每個元素髮送時都始終包含全部 12 個字段（文章 id `35947995586713`）。

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "ViscousDamper_D01", "DESC": "",
        "INPUT_METHOD": 0, "COMPANY": "", "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "DEVICE_TYPE": "",
      "DAMPER_TYPE": 0,
      "DASHPOT_TYPE": 0,
      "INPUT_TYPE": 0,
      "INPUT_TYPE_EXFN": 0,
      "ITEM": [
        { "OPT_DOF": true, "CE": 13000, "P1": 0, "C1": 0, "ALPHA1": 0, "K0": 0,
          "EXFN_PY": 1, "EXFN_VY": 1, "EXFN_DE": 0.3, "EXFN_DC": 1,
          "OPT_EXFN_CE": false, "EXFN_CE": 1 },
        { "OPT_DOF": false, "CE": 0, "P1": 0, "C1": 0, "ALPHA1": 0, "K0": 0,
          "EXFN_PY": 1, "EXFN_VY": 1, "EXFN_DE": 0.3, "EXFN_DC": 1,
          "OPT_EXFN_CE": false, "EXFN_CE": 1 }
      ]
    }
  }
}
```

### Python 範例

```python
# --- SDVI: 점성 댐퍼 물성 정의 ---
# ITEM 배열 순서: Dx, Dy, Dz, Rx, Ry, Rz
# DASHPOT_TYPE 값과 무관하게 ITEM 각 원소는 12개 필드를 모두 전송해야 함

def make_dof_item(active, CE=0, P1=0, C1=0, alpha1=1.0, K0=0,
                   exfn_py=1, exfn_vy=1, exfn_de=0.3, exfn_dc=1,
                   opt_exfn_ce=False, exfn_ce=1):
    return {
        "OPT_DOF": active, "CE": CE, "P1": P1, "C1": C1, "ALPHA1": alpha1, "K0": K0,
        "EXFN_PY": exfn_py, "EXFN_VY": exfn_vy, "EXFN_DE": exfn_de, "EXFN_DC": exfn_dc,
        "OPT_EXFN_CE": opt_exfn_ce, "EXFN_CE": exfn_ce
    }

sdvi_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "OilDamper_500kN",
                "DESC": "Seismic Oil Damper 500kN",
                "INPUT_METHOD": 0,
                "COMPANY": "SUMITOMO",
                "PRODUCT_NAME": "OD-500",
                "TYPE_NUMBER": "OD500-A"
            },
            "DEVICE_TYPE": "",
            "DAMPER_TYPE": 2,       # Maxwell 모델
            "DASHPOT_TYPE": 2,      # 지수함수 타입
            "INPUT_TYPE": 0,        # 감쇠비 α₁ 입력
            "INPUT_TYPE_EXFN": 0,
            "ITEM": [
                make_dof_item(True,  CE=500, P1=1000, C1=200, alpha1=0.5),  # Dx 활성
                make_dof_item(False),   # Dy 비활성
                make_dof_item(False),   # Dz
                make_dof_item(False),   # Rx
                make_dof_item(False),   # Ry
                make_dof_item(False),   # Rz
            ]
        }
    }
}

midas_api("POST", "/db/SDVI", sdvi_data)
```

---

## 17. `/db/SDVE` — Seismic Device – Viscoelastic Damper（耐震裝置 – 黏彈性阻尼器）<a id="db-sdve"></a>

定義黏彈性阻尼器 (Viscoelastic Damper) 的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="VE"` 引用。

**Endpoint:** `{base url}/db/SDVE`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後全面補充。** 舊版本只有 `COMMON`/`MATERIAL_TYPE`/`SHEAR_AREA` 3 個字段，而原文（文章 id `35948062417049`）的實際 Request Example 還額外發送了下列 14 個字段——僅憑表格無法得知，只有通過 Request Example 才能確認。

| No. | 說明 | 鍵 | 類型 | 必填 |
|-----|------|----|------|------|
| 1 | Common Data（與 SDVI 結構相同） | `"COMMON"` | Object | Required |
| 2 | Material Type · `"GR100"` / `"GR300"` / `"SR05"` / `"GR400"` / `"CST"` / `"TRC"` | `"MATERIAL_TYPE"` | String | Required |
| 3 | 剪切面積 | `"SHEAR_AREA"` | Number | Required |
| 4 | 厚度 | `"THICKNESS"` | Number | Required |
| 5 | 乘數 | `"MULTIPL"` | Number | Required |
| 6 | 方向（`"Dx"`/`"Dy"`/`"Dz"` 等） | `"DIR"` | String | Required |
| 7 | 頻率 | `"FREQ"` | Number | Required |
| 8 | 勁度係數 | `"STIFF_FACTOR"` | Number | Required |
| 9 | 阻尼係數 | `"DAMP_FACTOR"` | Number | Required |
| 10 | 參考溫度 | `"REF_T"` | Number | Required |
| 11 | 極限變形 | `"LIMIT_DEF"` | Number | Required |
| 12 | 有效勁度 | `"EFF_STIFF"` | Number | Required |
| 13 | 等效阻尼 | `"EQUI_DAMP"` | Number | Required |
| 14 | 是否使用安裝勁度 | `"OPT_MOUNT_STIFF"` | Boolean | Required |
| 15 | 安裝勁度 | `"MOUNT_STIFF"` | Number | Required |
| 16 | 是否使用動摩擦 | `"OPT_KINETIC_FRIC"` | Boolean | Required |
| 17 | 動摩擦 | `"KINETIC_FRIC"` | Number | Required |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "Viscoelastic01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "MATERIAL_TYPE": "GR100",
      "SHEAR_AREA": 0.2,
      "THICKNESS": 0.02,
      "MULTIPL": 1,
      "DIR": "Dx",
      "FREQ": 0,
      "STIFF_FACTOR": 1,
      "DAMP_FACTOR": 1,
      "REF_T": 20,
      "LIMIT_DEF": 0.3,
      "EFF_STIFF": 0,
      "EQUI_DAMP": 0,
      "OPT_MOUNT_STIFF": true,
      "MOUNT_STIFF": 1200,
      "OPT_KINETIC_FRIC": false,
      "KINETIC_FRIC": 0
    }
  }
}
```

### Python 範例

```python
# --- SDVE: 점탄성 댐퍼 물성 정의 ---

sdve_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "VE_Damper_GR100",
                "DESC": "Viscoelastic Damper - SUMITOMO GR100",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "GR100-Series",
                "TYPE_NUMBER": "GR100-200"
            },
            "MATERIAL_TYPE": "GR100",   # SUMITOMO GR100 재료
            "SHEAR_AREA": 0.2,          # 전단 면적 (m²)
            "THICKNESS": 0.02,          # 두께 (m)
            "MULTIPL": 1,               # 배수(적층 개수 등)
            "DIR": "Dx",
            "FREQ": 0,
            "STIFF_FACTOR": 1,
            "DAMP_FACTOR": 1,
            "REF_T": 20,                # 기준 온도 (°C)
            "LIMIT_DEF": 0.3,           # 한계 변형
            "EFF_STIFF": 0,
            "EQUI_DAMP": 0,
            "OPT_MOUNT_STIFF": True,
            "MOUNT_STIFF": 1200,
            "OPT_KINETIC_FRIC": False,
            "KINETIC_FRIC": 0
        }
    }
}

midas_api("POST", "/db/SDVE", sdve_data)
```

<!-- om-fields:35948062417049 -->
**OM 原文補充字段 — Seismic Device - Viscoelastic Damper ([35948062417049](https://support.midasuser.com/hc/en-us/articles/35948062417049))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 18. `/db/SDST` — Seismic Device – Steel Damper（耐震裝置 – 鋼阻尼器）<a id="db-sdst"></a>

定義鋼阻尼器 (Steel Damper) 的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="ST"` 引用。

**Endpoint:** `{base url}/db/SDST`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後全面更正。** 原文 Specifications 表格寫著該端點含有 `MATERIAL_TYPE`（SUMITOMO GR100 等）和 `MULTIPL` 字段，但這應是**第 17 節 SDVE（黏彈性阻尼器）頁面的內容被誤混入**——JSON Schema 和實際 Request Example 中都沒有 `MATERIAL_TYPE`。實際使用的是 `K0`/`P1`/`ALPHA1`/`KB` 以及各滯回模型的子物件（`BL2`/`LY2`/`LY3`/`IK2`）（文章 id `35948150053529`）。

| No. | 說明 | 鍵 | 類型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用資料 | `"COMMON"` | Object | Required |
| 2 | 方向 | `"DIR"` | String | Required |
| 3 | Hysteresis Model · Degrading Bilinear: `"BL2"` / Low Yielding Steel(LY2): `"LY2"` / Low Yielding Steel(LY3): `"LY3"` / Isotropic-Kinematic(IK2): `"IK2"` | `"SDST_HYS_MODEL"` | String | Required |
| 4 | 初始勁度 (K0) | `"K0"` | Number | Required |
| 5 | 降伏強度 (P1) | `"P1"` | Number | Required |
| 6 | 勁度係數 (α1) | `"ALPHA1"` | Number | Required |
| 7 | 安裝部件勁度 (Kb) | `"KB"` | Number | Required |

#### 按 `SDST_HYS_MODEL` 劃分的子物件

| 模型 | Key | 子字段 |
| --- | --- | --- |
| `"BL2"` | `"BL2"` | `BETA`(Exponent in Unloading Stiffness Calculation) |
| `"LY2"` | `"LY2"` | `ALPHA2`(Stiffness Factor)、`THETA`(Strength Factor) |
| `"LY3"` | `"LY3"` | `ALPHA2`、`THETA`、`GAMMA`(Stiffness Ratio) |
| `"IK2"` | `"IK2"` | `GAMMA`(Isotropic Factor) |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "SteelDamper01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "DIR": "Dx",
      "SDST_HYS_MODEL": "BL2",
      "K0": 1000,
      "P1": 100,
      "ALPHA1": 0.2,
      "KB": 2000,
      "BL2": { "BETA": 0 }
    }
  }
}
```

### Python 範例

```python
# --- SDST: 강재 댐퍼 물성 정의 ---

sdst_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "SteelDamper_Dx_300kN",
                "DESC": "Steel Damper 300kN Bilinear",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "SD-300",
                "TYPE_NUMBER": "SD300-B"
            },
            "DIR": "Dx",
            "SDST_HYS_MODEL": "BL2",     # Degrading Bilinear 이력 모델
            "K0": 1000,                  # 초기 강성
            "P1": 100,                   # 항복강도
            "ALPHA1": 0.2,               # 강성 계수
            "KB": 2000,                  # 부착부 강성
            "BL2": {"BETA": 0}           # BL2 모델 전용 파라미터
        }
    }
}

midas_api("POST", "/db/SDST", sdst_data)
```

<!-- om-fields:35948150053529 -->
**OM 原文補充字段 — Seismic Device - Steel Damper ([35948150053529](https://support.midasuser.com/hc/en-us/articles/35948150053529))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 19. `/db/SDHY` — Seismic Device – Hysteretic Isolator (MSS)（耐震裝置 – 滯回型隔震支承 (MSS)）<a id="db-sdhy"></a>

定義滯回型隔震裝置（多剪切彈簧模型，MSS）的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="HY"` 引用。

**Endpoint:** `{base url}/db/SDHY`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後補充。** 遺漏了 `P1`/`P2`/`ALPHA1`/`ALPHA2`/`BETA`/`Phi`/`LAMBDA` 7 個字段（文章 id `35948292269977`）。原文表格中還有 `MULTIPL`(Multiplier)，但 JSON Schema 和 Request Example 中均未出現（判斷與 SDST/SDVE 表格中反覆出現的原文錯誤相同），因此沒有放入表格。

| No. | 說明 | 鍵 | 類型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用資料 | `"COMMON"` | Object | Required |
| 2 | Hysteresis Model · `"DegradingBiLinear"` 等 | `"SDHY_HYS_MODEL"` | String | Required |
| 3 | 剪切彈簧數量 (MSS 剪切彈簧數) | `"MSS"` | Integer | Required |
| 4 | K0 初始勁度 | `"K0"` | Number | Required |
| 5 | P1 降伏強度 | `"P1"` | Number | Required |
| 6 | P2 降伏強度 | `"P2"` | Number | Required |
| 7 | Alpha1 勁度係數 | `"ALPHA1"` | Number | Required |
| 8 | Alpha2 勁度係數 | `"ALPHA2"` | Number | Required |
| 9 | Beta(Exponent in Unloading Stiffness Calculation) | `"BETA"` | Number | Required |
| 10 | Phi | `"Phi"` | Number | Required |
| 11 | Lambda | `"LAMBDA"` | Number | Required |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "HystereticIsolator01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "SDHY_HYS_MODEL": "DegradingBiLinear",
      "MSS": 8,
      "K0": 1000,
      "P1": 100,
      "P2": 0,
      "ALPHA1": 1,
      "ALPHA2": 0,
      "BETA": 0.5,
      "Phi": 0,
      "LAMBDA": 8
    }
  }
}
```

### Python 範例

```python
# --- SDHY: 이력형 격리장치 물성 정의 ---

sdhy_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "HI_DegBilinear_500",
                "DESC": "Hysteretic Isolator - Degrading Bilinear",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "HI-500",
                "TYPE_NUMBER": "HI500-A"
            },
            "SDHY_HYS_MODEL": "DegradingBiLinear",
            "MSS": 8,           # 전단 스프링 분할 수
            "K0": 5000.0,       # 초기 강성 (kN/m)
            "P1": 100.0,        # 1차 항복강도
            "P2": 0.0,          # 2차 항복강도
            "ALPHA1": 1.0,
            "ALPHA2": 0.0,
            "BETA": 0.5,
            "Phi": 0.0,
            "LAMBDA": 8.0
        }
    }
}

midas_api("POST", "/db/SDHY", sdhy_data)
```

<!-- om-fields:35948292269977 -->
**OM 原文補充字段 — Seismic Device - Hysteretic Isolator(MSS) ([35948292269977](https://support.midasuser.com/hc/en-us/articles/35948292269977))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 20. `/db/SDIS` — Seismic Device – Isolator (MSS)（耐震裝置 – 隔震支承 (MSS)）<a id="db-sdis"></a>

定義基于 MSS 的隔震裝置（鉛芯橡膠 LRB / 天然橡膠 NRB / 滑動 SB）的物性。  
由 NLLP 的 `APPLICATION_TYPE_D="IS"` 引用。

**Endpoint:** `{base url}/db/SDIS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後全面更正。** 舊版本存在以下錯誤：(1) 將 `SDIS_DEV_TYPE` 的第三個值誤記為 `"SB"`（實際為 **`"SLD"`**，只有資料物件的鍵是 `"SB"`）；(2) 將 LRB 的 `DX`/`OPT_CONS_NONL`/ `BETA`/`ALPHA`/`SIGMA_V` 誤記為同一層級的兄弟字段（實際上 **`DX` 是容納 `{OPT_CONS_NONL, BETA, ALPHA, SIGMA_V}` 的子物件**）；(3) 遺漏了 LRB 的 `KE`、`K0`（名稱相似但互不相同的兩個初始勁度字段）中的 `K0`；(4) 誤記 NRB Data 只有 `KH` 一項（實際為 `AR`/`TR`/`KH`/`DX{...}` 共 4+4 項）；(5) 遺漏了 SB Data 的 `QD`(Index)、`Pi_VALUE`。現已對照原文 JSON Schema + Request Example 全部重寫（文章 id `35948330042649`）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `DX` 類型（文檔 `Object`，官方表格 `Integer`）— 官方文章 35948330042649 的 JSON Schema 中，`SDIS.properties.LRB.DX` 明確為 `type: object`。
> - `DX` 必填（文檔 `Optional`，官方表格 `Required`）— 英文、韓文 Isolator(MSS) 使用者輸入範例（INPUT_METHOD=0）的 Assign.1.LRB、Assign.2.LRB、Assign.3.NRB 中省略了 DX。

| No. | 說明 | 鍵 | 類型 | 必填 |
|-----|------|----|------|------|
| 1 | 通用資料 | `"COMMON"` | Object | Required |
| 2 | Device Type · `"LRB"` / `"NRB"` / `"SLD"`（資料存放在 `"SB"` 物件中） | `"SDIS_DEV_TYPE"` | String | Required |
| 3 | 剪切彈簧數量 | `"MSS"` | Integer | Required |
| 4 | 調整參數 τk | `"TAU_K"` | Number | Required |
| 5 | 調整參數 τq | `"TAU_Q"` | Number | Required |
| 6 | 豎向勁度 Kv | `"KV"` | Number | Required |
| 7 | LRB Data（當 SDIS_DEV_TYPE="LRB" 時） | `"LRB"` | Object | Required |
| 8 | NRB Data（當 SDIS_DEV_TYPE="NRB" 時） | `"NRB"` | Object | Required |
| 9 | SB Data（當 SDIS_DEV_TYPE="SLD" 時） | `"SB"` | Object | Required |

**`LRB` 物件**

| No. | 說明 | 鍵 | 類型 | 必填 |
| --- | --- | --- | --- | --- |
| (1) | 滯回模型 | `"SDIS_HYS_MODEL"` | String | Required |
| (2) | 初始勁度 Ke | `"KE"` | Number | Required |
| (3) | 橡膠斷面面積 AR | `"AR"` | Number | Required |
| (4) | 橡膠總厚度 TR | `"TR"` | Number | Required |
| (5) | 初始勁度 K0（與 KE 是不同的字段） | `"K0"` | Number | Required |
| (6) | 第 2 勁度 K2 | `"K2"` | Number | Required |
| (7) | 特徵強度 QD | `"QD"` | Number | Required |
| (8) | 豎向特性 | `"DX"` | Object | Optional |
| (8)-i | 是否考慮豎向非線性（`DX` 下屬） | `"OPT_CONS_NONL"` | Boolean | **Required** |
| (8)-ii | 拉伸勁度折減係數 β（`DX` 下屬） | `"BETA"` | Number | **Required** |
| (8)-iii | 拉伸勁度折減比 α（`DX` 下屬） | `"ALPHA"` | Number | **Required** |
| (8)-iv | 拉伸極限強度（`DX` 下屬） | `"SIGMA_V"` | Number | **Required** |

**`NRB` 物件**

| No. | 說明 | 鍵 | 類型 | 必填 |
| --- | --- | --- | --- | --- |
| (1) | 橡膠斷面面積 AR | `"AR"` | Number | Required |
| (2) | 橡膠總厚度 TR | `"TR"` | Number | Required |
| (3) | 水平勁度 KH | `"KH"` | Number | Required |
| (4) | 豎向特性（`DX`，與 LRB 結構相同） | `"DX"` | Object | Optional |

**`SB` 物件**（SDIS_DEV_TYPE=`"SLD"`）

| No. | 說明 | 鍵 | 類型 | 必填 |
| --- | --- | --- | --- | --- |
| (1) | 滑動頭面積 AS | `"AS"` | Number | Required |
| (2) | 初始勁度 K0 | `"K0"` | Number | Required |
| (3) | 指數 Qd | `"QD"` | Integer | Required |
| (4) | Pi | `"Pi_VALUE"` | Number | Required |
| (5) | 摩擦係數 μ0 | `"MU0"` | Number | Required |

### 請求本文範例 (LRB / NRB / SLD)

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "LRB_Isolator_01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "LRB-500", "TYPE_NUMBER": "LRB500-A"
      },
      "SDIS_DEV_TYPE": "LRB", "MSS": 8,
      "TAU_K": 1.0, "TAU_Q": 1.0, "KV": 150000,
      "LRB": {
        "SDIS_HYS_MODEL": "BiLinear",
        "KE": 20000, "AR": 0.196, "TR": 0.15, "K0": 20000, "K2": 2000, "QD": 80,
        "DX": { "OPT_CONS_NONL": false, "BETA": 0.1, "ALPHA": 0.5, "SIGMA_V": 3000 }
      }
    },
    "3": {
      "COMMON": {
        "NAME": "NRB_Isolator_01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "SDIS_DEV_TYPE": "NRB", "MSS": 8,
      "TAU_K": 1.0, "KV": 150000,
      "NRB": { "AR": 0.196, "TR": 0.15, "KH": 1200 }
    },
    "4": {
      "COMMON": {
        "NAME": "SlidingBearing_01", "DESC": "", "INPUT_METHOD": 0,
        "PRODUCT_NAME": "", "TYPE_NUMBER": ""
      },
      "SDIS_DEV_TYPE": "SLD", "MSS": 8,
      "TAU_K": 1.0, "TAU_Q": 1.0, "KV": 150000,
      "SB": { "AS": 0.05, "K0": 100000, "QD": 2, "Pi_VALUE": 0, "MU0": 0.05 }
    }
  }
}
```

### Python 範例

```python
# --- SDIS: 지진격리장치 물성 정의 (LRB) ---
# LRB: Lead Rubber Bearing (납고무 받침)
# 납고무 받침은 비선형 시간이력 해석에서 필수적인 격리장치

sdis_lrb_data = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "LRB_500kN",
                "DESC": "Lead Rubber Bearing 500kN",
                "INPUT_METHOD": 0,
                "PRODUCT_NAME": "LRB-500",
                "TYPE_NUMBER": "LRB500-Standard"
            },
            "SDIS_DEV_TYPE": "LRB",
            "MSS": 8,               # 전단 스프링 분할 수
            "TAU_K": 1.0,           # 강성 보정 계수
            "TAU_Q": 1.0,           # 항복력 보정 계수
            "KV": 150000.0,         # 수직 강성 (kN/m)
            "LRB": {
                "SDIS_HYS_MODEL": "BiLinear",   # 이력 모델
                "KE": 20000.0,  # 초기 강성 Ke (kN/m)
                "AR": 0.196,    # 고무 단면적 (m²)
                "TR": 0.150,    # 고무 총 두께 (m)
                "K0": 20000.0,  # 초기 강성 K0 (KE와 별개 필드, kN/m)
                "K2": 2000.0,   # 이차 강성 (kN/m)
                "QD": 80.0,     # 특성강도 (kN)
                "DX": {                  # 수직 방향 특성(선택)
                    "OPT_CONS_NONL": False,
                    "BETA": 0.1,
                    "ALPHA": 0.5,
                    "SIGMA_V": 3000.0    # 인장 강도 한계 (kN/m²)
                }
            }
        }
    }
}

midas_api("POST", "/db/SDIS", sdis_lrb_data)
```

<!-- om-fields:35948330042649 -->
**OM 原文補充字段 — Seismic Device - Isolator(MSS) ([35948330042649](https://support.midasuser.com/hc/en-us/articles/35948330042649))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | Company | `"COMPANY"` | String | - | **Required** |

<!-- /om-fields -->


---

## 21. `/db/MCON` — Linear Constraints（線性約束）<a id="db-mcon"></a>

設置節點之間的線性從屬約束條件（等位移、加權位移等）。  
`SLAVE_TYPE` 的 6 位按 `[DX,DY,DZ,RX,RY,RZ]` 順序排列，`1` 表示啟用約束。

**Endpoint:** `{base url}/db/MCON`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

> ⚠️ **2026-08-25 複核後更正。** `SLAVES[]` 的字段因 `TYPE` 而不同——舊版本錯誤地認為兩種類型都使用 `COEFF`，但實際上 **只有 `"EX"` 使用 `COEFF`+`DOF` 組合**（每個元素單獨指定 DOF），**`"WD"` 僅使用 `WEIGHT"` 一項**（文章 id `35948507217689`）。

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Linear Constraints · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | — | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (3) | 約束節點的 DOF · 第 6 位: DX · 第 5 位: DY · 第 4 位: DZ · 第 3 位: RX · 第 2 位: RY · 第 1 位: RZ | `"SLAVE_TYPE"` | String | — | **Required** |
| (4) | 約束類型 · `"EX"`=Explicit, `"WD"`=Weighted Displacement | `"TYPE"` | String | — | Required |
| (5) | 獨立節點 | `"SLAVES"` | Array[Object] | — | Required |

**`TYPE="EX"`(Explicit) 時的 `SLAVES[]`**

| No. | 說明 | 鍵 | 類型 | 必填 |
| --- | --- | --- | --- | --- |
| i | 節點 ID | `"NODE_KEY"` | Integer | Required |
| ii | 係數 | `"COEFF"` | Number | Required |
| iii | Degree of Freedom · DX:0/DY:1/DZ:2/RX:3/RY:4/RZ:5 | `"DOF"` | Integer | Required |

**`TYPE="WD"`(Weighted Displacement) 時的 `SLAVES[]`**

| No. | 說明 | 鍵 | 類型 | 必填 |
| --- | --- | --- | --- | --- |
| i | 節點 ID | `"NODE_KEY"` | Integer | Required |
| ii | 權重 | `"WEIGHT"` | Number | Required |

### 請求本文範例

```json
{
  "Assign": {
    "21": {
      "ITEMS": [{
        "ID": 1, "GROUP_NAME": "Service", "SLAVE_TYPE": "100000",
        "TYPE": "EX",
        "SLAVES": [
          { "NODE_KEY": 22, "COEFF": 0.5, "DOF": 0 },
          { "NODE_KEY": 23, "COEFF": 0.5, "DOF": 1 }
        ]
      }]
    }
  }
}
```

### Python 範例

```python
# --- MCON: 선형 구속조건 (층 다이어프램 구속 대안) ---
# EX 타입: NODE_KEY+COEFF+DOF 조합으로 등변위/가중 구속 (DOF는 원소별 개별 지정)
# WD 타입: NODE_KEY+WEIGHT만 사용 (경사 지붕, 비정형 구조 등)

mcon_data = {
    "Assign": {
        # 절점 5, 10의 DX 변위를 동일하게 구속
        "1": {
            "ITEMS": [{
                "ID": 1,
                "GROUP_NAME": "Diaphragm_Constraint",
                "SLAVE_TYPE": "100000",   # DX만 활성
                "TYPE": "EX",
                "SLAVES": [
                    {"NODE_KEY": 5,  "COEFF":  1.0, "DOF": 0},
                    {"NODE_KEY": 10, "COEFF": -1.0, "DOF": 0}
                ]
            }]
        },
        # 가중 변위 구속 (WD): D_node5 = 0.5 * D_node10 + 0.5 * D_node15
        "2": {
            "ITEMS": [{
                "ID": 2,
                "GROUP_NAME": "Weighted_Constraint",
                "SLAVE_TYPE": "110001",   # DX, DY, RZ
                "TYPE": "WD",
                "SLAVES": [
                    {"NODE_KEY": 10, "WEIGHT": 0.5},
                    {"NODE_KEY": 15, "WEIGHT": 0.5}
                ]
            }]
        }
    }
}

midas_api("POST", "/db/MCON", mcon_data)
```

---

## 22. `/db/PZEF` — Panel Zone Effects（節點域效應）<a id="db-pzef"></a>

設置梁柱連接處節點域 (Panel Zone) 的變形效應。

**Endpoint:** `{base url}/db/PZEF`  
**Methods:** `POST` · `GET` · `PUT`  
*（不支援 DELETE）*

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Calculation Option · Auto Calculate Panel Zone Offset Distances: true · Do not Calculate: false | `"OPT_OFFSET"` | Boolean | — | **Required** |
| 2 | 偏移係數 | `"OFFS_FACTOR"` | Number | — | Required |
| 3 | Output Position · Panel Zone: 1 · Offset Position: 2 | `"OUTPUT_POSITION"` | Integer | — | **Required** |

### 請求本文範例

```json
{
  "Assign": {
    "1": {
      "OPT_OFFSET": true,
      "OFFS_FACTOR": 1.0,
      "OUTPUT_POSITION": 1
    }
  }
}
```

### Python 範例

```python
# --- PZEF: 패널 존 효과 설정 ---
# 보-기둥 접합부에서 강체 오프셋 자동 계산 사용

pzef_data = {
    "Assign": {
        "1": {
            "OPT_OFFSET": True,     # 자동 계산 사용
            "OFFS_FACTOR": 1.0,     # 오프셋 계수 (1.0 = 전체 적용)
            "OUTPUT_POSITION": 1    # 결과 출력 위치
        }
    }
}

# 패널 존 효과 설정 (프로젝트 전역 설정)
midas_api("POST", "/db/PZEF", pzef_data)

# 현재 설정 조회
current_pzef = midas_api("GET", "/db/PZEF")

# 설정 수정
pzef_data["Assign"]["1"]["OFFS_FACTOR"] = 0.8
midas_api("PUT", "/db/PZEF", pzef_data)
```

---

## 23. `/db/CLDR` — Define Constraints Label Direction（定義約束標籤方向）<a id="db-cldr"></a>

按節點指定約束條件標籤的顯示方向。

**Endpoint:** `{base url}/db/CLDR`  
**Methods:** `POST` · `GET` · `PUT`  
*（不支援 DELETE）*

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Constraint Label Direction · 局部 x (+): 0 · 局部 x (-): 1 · 局部 y (+): 2 · 局部 y (-): 3 · 局部 z (+): 4 · 局部 z (-): 5 | `"DIR"` | Integer | — | **Required** |

**DIR 值：**

| 值 | 方向 |
|----|------|
| 0 | 局部 x (+) |
| 1 | 局部 x (–) |
| 2 | 局部 y (+) |
| 3 | 局部 y (–) |
| 4 | 局部 z (+) |
| 5 | 局部 z (–) |

### 請求本文範例

```json
{
  "Assign": {
    "53": { "DIR": 0 },
    "55": { "DIR": 1 },
    "57": { "DIR": 2 },
    "59": { "DIR": 3 },
    "61": { "DIR": 4 },
    "63": { "DIR": 5 }
  }
}
```

### Python 範例

```python
# --- CLDR: 구속 레이블 방향 설정 ---
# 키: 절점 ID, 값: DIR(0~5)

cldr_data = {
    "Assign": {
        "10": {"DIR": 4},   # Local z (+) 방향으로 레이블 표시
        "11": {"DIR": 4},
        "12": {"DIR": 4},
        "20": {"DIR": 0},   # Local x (+) 방향
    }
}

midas_api("POST", "/db/CLDR", cldr_data)
```

---

## 24. `/db/DRLS` — Diaphragm Disconnect（解除剛性樓板）<a id="db-drls"></a>

將指定節點從剛性樓板 (Diaphragm) 中排除（解除）。  
`Assign` 的鍵為**節點 ID**，值為空物件 `{}`。

**Endpoint:** `{base url}/db/DRLS`  
**Methods:** `POST` · `GET` · `PUT` · `DELETE`

### 請求參數

| No. | 說明 | 鍵 | 類型 | 預設值 | 必填 |
|-----|------|----|------|--------|------|
| 1 | Assign Object · 按索引定義單元分配。 · Keys: 節點號 · Value: 佔位整數值 | `"Assign"` | Object | `{}` | **Required** |

### 請求本文範例

```json
{
  "Assign": {
    "1": {},
    "2": {},
    "5": {}
  }
}
```

### Python 範例

```python
# --- DRLS: 다이어프램 해제 ---
# 다이어프램에서 분리할 절점 ID를 키로 지정
# 예: 수직 부재, 코어벽 연결 절점 등을 다이어프램에서 제외

drls_data = {
    "Assign": {
        "5": {},    # 절점 5를 다이어프램에서 해제
        "12": {},   # 절점 12 해제
        "18": {},   # 절점 18 해제
    }
}

# 다이어프램 해제 절점 등록
midas_api("POST", "/db/DRLS", drls_data)

# 현재 해제 목록 조회
current_drls = midas_api("GET", "/db/DRLS")

# 특정 절점(ID=5) 해제 취소
midas_api("DELETE", "/db/DRLS", {"Assign": {"5": {}}})
```

<!-- om-fields:51740138178969 -->
**OM 原文補充字段 — Diaphragm Disconnect ([51740138178969](https://support.midasuser.com/hc/en-us/articles/51740138178969))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`DUMMY`

<!-- /om-fields -->


---

## 完整 Boundary 設置範例（工作流）<a id="workflow-example"></a>

以下是在典型 RC 建築模型中依次輸入 Boundary 資料的實務範例。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "your-mapi-key-here"

def midas_api(method, endpoint, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    r = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{r.status_code}] {method.upper()} {endpoint}")
    return r.json() if r.text else {}

# ── STEP 1: 지지조건 입력 ──────────────────────────────────────
# 1층 기둥 하단 절점(1~4) 완전 고정
cons_data = {
    "Assign": {
        str(n): {
            "ITEMS": [{"ID": n, "GROUP_NAME": "Foundation", "CONSTRAINT": "1111111"}]
        }
        for n in range(1, 5)
    }
}
midas_api("POST", "/db/CONS", cons_data)

# ── STEP 2: 힘-변위 함수 정의 (비선형 링크용) ────────────────────
mlfc_data = {
    "Assign": {
        "1": {
            "NAME": "Isolator_FD",
            "TYPE": "FORCE", "SYMM": True, "FUNC_ID": 0,
            "ITEMS": [
                {"X": 0.00, "Y":    0},
                {"X": 0.05, "Y":  300},
                {"X": 0.15, "Y":  500},
                {"X": 0.30, "Y":  600}
            ]
        }
    }
}
midas_api("POST", "/db/MLFC", mlfc_data)

# ── STEP 3: 강체 링크 (층 다이어프램) ────────────────────────────
rigd_data = {
    "Assign": {
        "100": {
            "ITEMS": [{
                "ID": 100,
                "GROUP_NAME": "Floor_Diaphragm",
                "DOF": 110001,           # DX, DY, RZ 구속
                "S_NODE": list(range(5, 25))  # 5∼24 슬레이브 절점
            }]
        }
    }
}
midas_api("POST", "/db/RIGD", rigd_data)

# ── STEP 4: 보 단부 해제 (핀 접합 보) ────────────────────────────
frls_data = {
    "Assign": {
        str(eid): {
            "ITEMS": [{
                "ID": eid,
                "GROUP_NAME": "Pin_Beams",
                "bVALUE": False,
                "FLAG_I": "0000110",   # My, Mz 해제
                "VALUE_I": [0]*7,
                "FLAG_J": "0000110",
                "VALUE_J": [0]*7
            }]
        }
        for eid in [101, 102, 103, 104]
    }
}
midas_api("POST", "/db/FRLS", frls_data)

# ── STEP 5: 패널 존 효과 ──────────────────────────────────────
midas_api("POST", "/db/PZEF", {
    "Assign": {"1": {"OPT_OFFSET": True, "OFFS_FACTOR": 1.0, "OUTPUT_POSITION": 1}}
})

print("Boundary 설정 완료")
```
