# 107. DB – Moving Loads（移動載重）

> **非官方參考譯文**，原文為 [107_DB_Moving_Loads.md](../107_DB_Moving_Loads.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Civil NX（移動載重僅限 Civil NX） **Base URL：** `https://moa-engineers.midasit.com:443/civil` **認證：** 所有請求都必須帶 `MAPI-Key: <key>` 請求頭 **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

> ⚠️ **本節所有端點僅限 MIDAS Civil NX。**

---

## 目錄<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [/db/MVCD](#db-mvcd) | 移動載重規範 |
| 2 | [/db/LLAN](#db-llan) | 線車道 |
| 3 | [/db/LLANch](#db-llanch) | 線車道 – 中國 |
| 4 | [/db/LLANid](#db-llanid) | 線車道 – 印度 |
| 5 | [/db/LLANtr](#db-llantr) | 線車道 – 橫向 |
| 6 | [/db/LLANop](#db-llanop) | 線車道 – 移動載重優化 |
| 7 | [/db/SLAN](#db-slan) | 面車道 |
| 8 | [/db/SLANch](#db-slanch) | 面車道 – 中國 |
| 9 | [/db/SLANop](#db-slanop) | 面車道 – 移動載重優化 |
| 10 | [/db/MVHL](#db-mvhl) | 車輛（AASHTO / LRFD / Canada / BS / Eurocode / Korea 等） |
| 11 | [/db/MVHLtr](#db-mvhltr) | 車輛 – 橫向 |
| 12 | [/db/MVLD](#db-mvld) | 移動載重狀況 |
| 13 | [/db/MVLDch](#db-mvldch) | 移動載重狀況 – 中國 |
| 14 | [/db/MVLDid](#db-mvldid) | 移動載重狀況 – 印度 |
| 15 | [/db/MVLDbs](#db-mvldbs) | 移動載重狀況 – BS |
| 16 | [/db/MVLDeu](#db-mvldeu) | 移動載重狀況 – Eurocode |
| 17 | [/db/MVLDpl](#db-mvldpl) | 移動載重狀況 – 波蘭 |
| 18 | [/db/MVLDtr](#db-mvldtr) | 移動載重狀況 – 橫向 |
| 19 | [/db/CRGR](#db-crgr) | 同時反力組 |
| 20 | [/db/CJFG](#db-cjfg) | 同時節點力組 |
| 21 | [/db/MVHC](#db-mvhc) | 車輛類别 |
| 22 | [/db/SINF](#db-sinf) | 影響面板單元 |
| 23 | [/db/MLSP](#db-mlsp) | 車道支承 – 中間墩處負彎矩 |
| 24 | [/db/MLSR](#db-mlsr) | 車道支承 – 中間墩處反力 |
| 25 | [/db/DYLA](#db-dyla) | 動力載重增大係數 |
| 26 | [/db/IMPF](#db-impf) | 附加衝擊係數 |
| 27 | [/db/DYFG](#db-dyfg) | 鐵路動力係數 |
| 28 | [/db/DYNF](#db-dynf) | 按單元的鐵路動力係數 |
| 29 | [/db/MLTT](#db-mltt) | 車道支承 – 所有內力/彎矩 – 單元 |
| 30 | [/db/MLTT-ELNK](#db-mltt-elnk) | 車道支承 – 所有內力/彎矩 – 彈性連結 |
| 31 | [/db/MLTT-NLNK](#db-mltt-nlnk) | 車道支承 – 所有內力/彎矩 – 一般連接 |

---

## 通用 Python 輔助函數<a id="python-helpers"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "<YOUR_MAPI_KEY>",
}

def mv_get(endpoint: str) -> dict:
    res = requests.get(f"{BASE_URL}/db/{endpoint}", headers=HEADERS)
    res.raise_for_status()
    return res.json()

def mv_post(endpoint: str, assign: dict) -> dict:
    body = {"Assign": assign}
    res = requests.post(f"{BASE_URL}/db/{endpoint}", headers=HEADERS, json=body)
    res.raise_for_status()
    return res.json()

def mv_put(endpoint: str, assign: dict) -> dict:
    body = {"Assign": assign}
    res = requests.put(f"{BASE_URL}/db/{endpoint}", headers=HEADERS, json=body)
    res.raise_for_status()
    return res.json()

def mv_delete(endpoint: str, keys: list) -> dict:
    body = {"Assign": {k: {} for k in keys}}
    res = requests.delete(f"{BASE_URL}/db/{endpoint}", headers=HEADERS, json=body)
    res.raise_for_status()
    return res.json()
```

---

## 1. /db/MVCD – Moving Load Code（移動載重規範）<a id="db-mvcd"></a>

> 設置移動載重分析所采用的設計規範。

**Input URI:** `{base url}/db/MVCD`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "CODE": "KSCE-LSD15"
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Moving Load Code ¹⁾ | `"CODE"` | String | – | Required |

**¹⁾ Moving Load Code 取值表**

| 規範 | CODE 值 |
|-----------|---------|
| KSCE-LSD15（韓國） | `"KSCE-LSD15"` |
| Korea (KS-RB / KS2005) | `"KOREA"` |
| AASHTO Standard | `"AASHTO STANDARD"` |
| AASHTO LRFD | `"AASHTO LRFD"` |
| PENNDOT | `"AASHTO LRFD(PENDOT)"` |
| China | `"CHINA"` |
| India | `"INDIA"` |
| Taiwan | `"TAIWAN"` |
| Canada | `"CANADA"` |
| BS | `"BS"` |
| Eurocode | `"EUROCODE"` |
| Australia | `"AUSTRALIA"` |
| Poland | `"POLAND"` |
| Russia | `"RUSSIA"` |
| South Africa | `"SOUTH AFRICA"` |
| Transverse | `"TRANS"` |

### Python 範例

```python
# 이동하중 코드를 KSCE-LSD15로 설정
result = mv_post("MVCD", {
    "1": {"CODE": "KSCE-LSD15"}
})
print(result)
```

---

## 2. /db/LLAN – Traffic Line Lanes（線車道）<a id="db-llan"></a>

> 定義基于橋梁主梁單元（Beam Element）的車道移動路徑。

**Input URI:** `{base url}/db/LLAN`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "LL_NAME": "LL_01",
        "LOAD_DIST": "LANE",
        "GROUP_NAME": "",
        "SKEW_START": 0,
        "SKEW_END": 0,
        "MOVING": "FORWARD",
        "WHEEL_SPACE": 1.8,
        "WIDTH": 3,
        "OPT_AUTO_LANE": true,
        "ALLOW_WIDTH": 3
      },
      "LANE_ITEMS": [
        {"ELEM": 1, "ECC": -1.5},
        {"ELEM": 2, "ECC": -1.5},
        {"ELEM": 3, "ECC": -1.5}
      ]
    }
  }
}
```

### Parameters – COMMON（通用）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 線車道名稱 | `"LL_NAME"` | String | – | Required |
| 2 | 車道寬度 ¹⁾ | `"WIDTH"` | Number | – | Required |
| 3 | 輪距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 4 | 橫向車道優化 ²⁾ | `"OPT_AUTO_LANE"` | Boolean | false | Optional |
| 5 | 優化允許寬度 ²⁾ | `"ALLOW_WIDTH"` | Number | – | Optional |
| 6 | 載重分佈 · 車道單元: "LANE" · 橫梁: "CROSS" | `"LOAD_DIST"` | String | – | **Required** |
| 7 | 結構群組名稱 ³⁾ | `"GROUP_NAME"` | String | Blank- | Optional |
| 8 | 起始斜交角 ³⁾ | `"SKEW_START"` | Number | 0 | Optional |
| 9 | 終止斜交角 ³⁾ | `"SKEW_END"` | Number | 0 | Optional |
| 10 | 移動方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 雙向: "BOTH" | `"MOVING"` | String | – | **Required** |

> ¹⁾ 僅對 Eurocode、Australia、Poland、BS、Russia、South Africa 有效  
> ²⁾ Taiwan 不可用  
> ³⁾ 僅當 Load Distribution 為 Cross Beam 時使用

### Parameters – LANE_ITEMS（各規範的附加字段）

| 規範 | 附加 Key | 說明 |
|------|----------|------|
| KSCE-LSD15, Canada, BS, Russia, South Africa | `"ECC"` | 偏心（選填） |
| Korea, AASHTO Standard, Taiwan | `"ECC"`, `"FACT"`, `"SPAN_START"` | ECC·衝擊係數·跨徑起點 |
| AASHTO LRFD | `"ECC"`, `"SPAN_START"`, `"CENT_F"` | ECC·跨徑起點·離心力係數 |
| PENNDOT | `"ECC"`, `"SPAN_START"` | ECC·跨徑起點 |
| Eurocode | `"ECC"`, `"ECCEN_VERT_LOAD"` | ECC·考慮超高的豎向偏心 |
| Australia, Poland | `"ECC"`, `"SPAN_START"` | ECC·跨徑起點 |

### Python 範例

```python
# KSCE-LSD15 기준 차선 정의 (Lane Element 방식)
result = mv_post("LLAN", {
    "1": {
        "COMMON": {
            "LL_NAME": "LL_01",
            "LOAD_DIST": "LANE",
            "GROUP_NAME": "",
            "SKEW_START": 0,
            "SKEW_END": 0,
            "MOVING": "FORWARD",
            "WHEEL_SPACE": 1.8,
            "WIDTH": 3,
            "OPT_AUTO_LANE": True,
            "ALLOW_WIDTH": 3,
        },
        "LANE_ITEMS": [
            {"ELEM": 1, "ECC": -1.5},
            {"ELEM": 2, "ECC": -1.5},
            {"ELEM": 3, "ECC": -1.5},
        ],
    },
    "2": {
        "COMMON": {
            "LL_NAME": "LL_02",
            "LOAD_DIST": "CROSS",
            "GROUP_NAME": "CrossBeam",
            "SKEW_START": 10,
            "SKEW_END": 10,
            "MOVING": "BOTH",
            "WHEEL_SPACE": 1.8,
            "WIDTH": 3,
            "OPT_AUTO_LANE": True,
            "ALLOW_WIDTH": 3,
        },
        "LANE_ITEMS": [
            {"ELEM": 163, "ECC": -1.5},
            {"ELEM": 164, "ECC": -1.5},
            {"ELEM": 165, "ECC": -1.55},
        ],
    },
})
print(result)
```

<!-- om-fields:35955170613273 -->
**OM 原文補充字段 — Traffic Line Lanes ([35955170613273](https://support.midasuser.com/hc/en-us/articles/35955170613273))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 3. /db/LLANch – Traffic Line Lanes – China（線車道 – 中國）<a id="db-llanch"></a>

> China 規範的線車道移動路徑。另行指定中國城市橋梁、公路橋的衝擊係數。

**Input URI:** `{base url}/db/LLANch`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "LL_NAME": "LL_01",
        "LOAD_DIST": "LANE",
        "GROUP_NAME": "",
        "SKEW_START": 0,
        "SKEW_END": 0,
        "MOVING": "BOTH",
        "WHEEL_SPACE": 1.8,
        "WIDTH": 3,
        "OPT_AUTO_LANE": true,
        "ALLOW_WIDTH": 3
      },
      "LANE_ITEMS": [
        {"ELEM": 1, "ECC": -1.5, "SPAN": 12, "SPAN_START": true, "SCALE_FACTOR": 1.1}
      ]
    }
  }
}
```

### Parameters – COMMON（通用）

與 LLAN COMMON 結構相同（`"LL_NAME"`, `"LOAD_DIST"`, `"MOVING"` 等）

### Parameters – LANE_ITEMS

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 單元號 | `"ELEM"` | Integer | – | Required |
| 2 | 偏心 | `"ECC"` | Number | 0 | Optional |
| 3 | 跨徑長度 | `"SPAN"` | Number | 0 | Optional |
| 4 | 跨徑起點 | `"SPAN_START"` | Boolean | false | Optional |
| 5 | 比例係數 | `"SCALE_FACTOR"` | Number | 0 | Optional |

### Python 範例

```python
result = mv_post("LLANch", {
    "1": {
        "COMMON": {
            "LL_NAME": "LL_01",
            "LOAD_DIST": "LANE",
            "GROUP_NAME": "",
            "SKEW_START": 0,
            "SKEW_END": 0,
            "MOVING": "BOTH",
            "WHEEL_SPACE": 1.8,
            "WIDTH": 3,
            "OPT_AUTO_LANE": True,
            "ALLOW_WIDTH": 3,
        },
        "LANE_ITEMS": [
            {"ELEM": 1,   "ECC": -1.5, "SPAN": 12, "SPAN_START": True,  "SCALE_FACTOR": 1.1},
            {"ELEM": 2,   "ECC": -1.5, "SPAN": 12, "SPAN_START": False, "SCALE_FACTOR": 1.1},
            {"ELEM": 3,   "ECC": -1.5, "SPAN": 12, "SPAN_START": False, "SCALE_FACTOR": 1.1},
        ],
    }
})
print(result)
```

<!-- om-fields:35955208713241 -->
**OM 原文補充字段 — Traffic Line Lanes - China ([35955208713241](https://support.midasuser.com/hc/en-us/articles/35955208713241))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 4. /db/LLANid – Traffic Line Lanes – India（線車道 – 印度）<a id="db-llanid"></a>

> India (IRC) 規範的車道。以 IF/CDA 或跨徑長度方式指定衝擊係數。

**Input URI:** `{base url}/db/LLANid`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "LL_NAME": "LL_01",
        "LOAD_DIST": "LANE",
        "GROUP_NAME": "",
        "SKEW_START": 0,
        "SKEW_END": 0,
        "MOVING": "BOTH",
        "WHEEL_SPACE": 1.8,
        "WIDTH": 0,
        "OPT_AUTO_LANE": false,
        "ALLOW_WIDTH": 0
      },
      "LANE_ITEMS": [
        {"ELEM": 1, "ECC": -1.5, "SPAN": 12, "IMPACT_SPAN": 1, "IMPACT_FACTOR": 0}
      ]
    }
  }
}
```

### Parameters – LANE_ITEMS

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 單元號 | `"ELEM"` | Integer | – | Required |
| 2 | 偏心 | `"ECC"` | Number | 0 | Optional |
| 3 | 選項 · IF/CDA: 0 · 跨徑長度: 1 | `"IMPACT_SPAN"` | Integer | 0 | Optional |
| 4 | 比例係數 · 當 "IMPACT_SPAN": 0 時 | `"IMPACT_FACTOR"` | Number | 0 | Optional |
| 5 | 跨徑長度 · 當 "IMPACT_SPAN": 1 時 | `"SPAN"` | Number | 0 | Optional |

### Python 範例

```python
result = mv_post("LLANid", {
    "1": {
        "COMMON": {
            "LL_NAME": "LL_01",
            "LOAD_DIST": "LANE",
            "GROUP_NAME": "",
            "SKEW_START": 0,
            "SKEW_END": 0,
            "MOVING": "BOTH",
            "WHEEL_SPACE": 1.8,
            "WIDTH": 0,
            "OPT_AUTO_LANE": False,
            "ALLOW_WIDTH": 0,
        },
        "LANE_ITEMS": [
            {"ELEM": 1, "ECC": -1.5, "SPAN": 12, "IMPACT_SPAN": 1, "IMPACT_FACTOR": 0},
            {"ELEM": 2, "ECC": -1.5, "SPAN": 12, "IMPACT_SPAN": 1, "IMPACT_FACTOR": 0},
        ],
    }
})
print(result)
```

<!-- om-fields:35955251576089 -->
**OM 原文補充字段 — Traffic Line Lanes - India ([35955251576089](https://support.midasuser.com/hc/en-us/articles/35955251576089))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ELEMS`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 5. /db/LLANtr – Traffic Line Lanes – Transverse（線車道 – 橫向）<a id="db-llantr"></a>

> 用于 Transverse 移動載重規範的車道。僅定義各單元的載重係數。

**Input URI:** `{base url}/db/LLANtr`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LL_NAME": "LL_01",
      "LANE_ITEMS": [
        {"ELEM": 1, "FACTOR": 1.1},
        {"ELEM": 2, "FACTOR": 1.1},
        {"ELEM": 3, "FACTOR": 1.1}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 線車道名稱 | `"LL_NAME"` | String | – | Required |
| 2 | 車道項 · 以物件形式輸入資料 | `"LANE_ITEMS"` | Array[Object] | – | **Required** |
| (1) | 單元 ID | `"ELEM"` | Integer | – | Required |
| (2) | 係數 | `"FACTOR"` | Number | – | Required |

### Python 範例

```python
result = mv_post("LLANtr", {
    "1": {
        "LL_NAME": "LL_01",
        "LANE_ITEMS": [
            {"ELEM": 1, "FACTOR": 1.1},
            {"ELEM": 2, "FACTOR": 1.1},
            {"ELEM": 3, "FACTOR": 1.1},
        ],
    }
})
print(result)
```

<!-- om-fields:35955355080217 -->
**OM 原文補充字段 — Traffic Line Lanes - Transverse ([35955355080217](https://support.midasuser.com/hc/en-us/articles/35955355080217))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ELEMS`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 6. /db/LLANop – Traffic Line Lanes – Moving Load Optimization（線車道 – 移動載重優化）<a id="db-llanop"></a>

> 移動載重優化（Moving Load Optimization）專用的車道定義。  
> 在車道寬度範圍內自動搜索最優位置。

**Input URI:** `{base url}/db/LLANop`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LL_NAME": "LL_01",
      "LOAD_DIST": "LANE",
      "GROUP_NAME": "",
      "SKEW_START": 0,
      "SKEW_END": 0,
      "MOVING": "BOTH",
      "OPTIM_WIDTH": 5,
      "LANE_WIDTH": 3,
      "OFFSET_TYPE": 0,
      "DIVIDE_NUM": 2,
      "ANAL_LANE_OFFSET": 1,
      "WHEEL_SPACE": 1.8288,
      "MARGIN": 0.1,
      "LANE_ITEMS": [
        {"ELEM": 1, "ECC": -1.5, "FACT": 1.25, "SPAN_START": true},
        {"ELEM": 2, "ECC": -1.5, "FACT": 1.25, "SPAN_START": false}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 線車道名稱 | `"LL_NAME"` | String | – | Required |
| 2 | 載重分佈 · 車道單元: "LANE" · 橫梁: "CROSS" | `"LOAD_DIST"` | String | – | **Required** |
| 3 | 結構群組名稱 ²⁾ | `"GROUP_NAME"` | String | `""` | Optional |
| 4 | 起始斜交角 ²⁾ | `"SKEW_START"` | Number | 0 | Optional |
| 5 | 終止斜交角 ²⁾ | `"SKEW_END"` | Number | 0 | Optional |
| 6 | 移動方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 雙向: "BOTH" | `"MOVING"` | String | – | **Required** |
| 7 | 優化車道 | `"OPTIM_WIDTH"` | Number | – | **Required** |
| 8 | 車道寬度 | `"LANE_WIDTH"` | Number | – | Required |
| 9 | 偏移類型（生成分析車道） · 車道數: 0 · 距中心線偏移: 1 | `"OFFSET_TYPE"` | Integer | – | **Required** |
| 10 | 劃分數（車道數） · 當 "OFFSET_TYPE": 0 時 | `"DIVIDE_NUM"` | Integer | 1 | Optional |
| 11 | 分析車道偏移 · 當 "OFFSET_TYPE": 1 時 | `"ANAL_LANE_OFFSET"` | Number | 1 | Optional |
| 12 | 輪距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 13 | 邊距 | `"MARGIN"` | Number | 0 | Optional |
| 14 | 車道項 · 以物件形式輸入資料 | `"LANE_ITEMS"` | Array[Object] | – | **Required** |

### Python 範例

```python
result = mv_post("LLANop", {
    "1": {
        "LL_NAME": "LL_01",
        "LOAD_DIST": "LANE",
        "GROUP_NAME": "",
        "SKEW_START": 0,
        "SKEW_END": 0,
        "MOVING": "BOTH",
        "OPTIM_WIDTH": 5,
        "LANE_WIDTH": 3,
        "OFFSET_TYPE": 0,
        "DIVIDE_NUM": 2,
        "ANAL_LANE_OFFSET": 1,
        "WHEEL_SPACE": 1.8288,
        "MARGIN": 0.1,
        "LANE_ITEMS": [
            {"ELEM": 1, "ECC": -1.5, "SPAN_START": True, "CENT_F": 0.5},
            {"ELEM": 2, "ECC": -1.5, "SPAN_START": False, "CENT_F": 0.5},
        ],
    }
})
print(result)
```

<!-- om-fields:35955410961689 -->
**OM 原文補充字段 — Traffic Line Lanes - Moving Load Optimizaion ([35955410961689](https://support.midasuser.com/hc/en-us/articles/35955410961689))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | Use Straddling Lane Type ¹⁾ | `"OPT_STRADD"` | Boolean | false | Optional |
| (3) | [China] Span length | `"SPAN"` | Number | 0 | Optional |
| (5) | Scale Factor | `"SCALE_FACTOR"` | Number | 0 | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 7. /db/SLAN – Traffic Surface Lanes（面車道）<a id="db-slan"></a>

> 基于板單元（Plate Element）的面車道移動路徑。以節點為基准定義車道路徑。

**Input URI:** `{base url}/db/SLAN`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "LL_01",
      "WIDTH": 3,
      "WHEEL_SPACE": 1.8,
      "SKEW_START": 10,
      "SKEW_END": 15,
      "bOPTIMIZE": true,
      "ALLOW_WIDTH": 3,
      "MV_DIR": "BOTH",
      "LANE_ITEMS": [
        {"NODE": 1, "OFFSET": -1.5},
        {"NODE": 2, "OFFSET": -1.5},
        {"NODE": 3, "OFFSET": -1.5},
        {"NODE": 4, "OFFSET": -1.5}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 面車道名稱 | `"NAME"` | String | – | Required |
| 2 | 車道寬度 | `"WIDTH"` | Number | – | Required |
| 3 | 輪距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 4 | 起始斜交角 | `"SKEW_START"` | Number | 0 | Optional |
| 5 | 終止斜交角 | `"SKEW_END"` | Number | 0 | Optional |
| 6 | 橫向車道優化 ¹⁾ | `"bOPTIMIZE"` | Boolean | false | Optional |
| 7 | 優化允許寬度 ¹⁾ | `"ALLOW_WIDTH"` | Number | 0 | Optional |
| 8 | 移動方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 雙向: "BOTH" | `"MV_DIR"` | String | – | **Required** |
| 9 | 序號（唯一） | `"SEQ"` | Integer | 1 | Optional |
| 10 | 車道項 · 以物件形式輸入資料 | `"LANE_ITEMS"` | Array[Object] | – | **Required** |

> ¹⁾ India、Taiwan 不可用

### Parameters – LANE_ITEMS（各規範的附加字段）

| 規範 | 附加 Key | 說明 |
|------|----------|------|
| KSCE-LSD15, Canada, BS, Russia, South Africa | `"NODE"`, `"OFFSET"` | 節點·偏心 |
| Korea, AASHTO Standard, Taiwan | `"NODE"`, `"OFFSET"`, `"IMPACT_FACTOR"`, `"bSPAN_START"` | +衝擊係數·跨徑起點 |
| AASHTO LRFD | `"NODE"`, `"OFFSET"`, `"bSPAN_START"`, `"CENTRI_FORCE"` | +跨徑起點·離心力係數 |
| PENNDOT, Australia, Poland | `"NODE"`, `"OFFSET"`, `"bSPAN_START"` | +跨徑起點 |
| India | `"NODE"`, `"OFFSET"`, `"IMPACT_SPAN_TYPE"`, `"IMPACT_FACTOR_INDIA"`, `"SPAN_LENGTH"` | 按衝擊方式分支 |
| Eurocode | `"NODE"`, `"OFFSET"`, `"ECCEN_VERT_LOAD"` | +考慮超高的豎向偏心 |

### Python 範例

```python
# KSCE-LSD15 기준 면 차선 정의
result = mv_post("SLAN", {
    "1": {
        "NAME": "SL_01",
        "WIDTH": 3,
        "WHEEL_SPACE": 1.8,
        "SKEW_START": 0,
        "SKEW_END": 0,
        "bOPTIMIZE": True,
        "ALLOW_WIDTH": 3,
        "MV_DIR": "BOTH",
        "LANE_ITEMS": [
            {"NODE": 1, "OFFSET": -1.5},
            {"NODE": 2, "OFFSET": -1.5},
            {"NODE": 3, "OFFSET": -1.5},
            {"NODE": 4, "OFFSET": -1.5},
        ],
    }
})
print(result)
```

---

## 8. /db/SLANch – Traffic Surface Lanes – China（面車道 – 中國）<a id="db-slanch"></a>

> China 規範的面車道。為每個節點另行指定跨徑長度（`SPAN_LENGTH`）。

**Input URI:** `{base url}/db/SLANch`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "LL_01",
      "WIDTH": 3,
      "WHEEL_SPACE": 1.8,
      "SKEW_START": 10,
      "SKEW_END": 15,
      "bOPTIMIZE": true,
      "ALLOW_WIDTH": 3,
      "MV_DIR": "BOTH",
      "LANE_ITEMS": [
        {"NODE": 1, "OFFSET": -1.5, "SPAN_LENGTH": 12},
        {"NODE": 2, "OFFSET": -1.5, "SPAN_LENGTH": 12}
      ]
    }
  }
}
```

### Parameters – LANE_ITEMS

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 節點號 | `"NODE"` | Integer | – | Required |
| 2 | 至車道中心的偏移距離 | `"OFFSET"` | Number | 0 | Optional |
| 3 | 跨徑長度 | `"SPAN_LENGTH"` | Number | 0 | Optional |

### Python 範例

```python
result = mv_post("SLANch", {
    "1": {
        "NAME": "SL_01",
        "WIDTH": 3,
        "WHEEL_SPACE": 1.8,
        "SKEW_START": 0,
        "SKEW_END": 0,
        "bOPTIMIZE": True,
        "ALLOW_WIDTH": 3,
        "MV_DIR": "BOTH",
        "LANE_ITEMS": [
            {"NODE": 1, "OFFSET": -1.5, "SPAN_LENGTH": 12},
            {"NODE": 2, "OFFSET": -1.5, "SPAN_LENGTH": 12},
        ],
    }
})
print(result)
```

<!-- om-fields:35956917206425 -->
**OM 原文補充字段 — Traffic Surface Lanes - China ([35956917206425](https://support.midasuser.com/hc/en-us/articles/35956917206425))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | Sequence Number (Unique) | `"SEQ"` | Integer | 1 | Optional |

<!-- /om-fields -->


---

## 9. /db/SLANop – Traffic Surface Lanes – Moving Load Optimization（面車道 – 移動載重優化）<a id="db-slanop"></a>

> 移動載重優化專用的面車道。在車道寬度範圍內搜索最優位置。

**Input URI:** `{base url}/db/SLANop`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LANE_NAME": "LL_01",
      "SKEW_START": 10,
      "SKEW_END": 15,
      "MOVING": "BOTH",
      "OPTIMIZE_WIDTH": 4,
      "LANE_WIDTH": 3,
      "WHEEL_SPACE": 1.8288,
      "MARGIN": 0.1,
      "OFFSET_TYPE": 0,
      "DIVIDE_NUM": 2,
      "ITEMS": [
        {"NODE_KEY": 1, "OFFSET": -1.5, "FACTOR": 1.25, "SPAN_START": true},
        {"NODE_KEY": 2, "OFFSET": -1.5, "FACTOR": 1.25, "SPAN_START": false}
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 面車道名稱 | `"LANE_NAME"` | String | – | **Required** |
| 2 | 起始斜交角 | `"SKEW_START"` | Number | 0 | Optional |
| 3 | 終止斜交角 | `"SKEW_END"` | Number | 0 | Optional |
| 4 | 移動方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 雙向: "BOTH" | `"MOVING"` | String | – | **Required** |
| 5 | 優化車道 | `"OPTIMIZE_WIDTH"` | Number | – | **Required** |
| 6 | 車道寬度 | `"LANE_WIDTH"` | Number | – | Required |
| 7 | 輪距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 8 | 邊距 | `"MARGIN"` | Number | 0 | Optional |
| 9 | 偏移類型（生成分析車道） · 車道數: 0 · 距中心線偏移: 1 | `"OFFSET_TYPE"` | Integer | – | **Required** |
| 10 | 劃分數（車道數） · 當 "OFFSET_TYPE": 0 時 | `"DIVIDE_NUM"` | Integer | 1 | Optional |
| 11 | 分析車道偏移 · 當 "OFFSET_TYPE": 1 時 | `"ANALYSIS_LANE_OFFSET"` | Number | 1 | Optional |
| 12 | 車道項 · 以物件形式輸入資料 | `"ITEMS"` | Array[Object] | – | **Required** |
| (1) | 節點 Key | `"NODE_KEY"` | Integer | – | Required |
| (2) | 偏移 | `"OFFSET"` | Number | 0 | Optional |
| (3) | 衝擊係數 / 離心力 | `"FACTOR"` / `"CENT_F"` | Number | 0 | Optional |
| (4) | 跨徑起點 | `"SPAN_START"` | Boolean | false | Optional |

> ⚠️ 官方 Specifications 表將 `MARGIN` 的必填欄寫為 `Optional9`。視為筆誤，按 `Optional` 記錄。

### Python 範例

```python
result = mv_post("SLANop", {
    "1": {
        "LANE_NAME": "SL_OP_01",
        "SKEW_START": 0,
        "SKEW_END": 0,
        "MOVING": "BOTH",
        "OPTIMIZE_WIDTH": 4,
        "LANE_WIDTH": 3,
        "WHEEL_SPACE": 1.8288,
        "MARGIN": 0.1,
        "OFFSET_TYPE": 0,
        "DIVIDE_NUM": 2,
        "ITEMS": [
            {"NODE_KEY": 1, "OFFSET": -1.5, "FACTOR": 1.25, "SPAN_START": True},
            {"NODE_KEY": 2, "OFFSET": -1.5, "FACTOR": 1.25, "SPAN_START": False},
        ],
    }
})
print(result)
```

<!-- om-fields:35956982840473 -->
**OM 原文補充字段 — Traffic Surface Lanes - Moving Load Optimization ([35956982840473](https://support.midasuser.com/hc/en-us/articles/35956982840473))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | Use Straddling Lane Type ¹⁾ | `"OPT_STRADD"` | Boolean | false | Optional |
| 13 | [China] Lane Items · Insert the data as an object | `"CHINA_ITEMS"` | Array [Object] | - | **Required** |
| (3) | Span Length | `"SPAN_LENGTH"` | Number | 0 | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`LANE_ID`

<!-- /om-fields -->


---

## 10. /db/MVHL – Vehicles（車輛）<a id="db-mvhl"></a>

> 定義移動載重車輛。通過 `STANDARD_CODE` 字段區分設計規範，同時支持預定義車輛（`VEHICLE_TYPE_NAME`）和使用者自訂車輛（`USER_LOAD_TYPE`）。

**Input URI:** `{base url}/db/MVHL`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body – AASHTO Standard

```json
{
  "Assign": {
    "1": {
      "MVLD_CODE": 1,
      "VEHICLE_LOAD_NAME": "US(ASL)_H20-44",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H20-44",
      "STANDARD_CODE": "AASHTO-STD",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    }
  }
}
```

### Request Body – AASHTO LRFD

```json
{
  "Assign": {
    "1": {
      "MVLD_CODE": 2,
      "VEHICLE_LOAD_NAME": "US(ALL)_HL-93TRK",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "HL-93TRK",
      "STANDARD_CODE": "AASHTO-LRFD",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 25,
        "CENT_F": true
      }
    }
  }
}
```

### Request Body – Korea (KS-RB)

```json
{
  "Assign": {
    "1": {
      "MVLD_CODE": 6,
      "VEHICLE_LOAD_NAME": "KR(SRB)_DB-24",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "DB-24",
      "STANDARD_CODE": "KS-RB",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    }
  }
}
```

### Request Body – Taiwan (CNS)

- **Source**: [Vehicles - Taiwan ↗](https://support.midasuser.com/hc/en-us/articles/35958804436633)

Taiwan（`MVLD_CODE: 4`）使用 `VEH_DEFAULT`。標准車輛以 `STANDARD_CODE: "CNS"` 和車輛名稱定義，使用者自訂車輛以 `USER_LOAD_TYPE`、`VEH_DEFAULT`、`LOAD_ITEMS` 定義。

**Vehicle - Standard**

```json
{
  "Assign": {
    "1": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_HS20-44(MS18)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "HS20-44(MS18)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "2": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_HS15-44(MS13.5)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "HS15-44(MS13.5)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "3": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_H20-44(M18)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H20-44(M18)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "4": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_H15-44(M13.5)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H15-44(M13.5)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "5": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_H10-44(M9)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H10-44(M9)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "6": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_HS-20-44(MS18)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "HS-20-44(MS18)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "7": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_HS-15-44(MS13.5)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "HS-15-44(MS13.5)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "8": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_H-20-44(M18)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H-20-44(M18)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "9": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_H-15-44(M13.5)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H-15-44(M13.5)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "10": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_H-10-44(M9)",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "H-10-44(M9)",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    },
    "11": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "TW_C-AML",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "C-AML",
      "STANDARD_CODE": "CNS",
      "VEH_DEFAULT": {
        "DYN_LOAD_ALLOWANCE": 0,
        "CENT_F": false
      }
    }
  }
}
```

**Vehicle - User Defined**

```json
{
  "Assign": {
    "12": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "UD_Truck",
      "VEHICLE_LOAD_NUM": 2,
      "USER_LOAD_TYPE": "Truck/Lane",
      "VEH_DEFAULT": {
        "UNIFORM_LOAD": 12,
        "PL": 160,
        "PLM": 180,
        "PLV": 200
      },
      "LOAD_ITEMS": [
        {
          "POINT_LOAD": 120,
          "POINT_DIST": 3
        },
        {
          "POINT_LOAD": 140,
          "POINT_DIST": 0
        }
      ]
    },
    "13": {
      "MVLD_CODE": 4,
      "VEHICLE_LOAD_NAME": "UD_Train",
      "VEHICLE_LOAD_NUM": 2,
      "USER_LOAD_TYPE": "TrainLoad",
      "VEH_DEFAULT": {
        "W1": 20,
        "W2": 30,
        "D1": 3.5,
        "D2": 7
      },
      "LOAD_ITEMS": [
        {
          "POINT_LOAD": 120,
          "POINT_DIST": 3
        },
        {
          "POINT_LOAD": 140,
          "POINT_DIST": 5
        },
        {
          "POINT_LOAD": 160,
          "POINT_DIST": 0
        }
      ]
    }
  }
}
```

#### Specifications — Taiwan

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 功能名稱 · Taiwan: 4 | `"MVLD_CODE"` | Integer | - | **Required** |
| 2 | 車輛載重名稱 | `"VEHICLE_LOAD_NAME"` | String | - | **Required** |
| 3 | 車輛載重編號 · 標准: 1 · 使用者自訂: 2 | `"VEHICLE_LOAD_NUM"` | Integer | - | **Required** |
| 4 | 車輛類型名稱 ¹⁾ | `"VEHICLE_TYPE_NAME"` | String | - | **Required** |
| 5 | 標准規範 ¹⁾ | `"STANDARD_CODE"` | String | - | **Required** |
| 6 | 使用者自訂載重類型 · Truck/Lane: "Truck/Lane" · Train: "Train Load" ²⁾ | `"USER_LOAD_TYPE"` | String | - | **Required** |
|  | **使用者自訂車輛 - Truck/Lane** |  |  |  |  |
| 7 | 車輛 | `"VEH_DEFAULT"` | Object | - | **Required** |
| (1) | └ 均布載重 | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| (2) | └ 構件內力用軸重 | `"PL"` | Number | 0 | Optional |
| (3) | └ 彎矩用軸重 | `"PLM"` | Number | 0 | Optional |
| (4) | └ 剪力用軸重 | `"PLV"` | Number | 0 | Optional |
| (5) | └ 附加離心力 | `"CENT_F"` | Boolean | false | Optional |
| 8 | 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| (1) | └ 載重 | `"POINT_LOAD"` | Number | - | **Required** |
| (2) | └ 間距 | `"POINT_DIST"` | Number | - | **Required** |
|  | **使用者自訂車輛 - Train** |  |  |  |  |
| 7 | 車輛 | `"VEH_DEFAULT"` | Object | - | **Required** |
| (1) | └ 分佈載重 - dW1 | `"W1"` | Number | 0 | Optional |
| (2) | └ 間距 - dD1 | `"D1"` | Number | 0 | Optional |
| (3) | └ 分佈載重 - dW2 | `"W2"` | Number | 0 | Optional |
| (4) | └ 間距 - dD2 | `"D2"` | Number | 0 | Optional |
| 8 | 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| (1) | └ 載重 | `"POINT_LOAD"` | Number | - | **Required** |
| (2) | └ 間距 | `"POINT_DIST"` | Number | - | **Required** |

#### ¹⁾ Standard Code 與 Vehicle Type Name — Taiwan

| No. | Standard Code | Vehicle Type Name |
| --- | --- | --- |
| 1 | Taiwan · `"CNS"` | `"HS20-44(MS18)"` · `"HS15-44(MS13.5)"` · `"H20-44(M18)"` · `"H15-44(M13.5)"` · `"H10-44(M9)"` · `"HS-20-44(MS18)"` · `"HS-15-44(MS13.5)"` · `"H-20-44(M18)"` · `"H-15-44(M13.5)"` · `"H-10-44(M9)"` · `"C-AML"` |

> ²⁾ ⚠️ 官方 Specifications 表將 Train 的值寫為 `"Train Load"`（含空格），而官方 Request Examples 的「Vehicle - User Defined」使用 `"USER_LOAD_TYPE": "TrainLoad"`（無空格）（en-us、ko 正文一致，2026-12-03 確認）。表格保留原文寫法，請依據範例優先原則，在請求中參考使用 `"TrainLoad"`。

### Parameters – 通用

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Moving Load Code (Integer) | `"MVLD_CODE"` | Integer | – | Required |
| 2 | 車輛載重名稱 | `"VEHICLE_LOAD_NAME"` | String | – | **Required** |
| 3 | 車輛載重編號 | `"VEHICLE_LOAD_NUM"` | Integer | – | Required |
| 4 | 車輛類型名稱 | `"VEHICLE_TYPE_NAME"` | String | – | Required |
| 5 | 標准規範 ¹⁾ | `"STANDARD_CODE"` | String | – | Required |
| 6 | 使用者自訂載重類型 | `"USER_LOAD_TYPE"` | String | – | Optional |
| 7 | Default Parameters | `"VEH_DEFAULT"` | Object | – | Required |
| 8 | 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array[Object] | – | Optional |

> ¹⁾ STANDARD_CODE 主要取值：`"AASHTO-STD"`, `"AASHTO-LRFD"`, `"KS-RB"`, `"KS2005"`, `"KSCE-LSD15"`, `"BS"`, `"EUROCODE"`, `"CANADA"`, `"AUSTRALIA"`, `"CHINA"`, `"INDIA"`, `"CNS"`(Taiwan), `"POLAND"`, `"RUSSIA"`, `"SOUTH_AFRICA"`

### Parameters – VEH_DEFAULT（通用字段）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 均布載重 | `"UNIFORM_LOAD"` | Number | – | Optional |
| 2 | 動力載重增大係數 (%) | `"DYN_LOAD_ALLOWANCE"` | Number | – | Optional |
| 3 | 寬度 1 (W1) | `"W1"` | Number | – | Optional |
| 4 | 寬度 2 (W2) | `"W2"` | Number | – | Optional |
| 5 | 距離 1 (D1) | `"D1"` | Number | – | Optional |
| 6 | 距離 2 (D2) | `"D2"` | Number | – | Optional |
| 7 | [使用者自訂車輛 - Truck/Lane] 構件內力用軸重 | `"PL"` | Number | – | Optional |
| 8 | [使用者自訂車輛 - Truck/Lane] 彎矩用軸重 | `"PLM"` | Number | – | Optional |
| 9 | [使用者自訂車輛 - Truck/Lane] 剪力用軸重 | `"PLV"` | Number | – | Optional |
| 10 | 附加離心力 | `"CENT_F"` | Boolean | false | Optional |

### Parameters – LOAD_ITEMS（使用者自訂車輛）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 集中載重 | `"POINT_LOAD"` | Number | – | Required |
| 2 | 集中載重間距 | `"POINT_DIST"` | Number | – | Required |

### Parameters – VEH_KSCE_LSD15（僅限 `STANDARD_CODE: "KSCE-LSD15"`）

- **Source**: [Vehicles - KSCE-LSD15](https://support.midasuser.com/hc/en-us/articles/35958367637273-Vehicles-KSCE-LSD15)

> ℹ️ **2026-07-30 更新。** 當 `STANDARD_CODE` 為 `"KSCE-LSD15"` 時，使用此專用物件代替 `VEH_DEFAULT`（該物件僅記載于官方手冊的單獨文章「Vehicles - KSCE-LSD15」中，舊版本曾遺漏）。官方 Specifications 表中，必填/選填會因 5 種情形（標准車輛 Standard、使用者自訂 Truck/Lane（1st·2nd Model）、Train、Lane）而不同，因此下表以 JSON Schema 為准彙總了全部字段 — 實際是否必填取決于 `USER_LOAD_TYPE`/`LENGTH_LANE` 的組合，請參考範例。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [標准車輛] 載重類型 · 僅限 "KL-510LNE" / 設計載重的 75%: 0 / 設計載重的 25%: 1 ¹⁾ | `"LOAD_TYPE"` | Integer | `0` | Optional |
| 2 | 車道加載長度 | `"LOADED_LENGTH"` | Number | `60` | Optional |
| 3 | 不超過加載長度的分佈載重 | `"W1"` | Number | `12.7` | Optional |
| 4 | 超過加載長度的分佈載重 | `"W2"` | Number | `12.7` | Optional |
| 5 | [使用者自訂車輛 - Train] 間距 - dD1 | `"D1"` | Number | `0` | Optional |
| 6 | [使用者自訂車輛 - Train] 間距 - dD2 | `"D2"` | Number | `0` | Optional |
| 7 | 計算 W2 分佈載重的指數 | `"EXP"` | Number | `0.1` | Optional |
| 8 | 動力載重增大係數 (%) | `"DYN_LOAD_ALLOWANCE"` | Number | `0` | Optional |
| 9 | 車道載重長度 · `0`=第 1 模型 / `1`=第 2 模型 | `"LENGTH_LANE"` | Integer | — | Required |
| 10 | [標准車輛] 車道載重長度（使用者） · 當 "LENGTH_LANE": 0 時 | `"LENGTH_LANE_USER"` | Number | `0` | Optional |
| 11 | 將集中載重轉換為分佈載重 | `"CONVERT_DIST_LOAD"` | Boolean | `false` | Optional |
| 12 | [使用者自訂車輛 - Lane] 均布載重數量 · N: N-1 | `"UNIFORM_LOAD_NUM"` | Number | `0` | Optional |
| 13 | [使用者自訂車輛 - Lane] 距離 | `"UNIFORM_LOAD_DIST"` | Number | `0` | Optional |
| 14 | [使用者自訂車輛 - Lane] 均布載重 | `"UNIFORM_LOAD_W"` | Number | — | **Required** |
| 15 | [使用者自訂車輛 - Lane] 均布載重長度 | `"UNIFORM_LOAD_LOAD_LENGTH_L"` | Number | — | **Required** |
| 16 | 定義軸重 · 以物件形式輸入資料 | `"POINT_ITEMS"` | Array [Object] | — | Required |
| 16-1 | └ 載重(Load) | `POINT_ITEMS[].POINT_LOAD` | Number | — | Required |
| 16-2 | └ 間距(Spacing) | `POINT_ITEMS[].POINT_DIST` | Number | — | Required |
| 16-3 | └ 等效均布換算長度 — 當 `CONVERT_DIST_LOAD: true` 時 | `POINT_ITEMS[].POINT_DIST2` | Number | `0` | Optional |

> ¹⁾ 官方 Specifications 表稱 `LOAD_TYPE` 僅用于 `"KL-510LNE"`，但官方 Request Examples 的 `KL-510TRK`、`KL-510FTG` 標准車輛範例中同樣包含 `"LOAD_TYPE": 0`。該字段本身在所有標准車輛請求中均會攜帶（預設值 `0`），而值 `1`（設計載重的 25%）實際有意義的似乎只有 `KL-510LNE` — 依據 CLAUDE.md 原則，以範例為准。

**請求範例 — 標准車輛（Standard）**

```json
{
  "Assign": {
    "1": {
      "MVLD_CODE": 13,
      "VEHICLE_LOAD_NAME": "ST_KL-510TRK",
      "VEHICLE_LOAD_NUM": 1,
      "VEHICLE_TYPE_NAME": "KL-510TRK",
      "STANDARD_CODE": "KSCE-LSD15",
      "VEH_KSCE_LSD15": {
        "LOAD_TYPE": 0,
        "DYN_LOAD_ALLOWANCE": 25,
        "LENGTH_LANE": 0,
        "LENGTH_LANE_USER": 0,
        "CONVERT_DIST_LOAD": false,
        "POINT_ITEMS": [
          { "POINT_LOAD": 48, "POINT_DIST": 3.6 },
          { "POINT_LOAD": 135, "POINT_DIST": 1.2 },
          { "POINT_LOAD": 135, "POINT_DIST": 7.2 },
          { "POINT_LOAD": 192, "POINT_DIST": 0 }
        ]
      }
    }
  }
}
```

**請求範例 — 使用者自訂（User Defined）Truck/Lane**

```json
{
  "Assign": {
    "8": {
      "MVLD_CODE": 13,
      "VEHICLE_LOAD_NAME": "UD_Truck/Lane1",
      "VEHICLE_LOAD_NUM": 2,
      "USER_LOAD_TYPE": "Truck/Lane",
      "VEH_KSCE_LSD15": {
        "LOADED_LENGTH": 60,
        "W1": 12.7,
        "W2": 12.7,
        "EXP": 0.1,
        "DYN_LOAD_ALLOWANCE": 25,
        "LENGTH_LANE": 0,
        "LENGTH_LANE_USER": 1.5,
        "CONVERT_DIST_LOAD": true,
        "POINT_ITEMS": [
          { "POINT_LOAD": 100, "POINT_DIST": 0.2, "POINT_DIST2": 0.45 }
        ]
      }
    }
  }
}
```

### Parameters – 各國專用 VEH_XX 物件<a id="parameters-veh-xx"></a>

> ⚠️ **2026-08-25 確認。** 舊文檔曾寫成 `VEH_DEFAULT` 通用于所有 `STANDARD_CODE`，但實際上只有 AASHTO Standard/LRFD、PENNDOT、Korea(KS-RB)、Taiwan 這 5 個規範使用 `VEH_DEFAULT`，其餘國家各自使用專用物件（`VEH_CA`/`VEH_BS`/`VEH_EUROCODE`/`VEH_AU`/ `VEH_PL`/`VEH_RU`/`VEH_ZA`/`VEH_CN`/`VEH_IN`）（與 KSCE-LSD15 的 `VEH_KSCE_LSD15` 模式相同）。下面補充各國 Schema。Canada/Australia/South Africa/China/Poland 記載全部子模式；BS/Eurocode/Russia/India 的原文本身非常龐大（多個標准、10 個以上子模式混雜），因此只記載代表模式（與 SECT/TDMT 相同的「代表範例」原則）— 全部子模式請參考各文檔的原文鏈接。

**VEH_CA (Canada, `STANDARD_CODE: "CANADA"`)** — [原文](https://support.midasuser.com/hc/en-us/articles/35957455014041)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 標准車輛通用 | | | | | |
| 1 | 動力載重增大係數選項 · Auto:`0` · User:`1` | `"DYNA_FACTOR"`（`DYNA` 下級） | Integer | `0` | Optional |
| 2 | 動力載重係數 · 僅使用 CL-W Truck 的單個軸 | `"DYNA_FACT_1_AXLE"`（`DYNA` 下級） | Number | 0 | Optional |
| 3 | 動力載重係數 · 使用任意兩個軸，或軸 1, 2 和 3 | `"DYNA_FACT_2_AXLE"`（`DYNA` 下級） | Number | 0 | Optional |
| 4 | 動力載重係數 · 使用除軸 1,2 和 3 以外的三個軸，或超過三個的軸 | `"DYNA_FACT_3_AXLE"`（`DYNA` 下級） | Number | 0 | Optional |
| 使用者自訂車輛 - Truck/Lane 追加項 | | | | | |
| 5 | 均布載重 | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| 6 | [使用者自訂車輛 - Truck/Lane] 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| 使用者自訂車輛 - Permit Truck 追加項 | | | | | |
| 7 | 許可載重 | `"PERMIT_LOAD"` | Object | - | Required |
| (1) | └ 衝擊係數 | `PERMIT_LOAD.IMPACT_FACTOR` | Number | 0 | Optional |
| (2) | └ Axle Types 陣列 · `AXLE_TYPE`/`EVENLY_DIST_LOAD`/`SYMMETRIC_VEHICLE`/`POINT_ITEMS`(`POINT_LOAD`/`POINT_DIST`) | `PERMIT_LOAD.AXLE_TYPES` | Array [Object] | - | Required |
| (3) | └ Permit Load 陣列 · `AXLE_TYPE`/`SPACING`/`EQUAL_J_NVSIDX` | `PERMIT_LOAD.PERMIT_LOADS` | Array [Object] | - | Required |

```python
# Canada 표준 차량 (CL-625 Truck, Auto Dynamic Load)
result = mv_post("MVHL", {
    "1": {
        "MVLD_CODE": 8,
        "VEHICLE_LOAD_NAME": "CA(Auto)_CL-625Truck",
        "VEHICLE_LOAD_NUM": 1,
        "VEHICLE_TYPE_NAME": "CL-625Truck",
        "STANDARD_CODE": "CANADA",
        "VEH_CA": {"DYN_LOAD_ALLOWANCE": 0, "DYNA": {"DYNA_FACTOR": 0}},
    }
})
```

**VEH_AU (Australia, `STANDARD_CODE: "AUSTRALIA"`)** — [原文](https://support.midasuser.com/hc/en-us/articles/35957830747033)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| AS 5100.2 - Road Traffic | | | | | |
| 1 | 動力載重增大係數 | `"DYN_LOAD_ALLOWANCE"` | Number | 0 | Optional |
| 2 | [標准車輛 - AS 5100.2 - 道路交通] 疲勞選項 · 僅限 "M1600 without UDL" | `"FATIGUE"` | Boolean | `false` | Optional |
| AS 5100.2 - Rail Traffic Load | | | | | |
| 3 | 動力載重增大係數 — 彎矩 | `"DYN_LOAD_ALLOWANCE"` | Number | 0 | Optional |
| 4 | 動力載重增大係數 — 其他所有效應 | `"DYN_LOAD_ALLOWANCE2"` | Number | 0 | Optional |
| 5 | 距離增量 | `"INCRE_LENGTH"` | Number | - | Required |
| AS 5100.2 - Heavy Load Platform & Rating Vehicles | | | | | |
| 6 | [標准車輛 - AS 5100.2 - 重載平台與評估車輛] 均布載重 · 加載長度超過 150m · 僅限 "L44 Lane Load" | `"W2"` | Number | 0 | Optional |
| User Defined - Truck/Lane | | | | | |
| 7 | 可變間距 (D6~D7) 選項 | `"VAR_SPACING"` | Boolean | `false` | Optional |
| 8 | 疲勞選項 | `"FATIGUE"` | Boolean | `false` | Optional |
| 9 | [使用者自訂車輛 - Truck/Lane] 均布載重 · 當 "FATIGUE": true 時 | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| 10 | 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined - Train | | | | | |
| 11 | 均布載重 | `"W1"` | Number | 0 | Optional |
| 12 | 加載長度 | `"D1"` | Number | 0 | Optional |
| User Defined - Rail Traffic Load | | | | | |
| 13 | 組編號 | `"GROUP_NUM"` | Integer | - | Required |
| User Defined - Permit Truck | | | | | |
| 14 | [使用者自訂車輛 - Permit Truck] 許可載重 | `"PERMIT_LOAD"` | Object | - | Required |

```python
# Australia AS 5100.2 Road Traffic (M1600)
result = mv_post("MVHL", {
    "1": {
        "MVLD_CODE": 14,
        "VEHICLE_LOAD_NAME": "AU(Road)_M1600",
        "VEHICLE_LOAD_NUM": 1,
        "VEHICLE_TYPE_NAME": "M1600",
        "STANDARD_CODE": "ROAD TRAFFIC",
        "VEH_AU": {"DYN_LOAD_ALLOWANCE": 0.3},
    }
})
```

**VEH_ZA (South Africa, `STANDARD_CODE: "NA"`/`"NB"`/`"NC"`)** — [原文](https://support.midasuser.com/hc/en-us/articles/35958066812057)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| NA Type | | | | | |
| 1 | 加載長度增量選項的單位長度 | `"INCRE_LENGTH"` | Boolean | `false` | Optional |
| 2 | 增量長度 | `"INCRE_LENGTH_VALUE"` | Number | 0 | Optional |
| NB Type | | | | | |
| 3 | [標准車輛 - NB 類型] 單元數量 · 36 或 24 | `"UNIT_NUM"` | Number | - | **Required** |
| NC Type | | | | | |
| 4 | 考慮產生相反作用的載重面積 | `"OPPOSITE"` | Boolean | `false` | Optional |
| 使用者自訂 - NA 類型追加項 | | | | | |
| 5 | [使用者自訂車輛 - NA 類型] 均布載重 · 不超過加載長度 | `"W1"` | Number | - | Required |
| 6 | [使用者自訂車輛 - NA 類型] 均布載重 · 超過加載長度 | `"W2"` | Number | - | Required |
| 7 | [使用者自訂車輛 - NA 類型] 均布載重 · 超過加載長度 | `"W3"` | Number | - | Required |
| 8 | 加載長度 | `"LOADED_LENGTH"` | Number | - | Required |
| 9 | 軸重(Pa) | `"PA"` | Number | 0 | Optional |
| 使用者自訂 - NB 類型追加項 | | | | | |
| 10 | 軸重(Pb) | `"PB"` | Number | - | Required |
| 11 | 軸重間距（端部） | `"D1"` | Number | 0 | Optional |
| 12 | 軸重間距（中部） | `"D2"` | Number | 0 | Optional |
| 13 | 計算 D3~D6 的係數 | `"DELTA"` | Number | 0 | Optional |
| 使用者自訂 - NC 類型追加項 | | | | | |
| 14 | 均布載重 | `"PRESSURE_LOAD"` | Number | - | Required |
| 15 | [使用者自訂車輛 - NC 類型] 載重數量 · [a, b, c] | `"NUM_LOAD_ARRAY"` | Array [Integer, 3] | - | **Required** |
| 16 | [使用者自訂車輛 - NC 類型] 不同的離散長度 | `"POINT_DIST_ARRAY"` | Array [Object, 3] | - | **Required** |
| 使用者自訂 - Permit Truck 追加項 | | | | | |
| 17 | [使用者自訂車輛 - Permit Truck] 許可載重 | `"PERMIT_LOAD"` | Object | - | Required |

```python
# South Africa NA Type 표준 차량
result = mv_post("MVHL", {
    "1": {
        "MVLD_CODE": 16,
        "VEHICLE_LOAD_NAME": "ZA(TMH7)_NA",
        "VEHICLE_LOAD_NUM": 1,
        "VEHICLE_TYPE_NAME": "TMH7",
        "STANDARD_CODE": "NA",
        "VEH_ZA": {"INCRE_LENGTH": False},
    }
})
```

**VEH_CN (China, `STANDARD_CODE` 參見原文 ¹⁾表中的 JTG/JTJ/CJJ/TB 等)** — [原文](https://support.midasuser.com/hc/en-us/articles/35958523379353)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 標准車輛通用 | | | | | |
| 1 | 衝擊係數 (z) | `"IMPACT_COEF"` | Number | 0 | Optional |
| 2 | [標准車輛] 寬度 ³⁾ | `"CROWD_WIDTH"` | Number | 0 | Optional |
| 3 | 車輛中心間距 | `"DD"` | Number | 0 | Optional |
| 使用者自訂 - Truck/Lane 通用 | | | | | |
| 4 | Truck/Lane 類型 · Crawler:`1` · Lane1:`0` · GC:`2` · Lane2:`5` | `"TRUCK_TYPE"` | Integer | - | Required |
| 5 | [使用者自訂車輛 - Truck/Lane: Lane Load 1] 軸重 (P) | `"P_"` | Number | 0 | Optional |
| 6 | [使用者自訂車輛 - Truck/Lane: Lane Load 1] 分佈載重 1 (Qm) | `"QM"` | Number | 0 | Optional |
| 7 | 分佈載重 2(Qq)/均布載重(qk)，Lane1·2 | `"QQ"` | Number | 0 | Optional |
| 8 | [使用者自訂車輛 - Truck/Lane: Lane Load 2] 軸重 (Pk) | `"PA"` | Number | 0 | Optional |
| 9 | [使用者自訂車輛 - Truck/Lane: Lane Load 2] 加載長度 (L <=) | `"D1"` | Number | 0 | Optional |
| 10 | [使用者自訂車輛 - Truck/Lane: Lane Load 2] 軸重 (Pk) | `"PB"` | Number | 0 | Optional |
| 11 | [使用者自訂車輛 - Truck/Lane: Lane Load 2] 加載長度 (L >=) | `"D2"` | Number | 0 | Optional |
| 12 | [使用者自訂車輛 - Truck/Lane: Crawler Type Load] 均布載重 (dW1) | `"W_TRAILER"` | Number | 0 | Optional |
| 13 | [使用者自訂車輛 - Truck/Lane: Crawler Type Load] 加載長度 (dD1) | `"D_TRAILER"` | Number | 0 | Optional |
| 14 | 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined - Train/Exceptional | | | | | |
| 15 | Train/Exceptional 類型 · Type1:`1` · Type2:`2` · Type3:`3` · Subway:`4` | `"TRAIN_TYPE"` | Integer | - | Required |
| 16 | [使用者自訂車輛 - Train/Exceptional: Type 1 & Type 3] 分佈載重 - dW1 | `"W1"` | Number | 0 | Optional |
| 16 | 分佈載重 - dW2 | `"W2"` | Number | 0 | Optional |
| 17 | [使用者自訂車輛 - Train/Exceptional: Type 1 & Type 3] 間距 - dD1 | `"D1"` | Number | 0 | Optional |
| 17 | 間距 - dD2 | `"D2"` | Number | 0 | Optional |
| 18 | [使用者自訂車輛 - Train/Exceptional: Type 2] 主車與重型車前端之間的距離 | `"FD"` | Number | 0 | Optional |
| 18 | 主車與重型車後端之間的距離 | `"BD"` | Number | 0 | Optional |
| 19 | [使用者自訂車輛 - Train/Exceptional: Subway] 衝擊係數折減係數 (IFR) | `"IMPACT_COEF"` | Number | 0 | Optional |
| 20 | [使用者自訂車輛 - Train/Exceptional: Subway] 軸重 · [P1, P2, P3, P4] | `"P_SUBWAY"` | Array [Number,4] | 0 | Optional |
| 20 | 距離 · [D1, D2, D3] | `"D_SUBWAY"` | Array [Number,3] | 0 | Optional |
| 21 | [使用者自訂車輛 - Train/Exceptional: Subway] 車廂間距 (dD) | `"CARRIAGE_DIST"` | Number | 0 | Optional |
| 21 | 車廂數 (n) · 1 至 15 | `"NUM_CARRIAGE"` | Integer | - | **Required** |
| 22 | [使用者自訂車輛 - Train/Exceptional: Subway] 負影響線用軸重 (Po) | `"P_OPPOSITE"` | Number | 0 | Optional |
| 23 | [使用者自訂車輛 - Train/Exceptional: Type 2] 重型車軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS2"` | Array [Object] | - | Optional |
| User Defined - Crowd | | | | | |
| 24 | [使用者自訂車輛 - Crowd: Type 1] 人群載重類型 · Type 1: 1 | `"VEHICLE_LOAD_USER_NUM"` | Integer | - | **Required** |
| 25 | [使用者自訂車輛 - Crowd: Type 1] 均布載重 | `"W_CROWD"` | Number | 0 | Optional |
| 26 | 分佈載重 dW/加載長度(Type2) | `"W_PRES_1"`/`"D1"`, `"W_PRES_2"`/`"D2"` | Number | 0 | Optional |
| 27 | 寬度(Type2) | `"DB"` | Number | 0 | Optional |

```python
# China Lane Load 1 (Truck/Lane 사용자정의)
result = mv_post("MVHL", {
    "1": {
        "MVLD_CODE": 3,
        "VEHICLE_LOAD_NAME": "CN_UD_Lane1",
        "VEHICLE_LOAD_NUM": 2,
        "USER_LOAD_TYPE": "Truck/Lane",
        "VEH_CN": {"TRUCK_TYPE": 0, "P_": 130, "QM": 10.5, "QQ": 7},
    }
})
```

**VEH_PL (Poland, `STANDARD_CODE` 參見原文 ¹⁾表)** — [原文](https://support.midasuser.com/hc/en-us/articles/35957893970457)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| PN-85/S-10030 公路橋與使用者 Truck/Lane 通用 | | | | | |
| 1 | 選擇車輛 / 載重類型 · Vehicle S:`0` · K:`1` · 2S:`2` · Walkway:`3` | `"SEL_VEHICLE"`（標准）/`"SUB_TYPE"`（User） | String/Integer | - | Required |
| 2 | 均布壓力載重 · 用于 Vehicle K 和 Vehicle S | `"PRESSURE_LOAD"` | Number | -（標准，只讀）/0（User） | - |
| 3 | 水平距離 · 僅限 Vehicle 2S | `"DSPACE"` | Number | -（標准，只讀）/0（User） | - |
| 4 | 動力放大係數選項 | `"DYNAMIC_AMP_FACTOR"` | Boolean | `false` | Optional |
| 5 | 係數類型 · Auto:`false` · User Input:`true` | `"USER_INPUT"` | Boolean | `false` | Optional |
| 6 | 係數值 | `"AMP"` | Number | 0 | Optional |
| 7 | 軸重 · 以物件形式輸入資料 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| Military Load Class 通用 | | | | | |
| 8 | 選擇車輛 | `"SEL_VEHICLE"` | String | - | **Required** |
| 8 | 載重類型 · 履帶式車輛: 0 · 輪式車輛: 1 | `"SUB_TYPE"` | Integer | - | **Required** |
| 9 | 車頭至車尾距離 | `"NOSE_TAIL_DIST"` | Number | 0 | Optional |
| 10 | 車輛數量 | `"NUM_VEHICLE"` | Integer/Number | 0 | Optional |
| 11 | [使用者自訂車輛 - Military Load (Tracked Vehicle)] 總載重 (P) | `"TOTAL_LOAD"` | Number | 0 | Optional |
| 11 | 履帶長度 (D) | `"TRACKED_LENGTH"` | Number | 0 | Optional |
| 12 | 輪距 | `"WHEEL_SPACING"` | Number | 0 | Optional |
| User Defined - Permit Truck | | | | | |
| 13 | [使用者自訂車輛 - Permit Truck] 許可載重 | `"PERMIT_LOAD"` | Object | - | Required |

```python
# Poland 표준 Vehicle K (PN-85/S-10030 Road Bridge)
result = mv_post("MVHL", {
    "1": {
        "MVLD_CODE": 15,
        "VEHICLE_LOAD_NAME": "PL_VehicleK",
        "VEHICLE_LOAD_NUM": 1,
        "VEHICLE_TYPE_NAME": "Vehicle K",
        "STANDARD_CODE": "PN-85/S-10030 - RoadBridge",
        "VEH_PL": {"SEL_VEHICLE": "Vehicle K", "DYNAMIC_AMP_FACTOR": False},
    }
})
```

**BS·Eurocode·Russia·India — 僅記載代表模式。** 以下 4 個規範的原文本身包含多個標准（例如 BS 混雜 BD37/01·BD21/01·BS5400·CS454·CS458，Russia 包含 AK/SK/N14/N11/Subway Trains/Tramcars/NK-80/ NG-60/Walkway 等 10 個以上子模式），因此只以字段表保留最具代表性的模式，其餘請參考原文鏈接。

| 國家 | VEH_XX | 代表模式 | 代表模式主要字段 | 原文 |
| --- | --- | --- | --- | --- |
| BS | `VEH_BS` | HA(BD37/01·BD21/01) | `"LANE_FACTOR"`(0=BD37/01, 1=BD21/01, 2=User), `"ADD_DATA_BD2101"`(Boolean), `"ADD_DATA_AL"`(Number,Required), `"ADD_DATA_CATEGORY"`/`"ADD_DATA_LOAD_LEVEL"`(Integer), `"LANE_FACTOR_ARRAY"`(Array[Number,4], 僅限 User) — HB 僅追加 `"UNIT_NUM"`(Number,Required) | [Vehicles - BS](https://support.midasuser.com/hc/en-us/articles/35957522468889) |
| Eurocode | `VEH_EUROCODE` | EN 1991-2:2003 Load Model 1 | `"SUB_TYPE"`(Integer,Required, Standard Code), `"TANDEM_ADJUST_VALUES"`(Array[Number,3]), `"UDL_ADJUST_VALUES"`(Array[Number,4]), `"AMP_VALUES"`(Array[Number,2], [Tandem,UDL] ψ 係數) | [Vehicles - Eurocode](https://support.midasuser.com/hc/en-us/articles/35957725805977) |
| Russia | `VEH_RU` | Road/Railway Bridge (AK) | `"SUB_TYPE"`(Integer,Required), `"RUSSIA_K"`(Integer,Required), `"FATIGUE"`(Boolean), `"SAME_LOADED_L"`(Boolean), `"DYNA_FACTOR"`(0=Auto/1=User), `"DYNA_FACTOR_VALUE"`/`"DYNA_FACTOR_UDL_VALUE"`(User 時 Required), `"LOAD_FACTOR"`(0=Auto/1=User), `"LOAD_FACTOR_VALUE"`/`"LOAD_FACTOR_UDL_VALUE"`(User 時 Required), `"LANE_FACTORS_1"`/`"LANE_FACTORS_1_UDL"`(Array[Number,3]) | [Vehicles - Russia](https://support.midasuser.com/hc/en-us/articles/35958016039577) |
| India | `VEH_IN` | IRC:6 Standard Load | 大多數標准車輛（Class A/B/AA/70R/40R 等）無需 `VEH_IN`，僅以 `STANDARD_CODE` 定義。只有 Footway 類型需要追加 `"FOOTWAY"`(Number,Required)·`"FOOTWAY_WIDTH"`(Number,Required) | [Vehicles - India](https://support.midasuser.com/hc/en-us/articles/35958578983065) |

```python
# BS BD37/01 HA 표준 차량
mv_post("MVHL", {"1": {
    "MVLD_CODE": 10, "VEHICLE_LOAD_NAME": "BS_(BD37)_HA", "VEHICLE_LOAD_NUM": 1,
    "VEHICLE_TYPE_NAME": "HA", "STANDARD_CODE": "BSBD37/01",
    "VEH_BS": {"LANE_FACTOR": 0},
}})

# Eurocode EN1991-2 Load Model 1
mv_post("MVHL", {"1": {
    "MVLD_CODE": 11, "VEHICLE_LOAD_NAME": "EU_(R)_LoadModel1", "VEHICLE_LOAD_NUM": 1,
    "VEHICLE_TYPE_NAME": "LoadModel1",
    "VEH_EUROCODE": {"SUB_TYPE": 19, "AMP_VALUES": [0.75, 0.4],
                      "TANDEM_ADJUST_VALUES": [1, 1, 1], "UDL_ADJUST_VALUES": [1, 1, 1, 1]},
}})

# Russia AK (Auto Dynamic/Load Factor)
mv_post("MVHL", {"1": {
    "MVLD_CODE": 12, "VEHICLE_LOAD_NAME": "RU_(RB)_AK_Auto", "VEHICLE_LOAD_NUM": 1,
    "VEHICLE_TYPE_NAME": "AK",
    "VEH_RU": {"SUB_TYPE": 1, "RUSSIA_K": 14, "DYNA_FACTOR": 0, "FATIGUE": True,
               "LOAD_FACTOR": 0, "LANE_FACTORS_1": [1, 0.6, 0.3],
               "LANE_FACTORS_1_UDL": [1, 0.6, 0.3], "SAME_LOADED_L": True},
    "LOAD_ITEMS": [{"POINT_LOAD": 10, "POINT_DIST": 1.5}, {"POINT_LOAD": 10, "POINT_DIST": 0}],
}})

# India IRC:6 Class A (VEH_IN 불필요) / Footway (VEH_IN 필요)
mv_post("MVHL", {
    "1": {"MVLD_CODE": 7, "VEHICLE_LOAD_NAME": "IN(IRC6)_ClassA", "VEHICLE_LOAD_NUM": 1,
          "VEHICLE_TYPE_NAME": "ClassA", "STANDARD_CODE": "IRC:6-2000"},
    "6": {"MVLD_CODE": 7, "VEHICLE_LOAD_NAME": "IN(IRC6)_Footway", "VEHICLE_LOAD_NUM": 1,
          "VEHICLE_TYPE_NAME": "Footway", "STANDARD_CODE": "IRC:6-2000",
          "VEH_IN": {"FOOTWAY": 4.903325, "FOOTWAY_WIDTH": 3}},
})
```

### Python 範例

```python
# KSCE-LSD15 기준 사전 정의 차량 — MVLD_CODE는 KSCE-LSD15 전용 코드(13)를 사용
result = mv_post("MVHL", {
    "1": {
        "MVLD_CODE": 13,   # KSCE-LSD15 코드
        "VEHICLE_LOAD_NAME": "KL-510FTG",
        "VEHICLE_LOAD_NUM": 1,
        "VEHICLE_TYPE_NAME": "ST_KL-510FTG",
        "STANDARD_CODE": "KSCE-LSD15",
        "VEH_KSCE_LSD15": {
            "LOAD_TYPE": 0,
            "DYN_LOAD_ALLOWANCE": 15,
            "LENGTH_LANE": 0,
            "LENGTH_LANE_USER": 0,
            "CONVERT_DIST_LOAD": False,
            "POINT_ITEMS": [
                {"POINT_LOAD": 38.4, "POINT_DIST": 3.6},
                {"POINT_LOAD": 108, "POINT_DIST": 1.2},
                {"POINT_LOAD": 108, "POINT_DIST": 7.2},
                {"POINT_LOAD": 153.6, "POINT_DIST": 0},
            ],
        },
    }
})
print(result)
```

<!-- om-fields:35957125531545 -->
**OM 原文補充字段 — Vehicles - AASHTO Standard ([35957125531545](https://support.midasuser.com/hc/en-us/articles/35957125531545))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`S1600`

<!-- /om-fields -->

<!-- om-fields:35957229130521 -->
**OM 原文補充字段 — Vehicles - AASHTO LRFD ([35957229130521](https://support.midasuser.com/hc/en-us/articles/35957229130521))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | [For User Defined Vehicle - Legal/Permit Load] Load Type · Legal Type: 0 · Permit Type: 1 | `"LEGAL_PERMIT_TYPE"` | Integer | - | **Required** |
| (3) | Distance · Only for Legal Type | `"COMBINED_TRUCK_SPACE"` | Number | 0 | Optional |
| (4) | Uniform Distribution Load | `"COMBINED_UNIFORM_LOAD"` | Number | 0 | Optional |
| (5) | Reduction Factor (%) · Only for Legal Type | `"LEGAL_R"` | Number | 0 | Optional |

<!-- /om-fields -->

<!-- om-fields:35957369367321 -->
**OM 原文補充字段 — Vehicles - PENNDOT ([35957369367321](https://support.midasuser.com/hc/en-us/articles/35957369367321))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`S1600`

<!-- /om-fields -->

<!-- om-fields:35957522468889 -->
**OM 原文補充字段 — Vehicles - BS ([35957522468889](https://support.midasuser.com/hc/en-us/articles/35957522468889))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (2) | [For Standard Vehicle - CS 454 Assessment: ALL MODEL 1] Loading Case · Single: 0 · Convoy: 1 | `"LM1_CASE"` | Integer | 0 | Optional |
| (3) | Road Surface · Good: 0 · Poor: 1 | `"LM1_SURFACE"` | Integer | 0 | Optional |
| (4) | Traffic Flow Category · High: 0 · Medium: 1 · Low: 2 | `"LM1_CATEGORY"` | Integer | 0 | Optional |
| (1) | [For Standard Vehicle - CS 458 (BD86/11) Special Load] Dynamic Amplification Factor Option | `"USE_DYNAMIC_FACTOR"` | Boolean | false | Optional |
| (2) | Factor Type · Auto: false · User Input: true | `"AMP_USER_INPUT"` | Boolean | false | Optional |
| (4) | Overload Factor Option | `"OVERLOAD_USER_INPUT"` | Boolean | false | Optional |
| (5) | Factor Type · Auto: 0 · User Input: 1 | `"OVERLOAD_VALUE"` | Integer | 0 | Optional |
| (6) | Critical Axle | `"CRITICAL_AXLE"` | Number | 0 | Optional |
| (7) | All Other Axles | `"OTHER_AXLE"` | Number | 0 | Optional |
| (8) | Distance to Front and Rear Vehicles · 25 or 5 | `"DIST_FRONT_TO_REAR_VEHICLE"` | Integer | 5 | Optional |
| (5) | [For User Defined Vehicle - HA Loading] Exponent (W2) | `"EXP2"` | Number | 0 | Optional |
| (6) | Loaded Length (W2) | `"LOADED_LENGTH2"` | Number | 0 | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`VEHICLE_SPEED`

<!-- /om-fields -->

<!-- om-fields:35957725805977 -->
**OM 原文補充字段 — Vehicles - Eurocode ([35957725805977](https://support.midasuser.com/hc/en-us/articles/35957725805977))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (2) | [For Standard Vehicle - EN 1991-2:2003 - Road Bridge (Load Model 2 & Load Model 4)] Adjustment Factor · Only for Load Model 2 | `"ADJUSTMENT2"` | Number | - | Optional |
| (3) | ψ factor | `"ADJUSTMENT"` | Number | - | Optional |
| (3) | [For Standard Vehicle - EN 1991-2:2003 - Road Bridge (Load Model 3 & UK NA)] Load Case 1 Option · Not Used for Select Vehicle Name of "600/150", "900/150" and UK NA | `"LM3_LOADCASE1"` | Boolean | - | **Required** |
| (4) | Load Case 2 Option · Not Used for Select Vehicle Name of "600/150", "900/150" and UK NA | `"LM3_LOADCASE2"` | Boolean | - | **Required** |
| (5) | Dynamic Amplification Factor Option | `"DYNAMIC_FACTOR"` | Boolean | false | Optional |
| (2) | [For Standard Vehicle - EN 1991-2:2003 - Footway and Footbridge] ψ factor · Not Used for Concentrated Load | `"ADJUSTMENT"` | Number | - | Optional |
| (5) | [Only for Fatigue Model 3 (Two Vehicle)] Two Vehicle Interval | `"INTERVAL"` | Number | - | Optional |
| (3) | [For Standard Vehicle - EN 1991-2:2003 - Rail Traffic Load (Load Model 71, Load Model SW/0, Load Model SW/2, Unloaded Train)] Loaded Length (W1) | `"DD1"` | Number | - | Read Only |
| (6) | Loaded Length (W2) | `"DD2"` | Number | - | Read Only |
| (8) | Adjustment Factor · Only for LM 71 and SW/0 | `"V_LOAD_FACTOR"` | Number | 0 | Optional |
| (9) | Consider Longitudinal Distribution of Point Loads Option · Only for LM 71 | `"LONGI_DIST"` | Boolean | false | Optional |
| (10) | Distance between Rail Support Points · Only for LM 71 | `"DIST_RAIL_SUPPORT"` | Number | 0 | Optional |
| (11) | Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (12) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |
| (3) | [For Standard Vehicle - EN 1991-2:2003 - Rail Traffic Load (HSLM A1 ~ HSLM A10)] Number of Intermediate Coaches (N) | `"HSLMA_NUM"` | Number | - | Read Only |
| (4) | Coach Length (D) | `"HSLMA_LENGTH"` | Number | - | Read Only |
| (5) | Bogle Axle Spacing (d) | `"HSLMA_SPACING"` | Number | - | Read Only |
| (6) | Point Force (P) | `"HSLMA_FORCE"` | Number | - | Read Only |
| (7) | Adjustment Factor | `"V_LOAD_FACTOR"` | Number | - | Read Only |
| (8) | Dynamic Effect (φ'(dyn)) | `"PHI_DYN_EFF1"` | Number | 0 | Optional |
| (9) | Dynamic Effect (φ'') | `"PHI_DYN_EFF2"` | Number | 0 | Optional |
| (10) | Consider Longitudinal Distribution of Point Loads Option | `"LONGI_DIST"` | Boolean | false | Optional |
| (11) | Distance between Rail Support Points | `"DIST_RAIL_SUPPORT"` | Number | 0 | Optional |
| (12) | Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (13) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |
| (2) | [For Standard Vehicle - EN 1991-2:2003 - Rail Traffic Load (HSLM B)] Number of Point Forces (N) | `"HSLMB_NUM"` | Number | 0 | Optional |
| (3) | Distance between the Loads (D) | `"HSLMB_DIST"` | Number | 0 | Optional |
| (4) | Point Force (P) | `"HSLMB_FORCE"` | Number | - | Read Only |
| (5) | Adjustment Factor | `"V_LOAD_FACTOR"` | Number | - | Read Only |
| (6) | Dynamic Effect (φ'(dyn)) | `"PHI_DYN_EFF1"` | Number | 0 | Optional |
| (7) | Dynamic Effect (φ'') | `"PHI_DYN_EFF2"` | Number | 0 | Optional |
| (8) | Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (9) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |
| (2) | [For User Defined Vehicle - EN 1991-2:2003 - Road Bridge/Footway and Footbridge (Load Model 1 / Fatigue Load Model 1)] Axle Loads for Tandem System | `"TANDEM_LOADS"` | Array [Number, 3] | - | Optional |
| (4) | Uniformly Distribution Loads for UDL System | `"UDL_LOADS"` | Array [Number,4] | - | Optional |
| (1) | [For User Defined Vehicle - EN 1991-2:2003 - Road Bridge/Footway and Footbridge (Load Model 2,4 / Fatigue Load Model 2,4)] Adjustment Factor α | `"ADJUSTMENT"` | Number | - | Optional |
| (2) | Adjustment Factor β | `"ADJUSTMENT2"` | Number | - | Optional |
| (1) | [For User Defined Vehicle - EN 1991-2:2003 - Road Bridge/Footway and Footbridge (Load Model 3)] Load Cases · Insert the data as an object | `"LOADCASES"` | Array [Object,3] | - | Optional |
| i. | Load Case Option | `"USE_POINT_LOAD"` | Boolean | - | **Required** |
| ii. | Number of Axle Loads | `"NUM_LOAD"` | Integer | - | **Required** |
| iii. | Dynamic Amplification Factor | `"DYNAMIC_FACTOR"` | Boolean | false | Optional |
| vi. | Define Axle Loads · Insert the data as an object | `"POINT_SET"` | Array [Object, NUM_LOAD] | - | **Required** |
| (3) | [For User Defined Vehicle - EN 1991-2:2003 - Road Bridge/Footway and Footbridge (Load Model 3 (Straddling))] Number of Axle | `"AXLE_NUM"` | Integer | - | Optional |
| (4) | Mininum Spacing | `"MIN_SPACING"` | Number | - | Optional |
| (5) | Maximum Spacing | `"MAX_SPACING"` | Number | - | Optional |
| (6) | Dynamic Amplification Factor | `"DYNAMIC_FACTOR"` | Boolean | false | Optional |
| (1) | [For User Defined Vehicle - EN 1991-2:2003 - Road Bridge/Footway and Footbridge (Fatigue Load Model 3)] Dynamic Amplification Factor for One Vehicle | `"USE_DYNAMIC_FACTOR2_0"` | Boolean | false | Optional |
| (2) | Factor Type for One Vehicle · Auto: false · User Defined: True | `"USE_POINT_LOAD3_0"` | Boolean | false | Optional |
| (4) | Dynamic Amplification Factor for Two Vehicle | `"USE_DYNAMIC_FACTOR2_1"` | Boolean | false | Optional |
| (5) | Factor Type for Two Vehicle · Auto: false · User Defined: True | `"USE_POINT_LOAD3_1"` | Boolean | false | Optional |
| (6) | Factor Value for Two Vehicle · Only for User Defined | `"AMP2"` | Number | 0 | Optional |
| (7) | Distance between Two Vehicles | `"INTERVAL"` | Number | 0 | Optional |
| (8) | Load Cases · Insert the data as an object | `"VEHICLES"` | Array [Object,2] | - | Optional |
| iii. | Axle Loads · Insert the data as an object | `"POINT_SET"` | Array [Object, NUM_LOAD] | - | **Required** |
| (6) | Consider Longitudinal Distribution of Point Loads Option | `"LONGI_DIST"` | Boolean | false | Optional |
| (7) | Distance between Rail Support Points | `"DIST_RAIL_SUPPORT"` | Number | 0 | Optional |
| (2) | [For User Defined Vehicle - EN 1991-2:2003 - Rail Traffic Load (Load Model SW/0, Load Model SW/2)] Loaded Length (W1) | `"DD1"` | Number | 0 | Optional |
| (5) | Loaded Length (W2) | `"DD2"` | Number | 0 | Optional |
| (6) | Adjustment Factor · Only for SW/0 | `"V_LOAD_FACTOR"` | Number | 0 | Optional |
| (7) | Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (8) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |
| (2) | [For User Defined Vehicle - EN 1991-2:2003 - Rail Traffic Load (Unloaded Train)] Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (3) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |
| (1) | [For User Defined Vehicle - EN 1991-2:2003 - Rail Traffic Load (HSLM A)] Number of Intermediate Coaches (N) | `"HSLMA_NUM"` | Number | 0 | Optional |
| (2) | Coach Length (D) | `"HSLMA_LENGTH"` | Number | 0 | Optional |
| (3) | Bogle Axle Spacing (d) | `"HSLMA_SPACING"` | Number | 0 | Optional |
| (4) | Point Force (P) | `"HSLMA_FORCE"` | Number | 0 | Optional |
| (5) | Dynamic Effect (φ'(dyn)) | `"PHI_DYN_EFF1"` | Number | 0 | Optional |
| (6) | Dynamic Effect (φ'') | `"PHI_DYN_EFF2"` | Number | 0 | Optional |
| (7) | Consider Longitudinal Distribution of Point Loads Option | `"LONGI_DIST"` | Boolean | false | Optional |
| (8) | Distance between Rail Support Points | `"DIST_RAIL_SUPPORT"` | Number | 0 | Optional |
| (9) | Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (10) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |
| (1) | [For User Defined Vehicle - EN 1991-2:2003 - Rail Traffic Load (HSLM B)] Number of Point Forces (N) | `"HSLMB_NUM"` | Number | 0 | Optional |
| (2) | Distance between the Loads (D) | `"HSLMB_DIST"` | Number | 0 | Optional |
| (3) | Point Force (P) | `"HSLMB_FORCE"` | Number | - | Read Only |
| (4) | Dynamic Effect (φ'(dyn)) | `"PHI_DYN_EFF1"` | Number | 0 | Optional |
| (5) | Dynamic Effect (φ'') | `"PHI_DYN_EFF2"` | Number | 0 | Optional |
| (6) | Eccentricity of Lateral Displacement of Vertical Loads Option | `"ECCEN_VERT_LOAD"` | Boolean | false | Optional |
| (7) | Eccentricity Value | `"ECCEN_VERT_LOAD_VALUE"` | Number | 0 | Optional |

<!-- /om-fields -->

<!-- om-fields:35958016039577 -->
**OM 原文補充字段 — Vehicles - Russia ([35958016039577](https://support.midasuser.com/hc/en-us/articles/35958016039577))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (7) | [For Standard Vehicle - Russia - Road Bridge and Railway Bridge (SK, SK Fatigue)] Epsilon Factor <strong> · </strong>Only for "SK" / To the second and third tracks: 0 / To the all the loaded tracks: 1 | `"EPSILON_FACTOR"` | Integer | 0 | Optional |
| (7) | [For Standard Vehicle - Russia - Road Bridge and Railway Bridge (N14, N11, N11(2nd edition))] Consider the Effect of Two Vehicles as well as One Vehicle Option | `"TWO_VEHICLE"` | Boolean | false | Optional |
| (8) | Reduction Factor | `"TWO_VEHICLE_FACTOR"` | Number | - | **Required** |
| (9) | Reduction for Limit State 2nd Group | `"_2ND_GROUP_REDUCT"` | Boolean | false | Optional |
| (10) | Reduction Factor | `"_2ND_GROUP_REDUCT_FACTOR"` | Number | - | **Required** |
| (3) | [For Standard Vehicle - Russia - Road Bridge and Railway Bridge (Subway Trains, Tramcars, NK-80)] Ratio of Empty Car to Loaded Car | `"RATIO_EMPTY_CAR"` | Number | - | Read Only |
| (4) | Min. D5 (Variable) | `"MIN_D5_VARIABLE"` | Number | - | Read Only |
| (2) | [For Standard Vehicle - Russia - Walkway and Pedestrian Bridge (Uniform Load, Uniform Load(w/o Other Loads))] Vehicular Load Type ¹⁾ | `"BRIDGE_TYPE"` | String | - | **Required** |
| (1) | [For User Defined Vehicle - AK] Lane Load | `"RUSSIA_W"` | Number | 0 | Optional |
| (1) | [For User Defined Vehicle - Subway Trains, Tramcars] Ratio of Empty Car to Loaded Car | `"RATIO_EMPTY_CAR"` | Number | 0 | Optional |
| (2) | Min. D5 (Variable) · Only for "Tramcars" | `"MIN_D5_VARIABLE"` | Number | 0 | Optional |
| (5) | [For User Defined Vehicle - N14, N11] Consider the Effect of Two Vehicles as well as One Vehicle Option | `"TWO_VEHICLE"` | Boolean | false | Optional |
| (6) | Reduction Factor | `"TWO_VEHICLE_FACTOR"` | Number | - | **Required** |
| (7) | Reduction for Limit State 2nd Group | `"_2ND_GROUP_REDUCT"` | Boolean | false | Optional |
| (8) | Reduction Factor | `"_2ND_GROUP_REDUCT_FACTOR"` | Number | - | **Required** |
| (2) | [For User Defined Vehicle - NG-60] Lane Load | `"RUSSIA_W"` | Number | 0 | Optional |
| (3) | Loaded Length | `"RUSSIA_D"` | Number | 0 | Optional |
| (2) | [For User Defined Vehicle - Walkway and Pedestrian Bridge] Lane Load | `"RUSSIA_W2"` | Number | 0 | Optional |
| (3) | Truck Load | `"RUSSIA_P"` | Number | 0 | Optional |

<!-- /om-fields -->

<!-- om-fields:35958302958745 -->
**OM 原文補充字段 — Vehicles - Korea ([35958302958745](https://support.midasuser.com/hc/en-us/articles/35958302958745))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`UNIFORM_LOAD_LENGTH_L`

<!-- /om-fields -->

<!-- om-fields:35958578983065 -->
**OM 原文補充字段 — Vehicles - India ([35958578983065](https://support.midasuser.com/hc/en-us/articles/35958578983065))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (2) | [For Standard Vehicle - IRS: Bridge Rules (Broad Gauge-1676mm, Metre Gauge-1000mm & Narrow Gauge-762mm)] Tractive | `"TRACTIVE"` | Number | 0 | Optional |
| (3) | Braking for LOCO | `"BRAKE_LOCO_RATIO"` | Number | 0 | Optional |
| (4) | Braking for Train | `"BRAKE_TRAIN_RATIO"` | Number | 0 | Optional |
| (3) | Braking for LOCO | `"BRAKE_LOCO"` | Number | 0 | Optional |
| (3) | [For Standard Vehicle - IRS: Bridge Rules (Footbridge & Footpath)] Span Length (L) | `"SPAN_LENGTH"` | Number | - | **Required** |
| (8) | [For User Defined Vehicle - IRC:6 Standard Load (Wheeled/Tracked/Bogie)] Minimum Nose to Tail Distance (Tracked) | `"NOSE_TAIL_DIST2"` | Number | 0 | Optional |
| (4) | [For User Defined Vehicle - IRC: Bridge Rules (Broad Guage & Heavy Mineral Loading)] Tractive | `"TRACTIVE"` | Number | 0 | Optional |
| (5) | Braking for LOCO | `"BRAKE_LOCO_RATIO"` | Number | 0 | Optional |
| (6) | Braking for Train | `"BRAKE_TRAIN_RATIO"` | Number | 0 | Optional |
| (7) | Axle Load · Insert the data as an object | `"POINT_SET"` | Array [Object] | - | Optional |
| (9) | [Only for Gondola Wagon] Position of Gondola Wagon · Front: 0 · Back: 1 · Both: 2 | `"POINT_LOAD_POS"` | Integer | 0 | Optional |
| (10) | Gondola Wagon Load · Insert the data as an object | `"POINT_SET3"` | Array [Object] | - | Optional |
| (9) | [Only for Train Load] Postion of Train Load · Front: 0 · Back: 1 · Both: 2 | `"DIST_LOAD_POS"` | Integer | 0 | Optional |
| (8) | Position of Train Load · Front: 0 · Back: 1 · Both: 2 | `"DIST_LOAD_POS"` | Integer | 0 | Optional |
| (9) | Axle Load · Insert the data as an object | `"POINT_SET"` | Array [Object] | - | Optional |

<!-- /om-fields -->


---

## 11. /db/MVHLtr – Vehicles – Transverse（車輛 – 橫向）<a id="db-mvhltr"></a>

> 用于 Transverse 移動載重規範的車輛。定義橫向佈置參數。

**Input URI:** `{base url}/db/MVHLtr`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "NAME": "Trans",
      "P": 120,
      "W": 2.3,
      "LW": 10,
      "NUM": 4,
      "DW": 0.3,
      "DV": 0.4,
      "DE": 0.5,
      "OPT_MEDIAN_STRIP": false
    },
    "2": {
      "NAME": "Trans_Medians",
      "P": 120,
      "W": 2.3,
      "LW": 10,
      "NUM": 4,
      "DW": 0.3,
      "DV": 0.4,
      "DE": 0.5,
      "OPT_MEDIAN_STRIP": true,
      "ML": 15,
      "MW": 1,
      "LEFT_LANES": 2
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 車輛載重名稱 | `"NAME"` | String | – | Required |
| 2 | 輪載(P) | `"P"` | Number | – | **Required** |
| 3 | 分佈寬度 | `"W"` | Number | – | Required |
| 4 | 縱向寬度 | `"LW"` | Number | – | Required |
| 5 | 最大車道數 (n) | `"NUM"` | Integer | – | Required |
| 6 | 輪距 (Dw) | `"DW"` | Number | – | Required |
| 7 | 車輛最小間距 (Dv) | `"DV"` | Number | – | Required |
| 8 | 輪載邊緣距離 (De) | `"DE"` | Number | 0 | Optional |
| 9 | 中央分隔帶選項 | `"OPT_MEDIAN_STRIP"` | Boolean | false | Optional |
| 10 | 位置 (Ml) | `"ML"` | Number | – | **Required** |
| 11 | 寬度 (Mw) | `"MW"` | Number | – | **Required** |
| 12 | 左側最大車道數 (n1) | `"LEFT_LANES"` | Integer | – | **Required** |

### Python 範例

```python
result = mv_post("MVHLtr", {
    "1": {
        "NAME": "Trans_Basic",
        "P": 120,
        "W": 2.3,
        "LW": 10,
        "NUM": 4,
        "DW": 0.3,
        "DV": 0.4,
        "DE": 0.5,
        "OPT_MEDIAN_STRIP": False,
    }
})
print(result)
```

---

## 12. /db/MVLD – Moving Load Cases（移動載重狀況）<a id="db-mvld"></a>

> 定義移動載重狀況。支持 General Load、Permit Vehicle、Moving Load Optimization 三種類型，且結構因移動載重規範而異。

**Input URI:** `{base url}/db/MVLD`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body – KSCE-LSD15 (General Load)

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_Case1",
      "DESC": "",
      "TYPE": 0,
      "DEFAULT": {
        "SCALE_FACTORS": [1, 0.9, 0.8, 0.7, 0.65, 0.65],
        "COMB_OPTION": "COMBINED",
        "LANE_FACTOR_TYPE": 1,
        "SUB_LOAD_DATAS": [
          {
            "VEHICLE_TYPE": "VL",
            "VEHICLE_NAME": "ST_KL-510FTG",
            "SCALE_FACTOR": 1,
            "MIN_LOADED_LANE": 1,
            "MAX_LOADED_LANE": 2,
            "LANE_NAMES": ["LL_01", "LL_02"]
          }
        ]
      }
    }
  }
}
```

### Request Body – AASHTO LRFD (Permit Vehicle)

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_Permit",
      "DESC": "",
      "TYPE": 1,
      "PERMIT_LOAD": {
        "VEHICLE_LOAD_NAME": "UD_PermitTruck",
        "REF_LANE": "LL_01",
        "SCALE_FACTOR": 1
      }
    }
  }
}
```

### Request Body – Moving Load Optimization

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_Optimize",
      "DESC": "",
      "TYPE": 2,
      "AUTO_OPTIMIZE": {
        "LANE_NAME": "LL_01",
        "SCALE_FACTORS": [1.2, 1, 0.85, 0.65, 0.65, 0.65],
        "MIN_VEHL_DIST": 1,
        "MIN_NUM_VEHICLE": 1,
        "MAX_NUM_VEHICLE": 2,
        "OPTIMIZE_ITEMS": [
          {"VEHICLE_TYPE": "VL", "VEHICLE_NAME": "HL-93TRK", "SCALE_FACTOR": 1}
        ]
      }
    }
  }
}
```

### Parameters – 通用

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 載重類型 ¹⁾ · General Load: 0 · Load Case for Permit Vehicle: 1 · Moving Load Optimization : 2 | `"TYPE"` | Integer | – | **Required** |

### Parameters – DEFAULT (General Load, KSCE-LSD15 / AASHTO STD / LRFD / PENNDOT / Taiwan / Canada)

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 車道係數類型 (1=Multiple Presence Factor) | `"LANE_FACTOR_TYPE"` | Integer | – | Required |
| 2 | 多車道折減係數 [L1~L6+] | `"SCALE_FACTORS"` | Array[Number, 6] | – | Required |
| 3 | 載重效應（`"COMBINED"` / `"INDEPENDENT"`） | `"COMB_OPTION"` | String | – | Required |
| 4 | 子載重狀況 | `"SUB_LOAD_DATAS"` | Array[Object] | – | Required |
| (i) | 車輛類型（`"VL"` / `"VC"`） | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | 車輛名稱 | `"VEHICLE_NAME"` | String | – | Required |
| (iii) | 比例係數 | `"SCALE_FACTOR"` | Number | – | Required |
| (iv) | 最小加載車道數 | `"MIN_LOADED_LANE"` | Integer | – | Required |
| (v) | 最大加載車道數 | `"MAX_LOADED_LANE"` | Integer | – | Required |
| (vi) | 選定車道 | `"LANE_NAMES"` | Array[String] | – | Required |

### Parameters – DEFAULT (Korea – 附加字段)

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 車道係數類型 (0=Multi-Lane KS Rail, 1=MPF) | `"LANE_FACTOR_TYPE"` | Integer | Required |
| 2 | 2 車道係數 L1 | `"_2_LANE_FACTOR_1"` | Number | Required |
| 3 | 2 車道係數 L2 | `"_2_LANE_FACTOR_2"` | Number | Required |
| 4~7 | 3 車道以上係數 (L1~L4) | `"_3_LANE_FACTOR_1"` ~ `"_3_LANE_FACTOR_4"` | Number | Required |

> ⚠️ 2026-08-25 確認：上表原文僅有 Value Type 列而沒有 Required 列，因此舊文檔也省略了該列；但重新查看 Specifications 表原文後，4 個字段均標為 Required，故予以補充（原文文章 [Moving Load Cases](https://support.midasuser.com/hc/en-us/articles/35959068573209)）。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `LCNAME` 類型（本文 `String`，官方表 `Object`）— 官方文章 35959068573209 的請求範例「KSCE-LSD15」中 `Assign.1.LCNAME` 使用 `"MV_Case1"`（string）。
> - `DESC` 類型（本文 `String`，官方表 `Object`）— 官方文章 35959068573209 的請求範例「KSCE-LSD15」中 `Assign.1.DESC` 使用 `""`（string）。
> - `TYPE` 類型（本文 `Integer`，官方表 `Object`）— 官方文章 35959068573209 的請求範例「KSCE-LSD15」中 `Assign.1.TYPE` 使用 `0`（integer）。

### Parameters – DEFAULT (Australia – 附加字段)

> ⚠️ 2026-08-25 確認：舊文檔曾預設認為 Australia 與 KSCE-LSD15/AASHTO 系列結構相同，但實際上額外增加了 `LOAD_MODEL`(0~3)·`LOAD_COMB_TYPE`（載重係數種類）·`FATIGUE`（僅限 Load Model 1）3 個字段，且 Heavy Load Platform（`LOAD_MODEL=2`）使用單獨的 `ASL` 物件，代替 `DEFAULT` 或與其並用。

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 選擇載重模型 · General:`0` · Fatigue:`1` · Heavy Load Platform:`2` · Rail Traffic Load:`3` | `"LOAD_MODEL"` | Integer | Required |
| 2 | 設計組合的載重係數類型 · Ultimate:`0` · Serviceability:`1` | `"LOAD_COMB_TYPE"` | Integer | Required |
| 3 | 疲勞選項（僅限 `LOAD_MODEL`=1 的 Load Model Fatigue） | `"FATIGUE"` | Boolean | Required |

**ASL (Australia Heavy Load Platform 並用, `LOAD_MODEL`=2)**

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 無障礙車道比例係數（例：0.5） | `"MULTIPLE_FACTOR"` | Number | Required |
| 2 | Load Case Data — Heavy Load 車輛名稱 | `"VEHICLE_LOAD_NAME"` | String | Required |
| 3 | Load Case Data — M1600/S1600 車輛名稱 | `"VEHICLE_LOAD_NAME2"` | String | Required |
| 4 | 最小加載車道數 | `"MIN_LOADED_LANE"` | Integer | Required |
| 5 | 最大加載車道數 | `"MAX_LOADED_LANE"` | Integer | Required |
| 6 | 已定義車道 | `"LINE_ITEMS"` | Object | Required |
| (1) | └ 選定車道 | `LINE_ITEMS.NA_LLAN_NAMES` | Array[String] | Required |
| (2) | └ 重載車道起點 | `LINE_ITEMS.STRAD_LLAN1_NAMES` | Array[String] | Required |
| (3) | └ 重載車道終點 | `LINE_ITEMS.STRAD_LLAN2_NAMES` | Array[String] | Required |

### Parameters – DEFAULT (Russia – 附加字段)

> ⚠️ 2026-08-25 確認：Russia 沒有 `LANE_FACTOR_TYPE`/`SCALE_FACTORS`，而是增加了 `LOAD_COMB_TYPE`（極限狀態組）。

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 載重組合類型 · Limit State Group I:`0` · Group I - Fatigue:`1` · Group II:`2` | `"LOAD_COMB_TYPE"` | Integer | Required |

### Parameters – PERMIT_LOAD (TYPE=1)

> 僅 AASHTO LRFD·Canada·Australia 支持。

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 車輛載重名稱 | `"VEHICLE_LOAD_NAME"` | String | Required |
| 2 | 參考車道 | `"REF_LANE"` | String | Required |
| 3 | 比例係數 | `"SCALE_FACTOR"` | Number | Required |

### Parameters – AUTO_OPTIMIZE (TYPE=2)

> AASHTO Standard/LRFD·PENNDOT·Canada·Australia·Russia 支持。`LOAD_MODEL`·`FATIGUE` 為 Australia 專用的附加字段（⚠️ 2026-08-25 補充）。

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 多車道折減係數 | `"SCALE_FACTORS"` | Array[Number, 6] | Required |
| 2 | 車輛最小間距 | `"MIN_VEHL_DIST"` | Number | Required |
| 3 | 加載車道名稱 | `"LANE_NAME"` | String | Required |
| 4 | 最小車輛數 | `"MIN_NUM_VEHICLE"` | Integer | Required |
| 5 | 最大車輛數 | `"MAX_NUM_VEHICLE"` | Integer | Required |
| 6 | 選擇載重模型（僅限 Australia，取值與 DEFAULT 的 LOAD_MODEL 相同） | `"LOAD_MODEL"` | Integer | **Required** |
| 7 | 疲勞選項（僅限 Australia） | `"FATIGUE"` | Boolean | **Required** |
| 8 | 優化項 · `VEHICLE_TYPE`("VL"/"VC")/`VEHICLE_NAME`/`SCALE_FACTOR` | `"OPTIMIZE_ITEMS"` | Array[Object] | Required |

### 各規範支持的 Load Type ¹⁾

| 規範 | General Load | Load Case for Permit Vehicle | Moving Load Optimization |
| --- | --- | --- | --- |
| KSCE-LSD15 | O | - | - |
| Korea | O | - | - |
| AASHTO Standard | O | - | O |
| AASHTO LRFD | O | O | O |
| PENNDOT | O | - | O |
| Taiwan | O | - | - |
| Canada | O | O | O |
| Australia | O | O | O |
| Russia | O | - | O |

### Python 範例

```python
# KSCE-LSD15 General Load Case
result = mv_post("MVLD", {
    "1": {
        "LCNAME": "MV_KSCE_1",
        "DESC": "",
        "TYPE": 0,
        "DEFAULT": {
            "SCALE_FACTORS": [1, 0.9, 0.8, 0.7, 0.65, 0.65],
            "COMB_OPTION": "COMBINED",
            "LANE_FACTOR_TYPE": 1,
            "SUB_LOAD_DATAS": [
                {
                    "VEHICLE_TYPE": "VL",
                    "VEHICLE_NAME": "ST_KL-510FTG",
                    "SCALE_FACTOR": 1,
                    "MIN_LOADED_LANE": 1,
                    "MAX_LOADED_LANE": 2,
                    "LANE_NAMES": ["LL_01", "LL_02"],
                }
            ],
        },
    }
})
print(result)
```

<!-- om-fields:35959068573209 -->
**OM 原文補充字段 — Moving Load Cases ([35959068573209](https://support.midasuser.com/hc/en-us/articles/35959068573209))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | [General Load - Korea] Multi Lane Factor in KS Rail Load · Above 3 Lane - Lane 2 | `"_3_LANE_FACTOR_2"` | Number | - | **Required** |
| (6) | Multi Lane Factor in KS Rail Load · Above 3 Lane - Lane 3 | `"_3_LANE_FACTOR_3"` | Number | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ECC`, `NUM_LOADED_LANES`

<!-- /om-fields -->


---

## 13. /db/MVLDch – Moving Load Cases – China（移動載重狀況 – 中國）<a id="db-mvldch"></a>

> China 移動載重狀況。另行指定各橋梁類型的車道係數。

**Input URI:** `{base url}/db/MVLDch`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_Case1",
      "DESC": "",
      "OPT_AUTO_OPTIMIZE": false,
      "BRIDGE_TYPE": 2,
      "SCALE_FACTOR_O": [1, 1, 0.8, 0.67, 0.6, 0.55, 0.55, 0.55],
      "SCALE_FACTOR_N": [1, 1, 0.78, 0.67, 0.6, 0.55, 0.52, 0.5],
      "SCALE_FACTOR_JTG": [1.2, 1, 0.78, 0.67, 0.6, 0.55, 0.52, 0.5],
      "LOADING_EFFECT": 1,
      "SUB_LOAD_ITEMS": [
        {
          "VEHICLE_CLASS": "CH(CJJ11)_C-CD(A/B)",
          "VEHICLE_TYPE": "VL",
          "SCALE_FACTOR": 1,
          "MIN_NUM_LOADED_LANES": 1,
          "MAX_NUM_LOADED_LANES": 2,
          "SELECTED_LANES": ["LL_01", "LL_02"]
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | Moving Load Optimization | `"OPT_AUTO_OPTIMIZE"` | Boolean | false | Optional |
| 4 | 橋梁類型 · 舊城市橋梁: 0 · 公路橋/新城市橋梁: 1 · JTG B01-2014: 2 | `"BRIDGE_TYPE"` | Integer | – | **Required** |
| 5 | 舊城市橋梁比例係數 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_O"` | Array[Number, 8] | – | **Required** |
| 6 | 公路橋/新城市橋梁比例係數 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_N"` | Array[Number, 8] | – | **Required** |
| 7 | JTG B01-2014 比例係數 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_JTG"` | Array[Number, 8] | – | **Required** |
| 8 | 組合選項 · Combined: 0 · Independent: 1 | `"LOADING_EFFECT"` | Integer | – | **Required** |
| General Load(`OPT_AUTO_OPTIMIZE`=false) | | | | | |
| 9 | [General Load] 子載重狀況 · 以物件形式輸入資料 | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | 車輛類型（`"VL"` / `"VC"`） | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | [General Load] 車輛類别名稱 | `"VEHICLE_CLASS"` | String | – | **Required** |
| (iii) | 比例係數 | `"SCALE_FACTOR"` | Number | – | Required |
| (iv) | [General Load] 最小加載車道數 | `"MIN_NUM_LOADED_LANES"` | Integer | – | **Required** |
| (v) | [General Load] 最大加載車道數 | `"MAX_NUM_LOADED_LANES"` | Integer | – | **Required** |
| (vi) | [General Load] 選定車道 | `"SELECTED_LANES"` | Array[String] | – | **Required** |
| Moving Load Optimization(`OPT_AUTO_OPTIMIZE`=true) | | | | | |
| 9 | 車輛最小間距 | `"MIN_VEHICLE_DIST"` | Number | – | Required |
| 10 | 加載車道名稱 | `"LOADED_LANE_NAME"` | String | – | Required |
| 11 | 最小車輛數 | `"MIN_NUM_VEHICLE"` | Integer | – | Required |
| 12 | 最大車輛數 | `"MAX_NUM_VEHICLE"` | Integer | – | Required |
| 13 | 分配車輛 | `"AUTO_OPTIMIZE_ITEMS"` | Array[Object] | – | Required |
| (i) | 車輛類型（`"VL"` / `"VC"`） | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | [Moving Load Optimization] 車輛類别名稱 | `"VEHICLE_NAME"` | String | – | **Required** |
| (iii) | 比例係數 | `"SCALE_FACTOR"` | Number | – | Required |

> ⚠️ 官方 Specifications 表將 `SUB_LOAD_ITEMS` 的必填欄留空。保留了原有寫法。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `LCNAME` 類型（本文 `String`，官方表 `Object`）— 官方文章 35960417354649 的請求範例「Moving Load Cases」中 `Assign.1.LCNAME` 使用 `"MV_Case1"`（string）。
> - `BRIDGE_TYPE` 類型（本文 `Integer`，官方表 `String`）— 官方文章 35960417354649 的請求範例「Moving Load Cases」中 `Assign.1.BRIDGE_TYPE` 使用 `2`（integer）。

> ⚠️ 2026-08-25 確認：舊文檔只介紹了 `OPT_AUTO_OPTIMIZE` 字段，遺漏了其為 `true` 時實際使用的 5 個 Moving Load Optimization 字段（`MIN_VEHICLE_DIST`~`AUTO_OPTIMIZE_ITEMS`）（原文 [Moving Load Cases - China](https://support.midasuser.com/hc/en-us/articles/35960417354649)）。

### Python 範例

```python
# General Load
result = mv_post("MVLDch", {
    "1": {
        "LCNAME": "MV_China_1",
        "DESC": "",
        "OPT_AUTO_OPTIMIZE": False,
        "BRIDGE_TYPE": 2,
        "SCALE_FACTOR_O":   [1, 1, 0.80, 0.67, 0.60, 0.55, 0.55, 0.55],
        "SCALE_FACTOR_N":   [1, 1, 0.78, 0.67, 0.60, 0.55, 0.52, 0.50],
        "SCALE_FACTOR_JTG": [1.2, 1, 0.78, 0.67, 0.60, 0.55, 0.52, 0.50],
        "LOADING_EFFECT": 1,
        "SUB_LOAD_ITEMS": [
            {
                "VEHICLE_CLASS": "CH(CJJ11)_C-CD(A/B)",
                "VEHICLE_TYPE": "VL",
                "SCALE_FACTOR": 1,
                "MIN_NUM_LOADED_LANES": 1,
                "MAX_NUM_LOADED_LANES": 2,
                "SELECTED_LANES": ["LL_01", "LL_02"],
            }
        ],
    }
})
print(result)

# Moving Load Optimization
mv_post("MVLDch", {
    "2": {
        "LCNAME": "MV_China_Opt",
        "DESC": "",
        "OPT_AUTO_OPTIMIZE": True,
        "BRIDGE_TYPE": 2,
        "SCALE_FACTOR_O":   [1, 1, 0.80, 0.67, 0.60, 0.55, 0.55, 0.55],
        "SCALE_FACTOR_N":   [1, 1, 0.78, 0.67, 0.60, 0.55, 0.52, 0.50],
        "SCALE_FACTOR_JTG": [1.2, 1, 0.78, 0.67, 0.60, 0.55, 0.52, 0.50],
        "MIN_VEHICLE_DIST": 1,
        "LOADED_LANE_NAME": "LL_01",
        "MAX_NUM_VEHICLE": 2,
        "LOADING_EFFECT": 0,
        "AUTO_OPTIMIZE_ITEMS": [
            {"VEHICLE_NAME": "CH(CJJ11)_C-CD(A/B)", "VEHICLE_TYPE": "VL", "SCALE_FACTOR": 1},
            {"VEHICLE_NAME": "CH(CJJ11)_C-CL(A)", "VEHICLE_TYPE": "VL", "SCALE_FACTOR": 1},
        ],
    }
})
```

<!-- om-fields:35960417354649 -->
**OM 原文補充字段 — Moving Load Cases - China ([35960417354649](https://support.midasuser.com/hc/en-us/articles/35960417354649))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AUTO_OPTIMIZE`

<!-- /om-fields -->


---

## 14. /db/MVLDid – Moving Load Cases – India（移動載重狀況 – 印度）<a id="db-mvldid"></a>

> India (IRC) 移動載重狀況。支持 Auto Live Load Combinations 和 Permit Vehicle。

**Input URI:** `{base url}/db/MVLDid`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_India_1",
      "DESC": "",
      "SCALE_FACTOR": [1, 0.9, 0.8, 0.8],
      "NUM_LOADED_LANES": 2,
      "SUB_LOAD_ITEMS": [
        {
          "VEHICLE_CLASS_1": "IN(IRC)_(25t1)_BroadGauge-1676mm",
          "SCALE_FACTOR": 1,
          "MIN_NUM_LOADED_LANES": 1,
          "MAX_NUM_LOADED_LANES": 2,
          "SELECTED_LANES": ["LL_01", "LL_02"]
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 多車道折減係數 · [1-2, 3, 4, >=5] | `"SCALE_FACTOR"` | Array[Number, 4] | – | **Required** |
| 4 | 自動活載重組合 · General Load: false · Auto Live Load Combinations: true | `"OPT_AUTO_LL"` | Boolean | false | Optional |
| 5 | 許可車輛載重狀況 · General Load: false · Load Cases for Permit Vehicle: true | `"OPT_LC_FOR_PERMIT_LOAD"` | Boolean | false | Optional |
| **General Load** | | | | | |
| 6 | 加載車道數 | `"NUM_LOADED_LANES"` | Integer | – | Required |
| 7 | 子載重狀況 | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | 比例係數 | `"SCALE_FACTOR"` | Number | – | Required |
| (ii) | 最小加載車道數 | `"MIN_NUM_LOADED_LANES"` | Integer | – | Required |
| (iii) | 最大加載車道數 | `"MAX_NUM_LOADED_LANES"` | Integer | – | Required |
| (iv) | 車輛 | `"VEHICLE_CLASS_1"` | String | – | Required |
| (v) | 選定車道 | `"SELECTED_LANES"` | Array[String] | – | Required |
| **Auto Live Load Combinations (OPT_AUTO_LL=true)** | | | | | |
| 6 | 加載車道數 | `"NUM_LOADED_LANES"` | Integer | – | Required |
| 7 | 子載重狀況 | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | 比例係數 | `"SCALE_FACTOR"` | Number | – | Required |
| (ii) | 車輛 Class I | `"VEHICLE_CLASS_1"` | String | – | Required |
| (iii) | 車輛 Class II | `"VEHICLE_CLASS_2"` | String | – | Required |
| (iv) | 人行道車輛 | `"FOOTWAY"` | String | – | Required |
| (v) | 行車道寬度 | `"CARRIAGE_WAY_WIDTH"` | Number | – | Read Only |
| (vi) | 行車道加載 | `"CARRIAGE_WAY_LOADING"` | Number | – | Read Only |
| (vii) | 行車道選定車道 | `"SELECTED_LANES"` | Array[String] | – | Required |
| (viii) | 人行道選定車道 | `"SELECTED_FOOTWAY_LANES"` | Array[String] | – | Required |
| **Permit Vehicle (OPT_LC_FOR_PERMIT_LOAD=true)** | | | | | |
| 6 | 許可車輛 ID | `"PERMIT_VEHICLE"` | Integer | – | Required |
| 7 | 參考車道 ID | `"REF_LANE"` | Integer | – | Required |
| 8 | 偏心 | `"ECCEN"` | Number | – | Required |
| 9 | 比例係數 | `"PERMIT_SCALE_FACTOR"` | Number | – | Required |

> ⚠️ 2026-08-25 確認：舊文檔僅將 `SUB_LOAD_ITEMS` 標為 "Array[Object]"，其實際下級字段全部遺漏（General Load·Auto Live Load Combinations 模式使用不同的下級結構）。已依據原文 [Moving Load Cases - India](https://support.midasuser.com/hc/en-us/articles/35961164029593) 補充。

### Python 範例

```python
result = mv_post("MVLDid", {
    "1": {
        "LCNAME": "MV_India_1",
        "DESC": "",
        "SCALE_FACTOR": [1, 0.9, 0.8, 0.8],
        "NUM_LOADED_LANES": 2,
        "SUB_LOAD_ITEMS": [
            {
                "VEHICLE_CLASS_1": "IN(IRC6)_ClassA",
                "SCALE_FACTOR": 1,
                "MIN_NUM_LOADED_LANES": 1,
                "MAX_NUM_LOADED_LANES": 2,
                "SELECTED_LANES": ["LL_01", "LL_02"],
            }
        ],
    }
})
print(result)

# Auto Live Load Combinations
mv_post("MVLDid", {
    "2": {
        "LCNAME": "MV_India_AutoLL",
        "DESC": "",
        "OPT_AUTO_LL": True,
        "SCALE_FACTOR": [1, 0.9, 0.8, 0.8],
        "NUM_LOADED_LANES": 2,
        "SUB_LOAD_ITEMS": [
            {
                "VEHICLE_CLASS_1": "IN(IRC6)_ClassA",
                "VEHICLE_CLASS_2": "IN(IRC6)_Class40R",
                "FOOTWAY": "IN(IRC6)_Footway",
                "SCALE_FACTOR": 1,
                "CARRIAGE_WAY_WIDTH": 0,
                "CARRIAGE_WAY_LOADING": 0,
                "SELECTED_LANES": ["LL_01", "LL_02"],
                "SELECTED_FOOTWAY_LANES": ["LL_03"],
            }
        ],
    }
})
```

---

## 15. /db/MVLDbs – Moving Load Cases – BS（移動載重狀況 – BS）<a id="db-mvldbs"></a>

> BS (British Standard) 移動載重狀況。

**Input URI:** `{base url}/db/MVLDbs`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_BS_1",
      "DESC": "",
      "bAUTOOPTIMIZE": false,
      "LOADMODEL": "STANDER",
      "bAUTOLIVELOADCOMB": true,
      "DGNCOMBFACTORTYPE": "ULTIMATE",
      "COMBMETHOD": "COMB_1",
      "LCDATA_STANDARD": {
        "LOADINGEFFECT": "INDEPEND",
        "SUBLOADDATA": [
          {
            "SCALEFACTOR": 1,
            "NUMLOADEDLANE": 4,
            "VEHICLE_NAME": "BS_(BD21)_HA&HB(Auto)",
            "SELECTEDLANES": ["LL_01", "LL_02", "LL_03", "LL_04"],
            "STRAD_LANE": [
              {"STARDD_LANE_1": "LL_03", "STARDD_LANE_2": "LL_04"}
            ]
          }
        ]
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 移動載重優化 · General Load: false · Moving Load Optimization: true | `"bAUTOOPTIMIZE"` | Boolean | false | Optional |
| 4 | 載重模型 · Standard(BD37/01,BS5400):`"STANDER"` · Special(BD86/11):`"SPECAIL"` · CS454 ALL Mode1:`"ALL_MODE_1"` · CS454 ALL Mode2:`"ALL_MODE_2"` | `"LOADMODEL"` | String | – | Required |
| 5 | 自動活載重組合 | `"bAUTOLIVELOADCOMB"` | Boolean | false | Optional |
| 6 | 設計組合係數類型 · 當 "bAUTOLIVELOADCOMB": true 時 / 承載能力極限狀態: "ULTIMATE" / 正常使用極限狀態: "SERVICEABIL" | `"DGNCOMBFACTORTYPE"` | String | – | **Required** |
| 7 | 載重組合 · 當 "bAUTOLIVELOADCOMB": true 時 / 組合 1: "COMB_1" / 組合 2 或 3: "COMB_2_3" | `"COMBMETHOD"` | String | – | **Required** |
| 8 | Standard Load Case Data(General, `LOADMODEL`="STANDER") | `"LCDATA_STANDARD"` | Object | – | Required |
| 9 | Special Load Case Data(General, `LOADMODEL`="SPECAIL") | `"LCDATA_SPECIAL"` | Object | – | Required |
| 10 | CS 454 Assessment Data(General, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2") | `"LCDATA_ALLMODE"` | Object | – | Required |
| 11 | Standard Load Case Data(Optimization, `bAUTOOPTIMIZE`=true & `LOADMODEL`="STANDER") | `"LCDATA_STANDARD_OPTI"` | Object | – | Required |
| 12 | Special Load Case Data(Optimization, `LOADMODEL`="SPECAIL") | `"LCDATA_SPECIAL_OPTI"` | Object | – | Required |
| 13 | CS 454 Assessment Data(Optimization, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2") | `"LCDATA_ALLMODE_OPTI"` | Object | – | Required |

**LCDATA_STANDARD (`LOADMODEL`="STANDER"，General Load 時的代表範例)**

| No. | 說明 | Key | 值類型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | 載重效應(`"INDEPEND"`) | `"LOADINGEFFECT"` | String | Required |
| 2 | 子載重狀況 | `"SUBLOADDATA"` | Array [Object] | Required |
| (1) | └ 比例係數 | `SUBLOADDATA[].SCALEFACTOR` | Number | Required |
| (2) | └ 加載車道數 | `SUBLOADDATA[].NUMLOADEDLANE` | Integer | Required |
| (3) | └ 車輛名稱 | `SUBLOADDATA[].VEHICLE_NAME` | String | Required |
| (4) | └ 選定車道 | `SUBLOADDATA[].SELECTEDLANES` | Array [String] | Required |
| (5) | └ HB 跨兩車道(`STARDD_LANE_1`/`STARDD_LANE_2`) | `SUBLOADDATA[].STRAD_LANE` | Array [Object] | Required |

> ⚠️ 2026-08-25 確認：舊文檔遺漏了 `LOADMODEL` 的第 4 個值 `"ALL_MODE_2"`，並完全遺漏了 `LCDATA_STANDARD`/`LCDATA_SPECIAL`/`LCDATA_ALLMODE` 的全部下級字段，以及 Moving Load Optimization 專用的 3 個物件（`LCDATA_STANDARD_OPTI`/`LCDATA_SPECIAL_OPTI`/`LCDATA_ALLMODE_OPTI`）。原文本身是一篇涵蓋 4 個 Load Model × General/Optimization 2 種模式 = 接近 8 種組合的大型文章（與 SECT/TDMT 原則相同），因此僅記載最具代表性的 `LCDATA_STANDARD` 的全部字段，其餘 5 個物件整理為下方彙總表 — 全部字段請參考原文 [Moving Load Cases - BS](https://support.midasuser.com/hc/en-us/articles/35961459443737)。

| 物件 | 使用條件 | 主要字段 |
| --- | --- | --- |
| `LCDATA_SPECIAL` | General, `LOADMODEL`="SPECAIL" | `VEHICLE_NAME`(標准車輛)·`SPECIAL_VIHICLE_NAME`(特殊車輛)·`SELECTEDLANES`·`STRAD_LANE`(均為 String/Array[String]/Array[Object], Required) |
| `LCDATA_ALLMODE` | General, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2" | 與 `LCDATA_SPECIAL` 相同的 4 個字段 + `REMAINING_LANE`(Array[String], 僅限 ALL_MODE_1) |
| `LCDATA_STANDARD_OPTI` | Optimization, `LOADMODEL`="STANDER" | `LOADINGEFFECT` + `OPTI_BASE`(`MINVEHLDIST`/`ASSIGN_LANE`/`NUMLOADEDLANES`) + `OPTI_VEHICLE_BASE`(Array, `VEHICLE_TYPE`"VL"/"VC"·`VEHICLE_NAME`·`SCALE_FACTOR`) |
| `LCDATA_SPECIAL_OPTI` | Optimization, `LOADMODEL`="SPECAIL" | `VEHICLE_NAME`·`SPECIAL_VIHICLE_NAME` + `OPTI_BASE`(同上 3 個字段) |
| `LCDATA_ALLMODE_OPTI` | Optimization, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2" | 與 `LCDATA_SPECIAL_OPTI` 相同 + `REMAINING_LANE`(僅限 ALL_MODE_1) |

### Python 範例

```python
result = mv_post("MVLDbs", {
    "1": {
        "LCNAME": "MV_BS_Standard",
        "DESC": "",
        "bAUTOOPTIMIZE": False,
        "LOADMODEL": "STANDER",
        "bAUTOLIVELOADCOMB": True,
        "DGNCOMBFACTORTYPE": "ULTIMATE",
        "COMBMETHOD": "COMB_1",
        "LCDATA_STANDARD": {
            "LOADINGEFFECT": "INDEPEND",
            "SUBLOADDATA": [
                {
                    "SCALEFACTOR": 1,
                    "NUMLOADEDLANE": 4,
                    "VEHICLE_NAME": "BS_(BD21)_HA&HB(Auto)",
                    "SELECTEDLANES": ["LL_01", "LL_02", "LL_03", "LL_04"],
                    "STRAD_LANE": [
                        {"STARDD_LANE_1": "LL_03", "STARDD_LANE_2": "LL_04"}
                    ],
                }
            ],
        },
    }
})
print(result)
```

---

## 16. /db/MVLDeu – Moving Load Cases – Eurocode（移動載重狀況 – Eurocode）<a id="db-mvldeu"></a>

> Eurocode (EN 1991-2) 移動載重狀況。支持 5 種 Load Model 類型（`TYPE_LOADMODEL`），且每種類型都支持 **General Load** / **Moving Load Optimization**（`OPT_AUTO_OPTIMIZE`）兩種輸入模式。

**Input URI:** `{base url}/db/MVLDeu`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body – LM 1 / FLM 1 / Footbridge (TYPE_LOADMODEL = 1, General Load)

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_Case1",
      "OPT_AUTO_OPTIMIZE": false,
      "TYPE_LOADMODEL": 1,
      "DESC": "",
      "VHLNAME1": "EU_(R)_LoadModel1",
      "VHLNAME2": "EU_(FF)_Uniformload(Road)",
      "OPT_LEADING": false,
      "SLN_LIST": ["LL_01", "LL_02"],
      "SRA_LIST": ["LL_04"],
      "FLN_LIST": ["LL_03"]
    }
  }
}
```

### Request Body – LM 2/3/4, FLM 2/3/4, Permit Truck (TYPE_LOADMODEL = 2, General Load)

```json
{
  "Assign": {
    "2": {
      "LCNAME": "MV_Case2",
      "OPT_AUTO_OPTIMIZE": false,
      "TYPE_LOADMODEL": 2,
      "DESC": "",
      "OPT_COMB": 1,
      "OPT_LEADING": true,
      "SUB_LOAD_LIST": [
        {
          "TYPE": 2,
          "NAME": "EU_(FF)_ConcentratedLoad",
          "SCALE_FACTOR": 1,
          "MIN_LOAD_LANE_TYPE": 1,
          "MAX_LOAD_LANE_TYPE": 4,
          "SLN_LIST": ["LL_01", "LL_02", "LL_03", "LL_04"]
        }
      ]
    }
  }
}
```

### Request Body – LM 1 & 3 Multi (TYPE_LOADMODEL = 3, General Load)

```json
{
  "Assign": {
    "3": {
      "LCNAME": "MV_Case3",
      "OPT_AUTO_OPTIMIZE": false,
      "TYPE_LOADMODEL": 3,
      "DESC": "",
      "VHLNAME1": "EU_(R)_LoadModel1",
      "VHLNAME2": "UD_LoadModel3",
      "OPT_LEADING": false,
      "SLN_LIST": ["LL_01", "LL_02"],
      "SRA_LIST": ["LL_04"]
    }
  }
}
```

### Request Body – LM 1 & 3 Multi (Straddling) (TYPE_LOADMODEL = 4, General Load)

```json
{
  "Assign": {
    "4": {
      "LCNAME": "MV_Case4",
      "OPT_AUTO_OPTIMIZE": false,
      "TYPE_LOADMODEL": 4,
      "DESC": "",
      "VHLNAME1": "EU_(R)_LoadModel1",
      "VHLNAME2": "EU_(R)_LoadModel3(UKNA)_SOV250_Auto",
      "OPT_LEADING": false,
      "SLN_LIST": ["LL_01", "LL_03", "LL_04"],
      "SRA_LIST": ["LL_02"],
      "STL_LIST": [
        {"NAME1": "LL_03", "NAME2": "LL_04"}
      ]
    }
  }
}
```

### Request Body – Railway Bridge (TYPE_LOADMODEL = 5, General Load)

```json
{
  "Assign": {
    "5": {
      "LCNAME": "MV_Case5",
      "OPT_AUTO_OPTIMIZE": false,
      "TYPE_LOADMODEL": 5,
      "DESC": "",
      "OPT_COMB": 1,
      "SCALE_FACTOR1": 0.8,
      "SCALE_FACTOR2": 0.7,
      "SCALE_FACTOR3": 0.6,
      "OPT_PSI_FACTOR": false,
      "MULTI_FACTOR1": 1,
      "MULTI_FACTOR2": 1,
      "MULTI_FACTOR3": 0.75,
      "SUB_LOAD_LIST": [
        {
          "TYPE": 2,
          "NAME": "EU_(RFL)_HSLMB",
          "SCALE_FACTOR": 1,
          "MIN_LOAD_LANE_TYPE": 1,
          "MAX_LOAD_LANE_TYPE": 4,
          "SLN_LIST": ["LL_01", "LL_02", "LL_03", "LL_04"]
        }
      ]
    }
  }
}
```

### Request Body – Moving Load Optimization (OPT_AUTO_OPTIMIZE = true, 例：LM 1)

```json
{
  "Assign": {
    "6": {
      "LCNAME": "MV_Case6",
      "OPT_AUTO_OPTIMIZE": true,
      "TYPE_LOADMODEL": 1,
      "DESC": "",
      "VHLNAME1": "EU_(R)_LoadModel1",
      "VHLNAME2": "EU_(FF)_Uniformload(Road)",
      "OPT_LEADING": false,
      "MINVHLDIST": 1,
      "OPTIMIZE_LANE_NAME": "LL_01",
      "LOADEDLANE": 3,
      "SLN_LIST": ["LL_01", "LL_03", "LL_04"]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 選擇載重模型 · LM 1, FLM 1 / Footbridge: 1 · LM 2,3,4 / FLM 2,3,4 / Footbridge / Permit Truck : 2 · LM 1 & 3 Multi: 3 · LM 1 & 3 Multi (Straddling): 4 · Railway Bridge: 5 ¹⁾ | `"TYPE_LOADMODEL"` | Integer | – | **Required** |
| 4 | 移動載重優化 · General Load: false · Moving Load Optimization: true | `"OPT_AUTO_OPTIMIZE"` | Boolean | false | Optional |
| 5 | 忽略 ψ(1) 係數 | `"OPT_LEADING"` | Boolean | – | Required (LM1/3/4, General·Optimization) |
| 6 | 載重狀況 – 車輛 | `"VHLNAME1"` | String | – | Required (LM1/3/4) |
| 7 | 載重狀況 – 人行道 | `"VHLNAME2"` | String | – | Optional (LM1) / Required (LM3/4, Optimization) |
| 8 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 選定車道 | `"SLN_LIST"` | Array[String] | – | **Required** |
| 9 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 剩餘區域 | `"SRA_LIST"` | Array[String] | – | **Required** |
| 10 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 人行道車道 · 用于 LM 1, FLM 1 / Footbridge | `"FLN_LIST"` | Array[String] | – | **Required** |
| 11 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 跨車道 · 用于 LM 1 & 3 Multi (Straddling) · 以物件形式輸入資料 | `"STL_LIST"` | Array[Object] | – | **Required** |
| 12 | 載重效應 (Combined: `0` / Independent: `1`) | `"OPT_COMB"` | String | – | Required (LM2/5) |
| 13 | 子載重狀況 — `(1)` 車輛載重類型 ²⁾ `"TYPE"`, `(2)` 名稱 `"NAME"`, `(3)` 比例係數 `"SCALE_FACTOR"`, `(4)` 最小加載車道數 `"MIN_LOAD_LANE_TYPE"`, `(5)` 最大加載車道數 `"MAX_LOAD_LANE_TYPE"`, `(6)` 選定車道 `"SLN_LIST"` | `"SUB_LOAD_LIST"` | Array[Object] | – | Required (LM2/5, General) |
| 14 | 忽略 ψ1 係數 | `"OPT_PSI_FACTOR"` | Boolean | – | Required (LM5) |
| 15 | 車道 1/2/3+ 的 ψ1 係數 | `"SCALE_FACTOR1"/"SCALE_FACTOR2"/"SCALE_FACTOR3"` | Number | – | Required (LM5) |
| 16 | 車道 1/2/3+ 的多車道折減係數 | `"MULTI_FACTOR1"/"MULTI_FACTOR2"/"MULTI_FACTOR3"` | Number | – | Required (LM5) |
| 17 | 車輛最小間距 | `"MINVHLDIST"` | Number | – | Required (Optimization) |
| 18 | 分配車道 | `"OPTIMIZE_LANE_NAME"` | String | – | Required (Optimization) |
| 19 | [Moving Load Optimization - (LM 1, FLM 1 / Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 加載車道數 | `"LOADEDLANE"` | Integer | – | **Required** |
| 20 | 最小/最大車輛數 | `"MIN_NUM_VHL"/"MAX_NUM_VHL"` | Integer | – | Required (Optimization, LM2/5) |
| 21 | [Moving Load Optimization - (LM 2,3,4 / FLM 2,3,4 / Footbridge / Permit Truck)] 子載重狀況 · 以物件形式輸入資料 | `"OPTIMIZE_LIST"` | Array[Object] | – | **Required** |

> ¹⁾ TYPE_LOADMODEL:  
> 1 = LM 1, FLM 1 / Footbridge  
> 2 = LM 2, 3, 4 / FLM 2, 3, 4 / Footbridge / Permit Truck  
> 3 = LM 1 & 3 Multi  
> 4 = LM 1 & 3 Multi (Straddling)  
> 5 = Railway Bridge
>
> ²⁾ 車輛載重類型(`"TYPE"`)：Vehicle Class = `1`（Eurocode 中不使用）/ Vehicle Load = `2`（Eurocode 固定值）

### Python 範例

```python
result = mv_post("MVLDeu", {
    "1": {
        "LCNAME": "MV_Case1",
        "OPT_AUTO_OPTIMIZE": False,
        "TYPE_LOADMODEL": 1,
        "DESC": "",
        "VHLNAME1": "EU_(R)_LoadModel1",
        "VHLNAME2": "EU_(FF)_Uniformload(Road)",
        "OPT_LEADING": False,
        "SLN_LIST": ["LL_01", "LL_02"],
        "SRA_LIST": ["LL_04"],
        "FLN_LIST": ["LL_03"],
    }
})
print(result)
```

---

## 17. /db/MVLDpl – Moving Load Cases – Poland（移動載重狀況 – 波蘭）<a id="db-mvldpl"></a>

> Poland 移動載重狀況。支持 3 種 Load Model（Vehicle S、Vehicle K、Military）。

**Input URI:** `{base url}/db/MVLDpl`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV1",
      "DESC": "",
      "LOAD_MODEL": 1,
      "bAUTO_OPTIMIZE": false,
      "bPERMIT_LOAD": false,
      "DEFAULT": {
        "COMB_OPTION": "INDEPENDENT",
        "SUB_LOAD_DATAS": [
          {
            "VEHICLE_NAME": "VehicleS",
            "SCALE_FACTOR": 1,
            "MIN_LOADED_LANE": 1,
            "MAX_LOADED_LANE": 2,
            "LANE_NAMES": ["L1", "L2"]
          }
        ]
      }
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 移動載重優化 · General Load: false · Moving Load Optimization: true | `"bAUTO_OPTIMIZE"` | Boolean | false | Optional |
| 4 | 許可車輛載重狀況 · General Load: false · Permit Vehicle: true | `"bPERMIT_LOAD"` | Boolean | false | Optional |
| 5 | 載重模型 (1=Vehicle S/2S/Permit, 2=Vehicle K, 3=Military) | `"LOAD_MODEL"` | Integer | – | Required |
| **General Load(`bAUTO_OPTIMIZE`=false, `bPERMIT_LOAD`=false)** | | | | | |
| 6 | 子載重狀況 | `"DEFAULT"` | Object | – | Required |
| **Vehicle S/2S/Permit(LOAD_MODEL=1)** | | | | | |
| (1) | 載重效應(`"COMBINED"`/`"INDEPENDENT"`) | `DEFAULT.COMB_OPTION` | String | – | Required |
| (2) | 子載重資料 | `DEFAULT.SUB_LOAD_DATAS` | Array[Object] | – | Required |
| (2-i) | └ 車輛名稱 | `SUB_LOAD_DATAS[].VEHICLE_NAME` | String | – | Required |
| (2-ii) | └ 比例係數 | `SUB_LOAD_DATAS[].SCALE_FACTOR` | Number | – | Required |
| (2-iii) | └ 最小加載車道數 | `SUB_LOAD_DATAS[].MIN_LOADED_LANE` | Integer | – | Required |
| (2-iv) | └ 最大加載車道數 | `SUB_LOAD_DATAS[].MAX_LOADED_LANE` | Integer | – | Required |
| (2-v) | └ 選定車道 | `SUB_LOAD_DATAS[].LANE_NAMES` | Array[String] | – | Required |
| **Vehicle K/Military(LOAD_MODEL=2/3)** | | | | | |
| (1) | 車輛名稱 | `DEFAULT.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | 子載重資料 | `DEFAULT.SUB_LOAD_DATAS` | Array[Object] | – | Required |
| (2-i) | └ 選定車道 | `SUB_LOAD_DATAS[].LANE_NAMES` | Array[String] | – | Required |
| **Moving Load Optimization(`bAUTO_OPTIMIZE`=true)** | | | | | |
| 6 | 子載重狀況 | `"AUTO_OPTIMIZE"` | Object | – | Required |
| **Vehicle S/2S(LOAD_MODEL=1)** | | | | | |
| (1) | 車輛最小間距 | `AUTO_OPTIMIZE.MIN_VEHL_DIST` | Number | – | Required |
| (2) | 加載車道 | `AUTO_OPTIMIZE.LANE_NAME` | String | – | Required |
| (3) | 最小車輛數 | `AUTO_OPTIMIZE.MIN_NUM_VEHICLE` | Integer | – | Required |
| (4) | 最大車輛數 | `AUTO_OPTIMIZE.MAX_NUM_VEHICLE` | Integer | – | Required |
| (5) | 載重效應(`"COMBINED"`/`"INDEPENDENT"`) | `AUTO_OPTIMIZE.COMB_OPTION` | String | – | Required |
| (6) | 子載重狀況 | `AUTO_OPTIMIZE.OPTIMIZE_ITEMS` | Array[Object] | – | Required |
| (6-i) | └ 車輛類型(`"VL"`/`"VC"`) | `OPTIMIZE_ITEMS[].VEHICLE_TYPE` | String | – | Required |
| (6-ii) | └ 車輛名稱 | `OPTIMIZE_ITEMS[].VEHICLE_NAME` | String | – | Required |
| (6-iii) | └ 比例係數 | `OPTIMIZE_ITEMS[].SCALE_FACTOR` | Number | – | Required |
| **Vehicle K/Military(LOAD_MODEL=2/3)** | | | | | |
| (1) | 車輛名稱 | `AUTO_OPTIMIZE.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | 車輛最小間距 | `AUTO_OPTIMIZE.MIN_VEHL_DIST` | Number | – | Required |
| (3) | 加載車道 | `AUTO_OPTIMIZE.LANE_NAME` | String | – | Required |
| (4) | 加載車道數 | `AUTO_OPTIMIZE.NUM_LOADED_LANES` | Integer | – | Required |
| **Load Case for Permit Vehicle(`bPERMIT_LOAD`=true)** | | | | | |
| 5 | 許可車輛 | `"PERMIT_LOAD"` | Object | – | Required |
| (1) | 車輛名稱 | `PERMIT_LOAD.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | 參考車道 | `PERMIT_LOAD.REF_LANE` | String | – | Required |
| (3) | 偏心 | `PERMIT_LOAD.ECC` | Number | – | Required |
| (4) | 比例係數 | `PERMIT_LOAD.SCALE_FACTOR` | Number | – | Required |

> ⚠️ 2026-08-25 確認：舊文檔連 General Load（`DEFAULT`）的下級字段都沒有列入表中，只在範例中有所暗示，而 Moving Load Optimization（`AUTO_OPTIMIZE`）和 Permit Vehicle（`PERMIT_LOAD`）物件則完全遺漏。已依據原文 [Moving Load Cases - Poland](https://support.midasuser.com/hc/en-us/articles/35961922701209) 全面補充。

### Python 範例

```python
result = mv_post("MVLDpl", {
    "1": {
        "LCNAME": "MV_PL_VehicleS",
        "DESC": "",
        "LOAD_MODEL": 1,
        "bAUTO_OPTIMIZE": False,
        "bPERMIT_LOAD": False,
        "DEFAULT": {
            "COMB_OPTION": "INDEPENDENT",
            "SUB_LOAD_DATAS": [
                {
                    "VEHICLE_NAME": "VehicleS",
                    "SCALE_FACTOR": 1,
                    "MIN_LOADED_LANE": 1,
                    "MAX_LOADED_LANE": 2,
                    "LANE_NAMES": ["L1", "L2"],
                }
            ],
        },
    }
})
print(result)

# Moving Load Optimization (Vehicle K)
mv_post("MVLDpl", {
    "2": {
        "LCNAME": "MV_PL_Opt_VehicleK",
        "DESC": "",
        "LOAD_MODEL": 2,
        "bAUTO_OPTIMIZE": True,
        "bPERMIT_LOAD": False,
        "AUTO_OPTIMIZE": {
            "VEHICLE_LOAD_NAME": "VehicleK",
            "MIN_VEHL_DIST": 1,
            "LANE_NAME": "L1",
            "NUM_LOADED_LANES": 2,
        },
    }
})

# Load Case for Permit Vehicle
mv_post("MVLDpl", {
    "3": {
        "LCNAME": "MV_PL_Permit",
        "DESC": "",
        "LOAD_MODEL": 1,
        "bAUTO_OPTIMIZE": False,
        "bPERMIT_LOAD": True,
        "PERMIT_LOAD": {
            "VEHICLE_LOAD_NAME": "UD_PermitTruck",
            "REF_LANE": "L1",
            "ECC": 1.2,
            "SCALE_FACTOR": 1,
        },
    }
})
```

---

## 18. /db/MVLDtr – Moving Load Cases – Transverse（移動載重狀況 – 橫向）<a id="db-mvldtr"></a>

> Transverse 移動載重規範專用的載重狀況。

**Input URI:** `{base url}/db/MVLDtr`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "LCNAME": "MV_Case1",
      "DESC": "",
      "MVHL_NAME": "Trans",
      "SCALEFACTOR": 1,
      "LLAN_NAME": "LL_01",
      "NUM_LANE": 3,
      "ITEMS": [1, 1, 0.9, 0.75]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 載重狀況名稱 | `"LCNAME"` | String | – | Required |
| 2 | 說明 | `"DESC"` | String | `""` | Optional |
| 3 | 車輛名稱 | `"MVHL_NAME"` | String | – | Required |
| 4 | 比例係數 | `"SCALEFACTOR"` | Number | – | Required |
| 5 | 線車道 | `"LLAN_NAME"` | String | – | Required |
| 6 | 加載車道數 | `"NUM_LANE"` | Integer | – | Required |
| 7 | 係數 · 長度: NUM_LANE + 1 | `"ITEMS"` | Array[Number] | – | **Required** |

### Python 範例

```python
result = mv_post("MVLDtr", {
    "1": {
        "LCNAME": "MV_Trans_1",
        "DESC": "",
        "MVHL_NAME": "Trans",
        "SCALEFACTOR": 1,
        "LLAN_NAME": "LL_01",
        "NUM_LANE": 3,
        "ITEMS": [1, 1, 0.9, 0.75],
    }
})
print(result)
```

---

## 19. /db/CRGR – Concurrent Reaction Group（同時反力組）<a id="db-crgr"></a>

> 定義移動載重分析時同時提取反力的結構群組。

**Input URI:** `{base url}/db/CRGR`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "GROUPS": ["Main3", "Main4", "Main5"]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 結構群組名稱 | `"GROUPS"` | Array[String] | – | Required |

### Python 範例

```python
result = mv_post("CRGR", {
    "1": {"GROUPS": ["Main3", "Main4", "Main5"]},
    "2": {"GROUPS": ["Pier1", "Pier2"]},
})
print(result)
```

---

## 20. /db/CJFG – Concurrent Joint Force Group（同時節點力組）<a id="db-cjfg"></a>

> 定義移動載重分析時同時提取節點力的結構群組。

**Input URI:** `{base url}/db/CJFG`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

### Request Body

```json
{
  "Assign": {
    "1": {
      "GROUPS": ["Main1", "Main2", "Main3", "Main4"]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 結構群組名稱 | `"GROUPS"` | Array[String] | – | Required |

### Python 範例

```python
result = mv_post("CJFG", {
    "1": {"GROUPS": ["Main1", "Main2", "Main3", "Main4"]},
})
print(result)
```

---

## 21. /db/MVHC – Vehicle Classes（車輛類别）<a id="db-mvhc"></a>

> 將多輛車輛歸為一個類别，在 Moving Load Case 中作為組使用。

**Input URI:** `{base url}/db/MVHC`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用的移動載重規範：AASHTO Standard, AASHTO LRFD, PENNDOT, Canada, Australia, Russia, Korea, KSCE-LSD15, China, Taiwan

### Request Body

```json
{
  "Assign": {
    "1": {
      "VEHICLE_CLS_NAME": "VCN1",
      "VEHICLE_LD_NAMES": ["DB-18"]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 車輛類别名稱 | `"VEHICLE_CLS_NAME"` | String | – | Required |
| 2 | 選定車輛列表 | `"VEHICLE_LD_NAMES"` | Array[String] | – | Required |

### Python 範例

```python
result = mv_post("MVHC", {
    "1": {
        "VEHICLE_CLS_NAME": "Heavy_Trucks",
        "VEHICLE_LD_NAMES": ["DB-18", "DB-24", "HL-93TRK"],
    }
})
print(result)
```

---

## 22. /db/SINF – Plate Element for Influence Surface（影響面板單元）<a id="db-sinf"></a>

> 指定用于影響面（Influence Surface）分析的板單元列表。

**Input URI:** `{base url}/db/SINF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：AASHTO Standard, AASHTO LRFD, PENNDOT, Canada, BS, Eurocode, South Africa, Korea, KSCE-LSD15, China, Taiwan

### Request Body

```json
{
  "Assign": {
    "1": {
      "ELEM_LISTS": [438, 439, 444, 462, 463]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 已分配單元列表 | `"ELEM_LISTS"` | Array[Integer] | – | Required |

### Python 範例

```python
result = mv_post("SINF", {
    "1": {"ELEM_LISTS": [438, 439, 440, 441, 442, 443, 444]},
})
print(result)
```

---

## 23. /db/MLSP – Lane Support – Negative Moments at Interior Piers（車道支承 – 中間墩處負彎矩）<a id="db-mlsp"></a>

> 指定連續橋中間支點處負(-)彎矩的車道支承位置。

**Input URI:** `{base url}/db/MLSP`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：AASHTO Standard, AASHTO LRFD, PENNDOT, Korea, Taiwan

### Request Body – Auto Input

```json
{
  "Assign": {
    "1": {
      "TYPE": "AutoInput",
      "GROUP_NAME": "CrossBeam"
    }
  }
}
```

### Request Body – User Input (Beam)

```json
{
  "Assign": {
    "1": {
      "TYPE": "UserInput",
      "ELEMENT_NO": 179,
      "ELEMENT_TYPE": "BEAM",
      "POSITION": "Both"
    },
    "2": {
      "TYPE": "UserInput",
      "ELEMENT_NO": 180,
      "ELEMENT_TYPE": "BEAM",
      "POSITION": "End-I"
    }
  }
}
```

### Request Body – User Input (Plate)

```json
{
  "Assign": {
    "1": {
      "TYPE": "UserInput",
      "ELEMENT_NO": 540,
      "ELEMENT_TYPE": "PLATE"
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 輸入類型（`"AutoInput"` / `"UserInput"`）¹⁾ | `"TYPE"` | String | – | Required |
| 2 | 結構群組名稱 · 僅限 "Auto Input" | `"GROUP_NAME"` | String | – | **Required** |
| 3 | 單元 ID | `"ELEMENT_NO"` | Integer | – | **Required** |
| 4 | 單元類型 · 梁: "BEAM" · 板: "PLATE" | `"ELEMENT_TYPE"` | String | – | **Required** |
| 5 | 支承位置 · 僅限 "BEAM" / 兩端: "Both" / I 端: "End-I" / J 端: "End-J" | `"POSITION"` | String | – | **Required** |

> ⚠️ 官方 Specifications 表將 `TYPE` 的值寫為 `"Auto Input"`，但同一文章的請求範例為 `"AutoInput"`·`"UserInput"`。采用了範例的寫法。

> ¹⁾ AutoInput 僅 AASHTO LRFD 可用

### Python 範例

```python
# Auto Input (AASHTO LRFD 전용)
result = mv_post("MLSP", {
    "1": {
        "TYPE": "AutoInput",
        "GROUP_NAME": "CrossBeam",
    }
})

# User Input (Beam Element)
result2 = mv_post("MLSP", {
    "1": {"TYPE": "UserInput", "ELEMENT_NO": 179, "ELEMENT_TYPE": "BEAM", "POSITION": "Both"},
    "2": {"TYPE": "UserInput", "ELEMENT_NO": 180, "ELEMENT_TYPE": "BEAM", "POSITION": "End-I"},
    "3": {"TYPE": "UserInput", "ELEMENT_NO": 540, "ELEMENT_TYPE": "PLATE"},
})
print(result, result2)
```

---

## 24. /db/MLSR – Lane Support – Reactions at Interior Piers（車道支承 – 中間墩處反力）<a id="db-mlsr"></a>

> 指定連續橋中間支點處反力的車道支承節點。

**Input URI:** `{base url}/db/MLSR`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：AASHTO LRFD, PENNDOT

### Request Body

```json
{
  "Assign": {
    "60":  {"NODE": 0},
    "201": {"NODE": 0},
    "202": {"NODE": 0},
    "203": {"NODE": 0}
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 固定值: 0 | `"NODE"` | Integer | – | **Required** |

> **注意：** `"Assign"` 物件的鍵值為支承節點 ID，值 `{"NODE": 0}` 為固定值。

### Python 範例

```python
# 내측 지점부 절점 60, 201, 202 지정
result = mv_post("MLSR", {
    "60":  {"NODE": 0},
    "201": {"NODE": 0},
    "202": {"NODE": 0},
})
print(result)
```

---

## 25. /db/DYLA – Dynamic Load Allowance（動力載重增大係數）<a id="db-dyla"></a>

> 按結構群組設置衝擊係數（Dynamic Load Allowance, IM）。

**Input URI:** `{base url}/db/DYLA`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：AASHTO LRFD, PENNDOT, KSCE-LSD15

### Request Body

```json
{
  "Assign": {
    "1": {
      "FACTOR": 15,
      "ITEMS": ["Main4", "Main5", "Main6"]
    },
    "2": {
      "FACTOR": 10,
      "ITEMS": ["Main1", "Main2", "Main7"]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 衝擊係數 (%) | `"FACTOR"` | Number | – | Required |
| 2 | 選定結構群組列表 | `"ITEMS"` | Array[String] | – | Required |

### Python 範例

```python
result = mv_post("DYLA", {
    "1": {"FACTOR": 33, "ITEMS": ["Deck_Joints"]},
    "2": {"FACTOR": 25, "ITEMS": ["All_Other_Components"]},
    "3": {"FACTOR": 15, "ITEMS": ["Fatigue"]},
})
print(result)
```

---

## 26. /db/IMPF – Additional Impact Factor（附加衝擊係數）<a id="db-impf"></a>

> 按車道、按單元類型設置附加衝擊係數或有效跨徑長度。

**Input URI:** `{base url}/db/IMPF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：Korea

### Request Body – Line Lane (Impact Factor)

```json
{
  "Assign": {
    "82": {
      "ITEMS": [
        {
          "ID": 1,
          "LANE_TYPE": "LINE",
          "LANE_NAME": "LL_01",
          "FACT_TYPE": "IMPACT_FACT",
          "FACTOR": 0.3
        }
      ]
    }
  }
}
```

### Request Body – Line Lane (Effective Span Length – Auto Calculation)

```json
{
  "Assign": {
    "163": {
      "ITEMS": [
        {
          "ID": 1,
          "LANE_TYPE": "LINE",
          "LANE_NAME": "LL_01",
          "ELEMTYPE": "BEAM",
          "FACT_TYPE": "EFF_SPAN_LEN_AUTO",
          "FACTOR": 0,
          "PARTS": [true, true, true, true, true],
          "COMPONENTS": [true, true, true, true, true, true, false, false]
        }
      ]
    }
  }
}
```

### Request Body – Surface Lane

```json
{
  "Assign": {
    "527": {
      "ITEMS": [
        {
          "ID": 1,
          "LANE_TYPE": "SURFACE",
          "LANE_NAME": "SL_01",
          "FACT_TYPE": "IMPACT_FACT",
          "FACTOR": 0.3
        }
      ]
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 附加衝擊係數項 | `"ITEMS"` | Array[Object] | – | Required |

**Line Lane / Surface Lane (Impact Factor, Effective Span Length – User Input)**

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 序號 | `"ID"` | Integer | Required |
| 2 | 車道類型（`"LINE"` / `"SURFACE"`） | `"LANE_TYPE"` | String | Required |
| 3 | 車道名稱 | `"LANE_NAME"` | String | Required |
| 4 | 係數類型（`"IMPACT_FACT"` / `"EFF_SPAN_LEN_USER"`） | `"FACT_TYPE"` | String | Required |
| 5 | 係數 | `"FACTOR"` | Number | Required |

**Line Lane (Effective Span Length – Auto Calculation)**

| No. | 說明 | Key | 值類型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 序號 | `"ID"` | Integer | Required |
| 2 | 車道類型：`"LINE"` | `"LANE_TYPE"` | String | Required |
| 3 | 車道名稱 | `"LANE_NAME"` | String | Required |
| 4 | 單元類型（`"BEAM"` / `"TRUSS"` / `"PLATE"`） | `"ELEMTYPE"` | String | Required |
| 5 | 係數類型：`"EFF_SPAN_LEN_AUTO"` | `"FACT_TYPE"` | String | Required |
| 6 | Parts (Beam: [i, 1/4, 1/2, 3/4, j] / Plate: [cent, i, j, k, l]) | `"PARTS"` | Array[Boolean] | Required（僅 Beam/Plate — ⚠️ Truss 範例中沒有 `PARTS` 字段，2026-08-25 確認） |
| 7 | Components (Beam: [My_max, My_min, Mz_max, Mz_min, Fx_max, Fx_min] / Truss: [Max, Min] / Plate: [Mxx_max, Mxx_min, Myy_max, Myy_min, Fxx_max, Fxx_min, Fyy_max, Fyy_min]) | `"COMPONENTS"` | Array[Boolean] | Required |

### Python 範例

```python
# 보 요소 자동 유효 경간 길이 계산
result = mv_post("IMPF", {
    "163": {
        "ITEMS": [
            {
                "ID": 1,
                "LANE_TYPE": "LINE",
                "LANE_NAME": "LL_01",
                "ELEMTYPE": "BEAM",
                "FACT_TYPE": "EFF_SPAN_LEN_AUTO",
                "FACTOR": 0,
                "PARTS": [True, True, True, True, True],
                "COMPONENTS": [True, True, True, True, True, True, False, False],
            }
        ]
    }
})
print(result)
```

<!-- om-fields:35963359844889 -->
**OM 原文補充字段 — Additional Impact Factor ([35963359844889](https://support.midasuser.com/hc/en-us/articles/35963359844889))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Impact Factor · Insert the data as an object | `"ITEM"` | Array [Object] | - | **Required** |

<!-- /om-fields -->


---

## 27. /db/DYFG – Railway Dynamic Factor（鐵路動力係數）<a id="db-dyfg"></a>

> 將基于 Eurocode 的鐵路動力係數(φ)應用于整個模型。

**Input URI:** `{base url}/db/DYFG`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：Eurocode

### Request Body – Auto Input

```json
{
  "Assign": {
    "1": {
      "INPUT_TYPE": 0,
      "LENGTH": 12,
      "MAINTAIN_TYPE": 0,
      "OPT_REDUCE_EFF": true,
      "HEIGHT_COVER": 1
    }
  }
}
```

### Request Body – User Input

```json
{
  "Assign": {
    "1": {
      "INPUT_TYPE": 1,
      "DYN_FACTOR": 1.2611627362707665
    }
  }
}
```

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 輸入類型 · Auto Input: 0 · User Input: 1 | `"INPUT_TYPE"` | Integer | – | **Required** |
| 2 | 特徵長度 (Lφ) | `"LENGTH"` | Number | – | **Required** |
| 3 | 軌道維護質量 · 精心維護: 0 · 標准維護: 1 | `"MAINTAIN_TYPE"` | Integer | – | **Required** |
| 4 | 考慮動力效應折減 | `"OPT_REDUCE_EFF"` | Boolean | false | Optional |
| 5 | 覆土高度 (h) · 當 "OPT_REDUCE_EFF": true 時 | `"HEIGHT_COVER"` | Number | – | **Required** |
| 6 | 動力係數 (φ) · 當 "INPUT_TYPE": 1 時 | `"DYN_FACTOR"` | Number | – | **Required** |

### Python 範例

```python
# Auto Input (전체 모델)
result = mv_post("DYFG", {
    "1": {
        "INPUT_TYPE": 0,
        "LENGTH": 12,
        "MAINTAIN_TYPE": 0,
        "OPT_REDUCE_EFF": True,
        "HEIGHT_COVER": 1,
    }
})
print(result)
```

---

## 28. /db/DYNF – Railway Dynamic Factor by Element（按單元的鐵路動力係數）<a id="db-dynf"></a>

> 將基于 Eurocode 的鐵路動力係數(φ)按單元應用。  
> 與 DYFG 結構相同，但 `"Assign"` 的鍵值為單元 ID。

**Input URI:** `{base url}/db/DYNF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用規範：Eurocode

### Request Body – Auto Input

```json
{
  "Assign": {
    "249": {
      "INPUT_TYPE": 0,
      "LENGTH": 12,
      "MAINTAIN_TYPE": 1,
      "OPT_REDUCE_EFF": true,
      "HEIGHT_COVER": 1
    }
  }
}
```

### Request Body – User Input

```json
{
  "Assign": {
    "88": {
      "INPUT_TYPE": 1,
      "DYN_FACTOR": 1.3
    }
  }
}
```

### 參數

與 DYFG 參數結構相同。`"Assign"` 的鍵值為各單元 ID。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 輸入類型 · Auto Input: 0 · User Input: 1 | `"INPUT_TYPE"` | Integer | – | **Required** |
| 2 | 特徵長度 (Lφ) | `"LENGTH"` | Number | – | **Required** |
| 3 | 軌道維護質量 · 精心維護: 0 · 標准維護: 1 | `"MAINTAIN_TYPE"` | Integer | – | **Required** |
| 4 | 考慮動力效應折減 | `"OPT_REDUCE_EFF"` | Boolean | false | Optional |
| 5 | 覆土高度 (h) · 當 "OPT_REDUCE_EFF": true 時 | `"HEIGHT_COVER"` | Number | – | **Required** |
| 6 | 動力係數 (φ) · 當 "INPUT_TYPE": 1 時 | `"DYN_FACTOR"` | Number | – | **Required** |

### Python 範例

```python
# 요소별 Auto Input
result = mv_post("DYNF", {
    "249": {
        "INPUT_TYPE": 0,
        "LENGTH": 12,
        "MAINTAIN_TYPE": 1,
        "OPT_REDUCE_EFF": True,
        "HEIGHT_COVER": 1,
    },
    "88": {
        "INPUT_TYPE": 1,
        "DYN_FACTOR": 1.3,
    },
})
print(result)
```

---

## 29. /db/MLTT – Lane Support – All Forces/Moments – Element（車道支承 – 所有內力/彎矩 – 單元）<a id="db-mltt"></a>

> 指定針對所有構件內力/彎矩的車道支承單元（Truss·Beam·Plate）。`"Assign"` 的鍵為單元 ID。（2026-11-30 官方新增）

**Input URI:** `{base url}/db/MLTT`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - Element ↗](https://support.midasuser.com/hc/en-us/articles/64860263518361)

> 官方請求範例分為兩種情形：Moving Load Code 為 AASHTO LRFD 或 New Zealand 時（無 `RF`），以及 PENNDOT 時（含 `RF`）。

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵值物件（字典）。每個屬性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 單元類型範圍：以 Assign 鍵為 ID 的單元的類型 · Truss: "TRUSS" · Beam: "BEAM" · Plate: "PLATE" | `"TYPE"` | string (enum) | - | **Required** |
| 2 | 折減係數 · 90%: 0 · 100%: 1 當 Moving Load Code = PENNDOT 時 | `"RF"` | integer (enum) | - | Optional |

### Request Body

**Moving Load Code: AASHTO LRFD or New Zealand**

```json
{
  "Assign": {
    "101": { "TYPE": "BEAM" },
    "102": { "TYPE": "BEAM" },
    "201": { "TYPE": "PLATE" }
  }
}
```

**Moving Load Code: PENNDOT**

```json
{
  "Assign": {
    "101": { "TYPE": "BEAM", "RF": 0 },
    "102": { "TYPE": "BEAM", "RF": 1 },
    "201": { "TYPE": "PLATE", "RF": 0 }
  }
}
```

### Response Body (GET)

```json
{
  "MLTT": {
    "101": { "TYPE": "BEAM" },
    "102": { "TYPE": "BEAM" },
    "201": { "TYPE": "PLATE" }
  }
}
```

### Python 範例

```python
# 요소 101, 102(Beam), 201(Plate)를 차선 지지 요소로 지정 (AASHTO LRFD)
result = mv_post("MLTT", {
    "101": {"TYPE": "BEAM"},
    "102": {"TYPE": "BEAM"},
    "201": {"TYPE": "PLATE"},
})
print(result)
```

---

## 30. /db/MLTT-ELNK – Lane Support – All Forces/Moments – Elastic Link（車道支承 – 所有內力/彎矩 – 彈性連結）<a id="db-mltt-elnk"></a>

> 指定針對所有構件內力/彎矩的車道支承彈性連結（Elastic Link）。`"Assign"` 的鍵為 Elastic Link ID。（2026-11-30 官方新增）

**Input URI:** `{base url}/db/MLTT-ELNK`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - Elastic Link ↗](https://support.midasuser.com/hc/en-us/articles/64860301094553)

> GET 回應的頂層鍵與 URI 不同，為 `"MLTT_ELNK"`（下劃線）（官方 Response 範例）。

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵值物件（字典）。每個屬性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 目標類型 · "ELASTIC LINK" | `"TYPE"` | string (enum) | - | Optional |
| 2 | 折減係數 · 90%: 0 · 100%: 1 當 Moving Load Code = PENNDOT 時 | `"RF"` | integer (enum) | - | Optional |

### Request Body

**Moving Load Code: AASHTO LRFD or New Zealand**

```json
{
  "Assign": {
    "1": { "TYPE": "ELASTIC LINK" },
    "2": { "TYPE": "ELASTIC LINK" }
  }
}
```

**Moving Load Code: PENNDOT**

```json
{
  "Assign": {
    "1": { "TYPE": "ELASTIC LINK", "RF": 0 },
    "2": { "TYPE": "ELASTIC LINK", "RF": 1 }
  }
}
```

### Response Body (GET)

```json
{
  "MLTT_ELNK": {
    "1": { "TYPE": "ELASTIC LINK" },
    "2": { "TYPE": "ELASTIC LINK" }
  }
}
```

### Python 範例

```python
# Elastic Link 1, 2를 차선 지지 링크로 지정 (PENNDOT, 감소계수 지정)
result = mv_post("MLTT-ELNK", {
    "1": {"TYPE": "ELASTIC LINK", "RF": 0},
    "2": {"TYPE": "ELASTIC LINK", "RF": 1},
})
print(result)
```

---

## 31. /db/MLTT-NLNK – Lane Support – All Forces/Moments – General Link（車道支承 – 所有內力/彎矩 – 一般連接）<a id="db-mltt-nlnk"></a>

> 指定針對所有構件內力/彎矩的車道支承一般連接（General Link）。`"Assign"` 的鍵為 General Link ID。（2026-11-30 官方新增）

**Input URI:** `{base url}/db/MLTT-NLNK`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - General Link ↗](https://support.midasuser.com/hc/en-us/articles/64860304634009)

### 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鍵值物件（字典）。每個屬性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 目標類型 · "GENERAL LINK" | `"TYPE"` | string (enum) | - | Optional |
| 2 | 折減係數 · 90%: 0 · 100%: 1 當 Moving Load Code = PENNDOT 時 | `"RF"` | integer (enum) | - | Optional |

### Request Body

**Moving Load Code: AASHTO LRFD or New Zealand**

```json
{
  "Assign": {
    "1": { "TYPE": "GENERAL LINK" },
    "2": { "TYPE": "GENERAL LINK" }
  }
}
```

**Moving Load Code: PENNDOT**

```json
{
  "Assign": {
    "1": { "TYPE": "GENERAL LINK", "RF": 0 },
    "2": { "TYPE": "GENERAL LINK", "RF": 1 }
  }
}
```

### Response Body (GET)

> GET 回應的頂層鍵與 URI 不同，為 `"MLTT_NLNK"`（下劃線）（官方 Response 範例）。

```json
{
  "MLTT_NLNK": {
    "1": { "TYPE": "GENERAL LINK" },
    "2": { "TYPE": "GENERAL LINK" }
  }
}
```

### Python 範例

```python
# General Link 1, 2를 차선 지지 링크로 지정 (AASHTO LRFD)
result = mv_post("MLTT-NLNK", {
    "1": {"TYPE": "GENERAL LINK"},
    "2": {"TYPE": "GENERAL LINK"},
})
print(result)
```

---

## 移動載重建模工作流範例<a id="workflow-example"></a>

> 橋梁移動載重分析的完整設置順序（以 KSCE-LSD15 為准）

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "<YOUR_MAPI_KEY>",
}

def post(ep, assign):
    r = requests.post(f"{BASE_URL}/db/{ep}", headers=HEADERS, json={"Assign": assign})
    r.raise_for_status()
    print(f"  ✓ {ep}: {r.status_code}")
    return r.json()

# Step 1: 이동하중 코드 설정
post("MVCD", {"1": {"CODE": "KSCE-LSD15"}})

# Step 2: 차선 정의 (Lane Element 방식)
post("LLAN", {
    "1": {
        "COMMON": {
            "LL_NAME": "LL_01", "LOAD_DIST": "LANE", "GROUP_NAME": "",
            "SKEW_START": 0, "SKEW_END": 0, "MOVING": "BOTH",
            "WHEEL_SPACE": 1.8, "WIDTH": 3, "OPT_AUTO_LANE": True, "ALLOW_WIDTH": 3,
        },
        "LANE_ITEMS": [
            {"ELEM": i, "ECC": -1.5} for i in range(1, 11)
        ],
    },
    "2": {
        "COMMON": {
            "LL_NAME": "LL_02", "LOAD_DIST": "LANE", "GROUP_NAME": "",
            "SKEW_START": 0, "SKEW_END": 0, "MOVING": "BOTH",
            "WHEEL_SPACE": 1.8, "WIDTH": 3, "OPT_AUTO_LANE": True, "ALLOW_WIDTH": 3,
        },
        "LANE_ITEMS": [
            {"ELEM": i, "ECC": 1.5} for i in range(1, 11)
        ],
    },
})

# Step 3: 차량 정의 (KSCE-LSD15 표준 차량 — MVLD_CODE 13 + VEH_KSCE_LSD15 스키마 사용)
post("MVHL", {
    "1": {
        "MVLD_CODE": 13, "VEHICLE_LOAD_NAME": "KL-510FTG",
        "VEHICLE_LOAD_NUM": 1, "VEHICLE_TYPE_NAME": "KL-510FTG",
        "STANDARD_CODE": "KSCE-LSD15",
        "VEH_KSCE_LSD15": {
            "LOAD_TYPE": 0, "DYN_LOAD_ALLOWANCE": 15,
            "LENGTH_LANE": 0, "LENGTH_LANE_USER": 0, "CONVERT_DIST_LOAD": False,
            "POINT_ITEMS": [
                {"POINT_LOAD": 38.4, "POINT_DIST": 3.6},
                {"POINT_LOAD": 108, "POINT_DIST": 1.2},
                {"POINT_LOAD": 108, "POINT_DIST": 7.2},
                {"POINT_LOAD": 153.6, "POINT_DIST": 0},
            ],
        },
    }
})

# Step 4: 이동하중 케이스 정의
post("MVLD", {
    "1": {
        "LCNAME": "MV_KSCE_1", "DESC": "", "TYPE": 0,
        "DEFAULT": {
            "SCALE_FACTORS": [1, 0.9, 0.8, 0.7, 0.65, 0.65],
            "COMB_OPTION": "COMBINED",
            "LANE_FACTOR_TYPE": 1,
            "SUB_LOAD_DATAS": [{
                "VEHICLE_TYPE": "VL", "VEHICLE_NAME": "KL-510FTG",
                "SCALE_FACTOR": 1, "MIN_LOADED_LANE": 1, "MAX_LOADED_LANE": 2,
                "LANE_NAMES": ["LL_01", "LL_02"],
            }],
        },
    }
})

# Step 5: 충격 계수 설정 (AASHTO LRFD 사용 시)
# post("DYLA", {"1": {"FACTOR": 33, "ITEMS": ["Deck"]}})

print("이동하중 모델링 완료!")
```
