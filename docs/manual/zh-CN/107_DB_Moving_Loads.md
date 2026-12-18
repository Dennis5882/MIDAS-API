# 107. DB – Moving Loads（移动荷载）

> **非官方参考译文**，原文为 [107_DB_Moving_Loads.md](../107_DB_Moving_Loads.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX（移动荷载仅限 Civil NX） **Base URL：** `https://moa-engineers.midasit.com:443/civil` **认证：** 所有请求都必须带 `MAPI-Key: <key>` 请求头 **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

> ⚠️ **本节所有端点仅限 MIDAS Civil NX。**

---

## 目录<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [/db/MVCD](#db-mvcd) | 移动荷载规范 |
| 2 | [/db/LLAN](#db-llan) | 线车道 |
| 3 | [/db/LLANch](#db-llanch) | 线车道 – 中国 |
| 4 | [/db/LLANid](#db-llanid) | 线车道 – 印度 |
| 5 | [/db/LLANtr](#db-llantr) | 线车道 – 横向 |
| 6 | [/db/LLANop](#db-llanop) | 线车道 – 移动荷载优化 |
| 7 | [/db/SLAN](#db-slan) | 面车道 |
| 8 | [/db/SLANch](#db-slanch) | 面车道 – 中国 |
| 9 | [/db/SLANop](#db-slanop) | 面车道 – 移动荷载优化 |
| 10 | [/db/MVHL](#db-mvhl) | 车辆（AASHTO / LRFD / Canada / BS / Eurocode / Korea 等） |
| 11 | [/db/MVHLtr](#db-mvhltr) | 车辆 – 横向 |
| 12 | [/db/MVLD](#db-mvld) | 移动荷载工况 |
| 13 | [/db/MVLDch](#db-mvldch) | 移动荷载工况 – 中国 |
| 14 | [/db/MVLDid](#db-mvldid) | 移动荷载工况 – 印度 |
| 15 | [/db/MVLDbs](#db-mvldbs) | 移动荷载工况 – BS |
| 16 | [/db/MVLDeu](#db-mvldeu) | 移动荷载工况 – Eurocode |
| 17 | [/db/MVLDpl](#db-mvldpl) | 移动荷载工况 – 波兰 |
| 18 | [/db/MVLDtr](#db-mvldtr) | 移动荷载工况 – 横向 |
| 19 | [/db/CRGR](#db-crgr) | 同时反力组 |
| 20 | [/db/CJFG](#db-cjfg) | 同时节点力组 |
| 21 | [/db/MVHC](#db-mvhc) | 车辆类别 |
| 22 | [/db/SINF](#db-sinf) | 影响面板单元 |
| 23 | [/db/MLSP](#db-mlsp) | 车道支承 – 中间墩处负弯矩 |
| 24 | [/db/MLSR](#db-mlsr) | 车道支承 – 中间墩处反力 |
| 25 | [/db/DYLA](#db-dyla) | 动力荷载增大系数 |
| 26 | [/db/IMPF](#db-impf) | 附加冲击系数 |
| 27 | [/db/DYFG](#db-dyfg) | 铁路动力系数 |
| 28 | [/db/DYNF](#db-dynf) | 按单元的铁路动力系数 |
| 29 | [/db/MLTT](#db-mltt) | 车道支承 – 所有内力/弯矩 – 单元 |
| 30 | [/db/MLTT-ELNK](#db-mltt-elnk) | 车道支承 – 所有内力/弯矩 – 弹性连接 |
| 31 | [/db/MLTT-NLNK](#db-mltt-nlnk) | 车道支承 – 所有内力/弯矩 – 一般连接 |

---

## 通用 Python 辅助函数<a id="python-helpers"></a>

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

## 1. /db/MVCD – Moving Load Code（移动荷载规范）<a id="db-mvcd"></a>

> 设置移动荷载分析所采用的设计规范。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Moving Load Code ¹⁾ | `"CODE"` | String | – | Required |

**¹⁾ Moving Load Code 取值表**

| 规范 | CODE 值 |
|-----------|---------|
| KSCE-LSD15（韩国） | `"KSCE-LSD15"` |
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

### Python 示例

```python
# 이동하중 코드를 KSCE-LSD15로 설정
result = mv_post("MVCD", {
    "1": {"CODE": "KSCE-LSD15"}
})
print(result)
```

---

## 2. /db/LLAN – Traffic Line Lanes（线车道）<a id="db-llan"></a>

> 定义基于桥梁主梁单元（Beam Element）的车道移动路径。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 线车道名称 | `"LL_NAME"` | String | – | Required |
| 2 | 车道宽度 ¹⁾ | `"WIDTH"` | Number | – | Required |
| 3 | 轮距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 4 | 横向车道优化 ²⁾ | `"OPT_AUTO_LANE"` | Boolean | false | Optional |
| 5 | 优化允许宽度 ²⁾ | `"ALLOW_WIDTH"` | Number | – | Optional |
| 6 | 荷载分布 · 车道单元: "LANE" · 横梁: "CROSS" | `"LOAD_DIST"` | String | – | **Required** |
| 7 | 结构组名称 ³⁾ | `"GROUP_NAME"` | String | Blank- | Optional |
| 8 | 起始斜交角 ³⁾ | `"SKEW_START"` | Number | 0 | Optional |
| 9 | 终止斜交角 ³⁾ | `"SKEW_END"` | Number | 0 | Optional |
| 10 | 移动方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 双向: "BOTH" | `"MOVING"` | String | – | **Required** |

> ¹⁾ 仅对 Eurocode、Australia、Poland、BS、Russia、South Africa 有效  
> ²⁾ Taiwan 不可用  
> ³⁾ 仅当 Load Distribution 为 Cross Beam 时使用

### Parameters – LANE_ITEMS（各规范的附加字段）

| 规范 | 附加 Key | 说明 |
|------|----------|------|
| KSCE-LSD15, Canada, BS, Russia, South Africa | `"ECC"` | 偏心（可选） |
| Korea, AASHTO Standard, Taiwan | `"ECC"`, `"FACT"`, `"SPAN_START"` | ECC·冲击系数·跨径起点 |
| AASHTO LRFD | `"ECC"`, `"SPAN_START"`, `"CENT_F"` | ECC·跨径起点·离心力系数 |
| PENNDOT | `"ECC"`, `"SPAN_START"` | ECC·跨径起点 |
| Eurocode | `"ECC"`, `"ECCEN_VERT_LOAD"` | ECC·考虑超高的竖向偏心 |
| Australia, Poland | `"ECC"`, `"SPAN_START"` | ECC·跨径起点 |

### Python 示例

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
**OM 原文补充字段 — Traffic Line Lanes ([35955170613273](https://support.midasuser.com/hc/en-us/articles/35955170613273))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 3. /db/LLANch – Traffic Line Lanes – China（线车道 – 中国）<a id="db-llanch"></a>

> China 规范的线车道移动路径。另行指定中国城市桥梁、公路桥的冲击系数。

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

与 LLAN COMMON 结构相同（`"LL_NAME"`, `"LOAD_DIST"`, `"MOVING"` 等）

### Parameters – LANE_ITEMS

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 单元号 | `"ELEM"` | Integer | – | Required |
| 2 | 偏心 | `"ECC"` | Number | 0 | Optional |
| 3 | 跨径长度 | `"SPAN"` | Number | 0 | Optional |
| 4 | 跨径起点 | `"SPAN_START"` | Boolean | false | Optional |
| 5 | 比例系数 | `"SCALE_FACTOR"` | Number | 0 | Optional |

### Python 示例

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
**OM 原文补充字段 — Traffic Line Lanes - China ([35955208713241](https://support.midasuser.com/hc/en-us/articles/35955208713241))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 4. /db/LLANid – Traffic Line Lanes – India（线车道 – 印度）<a id="db-llanid"></a>

> India (IRC) 规范的车道。以 IF/CDA 或跨径长度方式指定冲击系数。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 单元号 | `"ELEM"` | Integer | – | Required |
| 2 | 偏心 | `"ECC"` | Number | 0 | Optional |
| 3 | 选项 · IF/CDA: 0 · 跨径长度: 1 | `"IMPACT_SPAN"` | Integer | 0 | Optional |
| 4 | 比例系数 · 当 "IMPACT_SPAN": 0 时 | `"IMPACT_FACTOR"` | Number | 0 | Optional |
| 5 | 跨径长度 · 当 "IMPACT_SPAN": 1 时 | `"SPAN"` | Number | 0 | Optional |

### Python 示例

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
**OM 原文补充字段 — Traffic Line Lanes - India ([35955251576089](https://support.midasuser.com/hc/en-us/articles/35955251576089))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ELEMS`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 5. /db/LLANtr – Traffic Line Lanes – Transverse（线车道 – 横向）<a id="db-llantr"></a>

> 用于 Transverse 移动荷载规范的车道。仅定义各单元的荷载系数。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 线车道名称 | `"LL_NAME"` | String | – | Required |
| 2 | 车道项 · 以对象形式输入数据 | `"LANE_ITEMS"` | Array[Object] | – | **Required** |
| (1) | 单元 ID | `"ELEM"` | Integer | – | Required |
| (2) | 系数 | `"FACTOR"` | Number | – | Required |

### Python 示例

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
**OM 原文补充字段 — Traffic Line Lanes - Transverse ([35955355080217](https://support.midasuser.com/hc/en-us/articles/35955355080217))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ELEMS`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 6. /db/LLANop – Traffic Line Lanes – Moving Load Optimization（线车道 – 移动荷载优化）<a id="db-llanop"></a>

> 移动荷载优化（Moving Load Optimization）专用的车道定义。  
> 在车道宽度范围内自动搜索最优位置。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 线车道名称 | `"LL_NAME"` | String | – | Required |
| 2 | 荷载分布 · 车道单元: "LANE" · 横梁: "CROSS" | `"LOAD_DIST"` | String | – | **Required** |
| 3 | 结构组名称 ²⁾ | `"GROUP_NAME"` | String | `""` | Optional |
| 4 | 起始斜交角 ²⁾ | `"SKEW_START"` | Number | 0 | Optional |
| 5 | 终止斜交角 ²⁾ | `"SKEW_END"` | Number | 0 | Optional |
| 6 | 移动方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 双向: "BOTH" | `"MOVING"` | String | – | **Required** |
| 7 | 优化车道 | `"OPTIM_WIDTH"` | Number | – | **Required** |
| 8 | 车道宽度 | `"LANE_WIDTH"` | Number | – | Required |
| 9 | 偏移类型（生成分析车道） · 车道数: 0 · 距中心线偏移: 1 | `"OFFSET_TYPE"` | Integer | – | **Required** |
| 10 | 划分数（车道数） · 当 "OFFSET_TYPE": 0 时 | `"DIVIDE_NUM"` | Integer | 1 | Optional |
| 11 | 分析车道偏移 · 当 "OFFSET_TYPE": 1 时 | `"ANAL_LANE_OFFSET"` | Number | 1 | Optional |
| 12 | 轮距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 13 | 边距 | `"MARGIN"` | Number | 0 | Optional |
| 14 | 车道项 · 以对象形式输入数据 | `"LANE_ITEMS"` | Array[Object] | – | **Required** |

### Python 示例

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
**OM 原文补充字段 — Traffic Line Lanes - Moving Load Optimizaion ([35955410961689](https://support.midasuser.com/hc/en-us/articles/35955410961689))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | Use Straddling Lane Type ¹⁾ | `"OPT_STRADD"` | Boolean | false | Optional |
| (3) | [China] Span length | `"SPAN"` | Number | 0 | Optional |
| (5) | Scale Factor | `"SCALE_FACTOR"` | Number | 0 | Optional |

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 7. /db/SLAN – Traffic Surface Lanes（面车道）<a id="db-slan"></a>

> 基于板单元（Plate Element）的面车道移动路径。以节点为基准定义车道路径。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 面车道名称 | `"NAME"` | String | – | Required |
| 2 | 车道宽度 | `"WIDTH"` | Number | – | Required |
| 3 | 轮距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 4 | 起始斜交角 | `"SKEW_START"` | Number | 0 | Optional |
| 5 | 终止斜交角 | `"SKEW_END"` | Number | 0 | Optional |
| 6 | 横向车道优化 ¹⁾ | `"bOPTIMIZE"` | Boolean | false | Optional |
| 7 | 优化允许宽度 ¹⁾ | `"ALLOW_WIDTH"` | Number | 0 | Optional |
| 8 | 移动方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 双向: "BOTH" | `"MV_DIR"` | String | – | **Required** |
| 9 | 序号（唯一） | `"SEQ"` | Integer | 1 | Optional |
| 10 | 车道项 · 以对象形式输入数据 | `"LANE_ITEMS"` | Array[Object] | – | **Required** |

> ¹⁾ India、Taiwan 不可用

### Parameters – LANE_ITEMS（各规范的附加字段）

| 规范 | 附加 Key | 说明 |
|------|----------|------|
| KSCE-LSD15, Canada, BS, Russia, South Africa | `"NODE"`, `"OFFSET"` | 节点·偏心 |
| Korea, AASHTO Standard, Taiwan | `"NODE"`, `"OFFSET"`, `"IMPACT_FACTOR"`, `"bSPAN_START"` | +冲击系数·跨径起点 |
| AASHTO LRFD | `"NODE"`, `"OFFSET"`, `"bSPAN_START"`, `"CENTRI_FORCE"` | +跨径起点·离心力系数 |
| PENNDOT, Australia, Poland | `"NODE"`, `"OFFSET"`, `"bSPAN_START"` | +跨径起点 |
| India | `"NODE"`, `"OFFSET"`, `"IMPACT_SPAN_TYPE"`, `"IMPACT_FACTOR_INDIA"`, `"SPAN_LENGTH"` | 按冲击方式分支 |
| Eurocode | `"NODE"`, `"OFFSET"`, `"ECCEN_VERT_LOAD"` | +考虑超高的竖向偏心 |

### Python 示例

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

## 8. /db/SLANch – Traffic Surface Lanes – China（面车道 – 中国）<a id="db-slanch"></a>

> China 规范的面车道。为每个节点另行指定跨径长度（`SPAN_LENGTH`）。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 节点号 | `"NODE"` | Integer | – | Required |
| 2 | 至车道中心的偏移距离 | `"OFFSET"` | Number | 0 | Optional |
| 3 | 跨径长度 | `"SPAN_LENGTH"` | Number | 0 | Optional |

### Python 示例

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
**OM 原文补充字段 — Traffic Surface Lanes - China ([35956917206425](https://support.midasuser.com/hc/en-us/articles/35956917206425))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | Sequence Number (Unique) | `"SEQ"` | Integer | 1 | Optional |

<!-- /om-fields -->


---

## 9. /db/SLANop – Traffic Surface Lanes – Moving Load Optimization（面车道 – 移动荷载优化）<a id="db-slanop"></a>

> 移动荷载优化专用的面车道。在车道宽度范围内搜索最优位置。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 面车道名称 | `"LANE_NAME"` | String | – | **Required** |
| 2 | 起始斜交角 | `"SKEW_START"` | Number | 0 | Optional |
| 3 | 终止斜交角 | `"SKEW_END"` | Number | 0 | Optional |
| 4 | 移动方向 · 正向: "FORWARD" · 反向: "BACKWARD" · 双向: "BOTH" | `"MOVING"` | String | – | **Required** |
| 5 | 优化车道 | `"OPTIMIZE_WIDTH"` | Number | – | **Required** |
| 6 | 车道宽度 | `"LANE_WIDTH"` | Number | – | Required |
| 7 | 轮距 | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 8 | 边距 | `"MARGIN"` | Number | 0 | Optional |
| 9 | 偏移类型（生成分析车道） · 车道数: 0 · 距中心线偏移: 1 | `"OFFSET_TYPE"` | Integer | – | **Required** |
| 10 | 划分数（车道数） · 当 "OFFSET_TYPE": 0 时 | `"DIVIDE_NUM"` | Integer | 1 | Optional |
| 11 | 分析车道偏移 · 当 "OFFSET_TYPE": 1 时 | `"ANALYSIS_LANE_OFFSET"` | Number | 1 | Optional |
| 12 | 车道项 · 以对象形式输入数据 | `"ITEMS"` | Array[Object] | – | **Required** |
| (1) | 节点 Key | `"NODE_KEY"` | Integer | – | Required |
| (2) | 偏移 | `"OFFSET"` | Number | 0 | Optional |
| (3) | 冲击系数 / 离心力 | `"FACTOR"` / `"CENT_F"` | Number | 0 | Optional |
| (4) | 跨径起点 | `"SPAN_START"` | Boolean | false | Optional |

> ⚠️ 官方 Specifications 表将 `MARGIN` 的必填栏写为 `Optional9`。视为笔误，按 `Optional` 记录。

### Python 示例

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
**OM 原文补充字段 — Traffic Surface Lanes - Moving Load Optimization ([35956982840473](https://support.midasuser.com/hc/en-us/articles/35956982840473))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | Use Straddling Lane Type ¹⁾ | `"OPT_STRADD"` | Boolean | false | Optional |
| 13 | [China] Lane Items · Insert the data as an object | `"CHINA_ITEMS"` | Array [Object] | - | **Required** |
| (3) | Span Length | `"SPAN_LENGTH"` | Number | 0 | Optional |

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`LANE_ID`

<!-- /om-fields -->


---

## 10. /db/MVHL – Vehicles（车辆）<a id="db-mvhl"></a>

> 定义移动荷载车辆。通过 `STANDARD_CODE` 字段区分设计规范，同时支持预定义车辆（`VEHICLE_TYPE_NAME`）和用户定义车辆（`USER_LOAD_TYPE`）。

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

Taiwan（`MVLD_CODE: 4`）使用 `VEH_DEFAULT`。标准车辆以 `STANDARD_CODE: "CNS"` 和车辆名称定义，用户定义车辆以 `USER_LOAD_TYPE`、`VEH_DEFAULT`、`LOAD_ITEMS` 定义。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 功能名称 · Taiwan: 4 | `"MVLD_CODE"` | Integer | - | **Required** |
| 2 | 车辆荷载名称 | `"VEHICLE_LOAD_NAME"` | String | - | **Required** |
| 3 | 车辆荷载编号 · 标准: 1 · 用户定义: 2 | `"VEHICLE_LOAD_NUM"` | Integer | - | **Required** |
| 4 | 车辆类型名称 ¹⁾ | `"VEHICLE_TYPE_NAME"` | String | - | **Required** |
| 5 | 标准规范 ¹⁾ | `"STANDARD_CODE"` | String | - | **Required** |
| 6 | 用户定义荷载类型 · Truck/Lane: "Truck/Lane" · Train: "Train Load" ²⁾ | `"USER_LOAD_TYPE"` | String | - | **Required** |
|  | **用户定义车辆 - Truck/Lane** |  |  |  |  |
| 7 | 车辆 | `"VEH_DEFAULT"` | Object | - | **Required** |
| (1) | └ 均布荷载 | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| (2) | └ 构件内力用轴重 | `"PL"` | Number | 0 | Optional |
| (3) | └ 弯矩用轴重 | `"PLM"` | Number | 0 | Optional |
| (4) | └ 剪力用轴重 | `"PLV"` | Number | 0 | Optional |
| (5) | └ 附加离心力 | `"CENT_F"` | Boolean | false | Optional |
| 8 | 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| (1) | └ 荷载 | `"POINT_LOAD"` | Number | - | **Required** |
| (2) | └ 间距 | `"POINT_DIST"` | Number | - | **Required** |
|  | **用户定义车辆 - Train** |  |  |  |  |
| 7 | 车辆 | `"VEH_DEFAULT"` | Object | - | **Required** |
| (1) | └ 分布荷载 - dW1 | `"W1"` | Number | 0 | Optional |
| (2) | └ 间距 - dD1 | `"D1"` | Number | 0 | Optional |
| (3) | └ 分布荷载 - dW2 | `"W2"` | Number | 0 | Optional |
| (4) | └ 间距 - dD2 | `"D2"` | Number | 0 | Optional |
| 8 | 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| (1) | └ 荷载 | `"POINT_LOAD"` | Number | - | **Required** |
| (2) | └ 间距 | `"POINT_DIST"` | Number | - | **Required** |

#### ¹⁾ Standard Code 与 Vehicle Type Name — Taiwan

| No. | Standard Code | Vehicle Type Name |
| --- | --- | --- |
| 1 | Taiwan · `"CNS"` | `"HS20-44(MS18)"` · `"HS15-44(MS13.5)"` · `"H20-44(M18)"` · `"H15-44(M13.5)"` · `"H10-44(M9)"` · `"HS-20-44(MS18)"` · `"HS-15-44(MS13.5)"` · `"H-20-44(M18)"` · `"H-15-44(M13.5)"` · `"H-10-44(M9)"` · `"C-AML"` |

> ²⁾ ⚠️ 官方 Specifications 表将 Train 的值写为 `"Train Load"`（含空格），而官方 Request Examples 的「Vehicle - User Defined」使用 `"USER_LOAD_TYPE": "TrainLoad"`（无空格）（en-us、ko 正文一致，2026-12-03 确认）。表格保留原文写法，请依据示例优先原则，在请求中参考使用 `"TrainLoad"`。

### Parameters – 通用

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Moving Load Code (Integer) | `"MVLD_CODE"` | Integer | – | Required |
| 2 | 车辆荷载名称 | `"VEHICLE_LOAD_NAME"` | String | – | **Required** |
| 3 | 车辆荷载编号 | `"VEHICLE_LOAD_NUM"` | Integer | – | Required |
| 4 | 车辆类型名称 | `"VEHICLE_TYPE_NAME"` | String | – | Required |
| 5 | 标准规范 ¹⁾ | `"STANDARD_CODE"` | String | – | Required |
| 6 | 用户定义荷载类型 | `"USER_LOAD_TYPE"` | String | – | Optional |
| 7 | Default Parameters | `"VEH_DEFAULT"` | Object | – | Required |
| 8 | 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array[Object] | – | Optional |

> ¹⁾ STANDARD_CODE 主要取值：`"AASHTO-STD"`, `"AASHTO-LRFD"`, `"KS-RB"`, `"KS2005"`, `"KSCE-LSD15"`, `"BS"`, `"EUROCODE"`, `"CANADA"`, `"AUSTRALIA"`, `"CHINA"`, `"INDIA"`, `"CNS"`(Taiwan), `"POLAND"`, `"RUSSIA"`, `"SOUTH_AFRICA"`

### Parameters – VEH_DEFAULT（通用字段）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 均布荷载 | `"UNIFORM_LOAD"` | Number | – | Optional |
| 2 | 动力荷载增大系数 (%) | `"DYN_LOAD_ALLOWANCE"` | Number | – | Optional |
| 3 | 宽度 1 (W1) | `"W1"` | Number | – | Optional |
| 4 | 宽度 2 (W2) | `"W2"` | Number | – | Optional |
| 5 | 距离 1 (D1) | `"D1"` | Number | – | Optional |
| 6 | 距离 2 (D2) | `"D2"` | Number | – | Optional |
| 7 | [用户定义车辆 - Truck/Lane] 构件内力用轴重 | `"PL"` | Number | – | Optional |
| 8 | [用户定义车辆 - Truck/Lane] 弯矩用轴重 | `"PLM"` | Number | – | Optional |
| 9 | [用户定义车辆 - Truck/Lane] 剪力用轴重 | `"PLV"` | Number | – | Optional |
| 10 | 附加离心力 | `"CENT_F"` | Boolean | false | Optional |

### Parameters – LOAD_ITEMS（用户定义车辆）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 集中荷载 | `"POINT_LOAD"` | Number | – | Required |
| 2 | 集中荷载间距 | `"POINT_DIST"` | Number | – | Required |

### Parameters – VEH_KSCE_LSD15（仅限 `STANDARD_CODE: "KSCE-LSD15"`）

- **Source**: [Vehicles - KSCE-LSD15](https://support.midasuser.com/hc/en-us/articles/35958367637273-Vehicles-KSCE-LSD15)

> ℹ️ **2026-07-30 更新。** 当 `STANDARD_CODE` 为 `"KSCE-LSD15"` 时，使用此专用对象代替 `VEH_DEFAULT`（该对象仅记载于官方手册的单独文章「Vehicles - KSCE-LSD15」中，旧版本曾遗漏）。官方 Specifications 表中，必填/选填会因 5 种情形（标准车辆 Standard、用户定义 Truck/Lane（1st·2nd Model）、Train、Lane）而不同，因此下表以 JSON Schema 为准汇总了全部字段 — 实际是否必填取决于 `USER_LOAD_TYPE`/`LENGTH_LANE` 的组合，请参考示例。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [标准车辆] 荷载类型 · 仅限 "KL-510LNE" / 设计荷载的 75%: 0 / 设计荷载的 25%: 1 ¹⁾ | `"LOAD_TYPE"` | Integer | `0` | Optional |
| 2 | 车道加载长度 | `"LOADED_LENGTH"` | Number | `60` | Optional |
| 3 | 不超过加载长度的分布荷载 | `"W1"` | Number | `12.7` | Optional |
| 4 | 超过加载长度的分布荷载 | `"W2"` | Number | `12.7` | Optional |
| 5 | [用户定义车辆 - Train] 间距 - dD1 | `"D1"` | Number | `0` | Optional |
| 6 | [用户定义车辆 - Train] 间距 - dD2 | `"D2"` | Number | `0` | Optional |
| 7 | 计算 W2 分布荷载的指数 | `"EXP"` | Number | `0.1` | Optional |
| 8 | 动力荷载增大系数 (%) | `"DYN_LOAD_ALLOWANCE"` | Number | `0` | Optional |
| 9 | 车道荷载长度 · `0`=第 1 模型 / `1`=第 2 模型 | `"LENGTH_LANE"` | Integer | — | Required |
| 10 | [标准车辆] 车道荷载长度（用户） · 当 "LENGTH_LANE": 0 时 | `"LENGTH_LANE_USER"` | Number | `0` | Optional |
| 11 | 将集中荷载转换为分布荷载 | `"CONVERT_DIST_LOAD"` | Boolean | `false` | Optional |
| 12 | [用户定义车辆 - Lane] 均布荷载数量 · N: N-1 | `"UNIFORM_LOAD_NUM"` | Number | `0` | Optional |
| 13 | [用户定义车辆 - Lane] 距离 | `"UNIFORM_LOAD_DIST"` | Number | `0` | Optional |
| 14 | [用户定义车辆 - Lane] 均布荷载 | `"UNIFORM_LOAD_W"` | Number | — | **Required** |
| 15 | [用户定义车辆 - Lane] 均布荷载长度 | `"UNIFORM_LOAD_LOAD_LENGTH_L"` | Number | — | **Required** |
| 16 | 定义轴重 · 以对象形式输入数据 | `"POINT_ITEMS"` | Array [Object] | — | Required |
| 16-1 | └ 荷载(Load) | `POINT_ITEMS[].POINT_LOAD` | Number | — | Required |
| 16-2 | └ 间距(Spacing) | `POINT_ITEMS[].POINT_DIST` | Number | — | Required |
| 16-3 | └ 等效均布换算长度 — 当 `CONVERT_DIST_LOAD: true` 时 | `POINT_ITEMS[].POINT_DIST2` | Number | `0` | Optional |

> ¹⁾ 官方 Specifications 表称 `LOAD_TYPE` 仅用于 `"KL-510LNE"`，但官方 Request Examples 的 `KL-510TRK`、`KL-510FTG` 标准车辆示例中同样包含 `"LOAD_TYPE": 0`。该字段本身在所有标准车辆请求中均会携带（默认值 `0`），而值 `1`（设计荷载的 25%）实际有意义的似乎只有 `KL-510LNE` — 依据 CLAUDE.md 原则，以示例为准。

**请求示例 — 标准车辆（Standard）**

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

**请求示例 — 用户定义（User Defined）Truck/Lane**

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

### Parameters – 各国专用 VEH_XX 对象<a id="parameters-veh-xx"></a>

> ⚠️ **2026-08-25 确认。** 旧文档曾写成 `VEH_DEFAULT` 通用于所有 `STANDARD_CODE`，但实际上只有 AASHTO Standard/LRFD、PENNDOT、Korea(KS-RB)、Taiwan 这 5 个规范使用 `VEH_DEFAULT`，其余国家各自使用专用对象（`VEH_CA`/`VEH_BS`/`VEH_EUROCODE`/`VEH_AU`/ `VEH_PL`/`VEH_RU`/`VEH_ZA`/`VEH_CN`/`VEH_IN`）（与 KSCE-LSD15 的 `VEH_KSCE_LSD15` 模式相同）。下面补充各国 Schema。Canada/Australia/South Africa/China/Poland 记载全部子模式；BS/Eurocode/Russia/India 的原文本身非常庞大（多个标准、10 个以上子模式混杂），因此只记载代表模式（与 SECT/TDMT 相同的「代表示例」原则）— 全部子模式请参考各文档的原文链接。

**VEH_CA (Canada, `STANDARD_CODE: "CANADA"`)** — [原文](https://support.midasuser.com/hc/en-us/articles/35957455014041)

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 标准车辆通用 | | | | | |
| 1 | 动力荷载增大系数选项 · Auto:`0` · User:`1` | `"DYNA_FACTOR"`（`DYNA` 下级） | Integer | `0` | Optional |
| 2 | 动力荷载系数 · 仅使用 CL-W Truck 的单个轴 | `"DYNA_FACT_1_AXLE"`（`DYNA` 下级） | Number | 0 | Optional |
| 3 | 动力荷载系数 · 使用任意两个轴，或轴 1, 2 和 3 | `"DYNA_FACT_2_AXLE"`（`DYNA` 下级） | Number | 0 | Optional |
| 4 | 动力荷载系数 · 使用除轴 1,2 和 3 以外的三个轴，或超过三个的轴 | `"DYNA_FACT_3_AXLE"`（`DYNA` 下级） | Number | 0 | Optional |
| 用户定义车辆 - Truck/Lane 追加项 | | | | | |
| 5 | 均布荷载 | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| 6 | [用户定义车辆 - Truck/Lane] 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| 用户定义车辆 - Permit Truck 追加项 | | | | | |
| 7 | 许可荷载 | `"PERMIT_LOAD"` | Object | - | Required |
| (1) | └ 冲击系数 | `PERMIT_LOAD.IMPACT_FACTOR` | Number | 0 | Optional |
| (2) | └ Axle Types 数组 · `AXLE_TYPE`/`EVENLY_DIST_LOAD`/`SYMMETRIC_VEHICLE`/`POINT_ITEMS`(`POINT_LOAD`/`POINT_DIST`) | `PERMIT_LOAD.AXLE_TYPES` | Array [Object] | - | Required |
| (3) | └ Permit Load 数组 · `AXLE_TYPE`/`SPACING`/`EQUAL_J_NVSIDX` | `PERMIT_LOAD.PERMIT_LOADS` | Array [Object] | - | Required |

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| AS 5100.2 - Road Traffic | | | | | |
| 1 | 动力荷载增大系数 | `"DYN_LOAD_ALLOWANCE"` | Number | 0 | Optional |
| 2 | [标准车辆 - AS 5100.2 - 道路交通] 疲劳选项 · 仅限 "M1600 without UDL" | `"FATIGUE"` | Boolean | `false` | Optional |
| AS 5100.2 - Rail Traffic Load | | | | | |
| 3 | 动力荷载增大系数 — 弯矩 | `"DYN_LOAD_ALLOWANCE"` | Number | 0 | Optional |
| 4 | 动力荷载增大系数 — 其他所有效应 | `"DYN_LOAD_ALLOWANCE2"` | Number | 0 | Optional |
| 5 | 距离增量 | `"INCRE_LENGTH"` | Number | - | Required |
| AS 5100.2 - Heavy Load Platform & Rating Vehicles | | | | | |
| 6 | [标准车辆 - AS 5100.2 - 重载平台与评估车辆] 均布荷载 · 加载长度超过 150m · 仅限 "L44 Lane Load" | `"W2"` | Number | 0 | Optional |
| User Defined - Truck/Lane | | | | | |
| 7 | 可变间距 (D6~D7) 选项 | `"VAR_SPACING"` | Boolean | `false` | Optional |
| 8 | 疲劳选项 | `"FATIGUE"` | Boolean | `false` | Optional |
| 9 | [用户定义车辆 - Truck/Lane] 均布荷载 · 当 "FATIGUE": true 时 | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| 10 | 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined - Train | | | | | |
| 11 | 均布荷载 | `"W1"` | Number | 0 | Optional |
| 12 | 加载长度 | `"D1"` | Number | 0 | Optional |
| User Defined - Rail Traffic Load | | | | | |
| 13 | 组编号 | `"GROUP_NUM"` | Integer | - | Required |
| User Defined - Permit Truck | | | | | |
| 14 | [用户定义车辆 - Permit Truck] 许可荷载 | `"PERMIT_LOAD"` | Object | - | Required |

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| NA Type | | | | | |
| 1 | 加载长度增量选项的单位长度 | `"INCRE_LENGTH"` | Boolean | `false` | Optional |
| 2 | 增量长度 | `"INCRE_LENGTH_VALUE"` | Number | 0 | Optional |
| NB Type | | | | | |
| 3 | [标准车辆 - NB 类型] 单元数量 · 36 或 24 | `"UNIT_NUM"` | Number | - | **Required** |
| NC Type | | | | | |
| 4 | 考虑产生相反作用的荷载面积 | `"OPPOSITE"` | Boolean | `false` | Optional |
| 用户定义 - NA 类型追加项 | | | | | |
| 5 | [用户定义车辆 - NA 类型] 均布荷载 · 不超过加载长度 | `"W1"` | Number | - | Required |
| 6 | [用户定义车辆 - NA 类型] 均布荷载 · 超过加载长度 | `"W2"` | Number | - | Required |
| 7 | [用户定义车辆 - NA 类型] 均布荷载 · 超过加载长度 | `"W3"` | Number | - | Required |
| 8 | 加载长度 | `"LOADED_LENGTH"` | Number | - | Required |
| 9 | 轴重(Pa) | `"PA"` | Number | 0 | Optional |
| 用户定义 - NB 类型追加项 | | | | | |
| 10 | 轴重(Pb) | `"PB"` | Number | - | Required |
| 11 | 轴重间距（端部） | `"D1"` | Number | 0 | Optional |
| 12 | 轴重间距（中部） | `"D2"` | Number | 0 | Optional |
| 13 | 计算 D3~D6 的系数 | `"DELTA"` | Number | 0 | Optional |
| 用户定义 - NC 类型追加项 | | | | | |
| 14 | 均布荷载 | `"PRESSURE_LOAD"` | Number | - | Required |
| 15 | [用户定义车辆 - NC 类型] 荷载数量 · [a, b, c] | `"NUM_LOAD_ARRAY"` | Array [Integer, 3] | - | **Required** |
| 16 | [用户定义车辆 - NC 类型] 不同的离散长度 | `"POINT_DIST_ARRAY"` | Array [Object, 3] | - | **Required** |
| 用户定义 - Permit Truck 追加项 | | | | | |
| 17 | [用户定义车辆 - Permit Truck] 许可荷载 | `"PERMIT_LOAD"` | Object | - | Required |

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

**VEH_CN (China, `STANDARD_CODE` 参见原文 ¹⁾表中的 JTG/JTJ/CJJ/TB 等)** — [原文](https://support.midasuser.com/hc/en-us/articles/35958523379353)

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 标准车辆通用 | | | | | |
| 1 | 冲击系数 (z) | `"IMPACT_COEF"` | Number | 0 | Optional |
| 2 | [标准车辆] 宽度 ³⁾ | `"CROWD_WIDTH"` | Number | 0 | Optional |
| 3 | 车辆中心间距 | `"DD"` | Number | 0 | Optional |
| 用户定义 - Truck/Lane 通用 | | | | | |
| 4 | Truck/Lane 类型 · Crawler:`1` · Lane1:`0` · GC:`2` · Lane2:`5` | `"TRUCK_TYPE"` | Integer | - | Required |
| 5 | [用户定义车辆 - Truck/Lane: Lane Load 1] 轴重 (P) | `"P_"` | Number | 0 | Optional |
| 6 | [用户定义车辆 - Truck/Lane: Lane Load 1] 分布荷载 1 (Qm) | `"QM"` | Number | 0 | Optional |
| 7 | 分布荷载 2(Qq)/均布荷载(qk)，Lane1·2 | `"QQ"` | Number | 0 | Optional |
| 8 | [用户定义车辆 - Truck/Lane: Lane Load 2] 轴重 (Pk) | `"PA"` | Number | 0 | Optional |
| 9 | [用户定义车辆 - Truck/Lane: Lane Load 2] 加载长度 (L <=) | `"D1"` | Number | 0 | Optional |
| 10 | [用户定义车辆 - Truck/Lane: Lane Load 2] 轴重 (Pk) | `"PB"` | Number | 0 | Optional |
| 11 | [用户定义车辆 - Truck/Lane: Lane Load 2] 加载长度 (L >=) | `"D2"` | Number | 0 | Optional |
| 12 | [用户定义车辆 - Truck/Lane: Crawler Type Load] 均布荷载 (dW1) | `"W_TRAILER"` | Number | 0 | Optional |
| 13 | [用户定义车辆 - Truck/Lane: Crawler Type Load] 加载长度 (dD1) | `"D_TRAILER"` | Number | 0 | Optional |
| 14 | 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined - Train/Exceptional | | | | | |
| 15 | Train/Exceptional 类型 · Type1:`1` · Type2:`2` · Type3:`3` · Subway:`4` | `"TRAIN_TYPE"` | Integer | - | Required |
| 16 | [用户定义车辆 - Train/Exceptional: Type 1 & Type 3] 分布荷载 - dW1 | `"W1"` | Number | 0 | Optional |
| 16 | 分布荷载 - dW2 | `"W2"` | Number | 0 | Optional |
| 17 | [用户定义车辆 - Train/Exceptional: Type 1 & Type 3] 间距 - dD1 | `"D1"` | Number | 0 | Optional |
| 17 | 间距 - dD2 | `"D2"` | Number | 0 | Optional |
| 18 | [用户定义车辆 - Train/Exceptional: Type 2] 主车与重型车前端之间的距离 | `"FD"` | Number | 0 | Optional |
| 18 | 主车与重型车后端之间的距离 | `"BD"` | Number | 0 | Optional |
| 19 | [用户定义车辆 - Train/Exceptional: Subway] 冲击系数折减系数 (IFR) | `"IMPACT_COEF"` | Number | 0 | Optional |
| 20 | [用户定义车辆 - Train/Exceptional: Subway] 轴重 · [P1, P2, P3, P4] | `"P_SUBWAY"` | Array [Number,4] | 0 | Optional |
| 20 | 距离 · [D1, D2, D3] | `"D_SUBWAY"` | Array [Number,3] | 0 | Optional |
| 21 | [用户定义车辆 - Train/Exceptional: Subway] 车厢间距 (dD) | `"CARRIAGE_DIST"` | Number | 0 | Optional |
| 21 | 车厢数 (n) · 1 至 15 | `"NUM_CARRIAGE"` | Integer | - | **Required** |
| 22 | [用户定义车辆 - Train/Exceptional: Subway] 负影响线用轴重 (Po) | `"P_OPPOSITE"` | Number | 0 | Optional |
| 23 | [用户定义车辆 - Train/Exceptional: Type 2] 重型车轴重 · 以对象形式输入数据 | `"LOAD_ITEMS2"` | Array [Object] | - | Optional |
| User Defined - Crowd | | | | | |
| 24 | [用户定义车辆 - Crowd: Type 1] 人群荷载类型 · Type 1: 1 | `"VEHICLE_LOAD_USER_NUM"` | Integer | - | **Required** |
| 25 | [用户定义车辆 - Crowd: Type 1] 均布荷载 | `"W_CROWD"` | Number | 0 | Optional |
| 26 | 分布荷载 dW/加载长度(Type2) | `"W_PRES_1"`/`"D1"`, `"W_PRES_2"`/`"D2"` | Number | 0 | Optional |
| 27 | 宽度(Type2) | `"DB"` | Number | 0 | Optional |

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

**VEH_PL (Poland, `STANDARD_CODE` 参见原文 ¹⁾表)** — [原文](https://support.midasuser.com/hc/en-us/articles/35957893970457)

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| PN-85/S-10030 公路桥与用户 Truck/Lane 通用 | | | | | |
| 1 | 选择车辆 / 荷载类型 · Vehicle S:`0` · K:`1` · 2S:`2` · Walkway:`3` | `"SEL_VEHICLE"`（标准）/`"SUB_TYPE"`（User） | String/Integer | - | Required |
| 2 | 均布压力荷载 · 用于 Vehicle K 和 Vehicle S | `"PRESSURE_LOAD"` | Number | -（标准，只读）/0（User） | - |
| 3 | 水平距离 · 仅限 Vehicle 2S | `"DSPACE"` | Number | -（标准，只读）/0（User） | - |
| 4 | 动力放大系数选项 | `"DYNAMIC_AMP_FACTOR"` | Boolean | `false` | Optional |
| 5 | 系数类型 · Auto:`false` · User Input:`true` | `"USER_INPUT"` | Boolean | `false` | Optional |
| 6 | 系数值 | `"AMP"` | Number | 0 | Optional |
| 7 | 轴重 · 以对象形式输入数据 | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| Military Load Class 通用 | | | | | |
| 8 | 选择车辆 | `"SEL_VEHICLE"` | String | - | **Required** |
| 8 | 荷载类型 · 履带式车辆: 0 · 轮式车辆: 1 | `"SUB_TYPE"` | Integer | - | **Required** |
| 9 | 车头至车尾距离 | `"NOSE_TAIL_DIST"` | Number | 0 | Optional |
| 10 | 车辆数量 | `"NUM_VEHICLE"` | Integer/Number | 0 | Optional |
| 11 | [用户定义车辆 - Military Load (Tracked Vehicle)] 总荷载 (P) | `"TOTAL_LOAD"` | Number | 0 | Optional |
| 11 | 履带长度 (D) | `"TRACKED_LENGTH"` | Number | 0 | Optional |
| 12 | 轮距 | `"WHEEL_SPACING"` | Number | 0 | Optional |
| User Defined - Permit Truck | | | | | |
| 13 | [用户定义车辆 - Permit Truck] 许可荷载 | `"PERMIT_LOAD"` | Object | - | Required |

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

**BS·Eurocode·Russia·India — 仅记载代表模式。** 以下 4 个规范的原文本身包含多个标准（例如 BS 混杂 BD37/01·BD21/01·BS5400·CS454·CS458，Russia 包含 AK/SK/N14/N11/Subway Trains/Tramcars/NK-80/ NG-60/Walkway 等 10 个以上子模式），因此只以字段表保留最具代表性的模式，其余请参考原文链接。

| 国家 | VEH_XX | 代表模式 | 代表模式主要字段 | 原文 |
| --- | --- | --- | --- | --- |
| BS | `VEH_BS` | HA(BD37/01·BD21/01) | `"LANE_FACTOR"`(0=BD37/01, 1=BD21/01, 2=User), `"ADD_DATA_BD2101"`(Boolean), `"ADD_DATA_AL"`(Number,Required), `"ADD_DATA_CATEGORY"`/`"ADD_DATA_LOAD_LEVEL"`(Integer), `"LANE_FACTOR_ARRAY"`(Array[Number,4], 仅限 User) — HB 仅追加 `"UNIT_NUM"`(Number,Required) | [Vehicles - BS](https://support.midasuser.com/hc/en-us/articles/35957522468889) |
| Eurocode | `VEH_EUROCODE` | EN 1991-2:2003 Load Model 1 | `"SUB_TYPE"`(Integer,Required, Standard Code), `"TANDEM_ADJUST_VALUES"`(Array[Number,3]), `"UDL_ADJUST_VALUES"`(Array[Number,4]), `"AMP_VALUES"`(Array[Number,2], [Tandem,UDL] ψ 系数) | [Vehicles - Eurocode](https://support.midasuser.com/hc/en-us/articles/35957725805977) |
| Russia | `VEH_RU` | Road/Railway Bridge (AK) | `"SUB_TYPE"`(Integer,Required), `"RUSSIA_K"`(Integer,Required), `"FATIGUE"`(Boolean), `"SAME_LOADED_L"`(Boolean), `"DYNA_FACTOR"`(0=Auto/1=User), `"DYNA_FACTOR_VALUE"`/`"DYNA_FACTOR_UDL_VALUE"`(User 时 Required), `"LOAD_FACTOR"`(0=Auto/1=User), `"LOAD_FACTOR_VALUE"`/`"LOAD_FACTOR_UDL_VALUE"`(User 时 Required), `"LANE_FACTORS_1"`/`"LANE_FACTORS_1_UDL"`(Array[Number,3]) | [Vehicles - Russia](https://support.midasuser.com/hc/en-us/articles/35958016039577) |
| India | `VEH_IN` | IRC:6 Standard Load | 大多数标准车辆（Class A/B/AA/70R/40R 等）无需 `VEH_IN`，仅以 `STANDARD_CODE` 定义。只有 Footway 类型需要追加 `"FOOTWAY"`(Number,Required)·`"FOOTWAY_WIDTH"`(Number,Required) | [Vehicles - India](https://support.midasuser.com/hc/en-us/articles/35958578983065) |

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

### Python 示例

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
**OM 原文补充字段 — Vehicles - AASHTO Standard ([35957125531545](https://support.midasuser.com/hc/en-us/articles/35957125531545))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`S1600`

<!-- /om-fields -->

<!-- om-fields:35957229130521 -->
**OM 原文补充字段 — Vehicles - AASHTO LRFD ([35957229130521](https://support.midasuser.com/hc/en-us/articles/35957229130521))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | [For User Defined Vehicle - Legal/Permit Load] Load Type · Legal Type: 0 · Permit Type: 1 | `"LEGAL_PERMIT_TYPE"` | Integer | - | **Required** |
| (3) | Distance · Only for Legal Type | `"COMBINED_TRUCK_SPACE"` | Number | 0 | Optional |
| (4) | Uniform Distribution Load | `"COMBINED_UNIFORM_LOAD"` | Number | 0 | Optional |
| (5) | Reduction Factor (%) · Only for Legal Type | `"LEGAL_R"` | Number | 0 | Optional |

<!-- /om-fields -->

<!-- om-fields:35957369367321 -->
**OM 原文补充字段 — Vehicles - PENNDOT ([35957369367321](https://support.midasuser.com/hc/en-us/articles/35957369367321))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`S1600`

<!-- /om-fields -->

<!-- om-fields:35957522468889 -->
**OM 原文补充字段 — Vehicles - BS ([35957522468889](https://support.midasuser.com/hc/en-us/articles/35957522468889))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`VEHICLE_SPEED`

<!-- /om-fields -->

<!-- om-fields:35957725805977 -->
**OM 原文补充字段 — Vehicles - Eurocode ([35957725805977](https://support.midasuser.com/hc/en-us/articles/35957725805977))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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
**OM 原文补充字段 — Vehicles - Russia ([35958016039577](https://support.midasuser.com/hc/en-us/articles/35958016039577))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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
**OM 原文补充字段 — Vehicles - Korea ([35958302958745](https://support.midasuser.com/hc/en-us/articles/35958302958745))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`UNIFORM_LOAD_LENGTH_L`

<!-- /om-fields -->

<!-- om-fields:35958578983065 -->
**OM 原文补充字段 — Vehicles - India ([35958578983065](https://support.midasuser.com/hc/en-us/articles/35958578983065))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

## 11. /db/MVHLtr – Vehicles – Transverse（车辆 – 横向）<a id="db-mvhltr"></a>

> 用于 Transverse 移动荷载规范的车辆。定义横向布置参数。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 车辆荷载名称 | `"NAME"` | String | – | Required |
| 2 | 轮载(P) | `"P"` | Number | – | **Required** |
| 3 | 分布宽度 | `"W"` | Number | – | Required |
| 4 | 纵向宽度 | `"LW"` | Number | – | Required |
| 5 | 最大车道数 (n) | `"NUM"` | Integer | – | Required |
| 6 | 轮距 (Dw) | `"DW"` | Number | – | Required |
| 7 | 车辆最小间距 (Dv) | `"DV"` | Number | – | Required |
| 8 | 轮载边缘距离 (De) | `"DE"` | Number | 0 | Optional |
| 9 | 中央分隔带选项 | `"OPT_MEDIAN_STRIP"` | Boolean | false | Optional |
| 10 | 位置 (Ml) | `"ML"` | Number | – | **Required** |
| 11 | 宽度 (Mw) | `"MW"` | Number | – | **Required** |
| 12 | 左侧最大车道数 (n1) | `"LEFT_LANES"` | Integer | – | **Required** |

### Python 示例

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

## 12. /db/MVLD – Moving Load Cases（移动荷载工况）<a id="db-mvld"></a>

> 定义移动荷载工况。支持 General Load、Permit Vehicle、Moving Load Optimization 三种类型，且结构因移动荷载规范而异。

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

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | 荷载类型 ¹⁾ · General Load: 0 · Load Case for Permit Vehicle: 1 · Moving Load Optimization : 2 | `"TYPE"` | Integer | – | **Required** |

### Parameters – DEFAULT (General Load, KSCE-LSD15 / AASHTO STD / LRFD / PENNDOT / Taiwan / Canada)

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 车道系数类型 (1=Multiple Presence Factor) | `"LANE_FACTOR_TYPE"` | Integer | – | Required |
| 2 | 多车道折减系数 [L1~L6+] | `"SCALE_FACTORS"` | Array[Number, 6] | – | Required |
| 3 | 荷载效应（`"COMBINED"` / `"INDEPENDENT"`） | `"COMB_OPTION"` | String | – | Required |
| 4 | 子荷载工况 | `"SUB_LOAD_DATAS"` | Array[Object] | – | Required |
| (i) | 车辆类型（`"VL"` / `"VC"`） | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | 车辆名称 | `"VEHICLE_NAME"` | String | – | Required |
| (iii) | 比例系数 | `"SCALE_FACTOR"` | Number | – | Required |
| (iv) | 最小加载车道数 | `"MIN_LOADED_LANE"` | Integer | – | Required |
| (v) | 最大加载车道数 | `"MAX_LOADED_LANE"` | Integer | – | Required |
| (vi) | 选定车道 | `"LANE_NAMES"` | Array[String] | – | Required |

### Parameters – DEFAULT (Korea – 附加字段)

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 车道系数类型 (0=Multi-Lane KS Rail, 1=MPF) | `"LANE_FACTOR_TYPE"` | Integer | Required |
| 2 | 2 车道系数 L1 | `"_2_LANE_FACTOR_1"` | Number | Required |
| 3 | 2 车道系数 L2 | `"_2_LANE_FACTOR_2"` | Number | Required |
| 4~7 | 3 车道以上系数 (L1~L4) | `"_3_LANE_FACTOR_1"` ~ `"_3_LANE_FACTOR_4"` | Number | Required |

> ⚠️ 2026-08-25 确认：上表原文仅有 Value Type 列而没有 Required 列，因此旧文档也省略了该列；但重新查看 Specifications 表原文后，4 个字段均标为 Required，故予以补充（原文文章 [Moving Load Cases](https://support.midasuser.com/hc/en-us/articles/35959068573209)）。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `LCNAME` 类型（本文 `String`，官方表 `Object`）— 官方文章 35959068573209 的请求示例「KSCE-LSD15」中 `Assign.1.LCNAME` 使用 `"MV_Case1"`（string）。
> - `DESC` 类型（本文 `String`，官方表 `Object`）— 官方文章 35959068573209 的请求示例「KSCE-LSD15」中 `Assign.1.DESC` 使用 `""`（string）。
> - `TYPE` 类型（本文 `Integer`，官方表 `Object`）— 官方文章 35959068573209 的请求示例「KSCE-LSD15」中 `Assign.1.TYPE` 使用 `0`（integer）。

### Parameters – DEFAULT (Australia – 附加字段)

> ⚠️ 2026-08-25 确认：旧文档曾默认认为 Australia 与 KSCE-LSD15/AASHTO 系列结构相同，但实际上额外增加了 `LOAD_MODEL`(0~3)·`LOAD_COMB_TYPE`（荷载系数种类）·`FATIGUE`（仅限 Load Model 1）3 个字段，且 Heavy Load Platform（`LOAD_MODEL=2`）使用单独的 `ASL` 对象，代替 `DEFAULT` 或与其并用。

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 选择荷载模型 · General:`0` · Fatigue:`1` · Heavy Load Platform:`2` · Rail Traffic Load:`3` | `"LOAD_MODEL"` | Integer | Required |
| 2 | 设计组合的荷载系数类型 · Ultimate:`0` · Serviceability:`1` | `"LOAD_COMB_TYPE"` | Integer | Required |
| 3 | 疲劳选项（仅限 `LOAD_MODEL`=1 的 Load Model Fatigue） | `"FATIGUE"` | Boolean | Required |

**ASL (Australia Heavy Load Platform 并用, `LOAD_MODEL`=2)**

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 无障碍车道比例系数（例：0.5） | `"MULTIPLE_FACTOR"` | Number | Required |
| 2 | Load Case Data — Heavy Load 车辆名称 | `"VEHICLE_LOAD_NAME"` | String | Required |
| 3 | Load Case Data — M1600/S1600 车辆名称 | `"VEHICLE_LOAD_NAME2"` | String | Required |
| 4 | 最小加载车道数 | `"MIN_LOADED_LANE"` | Integer | Required |
| 5 | 最大加载车道数 | `"MAX_LOADED_LANE"` | Integer | Required |
| 6 | 已定义车道 | `"LINE_ITEMS"` | Object | Required |
| (1) | └ 选定车道 | `LINE_ITEMS.NA_LLAN_NAMES` | Array[String] | Required |
| (2) | └ 重载车道起点 | `LINE_ITEMS.STRAD_LLAN1_NAMES` | Array[String] | Required |
| (3) | └ 重载车道终点 | `LINE_ITEMS.STRAD_LLAN2_NAMES` | Array[String] | Required |

### Parameters – DEFAULT (Russia – 附加字段)

> ⚠️ 2026-08-25 确认：Russia 没有 `LANE_FACTOR_TYPE`/`SCALE_FACTORS`，而是增加了 `LOAD_COMB_TYPE`（极限状态组）。

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 荷载组合类型 · Limit State Group I:`0` · Group I - Fatigue:`1` · Group II:`2` | `"LOAD_COMB_TYPE"` | Integer | Required |

### Parameters – PERMIT_LOAD (TYPE=1)

> 仅 AASHTO LRFD·Canada·Australia 支持。

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 车辆荷载名称 | `"VEHICLE_LOAD_NAME"` | String | Required |
| 2 | 参考车道 | `"REF_LANE"` | String | Required |
| 3 | 比例系数 | `"SCALE_FACTOR"` | Number | Required |

### Parameters – AUTO_OPTIMIZE (TYPE=2)

> AASHTO Standard/LRFD·PENNDOT·Canada·Australia·Russia 支持。`LOAD_MODEL`·`FATIGUE` 为 Australia 专用的附加字段（⚠️ 2026-08-25 补充）。

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 多车道折减系数 | `"SCALE_FACTORS"` | Array[Number, 6] | Required |
| 2 | 车辆最小间距 | `"MIN_VEHL_DIST"` | Number | Required |
| 3 | 加载车道名称 | `"LANE_NAME"` | String | Required |
| 4 | 最小车辆数 | `"MIN_NUM_VEHICLE"` | Integer | Required |
| 5 | 最大车辆数 | `"MAX_NUM_VEHICLE"` | Integer | Required |
| 6 | 选择荷载模型（仅限 Australia，取值与 DEFAULT 的 LOAD_MODEL 相同） | `"LOAD_MODEL"` | Integer | **Required** |
| 7 | 疲劳选项（仅限 Australia） | `"FATIGUE"` | Boolean | **Required** |
| 8 | 优化项 · `VEHICLE_TYPE`("VL"/"VC")/`VEHICLE_NAME`/`SCALE_FACTOR` | `"OPTIMIZE_ITEMS"` | Array[Object] | Required |

### 各规范支持的 Load Type ¹⁾

| 规范 | General Load | Load Case for Permit Vehicle | Moving Load Optimization |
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

### Python 示例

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
**OM 原文补充字段 — Moving Load Cases ([35959068573209](https://support.midasuser.com/hc/en-us/articles/35959068573209))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | [General Load - Korea] Multi Lane Factor in KS Rail Load · Above 3 Lane - Lane 2 | `"_3_LANE_FACTOR_2"` | Number | - | **Required** |
| (6) | Multi Lane Factor in KS Rail Load · Above 3 Lane - Lane 3 | `"_3_LANE_FACTOR_3"` | Number | - | **Required** |

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`ECC`, `NUM_LOADED_LANES`

<!-- /om-fields -->


---

## 13. /db/MVLDch – Moving Load Cases – China（移动荷载工况 – 中国）<a id="db-mvldch"></a>

> China 移动荷载工况。另行指定各桥梁类型的车道系数。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | Moving Load Optimization | `"OPT_AUTO_OPTIMIZE"` | Boolean | false | Optional |
| 4 | 桥梁类型 · 旧城市桥梁: 0 · 公路桥/新城市桥梁: 1 · JTG B01-2014: 2 | `"BRIDGE_TYPE"` | Integer | – | **Required** |
| 5 | 旧城市桥梁比例系数 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_O"` | Array[Number, 8] | – | **Required** |
| 6 | 公路桥/新城市桥梁比例系数 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_N"` | Array[Number, 8] | – | **Required** |
| 7 | JTG B01-2014 比例系数 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_JTG"` | Array[Number, 8] | – | **Required** |
| 8 | 组合选项 · Combined: 0 · Independent: 1 | `"LOADING_EFFECT"` | Integer | – | **Required** |
| General Load(`OPT_AUTO_OPTIMIZE`=false) | | | | | |
| 9 | [General Load] 子荷载工况 · 以对象形式输入数据 | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | 车辆类型（`"VL"` / `"VC"`） | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | [General Load] 车辆类别名称 | `"VEHICLE_CLASS"` | String | – | **Required** |
| (iii) | 比例系数 | `"SCALE_FACTOR"` | Number | – | Required |
| (iv) | [General Load] 最小加载车道数 | `"MIN_NUM_LOADED_LANES"` | Integer | – | **Required** |
| (v) | [General Load] 最大加载车道数 | `"MAX_NUM_LOADED_LANES"` | Integer | – | **Required** |
| (vi) | [General Load] 选定车道 | `"SELECTED_LANES"` | Array[String] | – | **Required** |
| Moving Load Optimization(`OPT_AUTO_OPTIMIZE`=true) | | | | | |
| 9 | 车辆最小间距 | `"MIN_VEHICLE_DIST"` | Number | – | Required |
| 10 | 加载车道名称 | `"LOADED_LANE_NAME"` | String | – | Required |
| 11 | 最小车辆数 | `"MIN_NUM_VEHICLE"` | Integer | – | Required |
| 12 | 最大车辆数 | `"MAX_NUM_VEHICLE"` | Integer | – | Required |
| 13 | 分配车辆 | `"AUTO_OPTIMIZE_ITEMS"` | Array[Object] | – | Required |
| (i) | 车辆类型（`"VL"` / `"VC"`） | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | [Moving Load Optimization] 车辆类别名称 | `"VEHICLE_NAME"` | String | – | **Required** |
| (iii) | 比例系数 | `"SCALE_FACTOR"` | Number | – | Required |

> ⚠️ 官方 Specifications 表将 `SUB_LOAD_ITEMS` 的必填栏留空。保留了原有写法。
>
> 对照官方表格及英文、韩文原文后，保留以下写法。
> - `LCNAME` 类型（本文 `String`，官方表 `Object`）— 官方文章 35960417354649 的请求示例「Moving Load Cases」中 `Assign.1.LCNAME` 使用 `"MV_Case1"`（string）。
> - `BRIDGE_TYPE` 类型（本文 `Integer`，官方表 `String`）— 官方文章 35960417354649 的请求示例「Moving Load Cases」中 `Assign.1.BRIDGE_TYPE` 使用 `2`（integer）。

> ⚠️ 2026-08-25 确认：旧文档只介绍了 `OPT_AUTO_OPTIMIZE` 字段，遗漏了其为 `true` 时实际使用的 5 个 Moving Load Optimization 字段（`MIN_VEHICLE_DIST`~`AUTO_OPTIMIZE_ITEMS`）（原文 [Moving Load Cases - China](https://support.midasuser.com/hc/en-us/articles/35960417354649)）。

### Python 示例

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
**OM 原文补充字段 — Moving Load Cases - China ([35960417354649](https://support.midasuser.com/hc/en-us/articles/35960417354649))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`AUTO_OPTIMIZE`

<!-- /om-fields -->


---

## 14. /db/MVLDid – Moving Load Cases – India（移动荷载工况 – 印度）<a id="db-mvldid"></a>

> India (IRC) 移动荷载工况。支持 Auto Live Load Combinations 和 Permit Vehicle。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | 多车道折减系数 · [1-2, 3, 4, >=5] | `"SCALE_FACTOR"` | Array[Number, 4] | – | **Required** |
| 4 | 自动活荷载组合 · General Load: false · Auto Live Load Combinations: true | `"OPT_AUTO_LL"` | Boolean | false | Optional |
| 5 | 许可车辆荷载工况 · General Load: false · Load Cases for Permit Vehicle: true | `"OPT_LC_FOR_PERMIT_LOAD"` | Boolean | false | Optional |
| **General Load** | | | | | |
| 6 | 加载车道数 | `"NUM_LOADED_LANES"` | Integer | – | Required |
| 7 | 子荷载工况 | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | 比例系数 | `"SCALE_FACTOR"` | Number | – | Required |
| (ii) | 最小加载车道数 | `"MIN_NUM_LOADED_LANES"` | Integer | – | Required |
| (iii) | 最大加载车道数 | `"MAX_NUM_LOADED_LANES"` | Integer | – | Required |
| (iv) | 车辆 | `"VEHICLE_CLASS_1"` | String | – | Required |
| (v) | 选定车道 | `"SELECTED_LANES"` | Array[String] | – | Required |
| **Auto Live Load Combinations (OPT_AUTO_LL=true)** | | | | | |
| 6 | 加载车道数 | `"NUM_LOADED_LANES"` | Integer | – | Required |
| 7 | 子荷载工况 | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | 比例系数 | `"SCALE_FACTOR"` | Number | – | Required |
| (ii) | 车辆 Class I | `"VEHICLE_CLASS_1"` | String | – | Required |
| (iii) | 车辆 Class II | `"VEHICLE_CLASS_2"` | String | – | Required |
| (iv) | 人行道车辆 | `"FOOTWAY"` | String | – | Required |
| (v) | 行车道宽度 | `"CARRIAGE_WAY_WIDTH"` | Number | – | Read Only |
| (vi) | 行车道加载 | `"CARRIAGE_WAY_LOADING"` | Number | – | Read Only |
| (vii) | 行车道选定车道 | `"SELECTED_LANES"` | Array[String] | – | Required |
| (viii) | 人行道选定车道 | `"SELECTED_FOOTWAY_LANES"` | Array[String] | – | Required |
| **Permit Vehicle (OPT_LC_FOR_PERMIT_LOAD=true)** | | | | | |
| 6 | 许可车辆 ID | `"PERMIT_VEHICLE"` | Integer | – | Required |
| 7 | 参考车道 ID | `"REF_LANE"` | Integer | – | Required |
| 8 | 偏心 | `"ECCEN"` | Number | – | Required |
| 9 | 比例系数 | `"PERMIT_SCALE_FACTOR"` | Number | – | Required |

> ⚠️ 2026-08-25 确认：旧文档仅将 `SUB_LOAD_ITEMS` 标为 "Array[Object]"，其实际下级字段全部遗漏（General Load·Auto Live Load Combinations 模式使用不同的下级结构）。已依据原文 [Moving Load Cases - India](https://support.midasuser.com/hc/en-us/articles/35961164029593) 补充。

### Python 示例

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

## 15. /db/MVLDbs – Moving Load Cases – BS（移动荷载工况 – BS）<a id="db-mvldbs"></a>

> BS (British Standard) 移动荷载工况。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | 移动荷载优化 · General Load: false · Moving Load Optimization: true | `"bAUTOOPTIMIZE"` | Boolean | false | Optional |
| 4 | 荷载模型 · Standard(BD37/01,BS5400):`"STANDER"` · Special(BD86/11):`"SPECAIL"` · CS454 ALL Mode1:`"ALL_MODE_1"` · CS454 ALL Mode2:`"ALL_MODE_2"` | `"LOADMODEL"` | String | – | Required |
| 5 | 自动活荷载组合 | `"bAUTOLIVELOADCOMB"` | Boolean | false | Optional |
| 6 | 设计组合系数类型 · 当 "bAUTOLIVELOADCOMB": true 时 / 承载能力极限状态: "ULTIMATE" / 正常使用极限状态: "SERVICEABIL" | `"DGNCOMBFACTORTYPE"` | String | – | **Required** |
| 7 | 荷载组合 · 当 "bAUTOLIVELOADCOMB": true 时 / 组合 1: "COMB_1" / 组合 2 或 3: "COMB_2_3" | `"COMBMETHOD"` | String | – | **Required** |
| 8 | Standard Load Case Data(General, `LOADMODEL`="STANDER") | `"LCDATA_STANDARD"` | Object | – | Required |
| 9 | Special Load Case Data(General, `LOADMODEL`="SPECAIL") | `"LCDATA_SPECIAL"` | Object | – | Required |
| 10 | CS 454 Assessment Data(General, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2") | `"LCDATA_ALLMODE"` | Object | – | Required |
| 11 | Standard Load Case Data(Optimization, `bAUTOOPTIMIZE`=true & `LOADMODEL`="STANDER") | `"LCDATA_STANDARD_OPTI"` | Object | – | Required |
| 12 | Special Load Case Data(Optimization, `LOADMODEL`="SPECAIL") | `"LCDATA_SPECIAL_OPTI"` | Object | – | Required |
| 13 | CS 454 Assessment Data(Optimization, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2") | `"LCDATA_ALLMODE_OPTI"` | Object | – | Required |

**LCDATA_STANDARD (`LOADMODEL`="STANDER"，General Load 时的代表示例)**

| No. | 说明 | Key | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | 荷载效应(`"INDEPEND"`) | `"LOADINGEFFECT"` | String | Required |
| 2 | 子荷载工况 | `"SUBLOADDATA"` | Array [Object] | Required |
| (1) | └ 比例系数 | `SUBLOADDATA[].SCALEFACTOR` | Number | Required |
| (2) | └ 加载车道数 | `SUBLOADDATA[].NUMLOADEDLANE` | Integer | Required |
| (3) | └ 车辆名称 | `SUBLOADDATA[].VEHICLE_NAME` | String | Required |
| (4) | └ 选定车道 | `SUBLOADDATA[].SELECTEDLANES` | Array [String] | Required |
| (5) | └ HB 跨两车道(`STARDD_LANE_1`/`STARDD_LANE_2`) | `SUBLOADDATA[].STRAD_LANE` | Array [Object] | Required |

> ⚠️ 2026-08-25 确认：旧文档遗漏了 `LOADMODEL` 的第 4 个值 `"ALL_MODE_2"`，并完全遗漏了 `LCDATA_STANDARD`/`LCDATA_SPECIAL`/`LCDATA_ALLMODE` 的全部下级字段，以及 Moving Load Optimization 专用的 3 个对象（`LCDATA_STANDARD_OPTI`/`LCDATA_SPECIAL_OPTI`/`LCDATA_ALLMODE_OPTI`）。原文本身是一篇涵盖 4 个 Load Model × General/Optimization 2 种模式 = 接近 8 种组合的大型文章（与 SECT/TDMT 原则相同），因此仅记载最具代表性的 `LCDATA_STANDARD` 的全部字段，其余 5 个对象整理为下方汇总表 — 全部字段请参考原文 [Moving Load Cases - BS](https://support.midasuser.com/hc/en-us/articles/35961459443737)。

| 对象 | 使用条件 | 主要字段 |
| --- | --- | --- |
| `LCDATA_SPECIAL` | General, `LOADMODEL`="SPECAIL" | `VEHICLE_NAME`(标准车辆)·`SPECIAL_VIHICLE_NAME`(特殊车辆)·`SELECTEDLANES`·`STRAD_LANE`(均为 String/Array[String]/Array[Object], Required) |
| `LCDATA_ALLMODE` | General, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2" | 与 `LCDATA_SPECIAL` 相同的 4 个字段 + `REMAINING_LANE`(Array[String], 仅限 ALL_MODE_1) |
| `LCDATA_STANDARD_OPTI` | Optimization, `LOADMODEL`="STANDER" | `LOADINGEFFECT` + `OPTI_BASE`(`MINVEHLDIST`/`ASSIGN_LANE`/`NUMLOADEDLANES`) + `OPTI_VEHICLE_BASE`(Array, `VEHICLE_TYPE`"VL"/"VC"·`VEHICLE_NAME`·`SCALE_FACTOR`) |
| `LCDATA_SPECIAL_OPTI` | Optimization, `LOADMODEL`="SPECAIL" | `VEHICLE_NAME`·`SPECIAL_VIHICLE_NAME` + `OPTI_BASE`(同上 3 个字段) |
| `LCDATA_ALLMODE_OPTI` | Optimization, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2" | 与 `LCDATA_SPECIAL_OPTI` 相同 + `REMAINING_LANE`(仅限 ALL_MODE_1) |

### Python 示例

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

## 16. /db/MVLDeu – Moving Load Cases – Eurocode（移动荷载工况 – Eurocode）<a id="db-mvldeu"></a>

> Eurocode (EN 1991-2) 移动荷载工况。支持 5 种 Load Model 类型（`TYPE_LOADMODEL`），且每种类型都支持 **General Load** / **Moving Load Optimization**（`OPT_AUTO_OPTIMIZE`）两种输入模式。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | 选择荷载模型 · LM 1, FLM 1 / Footbridge: 1 · LM 2,3,4 / FLM 2,3,4 / Footbridge / Permit Truck : 2 · LM 1 & 3 Multi: 3 · LM 1 & 3 Multi (Straddling): 4 · Railway Bridge: 5 ¹⁾ | `"TYPE_LOADMODEL"` | Integer | – | **Required** |
| 4 | 移动荷载优化 · General Load: false · Moving Load Optimization: true | `"OPT_AUTO_OPTIMIZE"` | Boolean | false | Optional |
| 5 | 忽略 ψ(1) 系数 | `"OPT_LEADING"` | Boolean | – | Required (LM1/3/4, General·Optimization) |
| 6 | 荷载工况 – 车辆 | `"VHLNAME1"` | String | – | Required (LM1/3/4) |
| 7 | 荷载工况 – 人行道 | `"VHLNAME2"` | String | – | Optional (LM1) / Required (LM3/4, Optimization) |
| 8 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 选定车道 | `"SLN_LIST"` | Array[String] | – | **Required** |
| 9 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 剩余区域 | `"SRA_LIST"` | Array[String] | – | **Required** |
| 10 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 人行道车道 · 用于 LM 1, FLM 1 / Footbridge | `"FLN_LIST"` | Array[String] | – | **Required** |
| 11 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 跨车道 · 用于 LM 1 & 3 Multi (Straddling) · 以对象形式输入数据 | `"STL_LIST"` | Array[Object] | – | **Required** |
| 12 | 荷载效应 (Combined: `0` / Independent: `1`) | `"OPT_COMB"` | String | – | Required (LM2/5) |
| 13 | 子荷载工况 — `(1)` 车辆荷载类型 ²⁾ `"TYPE"`, `(2)` 名称 `"NAME"`, `(3)` 比例系数 `"SCALE_FACTOR"`, `(4)` 最小加载车道数 `"MIN_LOAD_LANE_TYPE"`, `(5)` 最大加载车道数 `"MAX_LOAD_LANE_TYPE"`, `(6)` 选定车道 `"SLN_LIST"` | `"SUB_LOAD_LIST"` | Array[Object] | – | Required (LM2/5, General) |
| 14 | 忽略 ψ1 系数 | `"OPT_PSI_FACTOR"` | Boolean | – | Required (LM5) |
| 15 | 车道 1/2/3+ 的 ψ1 系数 | `"SCALE_FACTOR1"/"SCALE_FACTOR2"/"SCALE_FACTOR3"` | Number | – | Required (LM5) |
| 16 | 车道 1/2/3+ 的多车道折减系数 | `"MULTI_FACTOR1"/"MULTI_FACTOR2"/"MULTI_FACTOR3"` | Number | – | Required (LM5) |
| 17 | 车辆最小间距 | `"MINVHLDIST"` | Number | – | Required (Optimization) |
| 18 | 分配车道 | `"OPTIMIZE_LANE_NAME"` | String | – | Required (Optimization) |
| 19 | [Moving Load Optimization - (LM 1, FLM 1 / Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] 加载车道数 | `"LOADEDLANE"` | Integer | – | **Required** |
| 20 | 最小/最大车辆数 | `"MIN_NUM_VHL"/"MAX_NUM_VHL"` | Integer | – | Required (Optimization, LM2/5) |
| 21 | [Moving Load Optimization - (LM 2,3,4 / FLM 2,3,4 / Footbridge / Permit Truck)] 子荷载工况 · 以对象形式输入数据 | `"OPTIMIZE_LIST"` | Array[Object] | – | **Required** |

> ¹⁾ TYPE_LOADMODEL:  
> 1 = LM 1, FLM 1 / Footbridge  
> 2 = LM 2, 3, 4 / FLM 2, 3, 4 / Footbridge / Permit Truck  
> 3 = LM 1 & 3 Multi  
> 4 = LM 1 & 3 Multi (Straddling)  
> 5 = Railway Bridge
>
> ²⁾ 车辆荷载类型(`"TYPE"`)：Vehicle Class = `1`（Eurocode 中不使用）/ Vehicle Load = `2`（Eurocode 固定值）

### Python 示例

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

## 17. /db/MVLDpl – Moving Load Cases – Poland（移动荷载工况 – 波兰）<a id="db-mvldpl"></a>

> Poland 移动荷载工况。支持 3 种 Load Model（Vehicle S、Vehicle K、Military）。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | 移动荷载优化 · General Load: false · Moving Load Optimization: true | `"bAUTO_OPTIMIZE"` | Boolean | false | Optional |
| 4 | 许可车辆荷载工况 · General Load: false · Permit Vehicle: true | `"bPERMIT_LOAD"` | Boolean | false | Optional |
| 5 | 荷载模型 (1=Vehicle S/2S/Permit, 2=Vehicle K, 3=Military) | `"LOAD_MODEL"` | Integer | – | Required |
| **General Load(`bAUTO_OPTIMIZE`=false, `bPERMIT_LOAD`=false)** | | | | | |
| 6 | 子荷载工况 | `"DEFAULT"` | Object | – | Required |
| **Vehicle S/2S/Permit(LOAD_MODEL=1)** | | | | | |
| (1) | 荷载效应(`"COMBINED"`/`"INDEPENDENT"`) | `DEFAULT.COMB_OPTION` | String | – | Required |
| (2) | 子荷载数据 | `DEFAULT.SUB_LOAD_DATAS` | Array[Object] | – | Required |
| (2-i) | └ 车辆名称 | `SUB_LOAD_DATAS[].VEHICLE_NAME` | String | – | Required |
| (2-ii) | └ 比例系数 | `SUB_LOAD_DATAS[].SCALE_FACTOR` | Number | – | Required |
| (2-iii) | └ 最小加载车道数 | `SUB_LOAD_DATAS[].MIN_LOADED_LANE` | Integer | – | Required |
| (2-iv) | └ 最大加载车道数 | `SUB_LOAD_DATAS[].MAX_LOADED_LANE` | Integer | – | Required |
| (2-v) | └ 选定车道 | `SUB_LOAD_DATAS[].LANE_NAMES` | Array[String] | – | Required |
| **Vehicle K/Military(LOAD_MODEL=2/3)** | | | | | |
| (1) | 车辆名称 | `DEFAULT.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | 子荷载数据 | `DEFAULT.SUB_LOAD_DATAS` | Array[Object] | – | Required |
| (2-i) | └ 选定车道 | `SUB_LOAD_DATAS[].LANE_NAMES` | Array[String] | – | Required |
| **Moving Load Optimization(`bAUTO_OPTIMIZE`=true)** | | | | | |
| 6 | 子荷载工况 | `"AUTO_OPTIMIZE"` | Object | – | Required |
| **Vehicle S/2S(LOAD_MODEL=1)** | | | | | |
| (1) | 车辆最小间距 | `AUTO_OPTIMIZE.MIN_VEHL_DIST` | Number | – | Required |
| (2) | 加载车道 | `AUTO_OPTIMIZE.LANE_NAME` | String | – | Required |
| (3) | 最小车辆数 | `AUTO_OPTIMIZE.MIN_NUM_VEHICLE` | Integer | – | Required |
| (4) | 最大车辆数 | `AUTO_OPTIMIZE.MAX_NUM_VEHICLE` | Integer | – | Required |
| (5) | 荷载效应(`"COMBINED"`/`"INDEPENDENT"`) | `AUTO_OPTIMIZE.COMB_OPTION` | String | – | Required |
| (6) | 子荷载工况 | `AUTO_OPTIMIZE.OPTIMIZE_ITEMS` | Array[Object] | – | Required |
| (6-i) | └ 车辆类型(`"VL"`/`"VC"`) | `OPTIMIZE_ITEMS[].VEHICLE_TYPE` | String | – | Required |
| (6-ii) | └ 车辆名称 | `OPTIMIZE_ITEMS[].VEHICLE_NAME` | String | – | Required |
| (6-iii) | └ 比例系数 | `OPTIMIZE_ITEMS[].SCALE_FACTOR` | Number | – | Required |
| **Vehicle K/Military(LOAD_MODEL=2/3)** | | | | | |
| (1) | 车辆名称 | `AUTO_OPTIMIZE.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | 车辆最小间距 | `AUTO_OPTIMIZE.MIN_VEHL_DIST` | Number | – | Required |
| (3) | 加载车道 | `AUTO_OPTIMIZE.LANE_NAME` | String | – | Required |
| (4) | 加载车道数 | `AUTO_OPTIMIZE.NUM_LOADED_LANES` | Integer | – | Required |
| **Load Case for Permit Vehicle(`bPERMIT_LOAD`=true)** | | | | | |
| 5 | 许可车辆 | `"PERMIT_LOAD"` | Object | – | Required |
| (1) | 车辆名称 | `PERMIT_LOAD.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | 参考车道 | `PERMIT_LOAD.REF_LANE` | String | – | Required |
| (3) | 偏心 | `PERMIT_LOAD.ECC` | Number | – | Required |
| (4) | 比例系数 | `PERMIT_LOAD.SCALE_FACTOR` | Number | – | Required |

> ⚠️ 2026-08-25 确认：旧文档连 General Load（`DEFAULT`）的下级字段都没有列入表中，只在示例中有所暗示，而 Moving Load Optimization（`AUTO_OPTIMIZE`）和 Permit Vehicle（`PERMIT_LOAD`）对象则完全遗漏。已依据原文 [Moving Load Cases - Poland](https://support.midasuser.com/hc/en-us/articles/35961922701209) 全面补充。

### Python 示例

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

## 18. /db/MVLDtr – Moving Load Cases – Transverse（移动荷载工况 – 横向）<a id="db-mvldtr"></a>

> Transverse 移动荷载规范专用的荷载工况。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | – | Required |
| 2 | 说明 | `"DESC"` | String | `""` | Optional |
| 3 | 车辆名称 | `"MVHL_NAME"` | String | – | Required |
| 4 | 比例系数 | `"SCALEFACTOR"` | Number | – | Required |
| 5 | 线车道 | `"LLAN_NAME"` | String | – | Required |
| 6 | 加载车道数 | `"NUM_LANE"` | Integer | – | Required |
| 7 | 系数 · 长度: NUM_LANE + 1 | `"ITEMS"` | Array[Number] | – | **Required** |

### Python 示例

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

## 19. /db/CRGR – Concurrent Reaction Group（同时反力组）<a id="db-crgr"></a>

> 定义移动荷载分析时同时提取反力的结构组。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 结构组名称 | `"GROUPS"` | Array[String] | – | Required |

### Python 示例

```python
result = mv_post("CRGR", {
    "1": {"GROUPS": ["Main3", "Main4", "Main5"]},
    "2": {"GROUPS": ["Pier1", "Pier2"]},
})
print(result)
```

---

## 20. /db/CJFG – Concurrent Joint Force Group（同时节点力组）<a id="db-cjfg"></a>

> 定义移动荷载分析时同时提取节点力的结构组。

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 结构组名称 | `"GROUPS"` | Array[String] | – | Required |

### Python 示例

```python
result = mv_post("CJFG", {
    "1": {"GROUPS": ["Main1", "Main2", "Main3", "Main4"]},
})
print(result)
```

---

## 21. /db/MVHC – Vehicle Classes（车辆类别）<a id="db-mvhc"></a>

> 将多辆车辆归为一个类别，在 Moving Load Case 中作为组使用。

**Input URI:** `{base url}/db/MVHC`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用的移动荷载规范：AASHTO Standard, AASHTO LRFD, PENNDOT, Canada, Australia, Russia, Korea, KSCE-LSD15, China, Taiwan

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 车辆类别名称 | `"VEHICLE_CLS_NAME"` | String | – | Required |
| 2 | 选定车辆列表 | `"VEHICLE_LD_NAMES"` | Array[String] | – | Required |

### Python 示例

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

## 22. /db/SINF – Plate Element for Influence Surface（影响面板单元）<a id="db-sinf"></a>

> 指定用于影响面（Influence Surface）分析的板单元列表。

**Input URI:** `{base url}/db/SINF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：AASHTO Standard, AASHTO LRFD, PENNDOT, Canada, BS, Eurocode, South Africa, Korea, KSCE-LSD15, China, Taiwan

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 已分配单元列表 | `"ELEM_LISTS"` | Array[Integer] | – | Required |

### Python 示例

```python
result = mv_post("SINF", {
    "1": {"ELEM_LISTS": [438, 439, 440, 441, 442, 443, 444]},
})
print(result)
```

---

## 23. /db/MLSP – Lane Support – Negative Moments at Interior Piers（车道支承 – 中间墩处负弯矩）<a id="db-mlsp"></a>

> 指定连续桥中间支点处负(-)弯矩的车道支承位置。

**Input URI:** `{base url}/db/MLSP`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：AASHTO Standard, AASHTO LRFD, PENNDOT, Korea, Taiwan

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 输入类型（`"AutoInput"` / `"UserInput"`）¹⁾ | `"TYPE"` | String | – | Required |
| 2 | 结构组名称 · 仅限 "Auto Input" | `"GROUP_NAME"` | String | – | **Required** |
| 3 | 单元 ID | `"ELEMENT_NO"` | Integer | – | **Required** |
| 4 | 单元类型 · 梁: "BEAM" · 板: "PLATE" | `"ELEMENT_TYPE"` | String | – | **Required** |
| 5 | 支承位置 · 仅限 "BEAM" / 两端: "Both" / I 端: "End-I" / J 端: "End-J" | `"POSITION"` | String | – | **Required** |

> ⚠️ 官方 Specifications 表将 `TYPE` 的值写为 `"Auto Input"`，但同一文章的请求示例为 `"AutoInput"`·`"UserInput"`。采用了示例的写法。

> ¹⁾ AutoInput 仅 AASHTO LRFD 可用

### Python 示例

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

## 24. /db/MLSR – Lane Support – Reactions at Interior Piers（车道支承 – 中间墩处反力）<a id="db-mlsr"></a>

> 指定连续桥中间支点处反力的车道支承节点。

**Input URI:** `{base url}/db/MLSR`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：AASHTO LRFD, PENNDOT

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 固定值: 0 | `"NODE"` | Integer | – | **Required** |

> **注意：** `"Assign"` 对象的键值为支承节点 ID，值 `{"NODE": 0}` 为固定值。

### Python 示例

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

## 25. /db/DYLA – Dynamic Load Allowance（动力荷载增大系数）<a id="db-dyla"></a>

> 按结构组设置冲击系数（Dynamic Load Allowance, IM）。

**Input URI:** `{base url}/db/DYLA`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：AASHTO LRFD, PENNDOT, KSCE-LSD15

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 冲击系数 (%) | `"FACTOR"` | Number | – | Required |
| 2 | 选定结构组列表 | `"ITEMS"` | Array[String] | – | Required |

### Python 示例

```python
result = mv_post("DYLA", {
    "1": {"FACTOR": 33, "ITEMS": ["Deck_Joints"]},
    "2": {"FACTOR": 25, "ITEMS": ["All_Other_Components"]},
    "3": {"FACTOR": 15, "ITEMS": ["Fatigue"]},
})
print(result)
```

---

## 26. /db/IMPF – Additional Impact Factor（附加冲击系数）<a id="db-impf"></a>

> 按车道、按单元类型设置附加冲击系数或有效跨径长度。

**Input URI:** `{base url}/db/IMPF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：Korea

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 附加冲击系数项 | `"ITEMS"` | Array[Object] | – | Required |

**Line Lane / Surface Lane (Impact Factor, Effective Span Length – User Input)**

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 序号 | `"ID"` | Integer | Required |
| 2 | 车道类型（`"LINE"` / `"SURFACE"`） | `"LANE_TYPE"` | String | Required |
| 3 | 车道名称 | `"LANE_NAME"` | String | Required |
| 4 | 系数类型（`"IMPACT_FACT"` / `"EFF_SPAN_LEN_USER"`） | `"FACT_TYPE"` | String | Required |
| 5 | 系数 | `"FACTOR"` | Number | Required |

**Line Lane (Effective Span Length – Auto Calculation)**

| No. | 说明 | Key | 值类型 | 必填 |
|-----|-------------|-----|-----------|----------|
| 1 | 序号 | `"ID"` | Integer | Required |
| 2 | 车道类型：`"LINE"` | `"LANE_TYPE"` | String | Required |
| 3 | 车道名称 | `"LANE_NAME"` | String | Required |
| 4 | 单元类型（`"BEAM"` / `"TRUSS"` / `"PLATE"`） | `"ELEMTYPE"` | String | Required |
| 5 | 系数类型：`"EFF_SPAN_LEN_AUTO"` | `"FACT_TYPE"` | String | Required |
| 6 | Parts (Beam: [i, 1/4, 1/2, 3/4, j] / Plate: [cent, i, j, k, l]) | `"PARTS"` | Array[Boolean] | Required（仅 Beam/Plate — ⚠️ Truss 示例中没有 `PARTS` 字段，2026-08-25 确认） |
| 7 | Components (Beam: [My_max, My_min, Mz_max, Mz_min, Fx_max, Fx_min] / Truss: [Max, Min] / Plate: [Mxx_max, Mxx_min, Myy_max, Myy_min, Fxx_max, Fxx_min, Fyy_max, Fyy_min]) | `"COMPONENTS"` | Array[Boolean] | Required |

### Python 示例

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
**OM 原文补充字段 — Additional Impact Factor ([35963359844889](https://support.midasuser.com/hc/en-us/articles/35963359844889))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Impact Factor · Insert the data as an object | `"ITEM"` | Array [Object] | - | **Required** |

<!-- /om-fields -->


---

## 27. /db/DYFG – Railway Dynamic Factor（铁路动力系数）<a id="db-dyfg"></a>

> 将基于 Eurocode 的铁路动力系数(φ)应用于整个模型。

**Input URI:** `{base url}/db/DYFG`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：Eurocode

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 输入类型 · Auto Input: 0 · User Input: 1 | `"INPUT_TYPE"` | Integer | – | **Required** |
| 2 | 特征长度 (Lφ) | `"LENGTH"` | Number | – | **Required** |
| 3 | 轨道维护质量 · 精心维护: 0 · 标准维护: 1 | `"MAINTAIN_TYPE"` | Integer | – | **Required** |
| 4 | 考虑动力效应折减 | `"OPT_REDUCE_EFF"` | Boolean | false | Optional |
| 5 | 覆土高度 (h) · 当 "OPT_REDUCE_EFF": true 时 | `"HEIGHT_COVER"` | Number | – | **Required** |
| 6 | 动力系数 (φ) · 当 "INPUT_TYPE": 1 时 | `"DYN_FACTOR"` | Number | – | **Required** |

### Python 示例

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

## 28. /db/DYNF – Railway Dynamic Factor by Element（按单元的铁路动力系数）<a id="db-dynf"></a>

> 将基于 Eurocode 的铁路动力系数(φ)按单元应用。  
> 与 DYFG 结构相同，但 `"Assign"` 的键值为单元 ID。

**Input URI:** `{base url}/db/DYNF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ 可用规范：Eurocode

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

### 参数

与 DYFG 参数结构相同。`"Assign"` 的键值为各单元 ID。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 输入类型 · Auto Input: 0 · User Input: 1 | `"INPUT_TYPE"` | Integer | – | **Required** |
| 2 | 特征长度 (Lφ) | `"LENGTH"` | Number | – | **Required** |
| 3 | 轨道维护质量 · 精心维护: 0 · 标准维护: 1 | `"MAINTAIN_TYPE"` | Integer | – | **Required** |
| 4 | 考虑动力效应折减 | `"OPT_REDUCE_EFF"` | Boolean | false | Optional |
| 5 | 覆土高度 (h) · 当 "OPT_REDUCE_EFF": true 时 | `"HEIGHT_COVER"` | Number | – | **Required** |
| 6 | 动力系数 (φ) · 当 "INPUT_TYPE": 1 时 | `"DYN_FACTOR"` | Number | – | **Required** |

### Python 示例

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

## 29. /db/MLTT – Lane Support – All Forces/Moments – Element（车道支承 – 所有内力/弯矩 – 单元）<a id="db-mltt"></a>

> 指定针对所有构件内力/弯矩的车道支承单元（Truss·Beam·Plate）。`"Assign"` 的键为单元 ID。（2026-11-30 官方新增）

**Input URI:** `{base url}/db/MLTT`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - Element ↗](https://support.midasuser.com/hc/en-us/articles/64860263518361)

> 官方请求示例分为两种情形：Moving Load Code 为 AASHTO LRFD 或 New Zealand 时（无 `RF`），以及 PENNDOT 时（含 `RF`）。

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 单元类型范围：以 Assign 键为 ID 的单元的类型 · Truss: "TRUSS" · Beam: "BEAM" · Plate: "PLATE" | `"TYPE"` | string (enum) | - | **Required** |
| 2 | 折减系数 · 90%: 0 · 100%: 1 当 Moving Load Code = PENNDOT 时 | `"RF"` | integer (enum) | - | Optional |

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

### Python 示例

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

## 30. /db/MLTT-ELNK – Lane Support – All Forces/Moments – Elastic Link（车道支承 – 所有内力/弯矩 – 弹性连接）<a id="db-mltt-elnk"></a>

> 指定针对所有构件内力/弯矩的车道支承弹性连接（Elastic Link）。`"Assign"` 的键为 Elastic Link ID。（2026-11-30 官方新增）

**Input URI:** `{base url}/db/MLTT-ELNK`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - Elastic Link ↗](https://support.midasuser.com/hc/en-us/articles/64860301094553)

> GET 响应的顶层键与 URI 不同，为 `"MLTT_ELNK"`（下划线）（官方 Response 示例）。

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 目标类型 · "ELASTIC LINK" | `"TYPE"` | string (enum) | - | Optional |
| 2 | 折减系数 · 90%: 0 · 100%: 1 当 Moving Load Code = PENNDOT 时 | `"RF"` | integer (enum) | - | Optional |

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

### Python 示例

```python
# Elastic Link 1, 2를 차선 지지 링크로 지정 (PENNDOT, 감소계수 지정)
result = mv_post("MLTT-ELNK", {
    "1": {"TYPE": "ELASTIC LINK", "RF": 0},
    "2": {"TYPE": "ELASTIC LINK", "RF": 1},
})
print(result)
```

---

## 31. /db/MLTT-NLNK – Lane Support – All Forces/Moments – General Link（车道支承 – 所有内力/弯矩 – 一般连接）<a id="db-mltt-nlnk"></a>

> 指定针对所有构件内力/弯矩的车道支承一般连接（General Link）。`"Assign"` 的键为 General Link ID。（2026-11-30 官方新增）

**Input URI:** `{base url}/db/MLTT-NLNK`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - General Link ↗](https://support.midasuser.com/hc/en-us/articles/64860304634009)

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 目标类型 · "GENERAL LINK" | `"TYPE"` | string (enum) | - | Optional |
| 2 | 折减系数 · 90%: 0 · 100%: 1 当 Moving Load Code = PENNDOT 时 | `"RF"` | integer (enum) | - | Optional |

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

> GET 响应的顶层键与 URI 不同，为 `"MLTT_NLNK"`（下划线）（官方 Response 示例）。

```json
{
  "MLTT_NLNK": {
    "1": { "TYPE": "GENERAL LINK" },
    "2": { "TYPE": "GENERAL LINK" }
  }
}
```

### Python 示例

```python
# General Link 1, 2를 차선 지지 링크로 지정 (AASHTO LRFD)
result = mv_post("MLTT-NLNK", {
    "1": {"TYPE": "GENERAL LINK"},
    "2": {"TYPE": "GENERAL LINK"},
})
print(result)
```

---

## 移动荷载建模工作流示例<a id="workflow-example"></a>

> 桥梁移动荷载分析的完整设置顺序（以 KSCE-LSD15 为准）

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
