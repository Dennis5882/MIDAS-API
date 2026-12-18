# 107. DB – Moving Loads

> **Unofficial reference translation** of [107_DB_Moving_Loads.md](../107_DB_Moving_Loads.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target product:** MIDAS Civil NX (moving loads are Civil NX only) **Base URL:** `https://moa-engineers.midasit.com:443/civil` **Authentication:** `MAPI-Key: <key>` header required on every request **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

> ⚠️ **All endpoints in this section are MIDAS Civil NX only.**

---

## Contents<a id="contents"></a>

| No. | Endpoint | Function |
|-----|----------|------|
| 1 | [/db/MVCD](#db-mvcd) | Moving Load Code |
| 2 | [/db/LLAN](#db-llan) | Traffic Line Lanes |
| 3 | [/db/LLANch](#db-llanch) | Traffic Line Lanes – China |
| 4 | [/db/LLANid](#db-llanid) | Traffic Line Lanes – India |
| 5 | [/db/LLANtr](#db-llantr) | Traffic Line Lanes – Transverse |
| 6 | [/db/LLANop](#db-llanop) | Traffic Line Lanes – Moving Load Optimization |
| 7 | [/db/SLAN](#db-slan) | Traffic Surface Lanes |
| 8 | [/db/SLANch](#db-slanch) | Traffic Surface Lanes – China |
| 9 | [/db/SLANop](#db-slanop) | Traffic Surface Lanes – Moving Load Optimization |
| 10 | [/db/MVHL](#db-mvhl) | Vehicles (AASHTO / LRFD / Canada / BS / Eurocode / Korea, etc.) |
| 11 | [/db/MVHLtr](#db-mvhltr) | Vehicles – Transverse |
| 12 | [/db/MVLD](#db-mvld) | Moving Load Cases |
| 13 | [/db/MVLDch](#db-mvldch) | Moving Load Cases – China |
| 14 | [/db/MVLDid](#db-mvldid) | Moving Load Cases – India |
| 15 | [/db/MVLDbs](#db-mvldbs) | Moving Load Cases – BS |
| 16 | [/db/MVLDeu](#db-mvldeu) | Moving Load Cases – Eurocode |
| 17 | [/db/MVLDpl](#db-mvldpl) | Moving Load Cases – Poland |
| 18 | [/db/MVLDtr](#db-mvldtr) | Moving Load Cases – Transverse |
| 19 | [/db/CRGR](#db-crgr) | Concurrent Reaction Group |
| 20 | [/db/CJFG](#db-cjfg) | Concurrent Joint Force Group |
| 21 | [/db/MVHC](#db-mvhc) | Vehicle Classes |
| 22 | [/db/SINF](#db-sinf) | Plate Element for Influence Surface |
| 23 | [/db/MLSP](#db-mlsp) | Lane Support – Negative Moments at Interior Piers |
| 24 | [/db/MLSR](#db-mlsr) | Lane Support – Reactions at Interior Piers |
| 25 | [/db/DYLA](#db-dyla) | Dynamic Load Allowance |
| 26 | [/db/IMPF](#db-impf) | Additional Impact Factor |
| 27 | [/db/DYFG](#db-dyfg) | Railway Dynamic Factor |
| 28 | [/db/DYNF](#db-dynf) | Railway Dynamic Factor by Element |
| 29 | [/db/MLTT](#db-mltt) | Lane Support – All Forces/Moments – Element |
| 30 | [/db/MLTT-ELNK](#db-mltt-elnk) | Lane Support – All Forces/Moments – Elastic Link |
| 31 | [/db/MLTT-NLNK](#db-mltt-nlnk) | Lane Support – All Forces/Moments – General Link |

---

## Common Python helper<a id="python-helpers"></a>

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

## 1. /db/MVCD – Moving Load Code<a id="db-mvcd"></a>

> Sets the design code used for moving load analysis.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Moving Load Code ¹⁾ | `"CODE"` | String | – | Required |

**¹⁾ Moving Load Code value table**

| Design code | CODE value |
|-----------|---------|
| KSCE-LSD15 (Korea) | `"KSCE-LSD15"` |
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

### Python Example

```python
# 이동하중 코드를 KSCE-LSD15로 설정
result = mv_post("MVCD", {
    "1": {"CODE": "KSCE-LSD15"}
})
print(result)
```

---

## 2. /db/LLAN – Traffic Line Lanes<a id="db-llan"></a>

> Defines lane paths based on bridge girder elements (Beam Element).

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

### Parameters – COMMON

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Name of Line Lane | `"LL_NAME"` | String | – | Required |
| 2 | Lane Width ¹⁾ | `"WIDTH"` | Number | – | Required |
| 3 | Wheel Spacing | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 4 | Transverse Lane Optimization ²⁾ | `"OPT_AUTO_LANE"` | Boolean | false | Optional |
| 5 | Allow Width for Optimization ²⁾ | `"ALLOW_WIDTH"` | Number | – | Optional |
| 6 | Load Distribution · Lane Element: "LANE" · Cross Beam: "CROSS" | `"LOAD_DIST"` | String | – | **Required** |
| 7 | Name of Structure Group ³⁾ | `"GROUP_NAME"` | String | Blank- | Optional |
| 8 | Skew Start ³⁾ | `"SKEW_START"` | Number | 0 | Optional |
| 9 | Skew End ³⁾ | `"SKEW_END"` | Number | 0 | Optional |
| 10 | Moving Direction · Forward: "FORWARD" · Backward: "BACKWARD" · Both: "BOTH" | `"MOVING"` | String | – | **Required** |

> ¹⁾ Valid only for Eurocode, Australia, Poland, BS, Russia, South Africa  
> ²⁾ Not available for Taiwan  
> ³⁾ Used only when Load Distribution is Cross Beam

### Parameters – LANE_ITEMS (additional fields by code)

| Code | Additional Keys | Description |
|------|----------|------|
| KSCE-LSD15, Canada, BS, Russia, South Africa | `"ECC"` | Eccentricity (Optional) |
| Korea, AASHTO Standard, Taiwan | `"ECC"`, `"FACT"`, `"SPAN_START"` | ECC, impact factor, span start |
| AASHTO LRFD | `"ECC"`, `"SPAN_START"`, `"CENT_F"` | ECC, span start, centrifugal force factor |
| PENNDOT | `"ECC"`, `"SPAN_START"` | ECC, span start |
| Eurocode | `"ECC"`, `"ECCEN_VERT_LOAD"` | ECC, vertical eccentricity considering cant |
| Australia, Poland | `"ECC"`, `"SPAN_START"` | ECC, span start |

### Python Example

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
**Additional fields from the OM source — Traffic Line Lanes ([35955170613273](https://support.midasuser.com/hc/en-us/articles/35955170613273))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 3. /db/LLANch – Traffic Line Lanes – China<a id="db-llanch"></a>

> Lane path for the China code. The impact factors for Chinese urban bridges and highway bridges are specified separately.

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

### Parameters – COMMON

Same structure as LLAN COMMON (`"LL_NAME"`, `"LOAD_DIST"`, `"MOVING"`, etc.)

### Parameters – LANE_ITEMS

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Element No. | `"ELEM"` | Integer | – | Required |
| 2 | Eccentricity | `"ECC"` | Number | 0 | Optional |
| 3 | Span Length | `"SPAN"` | Number | 0 | Optional |
| 4 | Span Start | `"SPAN_START"` | Boolean | false | Optional |
| 5 | Scale Factor | `"SCALE_FACTOR"` | Number | 0 | Optional |

### Python Example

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
**Additional fields from the OM source — Traffic Line Lanes - China ([35955208713241](https://support.midasuser.com/hc/en-us/articles/35955208713241))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 4. /db/LLANid – Traffic Line Lanes – India<a id="db-llanid"></a>

> Lanes for the India (IRC) code. The impact factor is specified either by IF/CDA or by span length.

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

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Element No. | `"ELEM"` | Integer | – | Required |
| 2 | Eccentricity | `"ECC"` | Number | 0 | Optional |
| 3 | Option · IF/CDA: 0 · Span Length: 1 | `"IMPACT_SPAN"` | Integer | 0 | Optional |
| 4 | Scale Factor · When "IMPACT_SPAN": 0 | `"IMPACT_FACTOR"` | Number | 0 | Optional |
| 5 | Span Length · When "IMPACT_SPAN": 1 | `"SPAN"` | Number | 0 | Optional |

### Python Example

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
**Additional fields from the OM source — Traffic Line Lanes - India ([35955251576089](https://support.midasuser.com/hc/en-us/articles/35955251576089))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `ELEMS`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 5. /db/LLANtr – Traffic Line Lanes – Transverse<a id="db-llantr"></a>

> Lanes for the Transverse moving load code. Only per-element load factors are defined.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Name of Line Lane | `"LL_NAME"` | String | – | Required |
| 2 | Lane Items · Insert the data as an object | `"LANE_ITEMS"` | Array[Object] | – | **Required** |
| (1) | Element ID | `"ELEM"` | Integer | – | Required |
| (2) | Factor | `"FACTOR"` | Number | – | Required |

### Python Example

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
**Additional fields from the OM source — Traffic Line Lanes - Transverse ([35955355080217](https://support.midasuser.com/hc/en-us/articles/35955355080217))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `ELEMS`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 6. /db/LLANop – Traffic Line Lanes – Moving Load Optimization<a id="db-llanop"></a>

> Lane definition dedicated to Moving Load Optimization.  
> Automatically searches for the optimal position within the lane width.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Name of Line Lane | `"LL_NAME"` | String | – | Required |
| 2 | Load Distribution · Lane Element: "LANE" · Cross Beam: "CROSS" | `"LOAD_DIST"` | String | – | **Required** |
| 3 | Name of Structure Group ²⁾ | `"GROUP_NAME"` | String | `""` | Optional |
| 4 | Skew Start ²⁾ | `"SKEW_START"` | Number | 0 | Optional |
| 5 | Skew End ²⁾ | `"SKEW_END"` | Number | 0 | Optional |
| 6 | Moving Direction · Forward: "FORWARD" · Backward: "BACKWARD" · Both: "BOTH" | `"MOVING"` | String | – | **Required** |
| 7 | Optimization Lane | `"OPTIM_WIDTH"` | Number | – | **Required** |
| 8 | Lane Width | `"LANE_WIDTH"` | Number | – | Required |
| 9 | Offset Type (Generate Analysis Lanes) · Number of Lane: 0 · Offset from Centerline: 1 | `"OFFSET_TYPE"` | Integer | – | **Required** |
| 10 | Divide Number (Number of Lanes) · if "OFFSET_TYPE": 0 | `"DIVIDE_NUM"` | Integer | 1 | Optional |
| 11 | Analysis Lane Offset · if "OFFSET_TYPE": 1 | `"ANAL_LANE_OFFSET"` | Number | 1 | Optional |
| 12 | Wheel Spacing | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 13 | Margin | `"MARGIN"` | Number | 0 | Optional |
| 14 | Lane Items · Insert the data as an object | `"LANE_ITEMS"` | Array[Object] | – | **Required** |

### Python Example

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
**Additional fields from the OM source — Traffic Line Lanes - Moving Load Optimizaion ([35955410961689](https://support.midasuser.com/hc/en-us/articles/35955410961689))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9 | Use Straddling Lane Type ¹⁾ | `"OPT_STRADD"` | Boolean | false | Optional |
| (3) | [China] Span length | `"SPAN"` | Number | 0 | Optional |
| (5) | Scale Factor | `"SCALE_FACTOR"` | Number | 0 | Optional |

Keys found only in the Schema/request examples (may include typos in the source): `ELEMS`, `SPAN_START_NO_LIST`, `SPECIAL_LANE_ITEMS`

<!-- /om-fields -->


---

## 7. /db/SLAN – Traffic Surface Lanes<a id="db-slan"></a>

> Surface lane path based on Plate Elements. The lane path is defined by nodes.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Name of Surface Lane | `"NAME"` | String | – | Required |
| 2 | Lane Width | `"WIDTH"` | Number | – | Required |
| 3 | Wheel Spacing | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 4 | Skew Start | `"SKEW_START"` | Number | 0 | Optional |
| 5 | Skew End | `"SKEW_END"` | Number | 0 | Optional |
| 6 | Transverse Lane Optimization ¹⁾ | `"bOPTIMIZE"` | Boolean | false | Optional |
| 7 | Allow Width for Optimization ¹⁾ | `"ALLOW_WIDTH"` | Number | 0 | Optional |
| 8 | Moving Direction · Forward: "FORWARD" · Backward: "BACKWARD" · Both: "BOTH" | `"MV_DIR"` | String | – | **Required** |
| 9 | Sequence Number (Unique) | `"SEQ"` | Integer | 1 | Optional |
| 10 | Lane Items · Insert the data as an object | `"LANE_ITEMS"` | Array[Object] | – | **Required** |

> ¹⁾ Not available for India and Taiwan

### Parameters – LANE_ITEMS (additional fields by code)

| Code | Additional Keys | Description |
|------|----------|------|
| KSCE-LSD15, Canada, BS, Russia, South Africa | `"NODE"`, `"OFFSET"` | Nodes, eccentricity |
| Korea, AASHTO Standard, Taiwan | `"NODE"`, `"OFFSET"`, `"IMPACT_FACTOR"`, `"bSPAN_START"` | +impact factor, span start |
| AASHTO LRFD | `"NODE"`, `"OFFSET"`, `"bSPAN_START"`, `"CENTRI_FORCE"` | +span start, centrifugal force factor |
| PENNDOT, Australia, Poland | `"NODE"`, `"OFFSET"`, `"bSPAN_START"` | +span start |
| India | `"NODE"`, `"OFFSET"`, `"IMPACT_SPAN_TYPE"`, `"IMPACT_FACTOR_INDIA"`, `"SPAN_LENGTH"` | Branches by impact method |
| Eurocode | `"NODE"`, `"OFFSET"`, `"ECCEN_VERT_LOAD"` | +vertical eccentricity considering cant |

### Python Example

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

## 8. /db/SLANch – Traffic Surface Lanes – China<a id="db-slanch"></a>

> Surface lanes for the China code. A span length (`SPAN_LENGTH`) is additionally specified for each node.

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

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Node No. | `"NODE"` | Integer | – | Required |
| 2 | Offset Distance to Lane Center | `"OFFSET"` | Number | 0 | Optional |
| 3 | Span Length | `"SPAN_LENGTH"` | Number | 0 | Optional |

### Python Example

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
**Additional fields from the OM source — Traffic Surface Lanes - China ([35956917206425](https://support.midasuser.com/hc/en-us/articles/35956917206425))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9 | Sequence Number (Unique) | `"SEQ"` | Integer | 1 | Optional |

<!-- /om-fields -->


---

## 9. /db/SLANop – Traffic Surface Lanes – Moving Load Optimization<a id="db-slanop"></a>

> Surface lanes dedicated to Moving Load Optimization. Searches for the optimal position within the lane width.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Name of Surface Lane | `"LANE_NAME"` | String | – | **Required** |
| 2 | Skew Start | `"SKEW_START"` | Number | 0 | Optional |
| 3 | Skew End | `"SKEW_END"` | Number | 0 | Optional |
| 4 | Moving Direction · Forward: "FORWARD" · Backward: "BACKWARD" · Both: "BOTH" | `"MOVING"` | String | – | **Required** |
| 5 | Optimization Lane | `"OPTIMIZE_WIDTH"` | Number | – | **Required** |
| 6 | Lane Width | `"LANE_WIDTH"` | Number | – | Required |
| 7 | Wheel Spacing | `"WHEEL_SPACE"` | Number | 0 | Optional |
| 8 | Margin | `"MARGIN"` | Number | 0 | Optional |
| 9 | Offset Type (Generate Analysis Lanes) · Number of Lane: 0 · Offset from Centerline: 1 | `"OFFSET_TYPE"` | Integer | – | **Required** |
| 10 | Divide Number (Number of Lanes) · if "OFFSET_TYPE": 0 | `"DIVIDE_NUM"` | Integer | 1 | Optional |
| 11 | Analysis Lane Offset · if "OFFSET_TYPE": 1 | `"ANALYSIS_LANE_OFFSET"` | Number | 1 | Optional |
| 12 | Lane Items · Insert the data as an object | `"ITEMS"` | Array[Object] | – | **Required** |
| (1) | Node Key | `"NODE_KEY"` | Integer | – | Required |
| (2) | Offset | `"OFFSET"` | Number | 0 | Optional |
| (3) | Impact Factor / Centrifugal Force | `"FACTOR"` / `"CENT_F"` | Number | 0 | Optional |
| (4) | Span Start | `"SPAN_START"` | Boolean | false | Optional |

> ⚠️ The official Specifications table gives the required column of `MARGIN` as `Optional9`. Treated as a typo and written as `Optional`.

### Python Example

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
**Additional fields from the OM source — Traffic Surface Lanes - Moving Load Optimization ([35956982840473](https://support.midasuser.com/hc/en-us/articles/35956982840473))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9 | Use Straddling Lane Type ¹⁾ | `"OPT_STRADD"` | Boolean | false | Optional |
| 13 | [China] Lane Items · Insert the data as an object | `"CHINA_ITEMS"` | Array [Object] | - | **Required** |
| (3) | Span Length | `"SPAN_LENGTH"` | Number | 0 | Optional |

Keys found only in the Schema/request examples (may include typos in the source): `LANE_ID`

<!-- /om-fields -->


---

## 10. /db/MVHL – Vehicles<a id="db-mvhl"></a>

> Defines moving load vehicles. The design code is distinguished by the `STANDARD_CODE` field, and both predefined vehicles (`VEHICLE_TYPE_NAME`) and user-defined vehicles (`USER_LOAD_TYPE`) are supported.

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

Taiwan (`MVLD_CODE: 4`) uses `VEH_DEFAULT`. Standard vehicles are defined with `STANDARD_CODE: "CNS"` and the vehicle name; user-defined vehicles with `USER_LOAD_TYPE` plus `VEH_DEFAULT`/`LOAD_ITEMS`.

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

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Function Name · Taiwan: 4 | `"MVLD_CODE"` | Integer | - | **Required** |
| 2 | Vehicular Load Name | `"VEHICLE_LOAD_NAME"` | String | - | **Required** |
| 3 | Vehicular Load Number · Standard: 1 · User Defined: 2 | `"VEHICLE_LOAD_NUM"` | Integer | - | **Required** |
| 4 | Vehicular Type Name ¹⁾ | `"VEHICLE_TYPE_NAME"` | String | - | **Required** |
| 5 | Standard Code ¹⁾ | `"STANDARD_CODE"` | String | - | **Required** |
| 6 | User Defined Load Type · Truck/Lane: "Truck/Lane" · Train: "Train Load" ²⁾ | `"USER_LOAD_TYPE"` | String | - | **Required** |
|  | **For User Defined Vehicle - Truck/Lane** |  |  |  |  |
| 7 | Vehicle | `"VEH_DEFAULT"` | Object | - | **Required** |
| (1) | └ Uniform Distribution Load | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| (2) | └ Axle Load for Member Force | `"PL"` | Number | 0 | Optional |
| (3) | └ Axle Load for Moment | `"PLM"` | Number | 0 | Optional |
| (4) | └ Axle Load for Shear force | `"PLV"` | Number | 0 | Optional |
| (5) | └ Add Centrifugal Force | `"CENT_F"` | Boolean | false | Optional |
| 8 | Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| (1) | └ Load | `"POINT_LOAD"` | Number | - | **Required** |
| (2) | └ Spacing | `"POINT_DIST"` | Number | - | **Required** |
|  | **For User Defined Vehicle - Train** |  |  |  |  |
| 7 | Vehicle | `"VEH_DEFAULT"` | Object | - | **Required** |
| (1) | └ Distribution Load - dW1 | `"W1"` | Number | 0 | Optional |
| (2) | └ Spacing - dD1 | `"D1"` | Number | 0 | Optional |
| (3) | └ Distribution Load - dW2 | `"W2"` | Number | 0 | Optional |
| (4) | └ Spacing - dD2 | `"D2"` | Number | 0 | Optional |
| 8 | Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| (1) | └ Load | `"POINT_LOAD"` | Number | - | **Required** |
| (2) | └ Spacing | `"POINT_DIST"` | Number | - | **Required** |

#### ¹⁾ Standard Code & Vehicle Type Name — Taiwan

| No. | Standard Code | Vehicle Type Name |
| --- | --- | --- |
| 1 | Taiwan · `"CNS"` | `"HS20-44(MS18)"` · `"HS15-44(MS13.5)"` · `"H20-44(M18)"` · `"H15-44(M13.5)"` · `"H10-44(M9)"` · `"HS-20-44(MS18)"` · `"HS-15-44(MS13.5)"` · `"H-20-44(M18)"` · `"H-15-44(M13.5)"` · `"H-10-44(M9)"` · `"C-AML"` |

> ²⁾ ⚠️ The official Specifications table writes the Train value as `"Train Load"` (with a space), but the official Request Example "Vehicle - User Defined" uses `"USER_LOAD_TYPE": "TrainLoad"` (no space) (same in en-us and ko text, checked 2026-12-03). The table keeps the source wording; following the examples-first principle, refer to `"TrainLoad"` for requests.

### Parameters – Common

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Moving Load Code (Integer) | `"MVLD_CODE"` | Integer | – | Required |
| 2 | Vehicular Load Name | `"VEHICLE_LOAD_NAME"` | String | – | **Required** |
| 3 | Vehicular Load Number | `"VEHICLE_LOAD_NUM"` | Integer | – | Required |
| 4 | Vehicular Type Name | `"VEHICLE_TYPE_NAME"` | String | – | Required |
| 5 | Standard Code ¹⁾ | `"STANDARD_CODE"` | String | – | Required |
| 6 | User Defined Load Type | `"USER_LOAD_TYPE"` | String | – | Optional |
| 7 | Default Parameters | `"VEH_DEFAULT"` | Object | – | Required |
| 8 | Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array[Object] | – | Optional |

> ¹⁾ Main STANDARD_CODE values: `"AASHTO-STD"`, `"AASHTO-LRFD"`, `"KS-RB"`, `"KS2005"`, `"KSCE-LSD15"`, `"BS"`, `"EUROCODE"`, `"CANADA"`, `"AUSTRALIA"`, `"CHINA"`, `"INDIA"`, `"CNS"`(Taiwan), `"POLAND"`, `"RUSSIA"`, `"SOUTH_AFRICA"`

### Parameters – VEH_DEFAULT (common fields)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Uniform Load | `"UNIFORM_LOAD"` | Number | – | Optional |
| 2 | Dynamic Load Allowance (%) | `"DYN_LOAD_ALLOWANCE"` | Number | – | Optional |
| 3 | Width 1 (W1) | `"W1"` | Number | – | Optional |
| 4 | Width 2 (W2) | `"W2"` | Number | – | Optional |
| 5 | Distance 1 (D1) | `"D1"` | Number | – | Optional |
| 6 | Distance 2 (D2) | `"D2"` | Number | – | Optional |
| 7 | [For User Defined Vehicle - Truck/Lane] Axle Load for Member Force | `"PL"` | Number | – | Optional |
| 8 | [For User Defined Vehicle - Truck/Lane] Axle Load for Moment | `"PLM"` | Number | – | Optional |
| 9 | [For User Defined Vehicle - Truck/Lane] Axle Load for Shear force | `"PLV"` | Number | – | Optional |
| 10 | Add Centrifugal Force | `"CENT_F"` | Boolean | false | Optional |

### Parameters – LOAD_ITEMS (user-defined vehicle)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Point Load | `"POINT_LOAD"` | Number | – | Required |
| 2 | Point Distance | `"POINT_DIST"` | Number | – | Required |

### Parameters – VEH_KSCE_LSD15 (`STANDARD_CODE: "KSCE-LSD15"` only)

- **Source**: [Vehicles - KSCE-LSD15](https://support.midasuser.com/hc/en-us/articles/35958367637273-Vehicles-KSCE-LSD15)

> ℹ️ **Added 2026-07-30.** When `STANDARD_CODE` is `"KSCE-LSD15"`, this dedicated object is used instead of `VEH_DEFAULT` (it is documented only in the separate official article "Vehicles - KSCE-LSD15", so earlier versions missed it). In the official Specifications table, required/optional status differs across 5 cases — Standard vehicle, user-defined Truck/Lane (1st/2nd Model), Train and Lane — so the table below merges all fields based on the JSON Schema. Actual required status depends on the `USER_LOAD_TYPE`/`LENGTH_LANE` combination; see the examples.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | [For Standard Vehicle] Load Type · Only for "KL-510LNE" / 75% of Design Load: 0 / 25% of Design Load: 1 ¹⁾ | `"LOAD_TYPE"` | Integer | `0` | Optional |
| 2 | Lane Loaded Length | `"LOADED_LENGTH"` | Number | `60` | Optional |
| 3 | Distribution Load Not Exceeding Loaded Length | `"W1"` | Number | `12.7` | Optional |
| 4 | Distribution Load Exceeding Loaded Length | `"W2"` | Number | `12.7` | Optional |
| 5 | [For User Defined Vehicle - Train] Spacing - dD1 | `"D1"` | Number | `0` | Optional |
| 6 | [For User Defined Vehicle - Train] Spacing - dD2 | `"D2"` | Number | `0` | Optional |
| 7 | Exponent to Calculate Distribution Load of W2 | `"EXP"` | Number | `0.1` | Optional |
| 8 | Dynamic Load Allowance (%) | `"DYN_LOAD_ALLOWANCE"` | Number | `0` | Optional |
| 9 | Length of Lane Load · `0`=1st Model / `1`=2nd Model | `"LENGTH_LANE"` | Integer | — | Required |
| 10 | [For Standard Vehicle] Length of Lane Load (User) · if "LENGTH_LANE": 0 | `"LENGTH_LANE_USER"` | Number | `0` | Optional |
| 11 | Convert Point Load to Distributed Load | `"CONVERT_DIST_LOAD"` | Boolean | `false` | Optional |
| 12 | [For User Defined Vehicle - Lane] Number of Uniform Load · N: N-1 | `"UNIFORM_LOAD_NUM"` | Number | `0` | Optional |
| 13 | [For User Defined Vehicle - Lane] Distance | `"UNIFORM_LOAD_DIST"` | Number | `0` | Optional |
| 14 | [For User Defined Vehicle - Lane] Uniform Load | `"UNIFORM_LOAD_W"` | Number | — | **Required** |
| 15 | [For User Defined Vehicle - Lane] Uniform Load Length | `"UNIFORM_LOAD_LOAD_LENGTH_L"` | Number | — | **Required** |
| 16 | Define Axle Load · Insert data as object | `"POINT_ITEMS"` | Array [Object] | — | Required |
| 16-1 | └ Load | `POINT_ITEMS[].POINT_LOAD` | Number | — | Required |
| 16-2 | └ Spacing | `POINT_ITEMS[].POINT_DIST` | Number | — | Required |
| 16-3 | └ Equivalent distributed load length — when `CONVERT_DIST_LOAD: true` | `POINT_ITEMS[].POINT_DIST2` | Number | `0` | Optional |

> ¹⁾ The official Specifications table says `LOAD_TYPE` is only for `"KL-510LNE"`, but the official Request Examples include `"LOAD_TYPE": 0` in the `KL-510TRK` and `KL-510FTG` standard vehicle examples as well. The field itself is carried in every standard vehicle request (default `0`), and the value `1` (25% of Design Load) appears meaningful only for `KL-510LNE` — reflected based on the examples per the CLAUDE.md principle.

**Request example — Standard vehicle (Standard)**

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

**Request example — User Defined Truck/Lane**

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

### Parameters – Country-specific VEH_XX objects<a id="parameters-veh-xx"></a>

> ⚠️ **Checked 2026-08-25.** The previous document described `VEH_DEFAULT` as if it applied to every `STANDARD_CODE`, but in fact only 5 codes — AASHTO Standard/LRFD, PENNDOT, Korea (KS-RB) and Taiwan — use `VEH_DEFAULT`; the other countries each use a dedicated object (`VEH_CA`/`VEH_BS`/`VEH_EUROCODE`/`VEH_AU`/ `VEH_PL`/`VEH_RU`/`VEH_ZA`/`VEH_CN`/`VEH_IN`) (same pattern as `VEH_KSCE_LSD15` for KSCE-LSD15). Country-specific schemas are added below. Canada/Australia/South Africa/China/Poland document all sub-modes; for BS/Eurocode/Russia/India the source itself is very large (multiple standards, 10+ sub-modes mixed), so only representative modes are documented (same "representative example" principle as SECT/TDMT) — for all sub-modes, see the source link in each document.

**VEH_CA (Canada, `STANDARD_CODE: "CANADA"`)** — [Source](https://support.midasuser.com/hc/en-us/articles/35957455014041)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| Common to standard vehicles | | | | | |
| 1 | Dynamic Load Allowance Option · Auto:`0` · User:`1` | `"DYNA_FACTOR"`(under `DYNA`) | Integer | `0` | Optional |
| 2 | Dynamic Load Factor · Only one axle of the CL-W Truck is used | `"DYNA_FACT_1_AXLE"`(under `DYNA`) | Number | 0 | Optional |
| 3 | Dynamic Load Factor · Any two axle, or axles 1, 2 and 3 are used | `"DYNA_FACT_2_AXLE"`(under `DYNA`) | Number | 0 | Optional |
| 4 | Dynamic Load Factor · Three axles except for axles 1,2, and 3 or more than three axles are used | `"DYNA_FACT_3_AXLE"`(under `DYNA`) | Number | 0 | Optional |
| User Defined Vehicle - Truck/Lane additions | | | | | |
| 5 | Uniform Distribution Load | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| 6 | [For User Defined Vehicle - Truck/Lane] Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined Vehicle - Permit Truck additions | | | | | |
| 7 | Permit Load | `"PERMIT_LOAD"` | Object | - | Required |
| (1) | └ Impact Factor | `PERMIT_LOAD.IMPACT_FACTOR` | Number | 0 | Optional |
| (2) | └ Axle Types array · `AXLE_TYPE`/`EVENLY_DIST_LOAD`/`SYMMETRIC_VEHICLE`/`POINT_ITEMS`(`POINT_LOAD`/`POINT_DIST`) | `PERMIT_LOAD.AXLE_TYPES` | Array [Object] | - | Required |
| (3) | └ Permit Load array · `AXLE_TYPE`/`SPACING`/`EQUAL_J_NVSIDX` | `PERMIT_LOAD.PERMIT_LOADS` | Array [Object] | - | Required |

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

**VEH_AU (Australia, `STANDARD_CODE: "AUSTRALIA"`)** — [Source](https://support.midasuser.com/hc/en-us/articles/35957830747033)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| AS 5100.2 - Road Traffic | | | | | |
| 1 | Dynamic Load Allowance | `"DYN_LOAD_ALLOWANCE"` | Number | 0 | Optional |
| 2 | [For Standard Vehicle - AS 5100.2 - Road Traffic] Fatigue Option · Only for "M1600 without UDL" | `"FATIGUE"` | Boolean | `false` | Optional |
| AS 5100.2 - Rail Traffic Load | | | | | |
| 3 | Dynamic Load Allowance — Bending Moment | `"DYN_LOAD_ALLOWANCE"` | Number | 0 | Optional |
| 4 | Dynamic Load Allowance — All Other Effects | `"DYN_LOAD_ALLOWANCE2"` | Number | 0 | Optional |
| 5 | Increment of Distance | `"INCRE_LENGTH"` | Number | - | Required |
| AS 5100.2 - Heavy Load Platform & Rating Vehicles | | | | | |
| 6 | [For Standard Vehicle - AS 5100.2 - Heavy Load Platform & Rating Vehicles] Uniform Distribution Load · Loaded Length is Exceeding 150m · Only for "L44 Lane Load" | `"W2"` | Number | 0 | Optional |
| User Defined - Truck/Lane | | | | | |
| 7 | Variable Spacing(D6~D7) Option | `"VAR_SPACING"` | Boolean | `false` | Optional |
| 8 | Fatigue Option | `"FATIGUE"` | Boolean | `false` | Optional |
| 9 | [For User Defined Vehicle - Truck/Lane] Uniform Distribution Load · if "FATIGUE": true | `"UNIFORM_LOAD"` | Number | 0 | Optional |
| 10 | Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined - Train | | | | | |
| 11 | Uniform Distribution Load | `"W1"` | Number | 0 | Optional |
| 12 | Loaded Length | `"D1"` | Number | 0 | Optional |
| User Defined - Rail Traffic Load | | | | | |
| 13 | Group Number | `"GROUP_NUM"` | Integer | - | Required |
| User Defined - Permit Truck | | | | | |
| 14 | [For User Defined Vehicle - Permit Truck] Permit Load | `"PERMIT_LOAD"` | Object | - | Required |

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

**VEH_ZA (South Africa, `STANDARD_CODE: "NA"`/`"NB"`/`"NC"`)** — [Source](https://support.midasuser.com/hc/en-us/articles/35958066812057)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| NA Type | | | | | |
| 1 | Unit Length for Loaded Length Increment Option | `"INCRE_LENGTH"` | Boolean | `false` | Optional |
| 2 | Increment Length | `"INCRE_LENGTH_VALUE"` | Number | 0 | Optional |
| NB Type | | | | | |
| 3 | [For Standard Vehicle - NB Type] Number of Unit · 36 or 24 | `"UNIT_NUM"` | Number | - | **Required** |
| NC Type | | | | | |
| 4 | Consider Load Area Giving Opposite Contribution | `"OPPOSITE"` | Boolean | `false` | Optional |
| User Defined - NA Type additions | | | | | |
| 5 | [For User Defined Vehicle - NA Type] Uniform Distribution Load · Not Exceeding Loaded Length | `"W1"` | Number | - | Required |
| 6 | [For User Defined Vehicle - NA Type] Uniform Distribution Load · Exceeding Loaded Length | `"W2"` | Number | - | Required |
| 7 | [For User Defined Vehicle - NA Type] Uniform Distribution Load · Exceeding Loaded Length | `"W3"` | Number | - | Required |
| 8 | Loaded Length | `"LOADED_LENGTH"` | Number | - | Required |
| 9 | Axle Load(Pa) | `"PA"` | Number | 0 | Optional |
| User Defined - NB Type additions | | | | | |
| 10 | Axle Load(Pb) | `"PB"` | Number | - | Required |
| 11 | Distance between Axle Load(End) | `"D1"` | Number | 0 | Optional |
| 12 | Distance between Axle Load(Middle) | `"D2"` | Number | 0 | Optional |
| 13 | Factor to Calculate D3~D6 | `"DELTA"` | Number | 0 | Optional |
| User Defined - NC Type additions | | | | | |
| 14 | Uniform Distribution Load | `"PRESSURE_LOAD"` | Number | - | Required |
| 15 | [For User Defined Vehicle - NC Type] Number of Load · [a, b, c] | `"NUM_LOAD_ARRAY"` | Array [Integer, 3] | - | **Required** |
| 16 | [For User Defined Vehicle - NC Type] Different Discreate Lengths | `"POINT_DIST_ARRAY"` | Array [Object, 3] | - | **Required** |
| User Defined - Permit Truck additions | | | | | |
| 17 | [For User Defined Vehicle - Permit Truck] Permit Load | `"PERMIT_LOAD"` | Object | - | Required |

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

**VEH_CN (China, for `STANDARD_CODE` see the source ¹⁾ table: JTG/JTJ/CJJ/TB, etc.)** — [Source](https://support.midasuser.com/hc/en-us/articles/35958523379353)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| Common to standard vehicles | | | | | |
| 1 | Impact Factor (z) | `"IMPACT_COEF"` | Number | 0 | Optional |
| 2 | [For Standard Vehicle] Width ³⁾ | `"CROWD_WIDTH"` | Number | 0 | Optional |
| 3 | Distance Between Center of Vehicles | `"DD"` | Number | 0 | Optional |
| Common to User Defined - Truck/Lane | | | | | |
| 4 | Truck/Lane Type · Crawler:`1` · Lane1:`0` · GC:`2` · Lane2:`5` | `"TRUCK_TYPE"` | Integer | - | Required |
| 5 | [For User Defined Vehicle - Truck/Lane: Lane Load 1] Axle Load (P) | `"P_"` | Number | 0 | Optional |
| 6 | [For User Defined Vehicle - Truck/Lane: Lane Load 1] Distribution Load 1 (Qm) | `"QM"` | Number | 0 | Optional |
| 7 | Distribution Load 2(Qq)/Uniform Load(qk), Lane1·2 | `"QQ"` | Number | 0 | Optional |
| 8 | [For User Defined Vehicle - Truck/Lane: Lane Load 2] Axle Load (Pk) | `"PA"` | Number | 0 | Optional |
| 9 | [For User Defined Vehicle - Truck/Lane: Lane Load 2] Loaded Length (L <=) | `"D1"` | Number | 0 | Optional |
| 10 | [For User Defined Vehicle - Truck/Lane: Lane Load 2] Axle Load (Pk) | `"PB"` | Number | 0 | Optional |
| 11 | [For User Defined Vehicle - Truck/Lane: Lane Load 2] Loaded Length (L >=) | `"D2"` | Number | 0 | Optional |
| 12 | [For User Defined Vehicle - Truck/Lane: Crawler Type Load] Uniform Distribution Load (dW1) | `"W_TRAILER"` | Number | 0 | Optional |
| 13 | [For User Defined Vehicle - Truck/Lane: Crawler Type Load] Loaded Length (dD1) | `"D_TRAILER"` | Number | 0 | Optional |
| 14 | Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| User Defined - Train/Exceptional | | | | | |
| 15 | Train/Exceptional Type · Type1:`1` · Type2:`2` · Type3:`3` · Subway:`4` | `"TRAIN_TYPE"` | Integer | - | Required |
| 16 | [For User Defined Vehicle - Train/Exceptional: Type 1 & Type 3] Distribution Load - dW1 | `"W1"` | Number | 0 | Optional |
| 16 | Distribution Load - dW2 | `"W2"` | Number | 0 | Optional |
| 17 | [For User Defined Vehicle - Train/Exceptional: Type 1 & Type 3] Spacing - dD1 | `"D1"` | Number | 0 | Optional |
| 17 | Spacing - dD2 | `"D2"` | Number | 0 | Optional |
| 18 | [For User Defined Vehicle - Train/Exceptional: Type 2] Distance Between Main Vehicle and Front of Heavy Vehicle | `"FD"` | Number | 0 | Optional |
| 18 | Distance Between Main Vehicle and Real of Heavy Vehicle | `"BD"` | Number | 0 | Optional |
| 19 | [For User Defined Vehicle - Train/Exceptional: Subway] Impact Factor Reduction Coefficient (IFR) | `"IMPACT_COEF"` | Number | 0 | Optional |
| 20 | [For User Defined Vehicle - Train/Exceptional: Subway] Axle Load · [P1, P2, P3, P4] | `"P_SUBWAY"` | Array [Number,4] | 0 | Optional |
| 20 | Distance · [D1, D2, D3] | `"D_SUBWAY"` | Array [Number,3] | 0 | Optional |
| 21 | [For User Defined Vehicle - Train/Exceptional: Subway] Distance between Carriages (dD) | `"CARRIAGE_DIST"` | Number | 0 | Optional |
| 21 | Number of Carriage (n) · 1 to 15 | `"NUM_CARRIAGE"` | Integer | - | **Required** |
| 22 | [For User Defined Vehicle - Train/Exceptional: Subway] Axle load for Negative Influence Line (Po) | `"P_OPPOSITE"` | Number | 0 | Optional |
| 23 | [For User Defined Vehicle - Train/Exceptional: Type 2] Axle Load of Heavy Vehicles · Insert the data as an object | `"LOAD_ITEMS2"` | Array [Object] | - | Optional |
| User Defined - Crowd | | | | | |
| 24 | [For User Defined Vehicle - Crowd: Type 1] Crowd Load Type · Type 1: 1 | `"VEHICLE_LOAD_USER_NUM"` | Integer | - | **Required** |
| 25 | [For User Defined Vehicle - Crowd: Type 1] Uniform Distribution Load | `"W_CROWD"` | Number | 0 | Optional |
| 26 | Distribution Load dW/Loaded Length(Type2) | `"W_PRES_1"`/`"D1"`, `"W_PRES_2"`/`"D2"` | Number | 0 | Optional |
| 27 | Width(Type2) | `"DB"` | Number | 0 | Optional |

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

**VEH_PL (Poland, for `STANDARD_CODE` see the source ¹⁾ table)** — [Source](https://support.midasuser.com/hc/en-us/articles/35957893970457)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| Common to PN-85/S-10030 Road Bridge & User Truck/Lane | | | | | |
| 1 | Select Vehicle / Load Type · Vehicle S:`0` · K:`1` · 2S:`2` · Walkway:`3` | `"SEL_VEHICLE"`(standard)/`"SUB_TYPE"`(User) | String/Integer | - | Required |
| 2 | Uniform Distribution Pressure Load · For Vehicle K and Vehicle S | `"PRESSURE_LOAD"` | Number | -(standard, Read Only)/0(User) | - |
| 3 | Horizontal Distance · Only for Vehicle 2S | `"DSPACE"` | Number | -(standard, Read Only)/0(User) | - |
| 4 | Dynamic Amplification Factor Option | `"DYNAMIC_AMP_FACTOR"` | Boolean | `false` | Optional |
| 5 | Factor Type · Auto:`false` · User Input:`true` | `"USER_INPUT"` | Boolean | `false` | Optional |
| 6 | Factor Value | `"AMP"` | Number | 0 | Optional |
| 7 | Axle Load · Insert the data as an object | `"LOAD_ITEMS"` | Array [Object] | - | Optional |
| Common to Military Load Class | | | | | |
| 8 | Select Vehicle | `"SEL_VEHICLE"` | String | - | **Required** |
| 8 | Load Type · Tracked Vehicle: 0 · Wheeled Vehicle: 1 | `"SUB_TYPE"` | Integer | - | **Required** |
| 9 | Nose to Tail Distance | `"NOSE_TAIL_DIST"` | Number | 0 | Optional |
| 10 | Number of Vehicle | `"NUM_VEHICLE"` | Integer/Number | 0 | Optional |
| 11 | [For User Defined Vehicle - Military Load (Tracked Vehicle)] Total Load (P) | `"TOTAL_LOAD"` | Number | 0 | Optional |
| 11 | Tracked Length (D) | `"TRACKED_LENGTH"` | Number | 0 | Optional |
| 12 | Wheel Spacing | `"WHEEL_SPACING"` | Number | 0 | Optional |
| User Defined - Permit Truck | | | | | |
| 13 | [For User Defined Vehicle - Permit Truck] Permit Load | `"PERMIT_LOAD"` | Object | - | Required |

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

**BS, Eurocode, Russia, India — only representative modes documented.** The 4 codes below each contain several standards in the source (e.g. BS mixes BD37/01, BD21/01, BS5400, CS454 and CS458; Russia has 10+ sub-modes such as AK/SK/N14/N11/Subway Trains/Tramcars/NK-80/ NG-60/Walkway), so only the most representative mode is kept as a field table and the rest are referred to the source link.

| Country | VEH_XX | Representative mode | Main fields of the representative mode | Source |
| --- | --- | --- | --- | --- |
| BS | `VEH_BS` | HA(BD37/01·BD21/01) | `"LANE_FACTOR"`(0=BD37/01, 1=BD21/01, 2=User), `"ADD_DATA_BD2101"`(Boolean), `"ADD_DATA_AL"`(Number,Required), `"ADD_DATA_CATEGORY"`/`"ADD_DATA_LOAD_LEVEL"`(Integer), `"LANE_FACTOR_ARRAY"`(Array[Number,4], User only) — HB adds only `"UNIT_NUM"`(Number,Required) | [Vehicles - BS](https://support.midasuser.com/hc/en-us/articles/35957522468889) |
| Eurocode | `VEH_EUROCODE` | EN 1991-2:2003 Load Model 1 | `"SUB_TYPE"`(Integer,Required, Standard Code), `"TANDEM_ADJUST_VALUES"`(Array[Number,3]), `"UDL_ADJUST_VALUES"`(Array[Number,4]), `"AMP_VALUES"`(Array[Number,2], [Tandem,UDL] ψ factors) | [Vehicles - Eurocode](https://support.midasuser.com/hc/en-us/articles/35957725805977) |
| Russia | `VEH_RU` | Road/Railway Bridge (AK) | `"SUB_TYPE"`(Integer,Required), `"RUSSIA_K"`(Integer,Required), `"FATIGUE"`(Boolean), `"SAME_LOADED_L"`(Boolean), `"DYNA_FACTOR"`(0=Auto/1=User), `"DYNA_FACTOR_VALUE"`/`"DYNA_FACTOR_UDL_VALUE"`(Required when User), `"LOAD_FACTOR"`(0=Auto/1=User), `"LOAD_FACTOR_VALUE"`/`"LOAD_FACTOR_UDL_VALUE"`(Required when User), `"LANE_FACTORS_1"`/`"LANE_FACTORS_1_UDL"`(Array[Number,3]) | [Vehicles - Russia](https://support.midasuser.com/hc/en-us/articles/35958016039577) |
| India | `VEH_IN` | IRC:6 Standard Load | Most standard vehicles (Class A/B/AA/70R/40R, etc.) are defined by `STANDARD_CODE` alone without `VEH_IN`. Only the Footway type requires `"FOOTWAY"`(Number,Required) and `"FOOTWAY_WIDTH"`(Number,Required) in addition | [Vehicles - India](https://support.midasuser.com/hc/en-us/articles/35958578983065) |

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

### Python Example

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
**Additional fields from the OM source — Vehicles - AASHTO Standard ([35957125531545](https://support.midasuser.com/hc/en-us/articles/35957125531545))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `S1600`

<!-- /om-fields -->

<!-- om-fields:35957229130521 -->
**Additional fields from the OM source — Vehicles - AASHTO LRFD ([35957229130521](https://support.midasuser.com/hc/en-us/articles/35957229130521))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (1) | [For User Defined Vehicle - Legal/Permit Load] Load Type · Legal Type: 0 · Permit Type: 1 | `"LEGAL_PERMIT_TYPE"` | Integer | - | **Required** |
| (3) | Distance · Only for Legal Type | `"COMBINED_TRUCK_SPACE"` | Number | 0 | Optional |
| (4) | Uniform Distribution Load | `"COMBINED_UNIFORM_LOAD"` | Number | 0 | Optional |
| (5) | Reduction Factor (%) · Only for Legal Type | `"LEGAL_R"` | Number | 0 | Optional |

<!-- /om-fields -->

<!-- om-fields:35957369367321 -->
**Additional fields from the OM source — Vehicles - PENNDOT ([35957369367321](https://support.midasuser.com/hc/en-us/articles/35957369367321))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `S1600`

<!-- /om-fields -->

<!-- om-fields:35957522468889 -->
**Additional fields from the OM source — Vehicles - BS ([35957522468889](https://support.midasuser.com/hc/en-us/articles/35957522468889))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

Keys found only in the Schema/request examples (may include typos in the source): `VEHICLE_SPEED`

<!-- /om-fields -->

<!-- om-fields:35957725805977 -->
**Additional fields from the OM source — Vehicles - Eurocode ([35957725805977](https://support.midasuser.com/hc/en-us/articles/35957725805977))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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
**Additional fields from the OM source — Vehicles - Russia ([35958016039577](https://support.midasuser.com/hc/en-us/articles/35958016039577))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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
**Additional fields from the OM source — Vehicles - Korea ([35958302958745](https://support.midasuser.com/hc/en-us/articles/35958302958745))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `UNIFORM_LOAD_LENGTH_L`

<!-- /om-fields -->

<!-- om-fields:35958578983065 -->
**Additional fields from the OM source — Vehicles - India ([35958578983065](https://support.midasuser.com/hc/en-us/articles/35958578983065))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

## 11. /db/MVHLtr – Vehicles – Transverse<a id="db-mvhltr"></a>

> Vehicles for the Transverse moving load code. Defines transverse placement parameters.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Vehicular Load Name | `"NAME"` | String | – | Required |
| 2 | Wheel Load(P) | `"P"` | Number | – | **Required** |
| 3 | Distribution Width | `"W"` | Number | – | Required |
| 4 | Longitudinal Width | `"LW"` | Number | – | Required |
| 5 | Max. Number of Lanes (n) | `"NUM"` | Integer | – | Required |
| 6 | Distance between Wheels (Dw) | `"DW"` | Number | – | Required |
| 7 | Min. Distance between Vehicle (Dv) | `"DV"` | Number | – | Required |
| 8 | Edge Distance of Wheel Loads (De) | `"DE"` | Number | 0 | Optional |
| 9 | Median Strip Option | `"OPT_MEDIAN_STRIP"` | Boolean | false | Optional |
| 10 | Location (Ml) | `"ML"` | Number | – | **Required** |
| 11 | Width (Mw) | `"MW"` | Number | – | **Required** |
| 12 | Max. Number of Left Lanes (n1) | `"LEFT_LANES"` | Integer | – | **Required** |

### Python Example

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

## 12. /db/MVLD – Moving Load Cases<a id="db-mvld"></a>

> Defines moving load cases. Three types are supported — General Load, Permit Vehicle and Moving Load Optimization — and the structure differs by moving load code.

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

### Parameters – Common

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Load Type ¹⁾ · General Load: 0 · Load Case for Permit Vehicle: 1 · Moving Load Optimization : 2 | `"TYPE"` | Integer | – | **Required** |

### Parameters – DEFAULT (General Load, KSCE-LSD15 / AASHTO STD / LRFD / PENNDOT / Taiwan / Canada)

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Lane Factor Type (1=Multiple Presence Factor) | `"LANE_FACTOR_TYPE"` | Integer | – | Required |
| 2 | Multiple Presence Factor [L1~L6+] | `"SCALE_FACTORS"` | Array[Number, 6] | – | Required |
| 3 | Loading Effect (`"COMBINED"` / `"INDEPENDENT"`) | `"COMB_OPTION"` | String | – | Required |
| 4 | Sub Load Cases | `"SUB_LOAD_DATAS"` | Array[Object] | – | Required |
| (i) | Vehicle Type (`"VL"` / `"VC"`) | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | Vehicle Name | `"VEHICLE_NAME"` | String | – | Required |
| (iii) | Scale Factor | `"SCALE_FACTOR"` | Number | – | Required |
| (iv) | Min. Number of Loaded Lane | `"MIN_LOADED_LANE"` | Integer | – | Required |
| (v) | Max. Number of Loaded Lane | `"MAX_LOADED_LANE"` | Integer | – | Required |
| (vi) | Selected Lanes | `"LANE_NAMES"` | Array[String] | – | Required |

### Parameters – DEFAULT (Korea – additional fields)

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Lane Factor Type (0=Multi-Lane KS Rail, 1=MPF) | `"LANE_FACTOR_TYPE"` | Integer | Required |
| 2 | 2-Lane Factor L1 | `"_2_LANE_FACTOR_1"` | Number | Required |
| 3 | 2-Lane Factor L2 | `"_2_LANE_FACTOR_2"` | Number | Required |
| 4~7 | 3+ Lane Factors (L1~L4) | `"_3_LANE_FACTOR_1"` ~ `"_3_LANE_FACTOR_4"` | Number | Required |

> ⚠️ Checked 2026-08-25: The table above has only the source Value Type column and no Required column, so the previous document omitted it; re-reading the source Specifications table shows all 4 fields marked Required, so this was added (source article [Moving Load Cases](https://support.midasuser.com/hc/en-us/articles/35959068573209)).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `LCNAME` type (document `String`, official table `Object`) — `Assign.1.LCNAME` in request example "KSCE-LSD15" of official article 35959068573209 uses `"MV_Case1"` (string).
> - `DESC` type (document `String`, official table `Object`) — `Assign.1.DESC` in request example "KSCE-LSD15" of official article 35959068573209 uses `""` (string).
> - `TYPE` type (document `Integer`, official table `Object`) — `Assign.1.TYPE` in request example "KSCE-LSD15" of official article 35959068573209 uses `0` (integer).

### Parameters – DEFAULT (Australia – additional fields)

> ⚠️ Checked 2026-08-25: The previous document implicitly assumed Australia had the same structure as the KSCE-LSD15/AASHTO family, but in fact 3 fields are added — `LOAD_MODEL` (0–3), `LOAD_COMB_TYPE` (type of load factor) and `FATIGUE` (Load Model 1 only) — and the Heavy Load Platform (`LOAD_MODEL=2`) uses a separate `ASL` object instead of / together with `DEFAULT`.

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Select Load Model · General:`0` · Fatigue:`1` · Heavy Load Platform:`2` · Rail Traffic Load:`3` | `"LOAD_MODEL"` | Integer | Required |
| 2 | Load Factor Type for Design Combination · Ultimate:`0` · Serviceability:`1` | `"LOAD_COMB_TYPE"` | Integer | Required |
| 3 | Fatigue Option (`LOAD_MODEL`=1 Load Model Fatigue only) | `"FATIGUE"` | Boolean | Required |

**ASL (used together with Australia Heavy Load Platform, `LOAD_MODEL`=2)**

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Unobstructed Lane Scale Factor (e.g. 0.5) | `"MULTIPLE_FACTOR"` | Number | Required |
| 2 | Load Case Data — Heavy Load vehicle name | `"VEHICLE_LOAD_NAME"` | String | Required |
| 3 | Load Case Data — M1600/S1600 vehicle name | `"VEHICLE_LOAD_NAME2"` | String | Required |
| 4 | Min. Number of Loaded Lanes | `"MIN_LOADED_LANE"` | Integer | Required |
| 5 | Max. Number of Loaded Lanes | `"MAX_LOADED_LANE"` | Integer | Required |
| 6 | Defined Lane | `"LINE_ITEMS"` | Object | Required |
| (1) | └ Selected Lanes | `LINE_ITEMS.NA_LLAN_NAMES` | Array[String] | Required |
| (2) | └ Heavy Load Lanes Start | `LINE_ITEMS.STRAD_LLAN1_NAMES` | Array[String] | Required |
| (3) | └ Heavy Load Lanes End | `LINE_ITEMS.STRAD_LLAN2_NAMES` | Array[String] | Required |

### Parameters – DEFAULT (Russia – additional fields)

> ⚠️ Checked 2026-08-25: Russia has no `LANE_FACTOR_TYPE`/`SCALE_FACTORS`; instead `LOAD_COMB_TYPE` (limit state group) is added.

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Load Combination Type · Limit State Group I:`0` · Group I - Fatigue:`1` · Group II:`2` | `"LOAD_COMB_TYPE"` | Integer | Required |

### Parameters – PERMIT_LOAD (TYPE=1)

> Supported only for AASHTO LRFD, Canada and Australia.

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Vehicle Load Name | `"VEHICLE_LOAD_NAME"` | String | Required |
| 2 | Reference Lane | `"REF_LANE"` | String | Required |
| 3 | Scale Factor | `"SCALE_FACTOR"` | Number | Required |

### Parameters – AUTO_OPTIMIZE (TYPE=2)

> Supported for AASHTO Standard/LRFD, PENNDOT, Canada, Australia and Russia. `LOAD_MODEL` and `FATIGUE` are Australia-only additional fields (⚠️ supplemented 2026-08-25).

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Multiple Presence Factor | `"SCALE_FACTORS"` | Array[Number, 6] | Required |
| 2 | Min. Vehicle Distance | `"MIN_VEHL_DIST"` | Number | Required |
| 3 | Loaded Lane Name | `"LANE_NAME"` | String | Required |
| 4 | Min. Number of Vehicle | `"MIN_NUM_VEHICLE"` | Integer | Required |
| 5 | Max. Number of Vehicle | `"MAX_NUM_VEHICLE"` | Integer | Required |
| 6 | Select Load Model (Australia only; values are the same as LOAD_MODEL in DEFAULT) | `"LOAD_MODEL"` | Integer | **Required** |
| 7 | Fatigue Option (Australia only) | `"FATIGUE"` | Boolean | **Required** |
| 8 | Optimize Items · `VEHICLE_TYPE`("VL"/"VC")/`VEHICLE_NAME`/`SCALE_FACTOR` | `"OPTIMIZE_ITEMS"` | Array[Object] | Required |

### Supported Load Types by code ¹⁾

| Code | General Load | Load Case for Permit Vehicle | Moving Load Optimization |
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

### Python Example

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
**Additional fields from the OM source — Moving Load Cases ([35959068573209](https://support.midasuser.com/hc/en-us/articles/35959068573209))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | [General Load - Korea] Multi Lane Factor in KS Rail Load · Above 3 Lane - Lane 2 | `"_3_LANE_FACTOR_2"` | Number | - | **Required** |
| (6) | Multi Lane Factor in KS Rail Load · Above 3 Lane - Lane 3 | `"_3_LANE_FACTOR_3"` | Number | - | **Required** |

Keys found only in the Schema/request examples (may include typos in the source): `ECC`, `NUM_LOADED_LANES`

<!-- /om-fields -->


---

## 13. /db/MVLDch – Moving Load Cases – China<a id="db-mvldch"></a>

> Moving load cases for China. Lane factors are specified separately for each bridge type.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Moving Load Optimization | `"OPT_AUTO_OPTIMIZE"` | Boolean | false | Optional |
| 4 | Bridge Type · Old Urban Bridge: 0 · Highway Bridge/New Urban Bridge: 1 · JTG B01-2014: 2 | `"BRIDGE_TYPE"` | Integer | – | **Required** |
| 5 | Scale factor for Old Urban Bridge · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_O"` | Array[Number, 8] | – | **Required** |
| 6 | Scale factor for Highway Bridge/New Urban Bridge · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_N"` | Array[Number, 8] | – | **Required** |
| 7 | Scale factor for JTG B01-2014 · [1, 2, 3, 4, 5, 7, >= 8] | `"SCALE_FACTOR_JTG"` | Array[Number, 8] | – | **Required** |
| 8 | Combination Option · Combined: 0 · Independent: 1 | `"LOADING_EFFECT"` | Integer | – | **Required** |
| General Load(`OPT_AUTO_OPTIMIZE`=false) | | | | | |
| 9 | [General Load] Sub-Load Cases · Insert the data as an object | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | Vehicle Type (`"VL"` / `"VC"`) | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | [General Load] Name of Vehicle Class | `"VEHICLE_CLASS"` | String | – | **Required** |
| (iii) | Scale Factor | `"SCALE_FACTOR"` | Number | – | Required |
| (iv) | [General Load] Min. Number of Loaded Lane | `"MIN_NUM_LOADED_LANES"` | Integer | – | **Required** |
| (v) | [General Load] Max. Number of Loaded Lane | `"MAX_NUM_LOADED_LANES"` | Integer | – | **Required** |
| (vi) | [General Load] Selected Lane | `"SELECTED_LANES"` | Array[String] | – | **Required** |
| Moving Load Optimization(`OPT_AUTO_OPTIMIZE`=true) | | | | | |
| 9 | Min. Vehicle Distance | `"MIN_VEHICLE_DIST"` | Number | – | Required |
| 10 | Loaded Lane Name | `"LOADED_LANE_NAME"` | String | – | Required |
| 11 | Min. Number of Vehicle | `"MIN_NUM_VEHICLE"` | Integer | – | Required |
| 12 | Max. Number of Vehicle | `"MAX_NUM_VEHICLE"` | Integer | – | Required |
| 13 | Assignment Vehicle | `"AUTO_OPTIMIZE_ITEMS"` | Array[Object] | – | Required |
| (i) | Vehicle Type (`"VL"` / `"VC"`) | `"VEHICLE_TYPE"` | String | – | Required |
| (ii) | [Moving Load Optimization] Name of Vehicle Class | `"VEHICLE_NAME"` | String | – | **Required** |
| (iii) | Scale Factor | `"SCALE_FACTOR"` | Number | – | Required |

> ⚠️ The official Specifications table leaves the required column of `SUB_LOAD_ITEMS` blank. The existing notation was kept.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `LCNAME` type (document `String`, official table `Object`) — `Assign.1.LCNAME` in request example "Moving Load Cases" of official article 35960417354649 uses `"MV_Case1"` (string).
> - `BRIDGE_TYPE` type (document `Integer`, official table `String`) — `Assign.1.BRIDGE_TYPE` in request example "Moving Load Cases" of official article 35960417354649 uses `2` (integer).

> ⚠️ Checked 2026-08-25: The previous document introduced only the `OPT_AUTO_OPTIMIZE` field and was missing the 5 Moving Load Optimization fields (`MIN_VEHICLE_DIST`–`AUTO_OPTIMIZE_ITEMS`) actually used when it is `true` (source [Moving Load Cases - China](https://support.midasuser.com/hc/en-us/articles/35960417354649)).

### Python Example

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
**Additional fields from the OM source — Moving Load Cases - China ([35960417354649](https://support.midasuser.com/hc/en-us/articles/35960417354649))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `AUTO_OPTIMIZE`

<!-- /om-fields -->


---

## 14. /db/MVLDid – Moving Load Cases – India<a id="db-mvldid"></a>

> Moving load cases for India (IRC). Supports Auto Live Load Combinations and Permit Vehicle.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Multiple Presence Factor · [1-2, 3, 4, >=5] | `"SCALE_FACTOR"` | Array[Number, 4] | – | **Required** |
| 4 | Auto Live Load Combinations · General Load: false · Auto Live Load Combinations: true | `"OPT_AUTO_LL"` | Boolean | false | Optional |
| 5 | Load Cases for Permit Vehicle · General Load: false · Load Cases for Permit Vehicle: true | `"OPT_LC_FOR_PERMIT_LOAD"` | Boolean | false | Optional |
| **General Load** | | | | | |
| 6 | Number of Loaded Lanes | `"NUM_LOADED_LANES"` | Integer | – | Required |
| 7 | Sub-Load Cases | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | Scale Factor | `"SCALE_FACTOR"` | Number | – | Required |
| (ii) | Min. Number of Loaded Lanes | `"MIN_NUM_LOADED_LANES"` | Integer | – | Required |
| (iii) | Max. Number of Loaded Lanes | `"MAX_NUM_LOADED_LANES"` | Integer | – | Required |
| (iv) | Vehicle | `"VEHICLE_CLASS_1"` | String | – | Required |
| (v) | Selected Lanes | `"SELECTED_LANES"` | Array[String] | – | Required |
| **Auto Live Load Combinations (OPT_AUTO_LL=true)** | | | | | |
| 6 | Number of Loaded Lanes | `"NUM_LOADED_LANES"` | Integer | – | Required |
| 7 | Sub-Load Cases | `"SUB_LOAD_ITEMS"` | Array[Object] | – | Required |
| (i) | Scale Factor | `"SCALE_FACTOR"` | Number | – | Required |
| (ii) | Vehicle Class I | `"VEHICLE_CLASS_1"` | String | – | Required |
| (iii) | Vehicle Class II | `"VEHICLE_CLASS_2"` | String | – | Required |
| (iv) | Vehicle Footway | `"FOOTWAY"` | String | – | Required |
| (v) | Carriageway Width | `"CARRIAGE_WAY_WIDTH"` | Number | – | Read Only |
| (vi) | Carriageway Loading | `"CARRIAGE_WAY_LOADING"` | Number | – | Read Only |
| (vii) | Selected Lanes for Carriageway | `"SELECTED_LANES"` | Array[String] | – | Required |
| (viii) | Selected Lanes for Footway | `"SELECTED_FOOTWAY_LANES"` | Array[String] | – | Required |
| **Permit Vehicle (OPT_LC_FOR_PERMIT_LOAD=true)** | | | | | |
| 6 | Permit Vehicle ID | `"PERMIT_VEHICLE"` | Integer | – | Required |
| 7 | Reference Lane ID | `"REF_LANE"` | Integer | – | Required |
| 8 | Eccentricity | `"ECCEN"` | Number | – | Required |
| 9 | Scale Factor | `"PERMIT_SCALE_FACTOR"` | Number | – | Required |

> ⚠️ Checked 2026-08-25: The previous document listed `SUB_LOAD_ITEMS` only as "Array[Object]" and omitted all of its sub-fields (the General Load and Auto Live Load Combinations modes use different sub-structures). Supplemented based on the source [Moving Load Cases - India](https://support.midasuser.com/hc/en-us/articles/35961164029593).

### Python Example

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

## 15. /db/MVLDbs – Moving Load Cases – BS<a id="db-mvldbs"></a>

> Moving load cases for BS (British Standard).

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Moving Load Optimization · General Load: false · Moving Load Optimization: true | `"bAUTOOPTIMIZE"` | Boolean | false | Optional |
| 4 | Load Model · Standard(BD37/01,BS5400):`"STANDER"` · Special(BD86/11):`"SPECAIL"` · CS454 ALL Mode1:`"ALL_MODE_1"` · CS454 ALL Mode2:`"ALL_MODE_2"` | `"LOADMODEL"` | String | – | Required |
| 5 | Auto Live Load Combinations | `"bAUTOLIVELOADCOMB"` | Boolean | false | Optional |
| 6 | Type of Design Combination Factor · if "bAUTOLIVELOADCOMB": true / Ultimate Limit State: "ULTIMATE" / Serviceability Limit State: "SERVICEABIL" | `"DGNCOMBFACTORTYPE"` | String | – | **Required** |
| 7 | Combination of Loads · if "bAUTOLIVELOADCOMB": true / Combination 1: "COMB_1" / Combination 2 or 3: "COMB_2_3" | `"COMBMETHOD"` | String | – | **Required** |
| 8 | Standard Load Case Data(General, `LOADMODEL`="STANDER") | `"LCDATA_STANDARD"` | Object | – | Required |
| 9 | Special Load Case Data(General, `LOADMODEL`="SPECAIL") | `"LCDATA_SPECIAL"` | Object | – | Required |
| 10 | CS 454 Assessment Data(General, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2") | `"LCDATA_ALLMODE"` | Object | – | Required |
| 11 | Standard Load Case Data(Optimization, `bAUTOOPTIMIZE`=true & `LOADMODEL`="STANDER") | `"LCDATA_STANDARD_OPTI"` | Object | – | Required |
| 12 | Special Load Case Data(Optimization, `LOADMODEL`="SPECAIL") | `"LCDATA_SPECIAL_OPTI"` | Object | – | Required |
| 13 | CS 454 Assessment Data(Optimization, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2") | `"LCDATA_ALLMODE_OPTI"` | Object | – | Required |

**LCDATA_STANDARD (`LOADMODEL`="STANDER", representative example for General Load)**

| No. | Description | Key | Value Type | Required |
| --- | --- | --- | --- | --- |
| 1 | Loading Effect(`"INDEPEND"`) | `"LOADINGEFFECT"` | String | Required |
| 2 | Sub-Load Cases | `"SUBLOADDATA"` | Array [Object] | Required |
| (1) | └ Scale Factor | `SUBLOADDATA[].SCALEFACTOR` | Number | Required |
| (2) | └ Number of Loaded Lanes | `SUBLOADDATA[].NUMLOADEDLANE` | Integer | Required |
| (3) | └ Vehicle Name | `SUBLOADDATA[].VEHICLE_NAME` | String | Required |
| (4) | └ Selected Lanes | `SUBLOADDATA[].SELECTEDLANES` | Array [String] | Required |
| (5) | └ HB Straddling Two Lanes(`STARDD_LANE_1`/`STARDD_LANE_2`) | `SUBLOADDATA[].STRAD_LANE` | Array [Object] | Required |

> ⚠️ Checked 2026-08-25: The previous document was missing the 4th `LOADMODEL` value `"ALL_MODE_2"`, and entirely missing all sub-fields of `LCDATA_STANDARD`/`LCDATA_SPECIAL`/`LCDATA_ALLMODE` as well as the 3 Moving Load Optimization objects (`LCDATA_STANDARD_OPTI`/`LCDATA_SPECIAL_OPTI`/`LCDATA_ALLMODE_OPTI`). The source is a large article covering close to 8 combinations (4 Load Models × 2 modes, General/Optimization) (same principle as SECT/TDMT), so only the most representative `LCDATA_STANDARD` is given with all fields and the remaining 5 objects are summarized in the table below — for all fields see the source [Moving Load Cases - BS](https://support.midasuser.com/hc/en-us/articles/35961459443737).

| Object | Used when | Main fields |
| --- | --- | --- |
| `LCDATA_SPECIAL` | General, `LOADMODEL`="SPECAIL" | `VEHICLE_NAME`(standard vehicle), `SPECIAL_VIHICLE_NAME`(special vehicle), `SELECTEDLANES`, `STRAD_LANE`(all String/Array[String]/Array[Object], Required) |
| `LCDATA_ALLMODE` | General, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2" | Same 4 fields as `LCDATA_SPECIAL` + `REMAINING_LANE`(Array[String], ALL_MODE_1 only) |
| `LCDATA_STANDARD_OPTI` | Optimization, `LOADMODEL`="STANDER" | `LOADINGEFFECT` + `OPTI_BASE`(`MINVEHLDIST`/`ASSIGN_LANE`/`NUMLOADEDLANES`) + `OPTI_VEHICLE_BASE`(Array, `VEHICLE_TYPE`"VL"/"VC"·`VEHICLE_NAME`·`SCALE_FACTOR`) |
| `LCDATA_SPECIAL_OPTI` | Optimization, `LOADMODEL`="SPECAIL" | `VEHICLE_NAME`, `SPECIAL_VIHICLE_NAME` + `OPTI_BASE`(same 3 fields as above) |
| `LCDATA_ALLMODE_OPTI` | Optimization, `LOADMODEL`="ALL_MODE_1"/"ALL_MODE_2" | Same as `LCDATA_SPECIAL_OPTI` + `REMAINING_LANE`(ALL_MODE_1 only) |

### Python Example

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

## 16. /db/MVLDeu – Moving Load Cases – Eurocode<a id="db-mvldeu"></a>

> Moving load cases for Eurocode (EN 1991-2). Supports 5 Load Model types (`TYPE_LOADMODEL`), each with two input modes: **General Load** / **Moving Load Optimization** (`OPT_AUTO_OPTIMIZE`).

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

### Request Body – Moving Load Optimization (OPT_AUTO_OPTIMIZE = true, e.g. LM 1)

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Select Load Model · LM 1, FLM 1 / Footbridge: 1 · LM 2,3,4 / FLM 2,3,4 / Footbridge / Permit Truck : 2 · LM 1 & 3 Multi: 3 · LM 1 & 3 Multi (Straddling): 4 · Railway Bridge: 5 ¹⁾ | `"TYPE_LOADMODEL"` | Integer | – | **Required** |
| 4 | Moving Load Optimization · General Load: false · Moving Load Optimization: true | `"OPT_AUTO_OPTIMIZE"` | Boolean | false | Optional |
| 5 | Ignore ψ(1) factor | `"OPT_LEADING"` | Boolean | – | Required (LM1/3/4, General·Optimization) |
| 6 | Load Case – Vehicle | `"VHLNAME1"` | String | – | Required (LM1/3/4) |
| 7 | Load Case – Footway | `"VHLNAME2"` | String | – | Optional (LM1) / Required (LM3/4, Optimization) |
| 8 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] Selected Lanes | `"SLN_LIST"` | Array[String] | – | **Required** |
| 9 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] Remaining Area | `"SRA_LIST"` | Array[String] | – | **Required** |
| 10 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] Footway Lanes · For LM 1, FLM 1 / Footbridge | `"FLN_LIST"` | Array[String] | – | **Required** |
| 11 | [General Load - (LM 1, FLM 1/Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] Straddling Lanes · For LM 1 & 3 Multi (Straddling) · Insert the data as an object | `"STL_LIST"` | Array[Object] | – | **Required** |
| 12 | Loading Effect (Combined: `0` / Independent: `1`) | `"OPT_COMB"` | String | – | Required (LM2/5) |
| 13 | Sub-Load Cases — `(1)` Vehicle Load Type ²⁾ `"TYPE"`, `(2)` Name `"NAME"`, `(3)` Scale Factor `"SCALE_FACTOR"`, `(4)` Min. Loaded Lanes `"MIN_LOAD_LANE_TYPE"`, `(5)` Max. Loaded Lanes `"MAX_LOAD_LANE_TYPE"`, `(6)` Selected Lanes `"SLN_LIST"` | `"SUB_LOAD_LIST"` | Array[Object] | – | Required (LM2/5, General) |
| 14 | Ignore ψ1 factor | `"OPT_PSI_FACTOR"` | Boolean | – | Required (LM5) |
| 15 | ψ1 factor for Lane 1/2/3+ | `"SCALE_FACTOR1"/"SCALE_FACTOR2"/"SCALE_FACTOR3"` | Number | – | Required (LM5) |
| 16 | Multi Presence Factor for Lane 1/2/3+ | `"MULTI_FACTOR1"/"MULTI_FACTOR2"/"MULTI_FACTOR3"` | Number | – | Required (LM5) |
| 17 | Min. Vehicle Distance | `"MINVHLDIST"` | Number | – | Required (Optimization) |
| 18 | Assignment Lane | `"OPTIMIZE_LANE_NAME"` | String | – | Required (Optimization) |
| 19 | [Moving Load Optimization - (LM 1, FLM 1 / Footbridge), (LM 1 & 3 Multi), (LM 1 & 3 Multi (Straddling))] Number of Loaded Lane | `"LOADEDLANE"` | Integer | – | **Required** |
| 20 | Min./Max. Number of Vehicle | `"MIN_NUM_VHL"/"MAX_NUM_VHL"` | Integer | – | Required (Optimization, LM2/5) |
| 21 | [Moving Load Optimization - (LM 2,3,4 / FLM 2,3,4 / Footbridge / Permit Truck)] Sub-Load Cases · Insert the data as an object | `"OPTIMIZE_LIST"` | Array[Object] | – | **Required** |

> ¹⁾ TYPE_LOADMODEL:  
> 1 = LM 1, FLM 1 / Footbridge  
> 2 = LM 2, 3, 4 / FLM 2, 3, 4 / Footbridge / Permit Truck  
> 3 = LM 1 & 3 Multi  
> 4 = LM 1 & 3 Multi (Straddling)  
> 5 = Railway Bridge
>
> ²⁾ Vehicle Load Type(`"TYPE"`): Vehicle Class = `1` (not used for Eurocode) / Vehicle Load = `2` (fixed value for Eurocode)

### Python Example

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

## 17. /db/MVLDpl – Moving Load Cases – Poland<a id="db-mvldpl"></a>

> Moving load cases for Poland. Supports 3 Load Models (Vehicle S, Vehicle K, Military).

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Moving Load Optimization · General Load: false · Moving Load Optimization: true | `"bAUTO_OPTIMIZE"` | Boolean | false | Optional |
| 4 | Load Case for Permit Vehicle · General Load: false · Permit Vehicle: true | `"bPERMIT_LOAD"` | Boolean | false | Optional |
| 5 | Load Model (1=Vehicle S/2S/Permit, 2=Vehicle K, 3=Military) | `"LOAD_MODEL"` | Integer | – | Required |
| **General Load(`bAUTO_OPTIMIZE`=false, `bPERMIT_LOAD`=false)** | | | | | |
| 6 | Sub-Load Cases | `"DEFAULT"` | Object | – | Required |
| **Vehicle S/2S/Permit(LOAD_MODEL=1)** | | | | | |
| (1) | Loading Effect(`"COMBINED"`/`"INDEPENDENT"`) | `DEFAULT.COMB_OPTION` | String | – | Required |
| (2) | Sub-Load Data | `DEFAULT.SUB_LOAD_DATAS` | Array[Object] | – | Required |
| (2-i) | └ Vehicle Name | `SUB_LOAD_DATAS[].VEHICLE_NAME` | String | – | Required |
| (2-ii) | └ Scale Factor | `SUB_LOAD_DATAS[].SCALE_FACTOR` | Number | – | Required |
| (2-iii) | └ Min. Number of Loaded Lane | `SUB_LOAD_DATAS[].MIN_LOADED_LANE` | Integer | – | Required |
| (2-iv) | └ Max. Number of Loaded Lane | `SUB_LOAD_DATAS[].MAX_LOADED_LANE` | Integer | – | Required |
| (2-v) | └ Selected Lanes | `SUB_LOAD_DATAS[].LANE_NAMES` | Array[String] | – | Required |
| **Vehicle K/Military(LOAD_MODEL=2/3)** | | | | | |
| (1) | Vehicle Name | `DEFAULT.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | Sub-Load Data | `DEFAULT.SUB_LOAD_DATAS` | Array[Object] | – | Required |
| (2-i) | └ Selected Lanes | `SUB_LOAD_DATAS[].LANE_NAMES` | Array[String] | – | Required |
| **Moving Load Optimization(`bAUTO_OPTIMIZE`=true)** | | | | | |
| 6 | Sub-Load Cases | `"AUTO_OPTIMIZE"` | Object | – | Required |
| **Vehicle S/2S(LOAD_MODEL=1)** | | | | | |
| (1) | Min. Vehicle Distance | `AUTO_OPTIMIZE.MIN_VEHL_DIST` | Number | – | Required |
| (2) | Loaded Lane | `AUTO_OPTIMIZE.LANE_NAME` | String | – | Required |
| (3) | Min. Number of Vehicle | `AUTO_OPTIMIZE.MIN_NUM_VEHICLE` | Integer | – | Required |
| (4) | Max. Number of Vehicle | `AUTO_OPTIMIZE.MAX_NUM_VEHICLE` | Integer | – | Required |
| (5) | Loading Effect(`"COMBINED"`/`"INDEPENDENT"`) | `AUTO_OPTIMIZE.COMB_OPTION` | String | – | Required |
| (6) | Sub-Load Cases | `AUTO_OPTIMIZE.OPTIMIZE_ITEMS` | Array[Object] | – | Required |
| (6-i) | └ Vehicle Type(`"VL"`/`"VC"`) | `OPTIMIZE_ITEMS[].VEHICLE_TYPE` | String | – | Required |
| (6-ii) | └ Vehicle Name | `OPTIMIZE_ITEMS[].VEHICLE_NAME` | String | – | Required |
| (6-iii) | └ Scale Factor | `OPTIMIZE_ITEMS[].SCALE_FACTOR` | Number | – | Required |
| **Vehicle K/Military(LOAD_MODEL=2/3)** | | | | | |
| (1) | Vehicle Name | `AUTO_OPTIMIZE.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | Min. Vehicle Distance | `AUTO_OPTIMIZE.MIN_VEHL_DIST` | Number | – | Required |
| (3) | Loaded Lane | `AUTO_OPTIMIZE.LANE_NAME` | String | – | Required |
| (4) | Number of Loaded Lanes | `AUTO_OPTIMIZE.NUM_LOADED_LANES` | Integer | – | Required |
| **Load Case for Permit Vehicle(`bPERMIT_LOAD`=true)** | | | | | |
| 5 | Permit Vehicle | `"PERMIT_LOAD"` | Object | – | Required |
| (1) | Vehicle Name | `PERMIT_LOAD.VEHICLE_LOAD_NAME` | String | – | Required |
| (2) | Reference Lane | `PERMIT_LOAD.REF_LANE` | String | – | Required |
| (3) | Eccentricity | `PERMIT_LOAD.ECC` | Number | – | Required |
| (4) | Scale Factor | `PERMIT_LOAD.SCALE_FACTOR` | Number | – | Required |

> ⚠️ Checked 2026-08-25: The previous document did not even list the sub-fields of General Load (`DEFAULT`) in a table, only implied them in the example, and the Moving Load Optimization (`AUTO_OPTIMIZE`) and Permit Vehicle (`PERMIT_LOAD`) objects were entirely missing. Fully supplemented based on the source [Moving Load Cases - Poland](https://support.midasuser.com/hc/en-us/articles/35961922701209).

### Python Example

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

## 18. /db/MVLDtr – Moving Load Cases – Transverse<a id="db-mvldtr"></a>

> Load cases dedicated to the Transverse moving load code.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | – | Required |
| 2 | Description | `"DESC"` | String | `""` | Optional |
| 3 | Vehicle Name | `"MVHL_NAME"` | String | – | Required |
| 4 | Scale Factor | `"SCALEFACTOR"` | Number | – | Required |
| 5 | Line Lane | `"LLAN_NAME"` | String | – | Required |
| 6 | Number of Loaded Lanes | `"NUM_LANE"` | Integer | – | Required |
| 7 | Factors · Length: NUM_LANE + 1 | `"ITEMS"` | Array[Number] | – | **Required** |

### Python Example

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

## 19. /db/CRGR – Concurrent Reaction Group<a id="db-crgr"></a>

> Defines the structure groups whose reactions are extracted at the same time during moving load analysis.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Structure Group Names | `"GROUPS"` | Array[String] | – | Required |

### Python Example

```python
result = mv_post("CRGR", {
    "1": {"GROUPS": ["Main3", "Main4", "Main5"]},
    "2": {"GROUPS": ["Pier1", "Pier2"]},
})
print(result)
```

---

## 20. /db/CJFG – Concurrent Joint Force Group<a id="db-cjfg"></a>

> Defines the structure groups whose nodal forces are extracted at the same time during moving load analysis.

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Structure Group Names | `"GROUPS"` | Array[String] | – | Required |

### Python Example

```python
result = mv_post("CJFG", {
    "1": {"GROUPS": ["Main1", "Main2", "Main3", "Main4"]},
})
print(result)
```

---

## 21. /db/MVHC – Vehicle Classes<a id="db-mvhc"></a>

> Groups several vehicles into one class for use as a group in a Moving Load Case.

**Input URI:** `{base url}/db/MVHC`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available moving load codes: AASHTO Standard, AASHTO LRFD, PENNDOT, Canada, Australia, Russia, Korea, KSCE-LSD15, China, Taiwan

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Vehicle Class Name | `"VEHICLE_CLS_NAME"` | String | – | Required |
| 2 | Selected Vehicle List | `"VEHICLE_LD_NAMES"` | Array[String] | – | Required |

### Python Example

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

## 22. /db/SINF – Plate Element for Influence Surface<a id="db-sinf"></a>

> Specifies the list of plate elements used for Influence Surface analysis.

**Input URI:** `{base url}/db/SINF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: AASHTO Standard, AASHTO LRFD, PENNDOT, Canada, BS, Eurocode, South Africa, Korea, KSCE-LSD15, China, Taiwan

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Assigned Element List | `"ELEM_LISTS"` | Array[Integer] | – | Required |

### Python Example

```python
result = mv_post("SINF", {
    "1": {"ELEM_LISTS": [438, 439, 440, 441, 442, 443, 444]},
})
print(result)
```

---

## 23. /db/MLSP – Lane Support – Negative Moments at Interior Piers<a id="db-mlsp"></a>

> Specifies lane support positions for negative (-) moment at interior supports of continuous bridges.

**Input URI:** `{base url}/db/MLSP`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: AASHTO Standard, AASHTO LRFD, PENNDOT, Korea, Taiwan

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Input Type (`"AutoInput"` / `"UserInput"`) ¹⁾ | `"TYPE"` | String | – | Required |
| 2 | Structure Group Name · Only for "Auto Input" | `"GROUP_NAME"` | String | – | **Required** |
| 3 | Element ID | `"ELEMENT_NO"` | Integer | – | **Required** |
| 4 | Element Type · Beam: "BEAM" · Plate: "PLATE" | `"ELEMENT_TYPE"` | String | – | **Required** |
| 5 | Support Position · Only for "BEAM" / Both: "Both" / End-i: "End-I" / End-j: "End-J" | `"POSITION"` | String | – | **Required** |

> ⚠️ The official Specifications table writes the value of `TYPE` as `"Auto Input"`, but the request examples in the same article use `"AutoInput"` and `"UserInput"`. The examples are followed here.

> ¹⁾ AutoInput is available only for AASHTO LRFD

### Python Example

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

## 24. /db/MLSR – Lane Support – Reactions at Interior Piers<a id="db-mlsr"></a>

> Specifies lane support nodes for reactions at interior supports of continuous bridges.

**Input URI:** `{base url}/db/MLSR`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: AASHTO LRFD, PENNDOT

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Fixed Value: 0 | `"NODE"` | Integer | – | **Required** |

> **Note:** The keys of the `"Assign"` object are support node IDs, and the value `{"NODE": 0}` is fixed.

### Python Example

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

## 25. /db/DYLA – Dynamic Load Allowance<a id="db-dyla"></a>

> Sets the impact factor (Dynamic Load Allowance, IM) per structure group.

**Input URI:** `{base url}/db/DYLA`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: AASHTO LRFD, PENNDOT, KSCE-LSD15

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Impact Factor (%) | `"FACTOR"` | Number | – | Required |
| 2 | Selected Structure Group List | `"ITEMS"` | Array[String] | – | Required |

### Python Example

```python
result = mv_post("DYLA", {
    "1": {"FACTOR": 33, "ITEMS": ["Deck_Joints"]},
    "2": {"FACTOR": 25, "ITEMS": ["All_Other_Components"]},
    "3": {"FACTOR": 15, "ITEMS": ["Fatigue"]},
})
print(result)
```

---

## 26. /db/IMPF – Additional Impact Factor<a id="db-impf"></a>

> Sets an additional impact factor or effective span length per lane and per element type.

**Input URI:** `{base url}/db/IMPF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: Korea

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Additional Impact Factor Items | `"ITEMS"` | Array[Object] | – | Required |

**Line Lane / Surface Lane (Impact Factor, Effective Span Length – User Input)**

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Serial Number | `"ID"` | Integer | Required |
| 2 | Lane Type (`"LINE"` / `"SURFACE"`) | `"LANE_TYPE"` | String | Required |
| 3 | Lane Name | `"LANE_NAME"` | String | Required |
| 4 | Factor Type (`"IMPACT_FACT"` / `"EFF_SPAN_LEN_USER"`) | `"FACT_TYPE"` | String | Required |
| 5 | Factor | `"FACTOR"` | Number | Required |

**Line Lane (Effective Span Length – Auto Calculation)**

| No. | Description | Key | Value Type | Required |
|-----|-------------|-----|-----------|----------|
| 1 | Serial Number | `"ID"` | Integer | Required |
| 2 | Lane Type: `"LINE"` | `"LANE_TYPE"` | String | Required |
| 3 | Lane Name | `"LANE_NAME"` | String | Required |
| 4 | Element Type (`"BEAM"` / `"TRUSS"` / `"PLATE"`) | `"ELEMTYPE"` | String | Required |
| 5 | Factor Type: `"EFF_SPAN_LEN_AUTO"` | `"FACT_TYPE"` | String | Required |
| 6 | Parts (Beam: [i, 1/4, 1/2, 3/4, j] / Plate: [cent, i, j, k, l]) | `"PARTS"` | Array[Boolean] | Required (Beam/Plate only — ⚠️ the Truss example has no `PARTS` field at all, checked 2026-08-25) |
| 7 | Components (Beam: [My_max, My_min, Mz_max, Mz_min, Fx_max, Fx_min] / Truss: [Max, Min] / Plate: [Mxx_max, Mxx_min, Myy_max, Myy_min, Fxx_max, Fxx_min, Fyy_max, Fyy_min]) | `"COMPONENTS"` | Array[Boolean] | Required |

### Python Example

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
**Additional fields from the OM source — Additional Impact Factor ([35963359844889](https://support.midasuser.com/hc/en-us/articles/35963359844889))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Additional Impact Factor · Insert the data as an object | `"ITEM"` | Array [Object] | - | **Required** |

<!-- /om-fields -->


---

## 27. /db/DYFG – Railway Dynamic Factor<a id="db-dyfg"></a>

> Applies the Eurocode-based railway dynamic factor (φ) to the entire model.

**Input URI:** `{base url}/db/DYFG`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: Eurocode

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

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Input Type · Auto Input: 0 · User Input: 1 | `"INPUT_TYPE"` | Integer | – | **Required** |
| 2 | Determinant Length (Lφ) | `"LENGTH"` | Number | – | **Required** |
| 3 | Quality of Track Maintenance · Carefully maintained: 0 · Standard maintenance: 1 | `"MAINTAIN_TYPE"` | Integer | – | **Required** |
| 4 | Consider Reduced Dynamic Effect | `"OPT_REDUCE_EFF"` | Boolean | false | Optional |
| 5 | Height of Cover (h) · if "OPT_REDUCE_EFF": true | `"HEIGHT_COVER"` | Number | – | **Required** |
| 6 | Dynamic Factor (φ) · if "INPUT_TYPE": 1 | `"DYN_FACTOR"` | Number | – | **Required** |

### Python Example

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

## 28. /db/DYNF – Railway Dynamic Factor by Element<a id="db-dynf"></a>

> Applies the Eurocode-based railway dynamic factor (φ) per element.  
> Same structure as DYFG, but the `"Assign"` keys are element IDs.

**Input URI:** `{base url}/db/DYNF`

**Active Methods:** `POST`, `GET`, `PUT`, `DELETE`

> ¹⁾ Available codes: Eurocode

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

### Parameters

Same parameter structure as DYFG. The `"Assign"` keys are individual element IDs.

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Input Type · Auto Input: 0 · User Input: 1 | `"INPUT_TYPE"` | Integer | – | **Required** |
| 2 | Determinant Length (Lφ) | `"LENGTH"` | Number | – | **Required** |
| 3 | Quality of Track Maintenance · Carefully maintained: 0 · Standard maintenance: 1 | `"MAINTAIN_TYPE"` | Integer | – | **Required** |
| 4 | Consider Reduced Dynamic Effect | `"OPT_REDUCE_EFF"` | Boolean | false | Optional |
| 5 | Height of Cover (h) · if "OPT_REDUCE_EFF": true | `"HEIGHT_COVER"` | Number | – | **Required** |
| 6 | Dynamic Factor (φ) · if "INPUT_TYPE": 1 | `"DYN_FACTOR"` | Number | – | **Required** |

### Python Example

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

## 29. /db/MLTT – Lane Support – All Forces/Moments – Element<a id="db-mltt"></a>

> Specifies lane support elements (Truss, Beam, Plate) for all member forces/moments. The keys of `"Assign"` are element IDs. (Newly added officially 2026-11-30)

**Input URI:** `{base url}/db/MLTT`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - Element ↗](https://support.midasuser.com/hc/en-us/articles/64860263518361)

> The official request examples are split into the case where the Moving Load Code is AASHTO LRFD or New Zealand (no `RF`) and the case of PENNDOT (with `RF`).

### Parameters

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is an ID string (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Element Type Range: Type of the element whose ID is the Assign key · Truss: "TRUSS" · Beam: "BEAM" · Plate: "PLATE" | `"TYPE"` | string (enum) | - | **Required** |
| 2 | Reduction Factor · 90%: 0 · 100%: 1 WHEN Moving Load Code = PENNDOT | `"RF"` | integer (enum) | - | Optional |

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

### Python Example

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

## 30. /db/MLTT-ELNK – Lane Support – All Forces/Moments – Elastic Link<a id="db-mltt-elnk"></a>

> Specifies lane support Elastic Links for all member forces/moments. The keys of `"Assign"` are Elastic Link IDs. (Newly added officially 2026-11-30)

**Input URI:** `{base url}/db/MLTT-ELNK`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - Elastic Link ↗](https://support.midasuser.com/hc/en-us/articles/64860301094553)

> Unlike the URI, the top-level key of the GET response is `"MLTT_ELNK"` (underscore) (official Response example).

### Parameters

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is an ID string (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Target Type · "ELASTIC LINK" | `"TYPE"` | string (enum) | - | Optional |
| 2 | Reduction Factor · 90%: 0 · 100%: 1 WHEN Moving Load Code = PENNDOT | `"RF"` | integer (enum) | - | Optional |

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

### Python Example

```python
# Elastic Link 1, 2를 차선 지지 링크로 지정 (PENNDOT, 감소계수 지정)
result = mv_post("MLTT-ELNK", {
    "1": {"TYPE": "ELASTIC LINK", "RF": 0},
    "2": {"TYPE": "ELASTIC LINK", "RF": 1},
})
print(result)
```

---

## 31. /db/MLTT-NLNK – Lane Support – All Forces/Moments – General Link<a id="db-mltt-nlnk"></a>

> Specifies lane support General Links for all member forces/moments. The keys of `"Assign"` are General Link IDs. (Newly added officially 2026-11-30)

**Input URI:** `{base url}/db/MLTT-NLNK`

**Active Methods:** `GET`, `POST`, `PUT`, `DELETE`

**Source:** [Lane Support - All Forces/Moments - General Link ↗](https://support.midasuser.com/hc/en-us/articles/64860304634009)

### Parameters

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is an ID string (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Target Type · "GENERAL LINK" | `"TYPE"` | string (enum) | - | Optional |
| 2 | Reduction Factor · 90%: 0 · 100%: 1 WHEN Moving Load Code = PENNDOT | `"RF"` | integer (enum) | - | Optional |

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

> Unlike the URI, the top-level key of the GET response is `"MLTT_NLNK"` (underscore) (official Response example).

```json
{
  "MLTT_NLNK": {
    "1": { "TYPE": "GENERAL LINK" },
    "2": { "TYPE": "GENERAL LINK" }
  }
}
```

### Python Example

```python
# General Link 1, 2를 차선 지지 링크로 지정 (AASHTO LRFD)
result = mv_post("MLTT-NLNK", {
    "1": {"TYPE": "GENERAL LINK"},
    "2": {"TYPE": "GENERAL LINK"},
})
print(result)
```

---

## Moving load modeling workflow example<a id="workflow-example"></a>

> Full setup sequence for bridge moving load analysis (based on KSCE-LSD15)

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
