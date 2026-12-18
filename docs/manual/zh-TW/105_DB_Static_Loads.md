# 105. DB – Static Loads（靜力載重）

> **非官方參考譯文**，原文為 [105_DB_Static_Loads.md](../105_DB_Static_Loads.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **認證：** 所有請求都必須帶 `MAPI-Key: <key>` 請求頭  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## 目錄<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [/db/STLD](#db-stld) | 靜力載重狀況 |
| 2 | [/db/BODF](#db-bodf) | 自重 |
| 3 | [/db/CNLD](#db-cnld) | 節點載重 |
| 4 | [/db/BMLD](#db-bmld) | 梁單元載重 |
| 5 | [/db/SDSP](#db-sdsp) | 支承強制位移 |
| 6 | [/db/NMAS](#db-nmas) | 節點質量 |
| 7 | [/db/LTOM](#db-ltom) | 載重轉換為質量 |
| 8 | [/db/NBOF](#db-nbof) | 節點體力 |
| 9 | [/db/PSLT](#db-pslt) | 定義壓力載重類型 |
| 10 | [/db/PRES](#db-pres) | 分配壓力載重 |
| 11 | [/db/PNLD](#db-pnld) | 定義平面載重類型 |
| 12 | [/db/PNLA](#db-pnla) | 分配平面載重 |
| 13 | [/db/FBLD](#db-fbld) | 定義樓板載重類型 |
| 14 | [/db/FBLA](#db-fbla) | 分配樓板載重 |
| 15 | [/db/FMLD](#db-fmld) | 裝修材料載重 |
| 16 | [/db/POSP](#db-posp) | 土體特性參數 |
| 17 | [/db/EPST](#db-epst) | 靜止土壓力 |
| 18 | [/db/EPSE](#db-epse) | 地震土壓力 |
| 19 | [/db/POSL](#db-posl) | 地震載重參數 |
| 20 | [/db/SWIND](#db-swind) | 靜力風力載重 (KDS 41-12:2022 / User Type) |
| 21 | [/db/SSEIS](#db-sseis) | 靜力地震載重 (KDS 41-17-00:2019 / User Type) |

---

## 通用 Python 輔助函數<a id="python-helpers"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY_HERE"

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}
```

---

## 1. /db/STLD — Static Load Cases（靜力載重狀況）<a id="db-stld"></a>

> 定義靜力載重狀況（Load Case）。之後所有載重資料都引用此處定義的 `NAME`（載重狀況名稱）。

**Input URI:** `{base url}/db/STLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "NAME": "DL",
      "TYPE": "D",
      "DESC": "DeadLoads"
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | GUI 中的排序索引 | `"NO"` | Integer | - | Read Only |
| 2 | 載重狀況名稱 | `"NAME"` | String | - | Required |
| 3 | 載重類型 ¹⁾ | `"TYPE"` | String | - | Required |
| 4 | 說明 | `"DESC"` | String | Blank | Optional |

> ¹⁾ Load Type 取值列表（67 種）：

| No. | 載重類型 | 值 | No. | 載重類型 | 值 |
|-----|-----------|-------|-----|-----------|-------|
| 1 | 使用者自訂載重 | `"USER"` | 2 | 靜載重 | `"D"` |
| 3 | 構件及附屬物靜載重 | `"DC"` | 4 | 鋪裝層及管線設施靜載重 | `"DW"` |
| 5 | 負摩阻力 | `"DD"` | 6 | 土壓力 | `"EP"` |
| 7 | 主動土壓力 – 原狀土 / 無黏性土 | `"EANN"` | 8 | 主動土壓力 – 原狀土 / 黏性土 | `"EANC"` |
| 9 | 主動土壓力 – 填土 / 無黏性土 | `"EAMN"` | 10 | 主動土壓力 – 填土 / 黏性土 | `"EAMC"` |
| 11 | 被動土壓力 – 原狀土 / 無黏性土 | `"EPNN"` | 12 | 被動土壓力 – 原狀土 / 黏性土 | `"EPNC"` |
| 13 | 被動土壓力 – 填土 / 無黏性土 | `"EPMN"` | 14 | 被動土壓力 – 填土 / 黏性土 | `"EPMC"` |
| 15 | 水平土壓力 | `"EH"` | 16 | 豎向土壓力 | `"EV"` |
| 17 | 土體超載 | `"ES"` | 18 | 架設鎖定應力 | `"EL"` |
| 19 | 活載重超載 | `"LS"` | 20 | 掛車或履帶車引起的超載 | `"LSC"` |
| 21 | 活載重 | `"L"` | 22 | 掛車或履帶車活載重 | `"LC"` |
| 23 | 超重活載重 | `"LP"` | 24 | 活載重衝擊 | `"IL"` |
| 25 | 超重活載重衝擊 | `"ILP"` | 26 | 離心力 | `"CF"` |
| 27 | 制動力 | `"BRK"` | 28 | 活載重縱向力 | `"BK"` |
| 29 | 人群載重 | `"CRL"` | 30 | 預力 | `"PS"` |
| 31 | 浮力 | `"B"` | 32 | 地下水壓力 | `"WP"` |
| 33 | 流體壓力 | `"FP"` | 34 | 水流壓力 | `"SF"` |
| 35 | 波浪壓力 | `"WPR"` | 36 | 結構風力載重 | `"W"` |
| 37 | 活載重風力載重 | `"WL"` | 38 | 沉陷 | `"STL"` |
| 39 | 潛變 | `"CR"` | 40 | 乾縮 | `"SH"` |
| 41 | 溫度 | `"T"` | 42 | 溫度梯度 | `"TPG"` |
| 43 | 撞擊載重 | `"CO"` | 44 | 車輛撞擊力 | `"CT"` |
| 45 | 船舶撞擊力 | `"CV"` | 46 | 地震 | `"E"` |
| 47 | 摩擦力 | `"FR"` | 48 | 冰壓力 | `"IP"` |
| 49 | 施工階段載重 | `"CS"` | 50 | 架設載重 | `"ER"` |
| 51 | 拱肋壓縮 | `"RS"` | 52 | 坡度效應 | `"GE"` |
| 53 | 屋面活載重 | `"LR"` | 54 | 雪載重 | `"S"` |
| 55 | 雨載重 | `"R"` | 56 | 縱向力 | `"LF"` |
| 57 | 斜向力 | `"RF"` | 58 | 基礎移動 | `"GD"` |
| 59 | 土體隆起 | `"SHV"` | 60 | 脫軌載重 | `"DRL"` |
| 61 | 橫風向風力載重 | `"WA"` | 62 | 扭轉風力載重 | `"WT"` |
| 63 | 豎向地震 | `"EVT"` | 64 | 地震土壓力 | `"EEP"` |
| 65 | 爆炸載重 | `"EX"` | 66 | 初始缺陷載重 | `"I"` |
| 67 | 彈性地震 | `"EE"` | | | |

### Python 範例

```python
# 정적 하중 케이스 생성 (POST)
stld_data = {
    "Assign": {
        "1": {"NAME": "DL",   "TYPE": "D",   "DESC": "Dead Load"},
        "2": {"NAME": "LL",   "TYPE": "L",   "DESC": "Live Load"},
        "3": {"NAME": "WX",   "TYPE": "W",   "DESC": "Wind Load X"},
        "4": {"NAME": "EX",   "TYPE": "E",   "DESC": "Earthquake X"},
        "5": {"NAME": "PS",   "TYPE": "PS",  "DESC": "Prestress"},
    }
}
result = midas_api("POST", "/db/STLD", stld_data)

# 전체 조회 (GET)
all_cases = midas_api("GET", "/db/STLD")

# 특정 케이스 수정 (PUT)
update_data = {
    "Assign": {
        "2": {"NAME": "LL",   "TYPE": "L",   "DESC": "Live Load (Revised)"}
    }
}
midas_api("PUT", "/db/STLD", update_data)

# 특정 케이스 삭제 (DELETE)
midas_api("DELETE", "/db/STLD", {"Assign": {"5": {}}})
```

---

## 2. /db/BODF — Self-Weight（自重）<a id="db-bodf"></a>

> 將自重（Self-Weight）施加到指定的載重狀況。`FV` 陣列是 [X, Y, Z] 方向的自重係數，通常使用 `[0, 0, -1]`。

**Input URI:** `{base url}/db/BODF`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "2": {
      "LCNAME": "D",
      "GROUP_NAME": "",
      "FV": [0, 0, -1]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| 2 | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| 3 | 自重係數 [X, Y, Z] | `"FV"` | Array \[Number, 3\] | - | Required |

### Python 範例

```python
# 자중 적용 (POST) — 구조그룹 없음, -Z 방향 전체 자중
bodf_data = {
    "Assign": {
        "1": {
            "LCNAME": "DL",      # 하중 케이스명 (STLD에서 정의)
            "GROUP_NAME": "",    # 구조그룹 없음 (전체 구조물)
            "FV": [0, 0, -1]     # X=0, Y=0, Z=-1 (중력 방향)
        }
    }
}
result = midas_api("POST", "/db/BODF", bodf_data)

# 조회
all_bodf = midas_api("GET", "/db/BODF")

# 수정 — 특정 구조그룹에만 적용
update_data = {
    "Assign": {
        "1": {
            "LCNAME": "DL",
            "GROUP_NAME": "MainStructure",
            "FV": [0, 0, -1]
        }
    }
}
midas_api("PUT", "/db/BODF", update_data)

# 삭제
midas_api("DELETE", "/db/BODF", {"Assign": {"1": {}}})
```

---

## 3. /db/CNLD — Nodal Loads（節點載重）<a id="db-cnld"></a>

> 在節點上直接施加集中力/彎矩。鍵（key）為**節點號**。

**Input URI:** `{base url}/db/CNLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "8": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "D",
          "GROUP_NAME": "",
          "FX": 10,
          "FY": 20,
          "FZ": 30,
          "MX": -40,
          "MY": -50,
          "MZ": -60
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 節點載重 · 以物件形式輸入資料 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 節點載重 - FX | `"FX"` | Number | 0 | Optional |
| (5) | 節點載重 - FY | `"FY"` | Number | 0 | Optional |
| (6) | 節點載重 - FZ | `"FZ"` | Number | 0 | Optional |
| (7) | 節點載重 - MX | `"MX"` | Number | 0 | Optional |
| (8) | 節點載重 - MY | `"MY"` | Number | 0 | Optional |
| (9) | 節點載重 - MZ | `"MZ"` | Number | 0 | Optional |

### Python 範例

```python
# 노드 집중하중 부가 (POST)
# 키 = 노드 번호, ITEMS 배열로 여러 하중 케이스 동시 입력 가능
cnld_data = {
    "Assign": {
        "8": {   # 노드 8번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",   # 활하중 케이스
                    "GROUP_NAME": "",
                    "FX": 0.0,
                    "FY": 0.0,
                    "FZ": -50.0,      # 50 kN (downward)
                    "MX": 0.0,
                    "MY": 0.0,
                    "MZ": 0.0
                }
            ]
        },
        "12": {   # 노드 12번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "WX",
                    "GROUP_NAME": "",
                    "FX": 100.0,      # X방향 풍하중
                    "FY": 0.0,
                    "FZ": 0.0,
                    "MX": 0.0,
                    "MY": 0.0,
                    "MZ": 0.0
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/CNLD", cnld_data)

# 조회
all_cnld = midas_api("GET", "/db/CNLD")

# 삭제 (노드 8번의 집중하중 삭제)
midas_api("DELETE", "/db/CNLD", {"Assign": {"8": {}}})
```

---

## 4. /db/BMLD — Beam Loads（梁單元載重）<a id="db-bmld"></a>

> 在梁單元上施加分佈載重、集中載重、壓力載重等。鍵（key）為**單元號**。

**Input URI:** `{base url}/db/BMLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構（均布載重範例）

```json
{
  "Assign": {
    "115": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "L",
          "GROUP_NAME": "",
          "CMD": "BEAM",
          "TYPE": "UNILOAD",
          "DIRECTION": "GZ",
          "USE_PROJECTION": false,
          "USE_ECCEN": false,
          "D": [0, 1, 0, 0],
          "P": [-50, -50, 0, 0]
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 梁單元載重 · 以物件形式輸入資料 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 載重分類 · 單元梁載重: "BEAM" · 線梁載重: "LINE" · 典型梁載重: "TYPICAL" | `"CMD"` | String | - | **Required** |
| (5) | 載重類型 · 集中力: "CONLOAD" · 集中彎矩/扭矩: "CONMOMENT" · 均布載重: "UNILOAD" · 均布彎矩/扭矩: "UNIMOMENT" · 梯形載重: "UNILOAD" · 梯形彎矩/扭矩: "UNIMOMENT" · 均布壓力: "PRESSURE" · 梯形壓力: "PRESSURE" | `"TYPE"` | String | - | **Required** |
| (6) | 方向 · 局部 x: "LX" · 局部 y: "LY" · 局部 z: "LZ" · 整體 X: "GX" · 整體 Y: "GY" · 整體 Z: "GZ" | `"DIRECTION"` | String | - | **Required** |
| (7) | 投影 | `"USE_PROJECTION"` | Boolean | false | Optional |
| (8) | 距離 [x1, x2, x3, x4] | `"D"` | Array \[Number, 4\] | 0 | Optional |
| (9) | 載重 [v1, v2, v3, v4] | `"P"` | Array \[Number, 4\] | 0 | Optional |
| (10) | 偏心 | `"USE_ECCEN"` | Boolean | false | Optional |
| (11) | 偏心類型 · 形心: 0 · 偏移: 1 | `"ECCEN_TYPE"` | Integer | 0 | Optional |
| (12) | 偏心方向 · 局部 y: "LY" · 局部 z: "LZ" · 整體 X: "GX" · 整體 Y: "GY" · 整體 Z: "GZ" | `"ECCEN_DIR"` | String | - | **Required** |
| (13) | I 端距離 | `"I_END"` | Number | 0 | Optional |
| (14) | J 端選項 | `"USE_J_END"` | Boolean | false | Optional |
| (15) | J 端距離 | `"J_END"` | Number | 0 | Optional |
| (16) | 附加頂部高度 H 選項 | `"USE_ADDITIONAL"` | Boolean | false | Optional |
| (17) | I 端距離 | `"ADDITIONAL_I_END"` | Number | 0 | Optional |
| (18) | J 端選項 | `"USE_ADDITIONAL_J_END"` | Boolean | false | Optional |
| (19) | J 端距離 | `"ADDITIONAL_J_END"` | Number | 0 | Optional |

### Python 範例

```python
# 보 하중 부가 (POST) — 균일 분포하중과 집중하중
bmld_data = {
    "Assign": {
        "115": {   # 요소 115번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",
                    "GROUP_NAME": "",
                    "CMD": "BEAM",           # 일반 보 요소
                    "TYPE": "UNILOAD",       # 균일 분포하중
                    "DIRECTION": "GZ",       # 전체 좌표계 Z방향
                    "USE_PROJECTION": False,
                    "USE_ECCEN": False,
                    "D": [0, 1, 0, 0],       # 전 길이 구간 [0~1 (비율)]
                    "P": [-30.0, -30.0, 0, 0]  # -30 kN/m 균일
                }
            ]
        },
        "120": {   # 요소 120번 — 집중하중
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",
                    "GROUP_NAME": "",
                    "CMD": "BEAM",
                    "TYPE": "CONLOAD",       # 집중하중
                    "DIRECTION": "GZ",
                    "USE_PROJECTION": False,
                    "USE_ECCEN": False,
                    "D": [0.5, 0, 0, 0],    # 요소 중간 지점 (비율 0.5)
                    "P": [-100.0, 0, 0, 0]  # -100 kN
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/BMLD", bmld_data)

# 조회
all_bmld = midas_api("GET", "/db/BMLD")

# 삭제
midas_api("DELETE", "/db/BMLD", {"Assign": {"115": {}}})
```

<!-- om-fields:35952826746521 -->
**OM 原文補充字段 — Beam Loads ([35952826746521](https://support.midasuser.com/hc/en-us/articles/35952826746521))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`VX`, `VY`, `VZ`

<!-- /om-fields -->


---

## 5. /db/SDSP — Specified Displacements of Support（支承強制位移）<a id="db-sdsp"></a>

> 定義支承強制位移（Settlement/Prescribed displacement）。鍵（key）為**節點號**。

**Input URI:** `{base url}/db/SDSP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "10": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "LL",
          "GROUP_NAME": "",
          "VALUES": [
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 0.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 0.5}
          ]
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 支承強制位移 · 以物件形式輸入資料 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 位移（局部方向） · [Dx, Dy, Dz, Rx, Ry, Rz] | `"VALUES"` | Array \[Object, 6\] | Blank | Optional |
| i. | 使用標誌 | `"OPT_FLAG"` | Boolean | false | Optional |
| ii. | 位移值 | `"DISPLACEMENT"` | Real | 0 | Optional |

### Python 範例

```python
# 지점 강제 변위 부가 (POST)
# VALUES 배열: 6개 요소 = [Dx, Dy, Dz, Rx, Ry, Rz]
sdsp_data = {
    "Assign": {
        "10": {   # 노드 10번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "STL",        # 침하 하중 케이스
                    "GROUP_NAME": "",
                    "VALUES": [
                        {"OPT_FLAG": True,  "DISPLACEMENT": -0.025},  # Dx = -25mm
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Dy (미사용)
                        {"OPT_FLAG": True,  "DISPLACEMENT": -0.050},  # Dz = -50mm
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Rx (미사용)
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Ry (미사용)
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Rz (미사용)
                    ]
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/SDSP", sdsp_data)

# 조회
all_sdsp = midas_api("GET", "/db/SDSP")

# 삭제
midas_api("DELETE", "/db/SDSP", {"Assign": {"10": {}}})
```

---

## 6. /db/NMAS — Nodal Masses（節點質量）<a id="db-nmas"></a>

> 在節點上定義集中質量。鍵（key）為**節點號**。

**Input URI:** `{base url}/db/NMAS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "mX": 1,
      "mY": 2,
      "mZ": 3,
      "rmX": 4,
      "rmY": 5,
      "rmZ": 6
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 整體座標系 X 方向平動集中質量 | `"mX"` | Number | - | **Required** |
| 2 | 整體座標系 Y 方向平動集中質量 | `"mY"` | Number | 0 | Optional |
| 3 | 整體座標系 Z 方向平動集中質量 | `"mZ"` | Number | 0 | Optional |
| 4 | 繞整體座標系 X 軸的轉動質量慣性矩 | `"rmX"` | Number | 0 | Optional |
| 5 | 繞整體座標系 Y 軸的轉動質量慣性矩 | `"rmY"` | Number | 0 | Optional |
| 6 | 繞整體座標系 Z 軸的轉動質量慣性矩 | `"rmZ"` | Number | 0 | Optional |

### Python 範例

```python
# 노드 질량 정의 (POST)
nmas_data = {
    "Assign": {
        "1":  {"mX": 500.0, "mY": 500.0, "mZ": 500.0, "rmX": 0.0, "rmY": 0.0, "rmZ": 0.0},
        "5":  {"mX": 750.0, "mY": 750.0, "mZ": 750.0, "rmX": 0.0, "rmY": 0.0, "rmZ": 0.0},
        "10": {"mX": 1000.0, "mY": 1000.0, "mZ": 1000.0,
               "rmX": 250.0, "rmY": 250.0, "rmZ": 500.0},
    }
}
result = midas_api("POST", "/db/NMAS", nmas_data)

# 조회
all_nmas = midas_api("GET", "/db/NMAS")

# 삭제
midas_api("DELETE", "/db/NMAS", {"Assign": {"5": {}}})
```

---

## 7. /db/LTOM — Loads to Masses（載重轉換為質量）<a id="db-ltom"></a>

> 將已有載重狀況的載重轉換為質量的設置。

**Input URI:** `{base url}/db/LTOM`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "DIR": "XYZ",
      "bNODAL": true,
      "bBEAM": true,
      "bFLOOR": true,
      "bPRES": true,
      "GRAV": 9.806,
      "vLC": [
        {"LCNAME": "D",  "FACTOR": 1.0},
        {"LCNAME": "L",  "FACTOR": 0.5}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 質量方向 · X: "X" · Y: "Y" · Z: "Z" · X, Y: "XY" · Y, Z: "YZ" · X, Z: "XZ" · X, Y, Z: "XYZ" | `"DIR"` | String | - | **Required** |
| 2 | 節點載重 | `"bNODAL"` | Boolean | false | Optional |
| 3 | 梁單元載重 | `"bBEAM"` | Boolean | false | Optional |
| 4 | 樓板載重 | `"bFLOOR"` | Boolean | false | Optional |
| 5 | 壓力（靜水壓力） | `"bPRES"` | Boolean | false | Optional |
| 6 | 重力加速度 | `"GRAV"` | Number | 0 | Optional |
| 7 | 載重狀況列表 · 以物件形式輸入資料 | `"vLC"` | Array \[Object\] | - | **Required** |
| (1) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (2) | 比例係數 | `"FACTOR"` | Number | - | Required |

### Python 範例

```python
# 하중→질량 변환 설정 (POST)
ltom_data = {
    "Assign": {
        "1": {
            "DIR": "XYZ",        # 3방향 변환
            "bNODAL": True,      # 노드 집중하중 포함
            "bBEAM": True,       # 보 하중 포함
            "bFLOOR": True,      # 바닥 하중 포함
            "bPRES": False,      # 수압 제외
            "GRAV": 9.806,       # 중력 가속도 (m/s²)
            "vLC": [
                {"LCNAME": "DL", "FACTOR": 1.0},   # 사하중 100%
                {"LCNAME": "LL", "FACTOR": 0.25},  # 활하중 25%
            ]
        }
    }
}
result = midas_api("POST", "/db/LTOM", ltom_data)

# 조회
all_ltom = midas_api("GET", "/db/LTOM")

# 삭제
midas_api("DELETE", "/db/LTOM", {"Assign": {"1": {}}})
```

---

## 8. /db/NBOF — Nodal Body Force（節點體力）<a id="db-nbof"></a>

> 由節點集中質量、載重轉換質量和結構質量計算並施加慣性力（體力）。

**Input URI:** `{base url}/db/NBOF`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構（節點列表方式）

```json
{
  "Assign": {
    "1": {
      "LCNAME": "E",
      "OPT_USE_GROUP": false,
      "KEY_NODE_ITEMS": [12, 42, 39, 40, 11, 41],
      "OPT_NODAL_MASS": true,
      "OPT_LOAD_TO_MASS": true,
      "OPT_STRUCT_MASS": true,
      "X": 10,
      "Y": 20,
      "Z": 30
    }
  }
}
```

### 請求本文結構（結構群組方式）

```json
{
  "Assign": {
    "2": {
      "LCNAME": "E",
      "OPT_USE_GROUP": true,
      "GROUP_NAME": "CrossBeam",
      "OPT_NODAL_MASS": true,
      "OPT_LOAD_TO_MASS": true,
      "OPT_STRUCT_MASS": true,
      "X": 10,
      "Y": 0,
      "Z": 0
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| 2 | 節點質量 | `"OPT_NODAL_MASS"` | Boolean | false | Optional |
| 3 | 載重轉換質量 | `"OPT_LOAD_TO_MASS"` | Boolean | false | Optional |
| 4 | 結構質量 | `"OPT_STRUCT_MASS"` | Boolean | false | Optional |
| 5 | X 方向力係數 | `"X"` | Number | - | Required |
| 6 | Y 方向力係數 | `"Y"` | Number | 0 | Optional |
| 7 | Z 方向力係數 | `"Z"` | Number | 0 | Optional |
| 8 | 結構群組選項 | `"OPT_USE_GROUP"` | Boolean | false | Optional |
| **OPT_USE_GROUP = true** | | | | | |
| 9 | 結構群組名稱 | `"GROUP_NAME"` | String | - | - |
| **OPT_USE_GROUP = false** | | | | | |
| 9 | 節點號列表 | `"KEY_NODE_ITEMS"` | Array \[Integer\] | - | - |

### Python 範例

```python
# 노드 체적력 부가 (POST)
nbof_data = {
    "Assign": {
        "1": {
            "LCNAME": "EX",              # 지진 하중 케이스
            "OPT_USE_GROUP": False,
            "KEY_NODE_ITEMS": [1, 2, 3, 4, 5],  # 적용 노드 목록
            "OPT_NODAL_MASS": True,
            "OPT_LOAD_TO_MASS": True,
            "OPT_STRUCT_MASS": True,
            "X": 1.0,    # X방향 계수 (지진 가속도 계수)
            "Y": 0.0,
            "Z": 0.0
        }
    }
}
result = midas_api("POST", "/db/NBOF", nbof_data)

# 조회
all_nbof = midas_api("GET", "/db/NBOF")

# 삭제
midas_api("DELETE", "/db/NBOF", {"Assign": {"1": {}}})
```

---

## 9. /db/PSLT — Define Pressure Load Type（定義壓力載重類型）<a id="db-pslt"></a>

> 定義作用在單元面/邊上的壓力載重類型。之後用 `/db/PRES` 分配給單元。

**Input URI:** `{base url}/db/PSLT`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構（Plate Face – Uniform）

```json
{
  "Assign": {
    "1": {
      "NAME": "PlateUniform",
      "DESC": "Plate/PlaneStress(Face)",
      "ELEM_TYPE": "Plate/PlaneStress(Face)",
      "PRESSURE_LOAD_ITEMS": [
        {"LOADCASENAME": "DC", "LOADTYPE": "Uniform", "LOAD_P1": -20},
        {"LOADCASENAME": "DW", "LOADTYPE": "Linear",
         "LOAD_P1": -1, "LOAD_P2": -2, "LOAD_P3": -3, "LOAD_P4": -4}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 壓力載重類型名稱 | `"NAME"` | String | - | Required |
| 2 | 說明 | `"DESC"` | String | - | Required |
| 3 | 單元類型 · "Plate/Plane Stress (Face)" · "Plate/Plane Stress (Edge)" · "Solid (Face)" · "Plane Strain (Edge)" · "Axisymmetric (Edge)" · "Wall (Edge)" | `"ELEM_TYPE"` | String | - | **Required** |
| 4 | 壓力載重 · 以物件形式輸入資料 | `"PRESSURE_LOAD_ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 載重狀況名稱 | `"LOADCASENAME"` | String | - | Required |
| (2) | 載重類型 · "Uniform" · "Linear" | `"LOADTYPE"` | String | - | **Required** |
| (3) | 載重: P1 ¹⁾ | `"LOAD_P1"` | Number | - | **Required** |
| (4) | 載重: P2 ¹⁾ | `"LOAD_P2"` | Number | 0 | Optional |
| (5) | 載重: P3 ¹⁾ | `"LOAD_P3"` | Number | 0 | Optional |
| (6) | 載重: P4 ¹⁾ | `"LOAD_P4"` | Number | 0 | Optional |

> ¹⁾ 各 Element Type 可否使用 P1~P4（O=使用，-=不使用）：

| 單元類型 | 載重類型 | P1 | P2 | P3 | P4 |
|---|---|:---:|:---:|:---:|:---:|
| `"Plate/Plane Stress (Face)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | O | O |
| `"Plate/Plane Stress (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Solid (Face)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | O | O |
| `"Plane Strain (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Axisymmetric (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Wall (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |

### Python 範例

```python
# 압력 하중 타입 정의 (POST)
pslt_data = {
    "Assign": {
        "1": {
            "NAME": "WaterPressure",
            "DESC": "Hydrostatic water pressure on wall",
            "ELEM_TYPE": "Plate/PlaneStress(Face)",
            "PRESSURE_LOAD_ITEMS": [
                {
                    "LOADCASENAME": "WP",   # Ground Water Pressure 케이스
                    "LOADTYPE": "Uniform",
                    "LOAD_P1": -25.0        # -25 kN/m²
                }
            ]
        },
        "2": {
            "NAME": "EarthPressureWall",
            "DESC": "Linear earth pressure on retaining wall (edge)",
            "ELEM_TYPE": "Plate/PlaneStress(Edge)",
            "PRESSURE_LOAD_ITEMS": [
                {
                    "LOADCASENAME": "EP",
                    "LOADTYPE": "Linear",
                    "LOAD_P1": 0.0,         # 상단 (top) 압력
                    "LOAD_P2": -40.0        # 하단 (bottom) 압력
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/PSLT", pslt_data)

# 조회
all_pslt = midas_api("GET", "/db/PSLT")

# 삭제
midas_api("DELETE", "/db/PSLT", {"Assign": {"2": {}}})
```

<!-- om-fields:35953165879833 -->
**OM 原文補充字段 — Define Pressure Load Type ([35953165879833](https://support.midasuser.com/hc/en-us/articles/35953165879833))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Load Case Name | `"CMD"` | String | 0 | **Required** |

<!-- /om-fields -->


---

## 10. /db/PRES — Assign Pressure Loads（分配壓力載重）<a id="db-pres"></a>

> 將 `/db/PSLT` 中定義的壓力載重類型分配給實際單元。鍵（key）為**單元號**。

**Input URI:** `{base url}/db/PRES`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構（Plate Face）

```json
{
  "Assign": {
    "116": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Element_Type1",
          "GROUP_NAME": "",
          "CMD": "PRES",
          "ELEM_TYPE": "PLATE",
          "FACE_EDGE_TYPE": "FACE",
          "DIRECTION": "LZ",
          "FORCES": [-10, 0, 0, 0, 0]
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 壓力載重 · 以物件形式輸入資料 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 命令類型 · 壓力載重: "PRES" | `"CMD"` | String | `"PRES"` | Optional |
| (5) | 單元類型 · 板/平面應力: "PLATE" · 實體: "SOLID" · 平面應變: "PLANE" · 軸對稱: "PLANE" · 牆: "PLATE" | `"ELEM_TYPE"` | String | `"PLATE"` | Optional |
| (6) | 壓力類型 · 面壓力: "FACE" · 邊壓力: "EDGE" · 實體: "PRES" | `"FACE_EDGE_TYPE"` | String | - | **Required** |
| (7) | 方向 ¹⁾ · 法向: "NORMAL" · 局部 x: "LX" · 局部 y: "LY" · 局部 z: "LZ" · 整體 X: "GX" · 整體 Y: "GY" · 整體 Z: "GZ" · 矢量: "VECTOR" | `"DIRECTION"` | String | `"NORMAL"` | Optional |
| (8) | 矢量 · "DIRECTION" 為 "VECTOR" 時 · [X, Y, Z] | `"VECTORS"` | Array \[Number, 3\] | - | Optional |
| (9) | 投影選項 · 僅限 GX、GY、GZ | `"OPT_PROJECTION"` | Boolean | false | Optional |
| (10) | 單元類型: 實體 · 面 #1: 1 · 面 #2: 2 · 面 #3: 3 · 面 #4: 4 · 面 #5: 5 · 面 #6: 6 單元類型: 板/平面 · 邊 #1: 1 · 邊 #2: 2 · 邊 #3: 3 · 邊 #4: 4 | `"EDGE_FACE"` | Integer | - | **Required** |
| **FACE_EDGE_TYPE = "FACE" or "PRES"** | | | | | |
| (11) | [壓力類型 "FACE_EDGE_TYPE" 為 "FACE" 或 "PRES" 時] 均布載重 · [PU, 0, 0, 0, 0] 線性載重 · [0, P1, P2, P3, P4] | `"FORCES"` | Array \[Number, 5\] | - | **Required** |
| **FACE_EDGE_TYPE = "EDGE"** | | | | | |
| (11) | [壓力類型 "FACE_EDGE_TYPE" 為 "EDGE" 時] 均布載重 · [EPU, 0, 0] 線性載重 · [0, EP1, EP2] | `"EDGE_LOADS"` | Array \[Number, 3\] | - | **Required** |

> Direction 支持矩陣：

| ELEM_TYPE | FACE_EDGE_TYPE | NORMAL | LX | LY | LZ | GX | GY | GZ | VECTOR |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `"PLATE"` | `"FACE"` | - | O | O | O | O | O | O | O |
| `"PLATE"` | `"EDGE"` | O | O | O | O | O | O | O | O |
| `"SOLID"` | `"PRES"` | O | O | O | O | O | O | O | O |
| `"PLANE"` | `"EDGE"` | O | O | O | O | - | - | - | O |

### Python 範例

```python
# 압력 하중 할당 (POST)
pres_data = {
    "Assign": {
        "116": {   # 요소 116번 (Plate 요소)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "WP",
                    "GROUP_NAME": "",
                    "CMD": "PRES",
                    "ELEM_TYPE": "PLATE",
                    "FACE_EDGE_TYPE": "FACE",
                    "DIRECTION": "NORMAL",   # 면 법선 방향
                    "EDGE_FACE": 1,
                    "FORCES": [-25.0, 0, 0, 0, 0]  # 균일 -25 kN/m²
                }
            ]
        },
        "320": {   # Solid 요소
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "EP",
                    "GROUP_NAME": "",
                    "CMD": "PRES",
                    "ELEM_TYPE": "SOLID",
                    "FACE_EDGE_TYPE": "PRES",
                    "DIRECTION": "NORMAL",
                    "EDGE_FACE": 1,          # Face #1
                    "FORCES": [0, -10, -30, -30, -10]  # 선형 압력
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/PRES", pres_data)

# 조회
all_pres = midas_api("GET", "/db/PRES")

# 삭제
midas_api("DELETE", "/db/PRES", {"Assign": {"116": {}}})
```

<!-- om-fields:35953322434457 -->
**OM 原文補充字段 — Assign Pressure Loads ([35953322434457](https://support.midasuser.com/hc/en-us/articles/35953322434457))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`PSLT_KEY`

<!-- /om-fields -->


---

## 11. /db/PNLD — Define Plane Load Type（定義平面載重類型）<a id="db-pnld"></a>

> 定義平面載重類型（點、線、面）。之後用 `/db/PNLA` 分配給單元。

**Input URI:** `{base url}/db/PNLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構（Point Load）

```json
{
  "Assign": {
    "1": {
      "NAME": "Point_examples",
      "DESC": "API_example",
      "LTYPE": "POINT",
      "POINTLOAD": [
        {"X": 0, "Y": 0, "F": -10},
        {"X": 1, "Y": -1, "F": 10.5}
      ],
      "COPY_X": [5, 5, 5],
      "COPY_Y": [3, 3]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重類型名稱 | `"NAME"` | String | - | Required |
| 2 | 說明 | `"DESC"` | String | Blank | Optional |
| 3 | 載重類型 · 點: "POINT" · 線: "LINE" · 面: "AREA" | `"LTYPE"` | String | - | **Required** |
| 4 | 沿 X 方向複製 | `"COPY_X"` | Array \[Number\] | - | Required |
| 5 | 沿 Y 方向複製 | `"COPY_Y"` | Array \[Number\] | - | Required |
| 6 | 序號（唯一） | `"SEQ"` | Integer | Auto | Optional |
| **LTYPE = "POINT"** | | | | | |
| 7 | [僅限點載重] 點載重 · 以物件形式輸入資料 | `"POINTLOAD"` | Array \[Object\] | - | **Required** |
| (1) | 點 X | `"X"` | Number | 0 | Optional |
| (2) | 點 Y | `"Y"` | Number | 0 | Optional |
| (3) | 力 | `"F"` | Number | 0 | Optional |
| **LTYPE = "LINE"** | | | | | |
| 7 | 線載重 | `"LINELOAD"` | Object | - | Required |
| (1) | 均布 (true) / 梯形 (false) | `"bUNIFORM"` | Boolean | true | Optional |
| (2) | [僅限線載重] X1、X2 座標 · [X1, X2] | `"X"` | Array \[Number, 2\] | 0 | Optional |
| (3) | [僅限線載重] Y1、Y2 座標 · [Y1, Y2] | `"Y"` | Array \[Number, 2\] | 0 | Optional |
| (4) | [僅限線載重] 力 · 均布: [F1] · 梯形: [F1, F2] | `"F"` | Array \[Number, 2\] | 0 | Optional |
| **LTYPE = "AREA"** | | | | | |
| 7 | 面載重 | `"AREALOAD"` | Object | - | Required |
| (1) | 均布 (true) / 梯形 (false) | `"bUNIFORM"` | Boolean | false | Optional |
| (2) | [僅限面載重] 點數 · 3 個點: true · 4 個點: false | `"b3PNT"` | Boolean | false | Optional |
| (3) | [僅限面載重] X1、X2、X3、X4 座標 · [X1, X2, X3, X4] | `"X"` | Array \[Number, 4\] | 0 | Optional |
| (4) | [僅限面載重] Y1、Y2、Y3、Y4 座標 · [Y1, Y2, Y3, Y4] | `"Y"` | Array \[Number, 4\] | 0 | Optional |
| (5) | [僅限面載重] 載重 · 均布: [F1] · 梯形: [F1, F2, F3, F4] | `"LOAD"` | Array \[Number, 4\] | 0 | Optional |

### Python 範例

```python
# 평면 하중 타입 정의 (POST) — 균일 면 하중
pnld_data = {
    "Assign": {
        "1": {
            "NAME": "UniformAreaLoad",
            "DESC": "Uniform load on floor area",
            "LTYPE": "AREA",
            "COPY_X": [0],    # 복사 없음
            "COPY_Y": [0],
            "AREALOAD": {
                "bUNIFORM": True,    # 균일 하중
                "b3PNT": False,      # 4점 정의
                "X": [0, 5, 5, 0],  # 가로 5m
                "Y": [0, 0, 4, 4],  # 세로 4m
                "LOAD": [-5.0, -5.0, -5.0, -5.0]  # -5 kN/m²
            }
        },
        "2": {
            "NAME": "LineLoadOnEdge",
            "DESC": "Line load along beam edge",
            "LTYPE": "LINE",
            "COPY_X": [0],
            "COPY_Y": [0],
            "LINELOAD": {
                "bUNIFORM": True,
                "X": [0, 6],     # X: 0~6m
                "Y": [0, 0],     # Y: 고정
                "F": [-10.0]     # -10 kN/m 균일
            }
        }
    }
}
result = midas_api("POST", "/db/PNLD", pnld_data)

# 조회
all_pnld = midas_api("GET", "/db/PNLD")

# 삭제
midas_api("DELETE", "/db/PNLD", {"Assign": {"2": {}}})
```

---

## 12. /db/PNLA — Assign Plane Loads（分配平面載重）<a id="db-pnla"></a>

> 將 `/db/PNLD` 中定義的平面載重類型通過座標系分配給實際單元。

**Input URI:** `{base url}/db/PNLA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "LCNAME": "AssignPlaneExample",
      "PNLD_KEY": 1,
      "ELEM_TYPE": "PLATE",
      "POINT_ORIGIN": [18, 2, 0],
      "AXIS_X": [19, 2, 0],
      "AXIS_Y": [19, 3, 0],
      "TOL": 0.0009144,
      "SELECT_TYPE": "ON_PLANE",
      "LOAD_DIR": "GLOBAL_Z",
      "PROJECT_TYPE": "NO"
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| 2 | 載重群組名稱 | `"LOAD_GROUP"` | String | - | Required |
| 3 | 已定義的平面載重 Key | `"PNLD_KEY"` | Integer | - | Required |
| 4 | 單元類型（`"PLATE"` / `"SOLID"`） | `"ELEM_TYPE"` | String | - | Required |
| 5 | 第一點（原點） · [x, y, z] | `"POINT_ORIGIN"` | Array \[Number, 3\] | - | **Required** |
| 6 | 第二點（x 軸上） · [x, y, z] | `"AXIS_X"` | Array \[Number, 3\] | - | **Required** |
| 7 | 第三點（x-y 平面上） · [x, y, z] | `"AXIS_Y"` | Array \[Number, 3\] | - | **Required** |
| 8 | 容差 | `"TOL"` | Number | - | Required |
| 9 | 單元選擇（`"ON_PLANE"` / `"IN_GROUP"`） | `"SELECT_TYPE"` | String | - | Required |
| 10 | 載重方向 · 法向（加載平面）: "NORMAL_PLANE" · 法向（單元）: "NORMAL_ELEM" · 整體 X: "GLOBAL_X" · 整體 Y: "GLOBAL_Y" · 整體 Z: "GLOBAL_Z" | `"LOAD_DIR"` | String | - | **Required** |
| 11 | 投影類型 · 無: "NO" · 載重方向: "LOAD_DIR" · 加載平面: "LOAD_PLANE" | `"PROJECT_TYPE"` | String | - | **Required** |
| 12 | 說明 | `"DESC"` | String | Blank | Optional |
| **ELEM_TYPE = "PLATE"** | | | | | |
| 13 | 定義加載區域的節點 | `"bDEFINE_NODE"` | Boolean | false | Optional |
| 14 | 加載邊界連接節點 | `"CONNECT_NODE"` | Array \[Integer, 15\] | - | Optional |
| **SELECT_TYPE = "IN_GROUP"** | | | | | |
| 13 | 單元組名稱 | `"ELEM_GROUP"` | String | - | Optional |
| **ELEM_TYPE = "SOLID"** | | | | | |
| 14 | [單元選擇類型 "ELEM_TYPE" 為 "SOLID" 時] 實體面號 (1~6) · 面 #1: 1 · 面 #2: 2 · 面 #3: 3 · 面 #4: 4 · 面 #5: 5 · 面 #6: 6 | `"FACE_NO"` | Integer | - | Optional |

> ⚠️ **2026-09-28 複核 — 原有錯誤未解決，並發現新錯誤。** 2026-09-01 的更新已更正 `ELEM_TYPE = "SOLID"` 條件行的 Key 筆誤（`"SELECT_TYPE"` → `"ELEM_TYPE"`），但同一行的**說明文字仍為 `Element Select Type`**（原文：`When Element Select Type, "ELEM_TYPE" is "SOLID"`）。同一表的第一個條件行為 `When Element Type, "ELEM_TYPE" is "PLATE"`，是正確的，因此只有這一行的文字尚未改正。
>
> **新的回退 — `SELECT_TYPE = "IN_GROUP"` 條件行的 Key 被汙染。** 2026-09-06 時該行為 `When Element Select Type, "SELECT_TYPE" is "IN_GROUP"`，Key 正確地為 `SELECT_TYPE`；但 2026-09-28 複核時**Key 已變為 `"ELEM_TYPE"`**（`When Element Select Type, "ELEM_TYPE" is "IN_GROUP"` — `IN_GROUP` 是 `SELECT_TYPE` 的取值而不是 `ELEM_TYPE` 的取值，語義上不成立）。韓文和英文頁面都同樣被汙染。上表依據實際 Schema 和 Specifications 表第 9 行的說明（`SELECT_TYPE` = Element Selection Type），更正為 `SELECT_TYPE`。

### Python 範例

```python
# 평면 하중 할당 (POST)
pnla_data = {
    "Assign": {
        "1": {
            "LCNAME": "LL",
            "LOAD_GROUP": "LiveLoadGroup",
            "PNLD_KEY": 1,                   # PNLD에서 정의한 키
            "ELEM_TYPE": "PLATE",
            "POINT_ORIGIN": [0.0, 0.0, 3.0], # 하중 평면 원점
            "AXIS_X":       [1.0, 0.0, 3.0], # x축 방향 정의점
            "AXIS_Y":       [1.0, 1.0, 3.0], # x-y 평면 정의점
            "TOL": 0.001,
            "SELECT_TYPE": "ON_PLANE",
            "LOAD_DIR": "GLOBAL_Z",
            "PROJECT_TYPE": "NO",
            "DESC": "3층 바닥 활하중"
        }
    }
}
result = midas_api("POST", "/db/PNLA", pnla_data)

# 조회
all_pnla = midas_api("GET", "/db/PNLA")

# 삭제
midas_api("DELETE", "/db/PNLA", {"Assign": {"1": {}}})
```

---

## 13. /db/FBLD — Define Floor Load Type（定義樓板載重類型）<a id="db-fbld"></a>

> 定義樓板載重類型（Floor Load Type），包含各載重狀況的面載重值。

**Input URI:** `{base url}/db/FBLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "NAME": "Floor_example",
      "DESC": "",
      "ITEM": [
        {"LCNAME": "DC",  "FLOOR_LOAD": 10, "OPT_SUB_BEAM_WEIGHT": true},
        {"LCNAME": "DW",  "FLOOR_LOAD": 20, "OPT_SUB_BEAM_WEIGHT": true}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 樓板載重類型名稱 | `"NAME"` | String | - | Required |
| 2 | 說明 | `"DESC"` | String | Blank | Optional |
| 3 | 樓板載重 · 以物件形式輸入資料 | `"ITEM"` | Array \[Object\] | - | **Required** |
| (1) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (2) | 樓板載重 | `"FLOOR_LOAD"` | Number | - | **Required** |
| (3) | 考慮次梁自重 | `"OPT_SUB_BEAM_WEIGHT"` | Boolean | false | Optional |

### Python 範例

```python
# 바닥 하중 타입 정의 (POST)
fbld_data = {
    "Assign": {
        "1": {
            "NAME": "TypicalFloor",
            "DESC": "일반 층 사하중 + 활하중",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 4.0,  "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 2.5,  "OPT_SUB_BEAM_WEIGHT": False},
            ]
        },
        "2": {
            "NAME": "RoofFloor",
            "DESC": "옥상 하중",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 3.5,  "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 1.0,  "OPT_SUB_BEAM_WEIGHT": False},
                {"LCNAME": "S",  "FLOOR_LOAD": 0.5,  "OPT_SUB_BEAM_WEIGHT": False},
            ]
        }
    }
}
result = midas_api("POST", "/db/FBLD", fbld_data)

# 조회
all_fbld = midas_api("GET", "/db/FBLD")

# 삭제
midas_api("DELETE", "/db/FBLD", {"Assign": {"2": {}}})
```

---

## 14. /db/FBLA — Assign Floor Loads（分配樓板載重）<a id="db-fbla"></a>

> 將 `/db/FBLD` 中定義的樓板載重類型分配給由節點圍成的區域。

**Input URI:** `{base url}/db/FBLA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構（One-Way 分配）

```json
{
  "Assign": {
    "1": {
      "FLOOR_LOAD_TYPE_NAME": "Floor_example",
      "FLOOR_DIST_TYPE": 1,
      "LOAD_ANGLE": 0,
      "SUB_BEAM_NUM": 2,
      "SUB_BEAM_ANGLE": 90,
      "UNIT_SELF_WEIGHT": 10,
      "DIR": "GZ",
      "OPT_PROJECTION": false,
      "DESC": "",
      "OPT_EXCLUDE_INNER_ELEM_AREA": true,
      "GROUP_NAME": "LoadGroup2",
      "NODES": [508, 509, 511, 510]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 樓板載重類型名稱 | `"FLOOR_LOAD_TYPE_NAME"` | String | - | Required |
| 2 | 分配類型 · 單向: 1 · 雙向: 2 · 多邊形-形心: 3 · 多邊形-邊長: 4 | `"FLOOR_DIST_TYPE"` | Integer | - | **Required** |
| 3 | 載重方向 · 局部 x: "LX" · 局部 y: "LY" · 局部 z: "LZ" · 整體 X: "GX" · 整體 Y: "GY" · 整體 Z: "GZ" | `"DIR"` | String | `"LX"` | Optional |
| 4 | 投影（布爾值） | `"OPT_PROJECTION"` | Boolean | false | Optional |
| 5 | 說明 | `"DESC"` | String | Blank | Optional |
| 6 | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| 7 | 定義加載區域的節點 | `"NODES"` | Array \[Integer\] | - | Required |
| **FLOOR_DIST_TYPE = 1** | | | | | |
| 8 | [分配類型 "FLOOR_DIST_TYPE" 為 1 時] 載重角度(A1) | `"LOAD_ANGLE"` | Number | 0 | Optional |
| **FLOOR_DIST_TYPE = 2** | | | | | |
| 8 | [分配類型 "FLOOR_DIST_TYPE" 為 2 時] 允許多邊形類型單位角度 | `"OPT_ALLOW_POLYGON_TYPE_UNIT_AREA"` | Boolean | false | Optional |
| **FLOOR_DIST_TYPE = 1 or 2** | | | | | |
| 9 | 排除區域內部單元 | `"OPT_EXCLUDE_INNER_ELEM_AREA"` | Boolean | false | Optional |
| 10 | 次梁數量 | `"SUB_BEAM_NUM"` | Integer | 0 | Optional |
| 11 | 次梁角度 (A2) | `"SUB_BEAM_ANGLE"` | Number | 0 | Optional |
| 12 | 單位自重 | `"UNIT_SELF_WEIGHT"` | Number | 0 | Optional |

### Python 範例

```python
# 바닥 하중 할당 (POST)
fbla_data = {
    "Assign": {
        "1": {
            "FLOOR_LOAD_TYPE_NAME": "TypicalFloor",  # FBLD에서 정의한 이름
            "FLOOR_DIST_TYPE": 2,    # Two Way 배분
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "DESC": "3층 바닥 영역",
            "GROUP_NAME": "FloorLoads",
            "NODES": [101, 102, 103, 104],  # 바닥 영역 노드
            "SUB_BEAM_NUM": 0,
            "UNIT_SELF_WEIGHT": 0.0
        },
        "2": {
            "FLOOR_LOAD_TYPE_NAME": "RoofFloor",
            "FLOOR_DIST_TYPE": 3,    # Polygon-Centroid
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "DESC": "옥상 영역",
            "GROUP_NAME": "RoofLoads",
            "NODES": [201, 202, 203, 204, 205]
        }
    }
}
result = midas_api("POST", "/db/FBLA", fbla_data)

# 조회
all_fbla = midas_api("GET", "/db/FBLA")

# 삭제
midas_api("DELETE", "/db/FBLA", {"Assign": {"2": {}}})
```

<!-- om-fields:35953653792665 -->
**OM 原文補充字段 — Assign Floor Loads ([35953653792665](https://support.midasuser.com/hc/en-us/articles/35953653792665))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 12 | [When Distribution Type, "FLOOR_DIST_TYPE" is 1 or 2] Unit Self Weight | `"UNIT_SELF_WIEGHT"` | Number | 0 | Optional |

<!-- /om-fields -->


---

## 15. /db/FMLD — Finishing Material Loads（裝修材料載重）<a id="db-fmld"></a>

> 定義柱/梁單元周圍的裝修材料載重（Finishing Material Load）。鍵（key）為**單元號**。

**Input URI:** `{base url}/db/FMLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "448": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "FMLD_examples",
          "GROUP_NAME": "LoadGroups",
          "COVERING_TYPE": "ENVELOP",
          "COVERING_RANGE": ["HALF", "HALF", "FULL", "FULL"],
          "THICKNESS": 0.2,
          "DENSITY": 24.5,
          "DIR": "GZ",
          "SCALE_FACTOR": 1.0
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 裝修材料載重 · 以物件形式輸入資料 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序號 | `"ID"` | Integer | 0 | Optional |
| (2) | 載重狀況名稱 | `"LCNAME"` | String | - | Required |
| (3) | 載重群組名稱 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 覆蓋類型 · 包覆: "ENVELOP" · 填充: "FILL" · 環繞: "SURROUND" | `"COVERING_TYPE"` | String | `"ENVELOP"` | Optional |
| (5) | 覆蓋範圍 · 全部: "FULL" · 一半: "HALF" · [+x 方向面, -y 方向面, -x 方向面, +y 方向面] | `"COVERING_RANGE"` | Array \[String, 4\] | - | **Required** |
| (6) | 覆蓋厚度 (d) | `"THICKNESS"` | Number | 0 | Optional |
| (7) | 填充材料屬性（密度） | `"DENSITY"` | Number | 0 | Optional |
| (8) | 方向 · 整體 X: "GX" · 整體 Y: "GY" · 整體 Z: "GZ" | `"DIR"` | String | `"GZ"` | Optional |
| (9) | 比例係數 | `"SCALE_FACTOR"` | Number | 0 | Required |

### Python 範例

```python
# 마감재 하중 정의 (POST)
fmld_data = {
    "Assign": {
        "200": {   # 요소 200번 (기둥)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "DL",
                    "GROUP_NAME": "",
                    "COVERING_TYPE": "ENVELOP",   # 외피형
                    "COVERING_RANGE": ["FULL", "FULL", "FULL", "FULL"],  # 4면 전체
                    "THICKNESS": 0.05,     # 50mm 마감재
                    "DENSITY": 20.0,       # 20 kN/m³
                    "DIR": "GZ",
                    "SCALE_FACTOR": 1.0
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/FMLD", fmld_data)

# 조회
all_fmld = midas_api("GET", "/db/FMLD")

# 삭제
midas_api("DELETE", "/db/FMLD", {"Assign": {"200": {}}})
```

---

## 16. /db/POSP — Parameter of Soil Properties（土體特性參數）<a id="db-posp"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `ITEMS` 類型（本文 `Array [Object]`，官方表 `Arrary [Object]`）— 官方表中的 Arrary 為拼寫錯誤，同一文章的請求範例使用物件陣列。

> 定義土壓力計算所用的地基特性參數。

**Input URI:** `{base url}/db/POSP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "NAME": "Soil-1",
      "DESC": "",
      "OPT_USE_N": false,
      "GROUND_LEVEL": 6,
      "BEDROCK_LEVEL": -21,
      "FOOTING_LEVEL": -17.5,
      "ITEMS": [
        {"HEIGHT": 7,  "ANGLE_OR_N": 30, "DENSITY": 17, "VS": 160, "KH": 11449, "DISP": 0.001},
        {"HEIGHT": 1,  "ANGLE_OR_N": 30, "DENSITY": 17, "VS": 160, "KH": 11449, "DISP": 0.001}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 土體特性參數名稱 | `"NAME"` | String | - | **Required** |
| 2 | 說明 | `"DESC"` | String | Blank | Optional |
| 3 | 使用 N 值 · True : 使用土的 N 值 · False : 使用土的內摩擦角 | `"OPT_USE_N"` | Number | false | Optional |
| 4 | 地表標高 | `"GROUND_LEVEL"` | Number | - | **Required** |
| 5 | 基岩標高 | `"BEDROCK_LEVEL"` | Number | - | Required |
| 6 | 基礎底面標高 | `"FOOTING_LEVEL"` | Number | - | **Required** |
| 7 | 土體特性 · 以物件形式輸入資料 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 土層厚度 | `"HEIGHT"` | Number | - | **Required** |
| (2) | 土的內摩擦角或 N 值 | `"ANGLE_OR_N"` | Number | - | **Required** |
| (3) | 土的單位體積重量 | `"DENSITY"` | Number | - | **Required** |
| (4) | 剪切波速 | `"VS"` | Number | - | Required |
| (5) | 水平地基反力係數 | `"KH"` | Number | - | **Required** |
| (6) | 相對位移 | `"DISP"` | Number | - | Required |

### Python 範例

```python
# 지반 특성 파라미터 정의 (POST)
posp_data = {
    "Assign": {
        "1": {
            "NAME": "SiteA-Soil",
            "DESC": "A 부지 지반 특성",
            "OPT_USE_N": False,       # 내부마찰각 기준
            "GROUND_LEVEL": 0.0,      # GL±0
            "BEDROCK_LEVEL": -25.0,   # 기반암 GL-25m
            "FOOTING_LEVEL": -10.0,   # 기초저면 GL-10m
            "ITEMS": [
                # [층두께, 내부마찰각(°), 단위중량(kN/m³), 전단파속도, 수평지반반력계수, 상대변위]
                {"HEIGHT": 5.0,  "ANGLE_OR_N": 28, "DENSITY": 17.0, "VS": 150, "KH": 10000, "DISP": 0.001},
                {"HEIGHT": 5.0,  "ANGLE_OR_N": 32, "DENSITY": 18.0, "VS": 200, "KH": 20000, "DISP": 0.001},
                {"HEIGHT": 15.0, "ANGLE_OR_N": 35, "DENSITY": 19.0, "VS": 300, "KH": 50000, "DISP": 0.001},
            ]
        }
    }
}
result = midas_api("POST", "/db/POSP", posp_data)

# 조회
all_posp = midas_api("GET", "/db/POSP")

# 삭제
midas_api("DELETE", "/db/POSP", {"Assign": {"1": {}}})
```

---

## 17. /db/EPST — Static Earth Pressure（靜止土壓力）<a id="db-epst"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `DIR` 類型（本文 `String`，官方表 `Stringr`）— 官方 Value 類型的拼寫或括號有誤。依據同一文章的 Schema 和請求範例補充。
> - `EP_TYPE` 類型（本文 `String`，官方表 `Number`）— 官方文章 49511059178521 的請求範例「Import to Json」中 `Assign.1.EP_TYPE` 使用 `"AT_REST"`（string）。

> 計算靜止土壓力並施加到牆體單元上。

**Input URI:** `{base url}/db/EPST`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "LOADCASE": "HsX(+)",
      "DIR": "XY",
      "ANGLE": 0,
      "IN_PT": [5000, 0, 0],
      "SF": 1,
      "EP_TYPE": "AT_REST",
      "SURCHARGE_LOAD": 16,
      "WATER_LEVEL": -4.7,
      "SOIL_PROP": "Soil-1",
      "SEL_TYPE": "GRUP",
      "ELEM_TYPE": "FRAME",
      "LOADING_AREA_GROUP": 1,
      "PRES_PROFILE_ITEMS": [
        {"LEVEL": 6,   "SOIL_PRES": 8,   "ADD_PRES": 0},
        {"LEVEL": -1,  "SOIL_PRES": 12,  "ADD_PRES": 0}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LOADCASE"` | String | - | Required |
| 2 | 載重方向（`"XY"` / `"NORMAL"`） | `"DIR"` | String | `"XY"` | Optional |
| 3 | 靜止土壓力角度 | `"ANGLE"` | Number | - | Required |
| 4 | 內部點 | `"IN_PT"` | Array \[Number\] | - | Optional |
| 5 | 比例係數 | `"SF"` | Number | - | Required |
| 6 | 土壓力類型（`"AT_REST"` / `"ACTIVE"`） | `"EP_TYPE"` | String | - | Required |
| 7 | 超載 | `"SURCHARGE_LOAD"` | Number | - | Required |
| 8 | 水位 | `"WATER_LEVEL"` | Number | - | Required |
| 9 | 土體特性名稱 | `"SOIL_PROP"` | String | - | Required |
| 10 | 選擇類型（`"GRUP"` / `"ELEMENT"`） | `"SEL_TYPE"` | String | - | Required |
| 11 | 單元類型（`"FRAME"` / `"PLANAR"`） | `"ELEM_TYPE"` | String | - | Required |
| 12 | 節點列表 | `"NODE_LIST"` | Array(Integer) | - | Optional |
| 13 | 單元列表 | `"ELEM_LIST"` | Array(Integer) | - | Optional |
| 14 | 加載區域組名稱 | `"LOADING_AREA_GROUP"` | Integer | - | Optional |
| 15 | 壓力分佈項 | `"PRES_PROFILE_ITEMS"` | Array(Object) | - | Optional |
| (1) | 壓力分佈點標高 | `"LEVEL"` | Number | - | Required |
| (2) | 該標高處的土壓力 | `"SOIL_PRES"` | Number | - | Required |
| (3) | 該標高處的附加壓力 | `"ADD_PRES"` | Number | - | Required |

### Python 範例

```python
# 정적 토압 부가 (POST)
epst_data = {
    "Assign": {
        "1": {
            "LOADCASE": "EP",
            "DIR": "XY",
            "ANGLE": 0.0,
            "IN_PT": [0, 0, 0],
            "SF": 1.0,
            "EP_TYPE": "AT_REST",         # 정지 토압
            "SURCHARGE_LOAD": 10.0,       # 상재하중 10 kN/m²
            "WATER_LEVEL": -5.0,          # 지하수위 GL-5m
            "SOIL_PROP": "SiteA-Soil",    # POSP에서 정의
            "SEL_TYPE": "ELEMENT",
            "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [501, 502, 503, 504],  # 대상 요소
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "SOIL_PRES": 0.0,  "ADD_PRES": 5.0},
                {"LEVEL": -5.0, "SOIL_PRES": 42.5, "ADD_PRES": 5.0},
                {"LEVEL": -10.0,"SOIL_PRES": 90.0, "ADD_PRES": 5.0},
            ]
        }
    }
}
result = midas_api("POST", "/db/EPST", epst_data)

# 조회
all_epst = midas_api("GET", "/db/EPST")

# 삭제
midas_api("DELETE", "/db/EPST", {"Assign": {"1": {}}})
```

---

## 18. /db/EPSE — Seismic Earth Pressure（地震土壓力）<a id="db-epse"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `DIR` 類型（本文 `String`，官方表 `Stringr`）— 官方 Value 類型的拼寫或括號有誤。依據同一文章的 Schema 和請求範例補充。

> 計算地震時的動土壓力並施加到牆體單元上。

**Input URI:** `{base url}/db/EPSE`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "LOADCASE": "HaX(+)",
      "DIR": "XY",
      "ANGLE": 0,
      "IN_PT": [0, 0, 0],
      "SF": 1,
      "CODE": "KDS(41-17-00:2019)",
      "SEIS_LOAD": "KDS(2019)",
      "LAYER_PARAM": "SINGLE",
      "LAYER_LV": 0,
      "SOIL_PROP": "Soil-1",
      "SEL_TYPE": "ELEMENT",
      "ELEM_TYPE": "PLANAR",
      "NODE_LIST": [3461, 3831, 4856, 5597],
      "ELEM_LIST": [18451],
      "PRES_PROFILE_ITEMS": []
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LOADCASE"` | String | - | Required |
| 2 | 載重方向 · "XY" : 沿水平方向施加載重 · "NORMAL" : 垂直于表面施加載重 | `"DIR"` | String | `"XY"` | Optional |
| 3 | 地震土壓力角度 | `"ANGLE"` | Number | 0 | Optional |
| 4 | 內部點 | `"IN_PT"` | Number | - | Optional |
| 5 | 比例係數 | `"SF"` | Number | - | Optional |
| 6 | 設計規範 | `"CODE"` | String | - | Optional |
| 7 | 地震載重規範 | `"SEIS_LOAD"` | String | - | **Required** |
| 8 | 土層參數 · "SINGLE" :按單層計算地基位移。 · "DOUBLE" :按兩層計算地基位移。 | `"LAYER_PARAM"` | String | `"SINGLE"` | Optional |
| 9 | 第二土層標高（用于 Double Cosine 方法） | `"LAYER_LV"` | Number | 0 | Optional |
| 10 | 土體特性參數 | `"SOIL_PROP"` | String | - | **Required** |
| 11 | 選擇類型 · GROUP: 使用加載區域平面的區域組 · ELEMENT: 使用所選邊界單元 | `"SEL_TYPE"` | String | - | **Required** |
| 12 | 單元類型 · FRAME: 將載重施加到框架節點 · PLANAR: 將載重施加到平面單元節點 | `"ELEM_TYPE"` | String | `"ELEM"` | Optional |
| 13 | 節點列表 | `"NODE_LIST"` | Array \[Integer\] | - | Optional |
| 14 | 單元列表 | `"ELEM_LIST"` | Array(Integer) | - | Optional |
| 15 | 加載區域組名稱 | `"LOADING_AREA_GROUP"` | Integer | - | Optional |
| 16 | 壓力分佈項 | `"PRES_PROFILE_ITEMS"` | Array(Object) | - | Optional |
| (1) | 標高 | `"LEVEL"` | Number | - | Required |
| (2) | 水平係數 KH | `"KH"` | Number | - | Required |
| (3) | 相對位移 | `"REL_DISP"` | Number | - | Required |
| (4) | 地震壓力 | `"SEIS_PRES"` | Number | - | Required |
| (5) | 附加壓力 | `"ADD_PRES"` | Number | - | Optional |

### Python 範例

```python
# 지진 토압 부가 (POST)
epse_data = {
    "Assign": {
        "1": {
            "LOADCASE": "EEP",             # 지진 토압 하중 케이스
            "DIR": "XY",
            "ANGLE": 0.0,
            "IN_PT": [0, 0, 0],
            "SF": 1.0,
            "CODE": "KDS(41-17-00:2019)",
            "SEIS_LOAD": "KDS(2019)",       # POSL에서 정의한 이름
            "LAYER_PARAM": "SINGLE",
            "LAYER_LV": 0.0,
            "SOIL_PROP": "SiteA-Soil",
            "SEL_TYPE": "ELEMENT",
            "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [501, 502, 503],
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "KH": 0.15, "REL_DISP": 0.01, "SEIS_PRES": 12.5, "ADD_PRES": 0.0},
                {"LEVEL": -10.0,"KH": 0.15, "REL_DISP": 0.01, "SEIS_PRES": 37.5, "ADD_PRES": 0.0},
            ]
        }
    }
}
result = midas_api("POST", "/db/EPSE", epse_data)

# 조회
all_epse = midas_api("GET", "/db/EPSE")

# 삭제
midas_api("DELETE", "/db/EPSE", {"Assign": {"1": {}}})
```

---

## 19. /db/POSL — Parameter of Seismic Loads（地震載重參數）<a id="db-posl"></a>

> 定義計算靜力地震載重所需的地震載重參數（基于 KDS 41-17-00:2019）。

**Input URI:** `{base url}/db/POSL`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 請求本文結構

```json
{
  "Assign": {
    "1": {
      "NAME": "KDS(2019)",
      "CODE": "KDS(41-17-00:2019)",
      "METHOD": "RES_DISP",
      "SZ": "1",
      "EPA": 0.22,
      "SC": "S1",
      "FA": 1.12,
      "FV": 0.84,
      "SDS": 0.41066666666666674,
      "SD1": 0.12319999999999999,
      "USER_GROUP": "1",
      "IF": 1.2,
      "RMF": 3
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 地震參數名稱 | `"NAME"` | String | - | **Required** |
| 2 | 地震載重規範 | `"CODE"` | String | - | Optional |
| 3 | 地震計算方法 · RES_DISP: 反應位移法 · EQV_STATIC: 等效靜力法 | `"METHOD"` | String | - | Optional |
| 4 | 地震區 | `"SZ"` | String | - | Required |
| 5 | 有效峰值地面加速度 | `"EPA"` | Number | - | Required |
| 6 | 場地類别 | `"SC"` | String | - | Required |
| 7 | 短周期場地係數 | `"FA"` | Number | - | **Required** |
| 8 | 長周期場地係數 | `"FV"` | Number | - | Required |
| 9 | 短周期設計譜加速度 | `"SDS"` | Number | - | Required |
| 10 | 1 秒周期設計譜加速度 | `"SD1"` | Number | - | Required |
| 11 | 耐震分類 | `"USER_GROUP"` | String | - | Optional |
| 12 | 用途係數 | `"IF"` | Number | - | Required |
| 13 | 反應修正係數 | `"RMF"` | Number | - | Required |

> ⚠️ 官方 Specifications 表將 `FV` 的說明寫為 `Soil layer thickness`、必填欄寫為 `Requirel`，將 `SDS`·`SD1`·`IF`·`RMF` 的必填欄寫為 `Require`，`USER_GROUP` 的必填欄為空。同一文章的 Schema 將 `FV` 寫作 `Fv`，且緊鄰的前一行是 `Short-period site coefficient`(Fa)，因此判斷 `FV` 的說明為筆誤，保留原有說明。必填欄按筆誤處理，寫為 `Required`/`Optional`。

### Python 範例

```python
# 지진 하중 파라미터 정의 (POST) — KDS 41-17-00:2019
posl_data = {
    "Assign": {
        "1": {
            "NAME": "KDS2019",
            "CODE": "KDS(41-17-00:2019)",
            "METHOD": "EQV_STATIC",    # 등가정적법
            "SZ": "1",                 # 지진구역 I
            "EPA": 0.22,               # 유효지반가속도
            "SC": "S2",                # 지반종류 (S2)
            "FA": 1.0,                 # 단주기 지반 증폭계수
            "FV": 1.4,                 # 장주기 지반 증폭계수
            "SDS": 0.2933,             # 단주기 설계스펙트럼
            "SD1": 0.1467,             # 1초 설계스펙트럼
            "USER_GROUP": "1",         # 내진등급 I
            "IF": 1.5,                 # 중요도 계수
            "RMF": 3.0                 # 반응수정계수
        }
    }
}
result = midas_api("POST", "/db/POSL", posl_data)

# 조회
all_posl = midas_api("GET", "/db/POSL")

# 삭제
midas_api("DELETE", "/db/POSL", {"Assign": {"1": {}}})
```

<!-- om-fields:49511410691609 -->
**OM 原文補充字段 — Parameter of Seismic Loads ([49511410691609](https://support.midasuser.com/hc/en-us/articles/49511410691609))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`CALC_OPT`

<!-- /om-fields -->


---

## 20. /db/SWIND — Static Wind Load（靜力風力載重）<a id="db-swind"></a>

> 定義基于 KDS 41-12:2022 的靜力風力載重。根據 `INPUT_METHOD` 選擇 Simplified / General / Vortex Shedding 方法。將 `WIND_CODE` 設為 `"USER TYPE"` 時，也可以直接輸入各樓層的風壓（參見下文 ADDITIONAL）。

**Input URI:** `{base url}/db/SWIND`  
**Active Methods:** `POST, GET, PUT, DELETE`

> **注意：** URL 路徑中使用 `DB/SWIND`（大寫）。

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 風力載重規範（`"KDS(41-12: 2022)"`） | `"WIND_CODE"` | string (enum) | - | Required |
| 2 | 選填說明。 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向比例係數。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例係數。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | KDS(41-12:2022) 風力載重參數。 | `"PARAMETERS"` | object | - | **Required** |
| (1) | KDS(41-12:2022) 風力載重參數的輸入方法。 · 0 : 簡化方法 · 1 : 一般方法 · 2 : 一般方法 - 渦激振動 | `"INPUT_METHOD"` | integer (enum) | - | **Required** |
| **INPUT_METHOD = 0 (Simplified)** | | | | | |
| | 基本風速 | `"WIND_SPEED"` | number | - | Required |
| | 屋頂高度 | `"ROOF_HEIGHT"` | number | system | Optional |
| | [INPUT_METHOD = 0 時] 暴露係數。 | `"CE"` | number | 1 | Optional |
| **INPUT_METHOD = 1 (General)** | | | | | |
| | [INPUT_METHOD = 1 時] 地面粗糙度類别。 · 0 : A · 1 : B · 2 : C · 3 : D | `"EXP_CATEGORY"` | integer (enum) | - | **Required** |
| | 基本風速 | `"WIND_SPEED"` | number | - | Required |
| | [INPUT_METHOD = 1 時] 用途係數。 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| | 屋頂高度 | `"ROOF_HEIGHT"` | number | system | Optional |
| | [INPUT_METHOD = 1 時] 選填的地形效應。 | `"TOPOGRAPHIC_EFFECT"` | object | - | Optional |
| a | 使用地形效應 | `"OPT_USE"` | boolean | false | Optional |
| a | [TOPOGRAPHIC_EFFECT.OPT_USE = true 時] 地形係數。 | `"KZT"` | number | - | Conditional |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 時] X 方向的方向係數。 | `"DIRECTION_FACTOR_X"` | number | 1 | Optional |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 時] Y 方向的方向係數。 | `"DIRECTION_FACTOR_Y"` | number | 1 | Optional |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 時] 勁度分類。 | `"RIGIDITY"` | integer | - | **Required** |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 時] X 方向陣風係數。 | `"GUST_FACTOR_X"` | number | - | **Required** |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 時] Y 方向陣風係數。 | `"GUST_FACTOR_Y"` | number | - | **Required** |
| | 風力係數 | `"FORCE_COEF"` | object | - | Optional |
| a | 使用使用者自訂風力係數 | `"OPT_USE"` | boolean | false | Optional |
| a | [FORCE_COEF.OPT_USE = true 時] 風力係數值。 | `"FORCE_COEF"` | number | - | Conditional |
| | [FORCE_COEF.OPT_USE = true 時] 建築類型。 · 0 : 中低層建築 · 1 : 高層建築 | `"BUILDING_TYPE"` | integer (enum) | - | Optional |
| | [FORCE_COEF.OPT_USE = true 時] 條件振動參數。 | `"VIBRATION_PARAMS"` | object | - | Optional |
| a | [FORCE_COEF.OPT_USE = true 時] 橫風向振動選項。 | `"ACROSS_WIND"` | boolean | false | Optional |
| b | [FORCE_COEF.OPT_USE = true 時] 扭轉風振動選項。 | `"TORSIONAL_WIND"` | boolean | false | Optional |
| c | [FORCE_COEF.OPT_USE = true 時] 風回應選項。 | `"WIND_RESPONSE"` | boolean | false | Optional |
| d | [FORCE_COEF.OPT_USE = true 時] 建築 X 向長度。 | `"BL_X"` | number | - | **Required** |
| e | [FORCE_COEF.OPT_USE = true 時] 建築 Y 向長度。 | `"BL_Y"` | number | - | **Required** |
| f | [FORCE_COEF.OPT_USE = true 時] X 方向自振頻率。 | `"NO_X"` | number | - | **Required** |
| g | [FORCE_COEF.OPT_USE = true 時] Y 方向自振頻率。 | `"NO_Y"` | number | - | **Required** |
| h | [FORCE_COEF.OPT_USE = true 時] 扭轉自振頻率。 | `"NO_T"` | number | - | **Required** |
| i | [FORCE_COEF.OPT_USE = true 時] 質量。 | `"M"` | number | system | Optional |
| j | [FORCE_COEF.OPT_USE = true 時] X 方向質量。 | `"MX"` | number | system | Optional |
| k | [FORCE_COEF.OPT_USE = true 時] Y 方向質量。 | `"MY"` | number | system | Optional |
| l | [FORCE_COEF.OPT_USE = true 時] 質量慣性矩。 | `"MI"` | number | system | Optional |
| m | [FORCE_COEF.OPT_USE = true 時] 阻尼比。 | `"ZF"` | number | - | **Required** |
| n | [FORCE_COEF.OPT_USE = true 時] 振型係數。 | `"VIBRATION_MODE"` | number | - | **Required** |
| **INPUT_METHOD = 2 (General + Vortex Shedding)** | | | | | |
| | 屋頂高度 | `"ROOF_HEIGHT"` | number | system | Optional |
| | [INPUT_METHOD = 2 時] 渦激振動參數 DM。 | `"DM"` | number | - | **Required** |
| | [INPUT_METHOD = 2 時] 渦激振動參數 DB。 | `"DB"` | number | - | **Required** |
| | [INPUT_METHOD = 2 時] 渦激振動檢核用自振頻率。 | `"N"` | number | - | **Required** |
| | 渦激振動檢核用質量 | `"M"` | number | system | Optional |
| | 渦激振動阻尼比 | `"ZF"` | number | - | Required |
| 6 | 各樓層附加風力載重列表。 | `"ADDITIONAL_LOAD"` | array \[object\] | - | Optional |
| (1) | 樓層名稱 | `"STORY_NAME"` | string | - | Required |
| (2) | X 方向附加順風向載重。 | `"ALONG_X"` | number | - | Optional |
| (3) | Y 方向附加順風向載重。 | `"ALONG_Y"` | number | - | Optional |
| (4) | X 方向附加橫風向載重。 | `"ACROSS_X"` | number | - | Optional |
| (5) | Y 方向附加橫風向載重。 | `"ACROSS_Y"` | number | - | Optional |
| (6) | 附加扭轉風力載重 RZ。 | `"TORSIONAL_RZ"` | number | - | Optional |
| (7) | X 方向附加扭轉風力載重 RZ。 | `"TORSIONAL_RZ_X"` | number | - | Optional |
| (8) | Y 方向附加扭轉風力載重 RZ。 | `"TORSIONAL_RZ_Y"` | number | - | Optional |

### Python 範例

```python
# 정적 풍하중 정의 (POST) — INPUT_METHOD=0: Simplified
swind_simplified = {
    "Assign": {
        "1": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "Simplified Method",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 0,          # Simplified Method
                "WIND_SPEED": 30.0,         # 기본풍속 30 m/s
                "ROOF_HEIGHT": 45.0,        # 건물 높이 45m
                "CE": 1.0                   # 노출계수
            }
        }
    }
}
result = midas_api("POST", "/db/SWIND", swind_simplified)

# General Method (INPUT_METHOD=1)
swind_general = {
    "Assign": {
        "2": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "General Method",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 1,
                "EXP_CATEGORY": 1,          # 노출범주 B
                "WIND_SPEED": 30.0,
                "IMPORTANCE_FACTOR": 1.1,
                "ROOF_HEIGHT": 45.0,
                "TOPOGRAPHIC_EFFECT": {"OPT_USE": False},
                "DIRECTION_FACTOR_X": 1.0,
                "DIRECTION_FACTOR_Y": 1.0,
                "RIGIDITY": 1,              # 강성 분류
                "GUST_FACTOR_X": 1.8,
                "GUST_FACTOR_Y": 1.8,
                "BUILDING_TYPE": 1          # 고층 건물
            }
        }
    }
}
midas_api("POST", "/db/SWIND", swind_general)

# 조회
all_swind = midas_api("GET", "/db/SWIND")

# 삭제
midas_api("DELETE", "/db/SWIND", {"Assign": {"1": {}}})
```

### ADDITIONAL — `WIND_CODE = "USER TYPE"` 變體（2026-08-07 官方更新）<a id="additional-wind-code-user-type"></a>

> 不使用 KDS(41-12:2022) 計算公式，而是直接輸入各樓層風壓的方式。將 `WIND_CODE` 設為 `"USER TYPE"` 時，使用 `STORY_WIND_PRESSURE` 陣列代替上文的 `PARAMETERS` 物件。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 風力載重規範。 | `"WIND_CODE"` | string (enum) | - | **Required** |
| 2 | 選填說明。 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向風力載重偏心選項。 · 0 : 正向 · 1 : 負向 · 2 : 無 | `"WIND_ECCEN_X"` | integer (enum) | `2` | Optional |
| 4 | Y 方向風力載重偏心選項。 · 0 : 正向 · 1 : 負向 · 2 : 無 | `"WIND_ECCEN_Y"` | integer (enum) | `2` | Optional |
| 5 | X 方向比例係數。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 6 | Y 方向比例係數。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 7 | 使用者自訂的各樓層風壓列表。 | `"STORY_WIND_PRESSURE"` | array [object] | - | **Required** |
| (1) | 樓層名稱。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | 使用者自訂的 X 方向風壓。 | `"PRESS_X"` | number | - | **Required** |
| (3) | 使用者自訂的 Y 方向風壓。 | `"PRESS_Y"` | number | - | **Required** |
| 8 | 各樓層附加風力載重列表。 | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | 樓層名稱。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | X 方向附加順風向載重。 | `"ALONG_X"` | number | - | Optional |
| (3) | Y 方向附加順風向載重。 | `"ALONG_Y"` | number | - | Optional |
| (4) | 附加扭轉風力載重 RZ。 | `"TORSIONAL_RZ"` | number | - | Optional |

> ⚠️ `ELEV`、`LOAD_H`、`LOAD_BX`、`LOAD_BY` 等只出現在 GET 回應中的樓層幾何字段，原文 JSON Schema 明確規定不得在請求負載中發送，因此已從上表中排除。

```json
{
  "Assign": {
    "1": {
      "LC_NAME": "WX",
      "WIND_CODE": "USER TYPE",
      "DESC": "",
      "WIND_ECCEN_X": 2,
      "WIND_ECCEN_Y": 2,
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "STORY_WIND_PRESSURE": [
        {"STORY_NAME": "RF", "PRESS_X": 1.2, "PRESS_Y": 1},
        {"STORY_NAME": "3F", "PRESS_X": 1, "PRESS_Y": 0.8},
        {"STORY_NAME": "2F", "PRESS_X": 0.8, "PRESS_Y": 0.6},
        {"STORY_NAME": "1F", "PRESS_X": 0.6, "PRESS_Y": 0.4}
      ],
      "ADDITIONAL_LOAD": [
        {"STORY_NAME": "RF", "ALONG_X": 10, "ALONG_Y": 8, "TORSIONAL_RZ": 2.5},
        {"STORY_NAME": "3F", "ALONG_X": 7, "ALONG_Y": 5, "TORSIONAL_RZ": 1.5}
      ]
    }
  }
}
```

### ADDITIONAL — `WIND_CODE = "DPT.1311-50:2007"` 變體（2026-11-30 官方更新）<a id="additional-wind-code-dpt-1311-50-2007"></a>

> 基于泰國 DPT.1311-50:2007 的靜力風力載重。通過 `PARAMETERS.INPUT_METHOD` 選擇 Simplified Method(0) 或 General Method(1)；條件行（**When …**）按官方表格原樣照錄。

- **Source**: [Static Wind Load - DPT(1311-50:2007) ↗](https://support.midasuser.com/hc/en-us/articles/64860426152729)

#### Specifications — DPT.1311-50:2007

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵值物件（字典）。每個屬性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 風力載重規範 · DPT.1311-50:2007: "DPT.1311-50:2007" | `"WIND_CODE"` | string (enum) | - | **Required** |
| 2 | 說明 | `"DESC"` | string | - | Optional |
| 3 | 風力載重參數 | `"PARAMETERS"` | object | - | **Required** |
| (1) | └ 計算方法 · 簡化方法: 0 · 一般方法: 1 | `"INPUT_METHOD"` | integer (enum) | - | **Required** |
| (2) | └ 風區 · Zone 1: 0 · Zone 2: 1 · Zone 3: 2 · Zone 4A: 3 · Zone 4B: 4 | `"WIND_ZONE"` | integer (enum) | - | **Required** |
| (3) | └ 基本風速 範圍: \> 0 單位: m/sec（固定 — 不隨模型單位制換算） | `"WIND_SPEED"` | number | - | **Required** |
| (4) | └ 地形類别 · A: 0 · B: 1 · C: 2 WHEN INPUT_METHOD = 1 | `"EXP_CATEGORY"` | integer (enum) | - | **Required** |
| (5) | └ 用途係數 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (6) | └ 地形效應 | `"TOPOGRAPHIC_EFFECT"` | object | - | **Required** |
| a | 　└ 考慮地形效應 | `"OPT_USE"` | boolean | - | **Required** |
|  | **When OPT_USE = true** |  |  |  |  |
| b | 　└ 山體形狀 · 2D 山脊或山谷: 0 · 2D 陡坡: 1 · 3D 軸對稱山丘: 2 | `"HILL_SHAPE"` | integer (enum) | - | Conditional |
| c | 　└ 建築位置 · 上風側: 0 · 下風側: 1 | `"BUILDING_LOCATION"` | integer (enum) | - | Conditional |
| d | 　└ 山體高度 | `"HILL_HEIGHT"` | number | - | Conditional |
| e | 　└ 山體長度 | `"HILL_LENGTH"` | number | - | Conditional |
| f | 　└ 山頂至建築距離 | `"BUILDING_DISTANCE"` | number | - | Conditional |
| (7) | └ 陣風係數和風壓係數 | `"GUST_FACTORS"` | object | - | **Required** |
| a | 　└ X 方向 | `"GUST_FACTOR_X"` | number | - | **Required** |
| b | 　└ Y 方向 | `"GUST_FACTOR_Y"` | number | - | **Required** |
|  | **When INPUT_METHOD = 1** |  |  |  |  |
| (8) | └ 附加參數 | `"ADDITIONAL_PARAMETERS"` | object | - | Conditional |
| a | 　└ 橫風向 | `"ACROSS_WIND"` | boolean | - | **Required** |
| b | 　└ 扭轉風 | `"TORSIONAL_WIND"` | boolean | - | **Required** |
|  | **When ACROSS_WIND = true** |  |  |  |  |
| c | 　└ 風振參數 | `"VIBRATION_PARAMS"` | object | - | Conditional |
| (a) | 　　└ 第 1 階自振頻率 | `"NATURAL_FREQUENCY"` | object | - | **Required** |
| ⅰ | 　　　└ 順風向 範圍: \>= 0 單位: Hz | `"ALONG_WIND"` | number | - | Conditional |
| ⅱ | 　　　└ 橫風向 範圍: \>= 0 單位: Hz | `"CROSS_WIND"` | number | - | Conditional |
| (b) | 　　└ 阻尼比 | `"DAMPING_RATIO"` | object | - | **Required** |
| ⅰ | 　　　└ 順風向 範圍: \>= 0 | `"ALONG_WIND"` | number | - | Conditional |
| ⅱ | 　　　└ 橫風向 範圍: \>= 0 | `"CROSS_WIND"` | number | - | Conditional |
|  | **When TORSIONAL_WIND = true** |  |  |  |  |
| d | 　└ 風振參數 | `"VIBRATION_PARAMS"` | object | - | Conditional |
| (a) | 　　└ 第 1 階自振頻率 | `"NATURAL_FREQUENCY"` | object | - | **Required** |
| ⅰ | 　　　└ 扭轉風 範圍: \>= 0 單位: Hz | `"TORSIONAL_WIND"` | number | - | Conditional |
| (b) | 　　└ 阻尼比 | `"DAMPING_RATIO"` | object | - | **Required** |
| ⅰ | 　　　└ 扭轉風 範圍: \>= 0 | `"TORSIONAL_WIND"` | number | - | Conditional |
|  | **When INPUT_METHOD = 0** |  |  |  |  |
| (9) | └ 風力載重偏心 | `"WIND_ECCENTRICITY"` | object | - | Conditional |
| a | 　└ X 方向 (Wx) · 正向: "POS" · 負向: "NEG" · 無: "NONE" | `"X_DIR"` | string (enum) | - | **Required** |
| b | 　└ Y 方向 (Wy) · 正向: "POS" · 負向: "NEG" · 無: "NONE" | `"Y_DIR"` | string (enum) | - | **Required** |
| 4 | X 方向比例係數 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 5 | Y 方向比例係數 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 6 | 附加風力載重 範圍: 1 項或以上 | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | └ 樓層 | `"STORY_NAME"` | string | - | **Required** |
|  | **When PARAMETERS.INPUT_METHOD = 0** |  |  |  |  |
| (2) | └ 附加 X | `"ALONG_X"` | number | - | **Required** |
| (3) | └ 附加 Y | `"ALONG_Y"` | number | - | **Required** |
| (4) | └ 附加 RZ | `"TORSIONAL_RZ"` | number | - | Conditional |
|  | **When PARAMETERS.INPUT_METHOD = 1** |  |  |  |  |
| (5) | └ 順風向附加 X | `"ALONG_X"` | number | - | **Required** |
| (6) | └ 順風向附加 Y | `"ALONG_Y"` | number | - | **Required** |
|  | **When PARAMETERS.ADDITIONAL_PARAMETERS.ACROSS_WIND = true** |  |  |  |  |
| (7) | └ 橫風向附加 X | `"ACROSS_X"` | number | - | Conditional |
| (8) | └ 橫風向附加 Y | `"ACROSS_Y"` | number | - | Conditional |
|  | **When PARAMETERS.ADDITIONAL_PARAMETERS.TORSIONAL_WIND = true** |  |  |  |  |
| (9) | └ 扭轉附加 RZ(X) | `"TORSIONAL_RZ_X"` | number | - | Conditional |
| (10) | └ 扭轉附加 RZ(Y) | `"TORSIONAL_RZ_Y"` | number | - | Conditional |

#### Request Examples — DPT.1311-50:2007

**簡化方法**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**簡化方法 - 地形效應**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**一般方法**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": false
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 橫風向**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": false,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 扭轉風**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 橫風向、扭轉風和地形效應**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

#### Response Examples — DPT.1311-50:2007

**簡化方法**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**簡化方法 - 地形效應**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**一般方法**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": false
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 橫風向**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": false,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 扭轉風**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 橫風向、扭轉風和地形效應**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

<!-- om-fields:58908673370521 -->
**OM 原文補充字段 — Static Wind Load - KDS(41-12:2022) ([58908673370521](https://support.midasuser.com/hc/en-us/articles/58908673370521))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`$comment`

<!-- /om-fields -->


---

## 21. /db/SSEIS — Static Seismic Load（靜力地震載重）<a id="db-sseis"></a>

> 定義基于 KDS 41-17-00:2019 的等效靜力地震載重。將 `SEIS_CODE` 設為 `"USER TYPE"` 時，也可以直接輸入各樓層的地震力（參見下文 ADDITIONAL）。

**Input URI:** `{base url}/db/SSEIS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 地震載重規範（`"KDS(41-17-00:2019)"`） | `"SEIS_CODE"` | string (enum) | - | Required |
| 2 | 說明 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向比例係數。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例係數。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | X 方向偶然偏心選項。 · 0 : 正向 · 1 : 負向 · 2 : 無 | `"ACCIDENT_ECCEN_X"` | integer (enum) | 0 | Optional |
| 6 | Y 方向偶然偏心選項。 · 0 : 正向 · 1 : 負向 · 2 : 無 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | 0 | Optional |
| 7 | 是否考慮偶然扭轉。 | `"ACCIDENT_TORSION"` | boolean | false | Optional |
| 8 | KDS(41-17-00:2019) 參數 | `"PARAMETERS"` | object | - | Required |
| (1) | 地震區。 · 0 : Zone 1 · 1 : Zone 2 | `"SEIS_ZONE"` | integer (enum) | - | **Required** |
| (2) | 有效峰值加速度。 | `"EPA"` | number | - | **Required** |
| (3) | 場地類别。 · 0 : S1 · 1 : S2 · 2 : S3 · 3 : S4 · 4 : S5 · 5 : S6 | `"SITE_CLASS"` | integer (enum) | - | **Required** |
| (4) | 短周期場地係數。 | `"FA"` | number | system | Optional |
| (5) | 長周期場地係數。 | `"FV"` | number | system | Optional |
| (6) | 短周期設計反應譜加速度。 | `"SDS"` | number | system | Optional |
| (7) | 1 秒周期設計反應譜加速度。 | `"SD1"` | number | system | Optional |
| (8) | 耐震分類。 · 0 : 特級 · 1 : I · 2 : II | `"SEIS_USE_GROUP"` | integer (enum) | - | **Required** |
| (9) | 用途係數。 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (10) | 周期輸入方法。 · 0 : 分析周期 · 1 : 近似周期 | `"PERIOD_METHOD"` | integer (enum) | - | **Required** |
| **PERIOD_METHOD = 0** | | | | | |
| | [PERIOD_METHOD = 0 時] X 方向分析周期。 | `"PERIOD_ANALYSIS_X"` | number | - | **Required** |
| | [PERIOD_METHOD = 0 時] Y 方向分析周期。 | `"PERIOD_ANALYSIS_Y"` | number | - | **Required** |
| | 近似周期 X | `"PERIOD_APPR_X"` | number | - | Required |
| | 近似周期 Y | `"PERIOD_APPR_Y"` | number | - | Required |
| **PERIOD_METHOD = 1** | | | | | |
| | 近似周期 X | `"PERIOD_APPR_X"` | number | - | Required |
| | 近似周期 Y | `"PERIOD_APPR_Y"` | number | - | Required |
| | [PERIOD_METHOD = 1 時] X 方向反應修正係數。 | `"RESPONSE_MOD_FACTOR_X"` | number | - | **Required** |
| | [PERIOD_METHOD = 1 時] Y 方向反應修正係數。 | `"RESPONSE_MOD_FACTOR_Y"` | number | - | **Required** |
| 9 | 各樓層附加地震載重。 | `"ADDITIONAL_LOAD"` | object | - | Optional |
| (1) | 樓層名稱 | `"STORY_NAME"` | string | - | Required |
| (2) | X 方向附加地震載重。 | `"ALONG_X"` | number | - | **Required** |
| (3) | Y 方向附加地震載重。 | `"ALONG_Y"` | number | - | **Required** |
| (4) | 附加扭轉地震載重 RZ。 | `"TORSIONAL_RZ"` | number | - | **Required** |

### Python 範例

```python
# 등가정적 지진하중 정의 (POST) — KDS 41-17-00:2019
sseis_data = {
    "Assign": {
        "1": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "X방향 지진하중",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 0.0,         # X방향만 적용
            "ACCIDENT_ECCEN_X": 0,          # X방향 우발 편심 (+)
            "ACCIDENT_ECCEN_Y": 2,          # Y방향 우발 편심 없음
            "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0,             # 지진구역 I
                "EPA": 0.22,
                "SITE_CLASS": 1,            # S2 지반
                "FA": 1.0,
                "FV": 1.4,
                "SDS": 0.2933,
                "SD1": 0.1467,
                "SEIS_USE_GROUP": 1,        # 내진등급 I
                "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,         # 근사주기법
                "PERIOD_APPR_X": 1.2,       # X방향 근사주기 (초)
                "PERIOD_APPR_Y": 1.0,       # Y방향 근사주기 (초)
                "RESPONSE_MOD_FACTOR_X": 5.0,  # X방향 반응수정계수
                "RESPONSE_MOD_FACTOR_Y": 5.0   # Y방향 반응수정계수
            }
        },
        "2": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "Y방향 지진하중",
            "SCALE_FACTOR_X": 0.0,
            "SCALE_FACTOR_Y": 1.0,
            "ACCIDENT_ECCEN_X": 2,
            "ACCIDENT_ECCEN_Y": 0,
            "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0,
                "EPA": 0.22,
                "SITE_CLASS": 1,
                "FA": 1.0,
                "FV": 1.4,
                "SEIS_USE_GROUP": 1,
                "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,
                "PERIOD_APPR_X": 1.2,
                "PERIOD_APPR_Y": 1.0,
                "RESPONSE_MOD_FACTOR_X": 5.0,
                "RESPONSE_MOD_FACTOR_Y": 5.0
            }
        }
    }
}
result = midas_api("POST", "/db/SSEIS", sseis_data)

# 조회
all_sseis = midas_api("GET", "/db/SSEIS")

# 삭제
midas_api("DELETE", "/db/SSEIS", {"Assign": {"2": {}}})
```

### ADDITIONAL — `SEIS_CODE = "USER TYPE"` 變體（2026-08-07 官方更新）<a id="additional-seis-code-user-type"></a>

> 不使用 KDS(41-17-00:2019) 計算公式，而是直接輸入各樓層地震力的方式。將 `SEIS_CODE` 設為 `"USER TYPE"` 時，使用 `SEISMIC_FORCE` 陣列代替上文的 `PARAMETERS` 物件。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 地震載重規範（`"USER TYPE"`） | `"SEIS_CODE"` | string (enum) | - | Required |
| 2 | 說明 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向比例係數。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例係數。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | X 方向偶然偏心選項。 · 0 : 正向 · 1 : 負向 · 2 : 無 | `"ACCIDENT_ECCEN_X"` | integer (enum) | `0` | Optional |
| 6 | Y 方向偶然偏心選項。 · 0 : 正向 · 1 : 負向 · 2 : 無 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | `0` | Optional |
| 7 | 是否考慮偶然扭轉。 | `"ACCIDENT_TORSION"` | boolean | `false` | Optional |
| 8 | 考慮固有扭轉 | `"INHERENT_TORSION"` | boolean | `false` | Optional |
| 9 | 使用者自訂的各樓層地震力 | `"SEISMIC_FORCE"` | array [object] | - | Required |
| (1) | 樓層名稱。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | 使用者自訂的 X 方向地震力。 | `"FORCE_X"` | number | - | **Required** |
| (3) | 使用者自訂的 Y 方向地震力。 | `"FORCE_Y"` | number | - | **Required** |
| 10 | 各樓層附加地震載重。 | `"ADDITIONAL_LOAD"` | object | - | Optional |
| (1) | 樓層名稱。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | X 方向附加地震載重。 | `"ALONG_X"` | number | - | **Required** |
| (3) | Y 方向附加地震載重。 | `"ALONG_Y"` | number | - | **Required** |
| (4) | 附加扭轉地震載重 RZ。 | `"TORSIONAL_RZ"` | number | - | **Required** |

> ⚠️ **原文 ko 語言版本汙染 — 2026-09-28 複核仍未解決（僅形式改變）。** 2026-09-06 首次發現的汙染表現為“KDS 與 User Type 兩篇文章的 ko 正文完全相同（56,247 字）”。複核 2026-09-28 的更新版後，**KDS 文章（`58908676674585`）的 ko 頁面內部仍不一致** — 只是症狀變了：
>
> | 文章 | 語言版本 | 最後編輯 | JSON Schema 部分 | Examples·表格 |
> | --- | --- | --- | --- | --- |
> | KDS (`58908676674585`) | en-us | 2026-06-18（未變更） | KDS Schema（`const: "KDS(41-17-00:2019)"`，`PARAMETERS` required）— 正常 | KDS 範例·表格 — 正常 |
> | KDS (`58908676674585`) | **ko** | **2026-09-28** | **仍為 User Type Schema**（`const: "USER TYPE"`，`SEISMIC_FORCE`/`INHERENT_TORSION` required，無 `PARAMETERS` 屬性）— **汙染持續** | 已更正為 KDS 範例·表格（`SEIS_CODE: "KDS(41-17-00: 2019)"`，存在 `PARAMETERS` 行） |
> | User Type (`58908928576153`) | ko / en-us | 2026-09-28 | User Type Schema — 正常 | 正常 |
>
> 也就是說，以前是“整個頁面被替換為 User Type 正文”，現在則是“Examples·表格已改為 KDS，只有 JSON Schema 部分仍為 User Type Schema”，屬于**形式不同的同一種不一致**。僅看 KDS ko 頁面仍無法構造正確的請求 — 因為 Schema 部分要求的字段（`SEISMIC_FORCE`、`INHERENT_TORSION`）與 Examples·表格實際使用的字段（`PARAMETERS`）不同。
>
> 此外，**`IINHERENT_TORSION`（I 重複）· `NHERENT_TORSION`（缺 I）的筆誤在 User Type 文章（`58908928576153`，ko·en-us 共同）中仍然存在** — JSON Schema 說明文字中 `IINHERENT_TORSION` 出現 1 次，兩個範例之一中 `NHERENT_TORSION` 出現 1 次。
>
> 下表和範例仍由 **USER TYPE JSON Schema**（`SEISMIC_FORCE` 陣列，`INHERENT_TORSION` boolean 預設值 `false`）支持，因此保持不變。原文完全恢復後需要重新對照。`scripts/manual_sync` 只獲取 `SYNC_LOCALE`（= **en-us**）正文，因此獲取的正文中不會出現 KDS ko 汙染 — 由于文章級 `updated_at` 取各語言版本時間戳的最大值，僅 ko 編輯也會觸發 changed 標記，本問題因此被發現。`check_diff.py` 的 `locale_note` 會給出 `en-us did NOT` 判定，遇到這種情況務必直接開啟 ko 頁面進行對照。

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "USER TYPE",
      "DESC": "",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "ACCIDENT_TORSION": false,
      "INHERENT_TORSION": false,
      "SEISMIC_FORCE": [
        {"STORY_NAME": "Roof", "FORCE_X": 1250.5, "FORCE_Y": 1180.75},
        {"STORY_NAME": "Story3", "FORCE_X": 980.25, "FORCE_Y": 925.5},
        {"STORY_NAME": "Story2", "FORCE_X": 710, "FORCE_Y": 665.25},
        {"STORY_NAME": "Story1", "FORCE_X": 420.75, "FORCE_Y": 390.5}
      ],
      "ADDITIONAL_LOAD": {
        "STORY_NAME": "Roof",
        "ALONG_X": 35.5,
        "ALONG_Y": 28.25,
        "TORSIONAL_RZ": 12.75
      }
    }
  }
}
```

### ADDITIONAL — `SEIS_CODE = "DPT.1301/1302-61:2018"` 變體（2026-11-30 官方更新）<a id="additional-seis-code-dpt-1301-1302-61-2018"></a>

> 基于泰國 DPT.1301/1302-61:2018 的靜力地震載重。通過 `PARAMETERS.REGION` 選擇 Bangkok(0) 或 Region except Bangkok(1)；條件行（**When …**）按官方表格原樣照錄。

- **Source**: [Static Seismic Load - DPT(1301/1302-61:2018) ↗](https://support.midasuser.com/hc/en-us/articles/64860474605081)

#### Specifications — DPT.1301/1302-61:2018

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵值物件（字典）。每個屬性名都是靜力載重狀況 ID（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 地震載重規範 · DPT.1301/1302-61:2018: "DPT.1301/1302-61:2018" | `"SEIS_CODE"` | string (enum) | - | **Required** |
| 2 | 說明 | `"DESC"` | string | "" | Optional |
| 3 | X 方向比例係數 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例係數 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | X 方向偶然偏心 · 正向: 0 · 負向: 1 · 無: 2 | `"ACCIDENT_ECCEN_X"` | integer (enum) | 0 | Optional |
| 6 | Y 方向偶然偏心 · 正向: 0 · 負向: 1 · 無: 2 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | 0 | Optional |
| 7 | 地震載重參數 | `"PARAMETERS"` | object | - | **Required** |
| (1) | └ 地區 · Bangkok: 0 · Bangkok 以外地區: 1 | `"REGION"` | integer (enum) | - | **Required** |
| (2) | └ 地震區 · Zone 1: 0 · Zone 2: 1 · Zone 3: 2 · Zone 4: 3 · Zone 5: 4 · Zone 6: 5 · Zone 7: 6 · Zone 8: 7 · Zone 9: 8 · Zone 10: 9 WHEN REGION = 0 | `"SEIS_ZONE"` | integer (enum) | - | Conditional |
|  | **When REGION = 1** |  |  |  |  |
| (3) | └ 設計譜加速度 | `"DESIGN_SPECTRAL_ACCELERATION"` | object | - | Conditional |
| a | 　└ 場地類别 · Sa: 0 · Sb: 1 · Sc: 2 · Sd: 3 · Se: 4 | `"SITE_CLASS"` | integer (enum) | - | **Required** |
| b | 　└ 按規範 | `"BY_CODE"` | boolean | - | **Required** |
| c | 　└ Ss 單位: g | `"SS"` | number | - | **Required** |
| d | 　└ S1 單位: g | `"S1"` | number | - | **Required** |
|  | **When BY_CODE = false** |  |  |  |  |
| e | 　└ Fa | `"FA"` | number | - | Conditional |
| f | 　└ Fv | `"FV"` | number | - | Conditional |
| g | 　└ Sds 單位: g | `"SDS"` | number | - | Conditional |
| h | 　└ Sd1 單位: g | `"SD1"` | number | - | Conditional |
| (4) | └ 類别 | `"CATEGORY"` | object | - | **Required** |
| a | 　└ 風險類别 · I: 0 · II: 1 · III: 2 · IV: 3 | `"RISK_CATEGORY"` | integer (enum) | - | **Required** |
| b | 　└ 重要性 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (5) | └ 結構參數 | `"STRUCTURAL_PARAMETERS"` | object | - | **Required** |
| a | 　└ 周期 · 分析周期: 0 · 近似周期: 1 | `"PERIOD_METHOD"` | integer (enum) | - | **Required** |
|  | **When PERIOD_METHOD = 0** |  |  |  |  |
| b | 　└ 分析周期 - 主方向 單位: sec | `"PERIOD_ANALYSIS_MAJOR"` | number | - | Conditional |
| c | 　└ 分析周期 - 正交方向 單位: sec | `"PERIOD_ANALYSIS_ORTHO"` | number | - | Conditional |
| d | 　└ 近似周期 - 主方向 單位: sec | `"PERIOD_APPR_MAJOR"` | number | - | **Required** |
| e | 　└ 近似周期 - 正交方向 單位: sec | `"PERIOD_APPR_ORTHO"` | number | - | **Required** |
| f | 　└ 反應修正係數 - 主方向 | `"RESPONSE_MOD_FACTOR_MAJOR"` | number | - | **Required** |
| g | 　└ 反應修正係數 - 正交方向 | `"RESPONSE_MOD_FACTOR_ORTHO"` | number | - | **Required** |
| h | 　└ 阻尼比 | `"DAMPING"` | number | - | **Required** |
| 8 | 附加地震載重 | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | └ 樓層 | `"STORY_NAME"` | string | - | **Required** |
| (2) | └ 附加 X | `"ALONG_X"` | number | - | **Required** |
| (3) | └ 附加 Y | `"ALONG_Y"` | number | - | **Required** |
| (4) | └ 附加 RZ | `"TORSIONAL_RZ"` | number | - | **Required** |

#### Request Examples — DPT.1301/1302-61:2018

**Bangkok - 分析周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok - 近似周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      }
    }
  }
}
```

**Bangkok 以外地區 - 按規範 - 分析周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地區 - 按規範 - 近似周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地區 - 使用者係數 - 分析周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地區 - 使用者係數 - 近似周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

#### Response Examples — DPT.1301/1302-61:2018

**Bangkok - 分析周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok - 近似周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      }
    }
  }
}
```

**Bangkok 以外地區 - 按規範 - 分析周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地區 - 按規範 - 近似周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地區 - 使用者係數 - 分析周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地區 - 使用者係數 - 近似周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

<!-- om-fields:58908676674585 -->
**OM 原文補充字段 — Static Seismic Load - KDS(41-17-00:2019) ([58908676674585](https://support.midasuser.com/hc/en-us/articles/58908676674585))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`$comment`

<!-- /om-fields -->


---

## 完整工作流範例<a id="workflow-example"></a>

下面是為典型建築結構批量輸入靜力載重資料的完整範例。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY_HERE"

def midas_api(method: str, endpoint: str, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    response = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{response.status_code}] {method.upper()} {endpoint}")
    return response.json() if response.text else {}

# ─── Step 1: 정적 하중 케이스 정의 ───────────────────────────────
stld_data = {
    "Assign": {
        "1": {"NAME": "DL",  "TYPE": "D",  "DESC": "사하중"},
        "2": {"NAME": "LL",  "TYPE": "L",  "DESC": "활하중"},
        "3": {"NAME": "WX",  "TYPE": "W",  "DESC": "풍하중 +X"},
        "4": {"NAME": "WY",  "TYPE": "W",  "DESC": "풍하중 +Y"},
        "5": {"NAME": "EX",  "TYPE": "E",  "DESC": "지진하중 X"},
        "6": {"NAME": "EY",  "TYPE": "E",  "DESC": "지진하중 Y"},
        "7": {"NAME": "EP",  "TYPE": "EP", "DESC": "토압"},
        "8": {"NAME": "STL", "TYPE": "STL","DESC": "지점 침하"},
    }
}
midas_api("POST", "/db/STLD", stld_data)

# ─── Step 2: 자중 (Self-Weight) ──────────────────────────────────
midas_api("POST", "/db/BODF", {
    "Assign": {
        "1": {"LCNAME": "DL", "GROUP_NAME": "", "FV": [0, 0, -1]}
    }
})

# ─── Step 3: 하중→질량 변환 ──────────────────────────────────────
midas_api("POST", "/db/LTOM", {
    "Assign": {
        "1": {
            "DIR": "XYZ",
            "bNODAL": True, "bBEAM": True, "bFLOOR": True, "bPRES": False,
            "GRAV": 9.806,
            "vLC": [
                {"LCNAME": "DL", "FACTOR": 1.0},
                {"LCNAME": "LL", "FACTOR": 0.25},
            ]
        }
    }
})

# ─── Step 4: 노드 집중하중 ────────────────────────────────────────
midas_api("POST", "/db/CNLD", {
    "Assign": {
        "50": {   # 노드 50번
            "ITEMS": [{"ID": 1, "LCNAME": "LL", "GROUP_NAME": "",
                       "FX": 0, "FY": 0, "FZ": -200.0, "MX": 0, "MY": 0, "MZ": 0}]
        }
    }
})

# ─── Step 5: 보 분포하중 ──────────────────────────────────────────
midas_api("POST", "/db/BMLD", {
    "Assign": {
        "100": {   # 요소 100번
            "ITEMS": [{"ID": 1, "LCNAME": "LL", "GROUP_NAME": "",
                       "CMD": "BEAM", "TYPE": "UNILOAD", "DIRECTION": "GZ",
                       "USE_PROJECTION": False, "USE_ECCEN": False,
                       "D": [0, 1, 0, 0], "P": [-25.0, -25.0, 0, 0]}]
        }
    }
})

# ─── Step 6: 바닥 하중 타입 정의 후 할당 ────────────────────────
midas_api("POST", "/db/FBLD", {
    "Assign": {
        "1": {
            "NAME": "TypFloor",
            "DESC": "",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 3.5, "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 2.5, "OPT_SUB_BEAM_WEIGHT": False},
            ]
        }
    }
})
midas_api("POST", "/db/FBLA", {
    "Assign": {
        "1": {
            "FLOOR_LOAD_TYPE_NAME": "TypFloor",
            "FLOOR_DIST_TYPE": 2,           # Two Way
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "GROUP_NAME": "FloorGroup",
            "NODES": [11, 12, 13, 14],      # 바닥 영역 노드
        }
    }
})

# ─── Step 7: 지반 파라미터 + 정적 토압 ──────────────────────────
midas_api("POST", "/db/POSP", {
    "Assign": {
        "1": {
            "NAME": "SiteA",
            "OPT_USE_N": False,
            "GROUND_LEVEL": 0.0,
            "BEDROCK_LEVEL": -20.0,
            "FOOTING_LEVEL": -8.0,
            "ITEMS": [
                {"HEIGHT": 8.0, "ANGLE_OR_N": 30, "DENSITY": 18.0,
                 "VS": 200, "KH": 20000, "DISP": 0.001},
                {"HEIGHT": 12.0,"ANGLE_OR_N": 35, "DENSITY": 19.0,
                 "VS": 350, "KH": 60000, "DISP": 0.001},
            ]
        }
    }
})
midas_api("POST", "/db/EPST", {
    "Assign": {
        "1": {
            "LOADCASE": "EP",
            "DIR": "XY", "ANGLE": 0, "IN_PT": [0, 0, 0], "SF": 1.0,
            "EP_TYPE": "AT_REST",
            "SURCHARGE_LOAD": 10.0, "WATER_LEVEL": -3.0,
            "SOIL_PROP": "SiteA",
            "SEL_TYPE": "ELEMENT", "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [201, 202, 203],
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "SOIL_PRES": 0.0,  "ADD_PRES": 5.0},
                {"LEVEL": -8.0, "SOIL_PRES": 72.0, "ADD_PRES": 5.0},
            ]
        }
    }
})

# ─── Step 8: 지진하중 파라미터 + 정적 지진하중 ──────────────────
midas_api("POST", "/db/POSL", {
    "Assign": {
        "1": {
            "NAME": "KDS2019",
            "CODE": "KDS(41-17-00:2019)",
            "METHOD": "EQV_STATIC",
            "SZ": "1", "EPA": 0.22, "SC": "S2",
            "FA": 1.0, "FV": 1.4,
            "SDS": 0.2933, "SD1": 0.1467,
            "USER_GROUP": "1", "IF": 1.5, "RMF": 5.0
        }
    }
})
midas_api("POST", "/db/SSEIS", {
    "Assign": {
        "1": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "EX", "SCALE_FACTOR_X": 1.0, "SCALE_FACTOR_Y": 0.0,
            "ACCIDENT_ECCEN_X": 0, "ACCIDENT_ECCEN_Y": 2, "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0, "EPA": 0.22, "SITE_CLASS": 1,
                "SEIS_USE_GROUP": 1, "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,
                "PERIOD_APPR_X": 1.2, "PERIOD_APPR_Y": 1.0,
                "RESPONSE_MOD_FACTOR_X": 5.0, "RESPONSE_MOD_FACTOR_Y": 5.0
            }
        }
    }
})

# ─── Step 9: 정적 풍하중 (KDS 41-12:2022) ───────────────────────
midas_api("POST", "/db/SWIND", {
    "Assign": {
        "1": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "Wind X+Y", "SCALE_FACTOR_X": 1.0, "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 0,       # Simplified
                "WIND_SPEED": 30.0,
                "ROOF_HEIGHT": 45.0,
                "CE": 1.0
            }
        }
    }
})

print("정적 하중 데이터 입력 완료")
```
