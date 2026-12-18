# 106. DB – Temperature / Prestress

> **Unofficial reference translation** of [106_DB_Temperature_Prestress.md](../106_DB_Temperature_Prestress.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **Authentication:** every request requires the `MAPI-Key: <key>` header  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## Contents<a id="contents"></a>

| No. | Endpoint | Function |
|-----|----------|------|
| 1 | [/db/ETMP](#db-etmp) | Element Temperature |
| 2 | [/db/GTMP](#db-gtmp) | Temperature Gradient |
| 3 | [/db/BTMP](#db-btmp) | Beam Section Temperature |
| 4 | [/db/STMP](#db-stmp) | System Temperature |
| 5 | [/db/NTMP](#db-ntmp) | Nodal Temperature |
| 6 | [/db/TDNT](#db-tdnt) | Tendon Property |
| 7 | [/db/TDNA](#db-tdna) | Tendon Profile |
| 8 | [/db/TDCS](#db-tdcs) | Tendon Location for Composite Section |
| 9 | [/db/TDPL](#db-tdpl) | Tendon Prestress |
| 10 | [/db/PRST](#db-prst) | Prestress Beam Loads |
| 11 | [/db/PTNS](#db-ptns) | Pretension Loads |
| 12 | [/db/EXLD](#db-exld) | External Type Load Case for Pretension |

---

## Common Python helper<a id="python-helpers"></a>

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

## 1. /db/ETMP — Element Temperature<a id="db-etmp"></a>

> Applies a uniform temperature load to Elements. The key is the **Element number**, and multiple load cases can be entered at once through the `ITEMS` array.

**Input URI:** `{base url}/db/ETMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Temp(+)",
          "GROUP_NAME": "",
          "TEMP": 35
        },
        {
          "ID": 2,
          "LCNAME": "Temp(-)",
          "GROUP_NAME": "",
          "TEMP": -20
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Element Temperature · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Temperature | `"TEMP"` | Number | - | Required |

### Python Example

```python
# 요소 온도 하중 적용 (POST)
# 키 = 요소 번호, ITEMS 배열로 여러 하중 케이스 동시 입력 가능
etmp_data = {
    "Assign": {
        "1": {   # 요소 1번
            "ITEMS": [
                {"ID": 1, "LCNAME": "Temp(+)", "GROUP_NAME": "", "TEMP": 35},
                {"ID": 2, "LCNAME": "Temp(-)", "GROUP_NAME": "", "TEMP": -20},
            ]
        },
        "5": {   # 요소 5번
            "ITEMS": [
                {"ID": 1, "LCNAME": "Temp(+)", "GROUP_NAME": "", "TEMP": 35},
            ]
        },
    }
}
result = midas_api("POST", "/db/ETMP", etmp_data)

# 전체 조회 (GET)
all_etmp = midas_api("GET", "/db/ETMP")

# 수정 (PUT)
update_data = {
    "Assign": {
        "1": {"ITEMS": [{"ID": 1, "LCNAME": "Temp(+)", "GROUP_NAME": "", "TEMP": 40}]}
    }
}
midas_api("PUT", "/db/ETMP", update_data)

# 삭제 (DELETE)
midas_api("DELETE", "/db/ETMP", {"Assign": {"1": {}}})
```

---

## 2. /db/GTMP — Temperature Gradient<a id="db-gtmp"></a>

> Applies a temperature gradient load to Beam or Plate elements. For beam elements, both z-direction and y-direction gradients can be specified.

**Input URI:** `{base url}/db/GTMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

**Beam type example:**

```json
{
  "Assign": {
    "2": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Temp(+)",
          "GROUP_NAME": "",
          "TYPE": 1,
          "TZ": 10,
          "USE_HZ": true,
          "TY": -10,
          "USE_HY": true
        },
        {
          "ID": 2,
          "LCNAME": "Temp(-)",
          "GROUP_NAME": "",
          "TYPE": 1,
          "TZ": 10,
          "USE_HZ": false,
          "HZ": 1.2,
          "TY": -10,
          "USE_HY": false,
          "HY": 0.5
        }
      ]
    }
  }
}
```

**Plate type example:**

```json
{
  "Assign": {
    "21": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Temp(+)",
          "GROUP_NAME": "",
          "TYPE": 2,
          "TZ": 10,
          "USE_HZ": true
        },
        {
          "ID": 2,
          "LCNAME": "Temp(-)",
          "GROUP_NAME": "",
          "TYPE": 2,
          "TZ": 10,
          "USE_HZ": false,
          "HZ": 0.2
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Temperature Gradient · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Element Type · Beam: `1` · Plate: `2` | `"TYPE"` | Integer | - | Required |
| (5) | T2z - T1z | `"TZ"` | Number | - | **Required** |
| (6) | Use Section Hz | `"USE_HZ"` | Boolean | `false` | Optional |
| (7) | Hz value | `"HZ"` | Number | - | Optional |
| (8) | [When Element Type, "TYPE" is 1 (Beam)] T2y-T1y | `"TY"` | Number | - | **Required** |
| (9) | [When Element Type, "TYPE" is 1 (Beam)] Use Section Hy | `"USE_HY"` | Boolean | `false` | Optional |
| (10) | [When Element Type, "TYPE" is 1 (Beam)] Hy value | `"HY"` | Number | - | Optional |

### Python Example

```python
# 보 요소에 온도 구배 적용 (POST)
gtmp_beam = {
    "Assign": {
        "2": {   # 요소 2번 (보)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "Temp(+)",
                    "GROUP_NAME": "",
                    "TYPE": 1,      # Beam
                    "TZ": 10,       # z방향 온도차 (T2z - T1z)
                    "USE_HZ": True, # 단면 Hz 사용
                    "TY": -10,      # y방향 온도차 (T2y - T1y)
                    "USE_HY": True, # 단면 Hy 사용
                },
            ]
        }
    }
}
midas_api("POST", "/db/GTMP", gtmp_beam)

# 판 요소에 온도 구배 적용 (POST)
gtmp_plate = {
    "Assign": {
        "21": {   # 요소 21번 (판)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "Temp(+)",
                    "GROUP_NAME": "",
                    "TYPE": 2,       # Plate
                    "TZ": 10,
                    "USE_HZ": False,
                    "HZ": 0.2,       # Hz 직접 입력
                },
            ]
        }
    }
}
midas_api("POST", "/db/GTMP", gtmp_plate)
```

---

## 3. /db/BTMP — Beam Section Temperature<a id="db-btmp"></a>

> Defines the temperature distribution of a beam section by segments. Two modes are supported: General section and PSC/Composite section.

**Input URI:** `{base url}/db/BTMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

> ⚠️ MIDAS Civil NX only

### Request body structure

**General – Section material referenced automatically (Elements):**

```json
{
  "Assign": {
    "51": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Temp(+)",
          "GROUP_NAME": "",
          "DIR": "LZ",
          "REF": "Centroid",
          "NUM": 1,
          "bPSC": false,
          "vSECTTMP": [
            {
              "TYPE": "ELEMENT",
              "VAL_B": 0.2,
              "VAL_H1": 0.1,
              "VAL_H2": 0.2,
              "VAL_T1": 3,
              "VAL_T2": 12.4
            }
          ]
        }
      ]
    }
  }
}
```

**General – Material entered directly (User Input):**

```json
{
  "Assign": {
    "51": {
      "ITEMS": [
        {
          "ID": 2,
          "LCNAME": "Temp(+)",
          "GROUP_NAME": "",
          "DIR": "LZ",
          "REF": "Centroid",
          "NUM": 1,
          "bPSC": false,
          "vSECTTMP": [
            {
              "TYPE": "INPUT",
              "ELAST": 34800000,
              "THERMAL": 1e-05,
              "VAL_B": 0.2,
              "VAL_H1": 0.1,
              "VAL_H2": 0.2,
              "VAL_T1": 3,
              "VAL_T2": 12.4
            }
          ]
        }
      ]
    }
  }
}
```

**PSC/Composite – Section material referenced automatically (Elements):**

```json
{
  "Assign": {
    "56": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Temp(-)",
          "GROUP_NAME": "",
          "DIR": "LZ",
          "REF": "Top",
          "NUM": 1,
          "bPSC": true,
          "vSECTTMP": [
            {
              "TYPE": "ELEMENT",
              "REF": 0,
              "OPT_B": 1,
              "VAL_B": 0.3,
              "OPT_H1": 3,
              "VAL_H1": 0.2,
              "OPT_H2": 3,
              "VAL_H2": 0.4,
              "VAL_T1": 3,
              "VAL_T2": 12.4
            }
          ]
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Beam Section Temperature · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Direction · Local-y: `"LY"` · Local-z: `"LZ"` | `"DIR"` | String | `"LZ"` | Optional |
| (5) | Ref. Position · Centroid: "Centroid" · +End(Top): "Top" · - End(Bot): "Bot" | `"REF"` | String | `"Centroid"` | Optional |
| (6) | Number of Section Temperature ("vSECTTMP") | `"NUM"` | Integer | - | **Required** |
| (7) | Section Type · General: false · PSC / Composite: true | `"bPSC"` | Boolean | `false` | Optional |
| (8) | Section Temperature List | `"vSECTTMP"` | Array \[Object\] | - | Required |
| i | Material Type · Element: `"ELEMENT"` · Input: `"INPUT"` | `"TYPE"` | String | `"ELEMENT"` | Optional |
| ii | B Value | `"VAL_B"` | Number | 0 | Optional |
| iii | H1 Value | `"VAL_H1"` | Number | - | Optional |
| iv | H2 Value | `"VAL_H2"` | Number | - | Optional |
| v | T1 Value | `"VAL_T1"` | Number | 0 | Optional |
| vi | T2 Value | `"VAL_T2"` | Number | 0 | Optional |
| vii | [When Material Type, "TYPE" is "INPUT"] Modulus of Elasticity | `"ELAST"` | Number | - | Optional |
| viii | [When Material Type, "TYPE" is "INPUT"] Thermal Coefficient | `"THERMAL"` | Number | - | Optional |
| ix | Ref. (`bPSC` = true) · Top: `0` · Bottom: `1` | `"REF"` | Integer | 0 | Optional |
| x | [When Section Type, "bPSC" is True (PSC/Composite)] B-Type · Section: 0 · Value: 1 | `"OPT_B"` | Integer | 1 | Optional |
| xi | [When Section Type, "bPSC" is True (PSC/Composite)] H1-Type · Z1: 0 · Z2: 1 · Z3: 2 · Value: 3 | `"OPT_H1"` | Integer | 3 | Optional |
| xii | [When Section Type, "bPSC" is True (PSC/Composite)] H2-Type · Z1: 0 · Z2: 1 · Z3: 2 · Value: 3 | `"OPT_H2"` | Integer | 3 | Optional |

### Python Example

```python
# 일반 보 단면 온도 분포 정의 (POST) — 단면 재료 자동 참조
btmp_general = {
    "Assign": {
        "51": {
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "Temp(+)",
                    "GROUP_NAME": "",
                    "DIR": "LZ",
                    "REF": "Centroid",
                    "NUM": 1,
                    "bPSC": False,
                    "vSECTTMP": [
                        {"TYPE": "ELEMENT", "VAL_B": 0.2, "VAL_H1": 0.1, "VAL_H2": 0.2, "VAL_T1": 3, "VAL_T2": 12.4}
                    ],
                }
            ]
        }
    }
}
midas_api("POST", "/db/BTMP", btmp_general)

# PSC/합성 단면 온도 분포 정의 (POST)
btmp_psc = {
    "Assign": {
        "56": {
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "Temp(-)",
                    "GROUP_NAME": "",
                    "DIR": "LZ",
                    "REF": "Top",
                    "NUM": 1,
                    "bPSC": True,
                    "vSECTTMP": [
                        {
                            "TYPE": "ELEMENT",
                            "REF": 0,
                            "OPT_B": 1, "VAL_B": 0.3,
                            "OPT_H1": 3, "VAL_H1": 0.2,
                            "OPT_H2": 3, "VAL_H2": 0.4,
                            "VAL_T1": 3, "VAL_T2": 12.4,
                        }
                    ],
                }
            ]
        }
    }
}
midas_api("POST", "/db/BTMP", btmp_psc)
```

---

## 4. /db/STMP — System Temperature<a id="db-stmp"></a>

> Applies a uniform temperature change to the entire structure (system). The key is a **sequence number**, and each item specifies the load case and temperature value directly.

**Input URI:** `{base url}/db/STMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "TEMPER": 12.5,
      "LCNAME": "Temp(+)",
      "GROUP_NAME": "LoadGroup1"
    },
    "2": {
      "TEMPER": -32.3,
      "LCNAME": "Temp(-)",
      "GROUP_NAME": "LoadGroup2"
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name | `"LCNAME"` | String | - | Required |
| 2 | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| 3 | System Temperature | `"TEMPER"` | Number | 0 | Optional |

### Python Example

```python
# 시스템 온도 하중 적용 (POST)
stmp_data = {
    "Assign": {
        "1": {"TEMPER": 12.5,  "LCNAME": "Temp(+)", "GROUP_NAME": ""},
        "2": {"TEMPER": -32.3, "LCNAME": "Temp(-)", "GROUP_NAME": ""},
    }
}
midas_api("POST", "/db/STMP", stmp_data)

# 조회 (GET)
midas_api("GET", "/db/STMP")

# 수정 (PUT)
midas_api("PUT", "/db/STMP", {
    "Assign": {"1": {"TEMPER": 15.0, "LCNAME": "Temp(+)", "GROUP_NAME": ""}}
})

# 삭제 (DELETE)
midas_api("DELETE", "/db/STMP", {"Assign": {"2": {}}})
```

---

## 5. /db/NTMP — Nodal Temperature<a id="db-ntmp"></a>

> Applies a temperature load directly to Nodes. The key is the **Node number**, and multiple load cases can be entered at once through the `ITEMS` array.

**Input URI:** `{base url}/db/NTMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "190": {
      "ITEMS": [
        {"ID": 1, "LCNAME": "Temp(-)", "GROUP_NAME": "LoadGroup2", "TEMPER": -3},
        {"ID": 3, "LCNAME": "Temp(+)", "GROUP_NAME": "LoadGroup1", "TEMPER":  2}
      ]
    },
    "234": {
      "ITEMS": [
        {"ID": 1, "LCNAME": "Temp(-)", "GROUP_NAME": "LoadGroup2", "TEMPER": -5},
        {"ID": 3, "LCNAME": "Temp(+)", "GROUP_NAME": "LoadGroup1", "TEMPER":  3}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Nodal Temperature · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Temperature | `"TEMPER"` | Number | - | Required |

### Python Example

```python
# 노드 온도 하중 적용 (POST)
ntmp_data = {
    "Assign": {
        "190": {
            "ITEMS": [
                {"ID": 1, "LCNAME": "Temp(-)", "GROUP_NAME": "", "TEMPER": -3},
                {"ID": 2, "LCNAME": "Temp(+)", "GROUP_NAME": "", "TEMPER":  2},
            ]
        },
        "234": {
            "ITEMS": [
                {"ID": 1, "LCNAME": "Temp(-)", "GROUP_NAME": "", "TEMPER": -5},
                {"ID": 2, "LCNAME": "Temp(+)", "GROUP_NAME": "", "TEMPER":  3},
            ]
        },
    }
}
midas_api("POST", "/db/NTMP", ntmp_data)

# 조회 (GET)
midas_api("GET", "/db/NTMP")

# 삭제 (DELETE)
midas_api("DELETE", "/db/NTMP", {"Assign": {"190": {}}})
```

---

## 6. /db/TDNT — Tendon Property<a id="db-tdnt"></a>

> Defines tendon properties (material number, area, relaxation, friction coefficients, etc.). Available parameters depend on the tendon type (INTERNAL/EXTERNAL) and the tensioning method (PRE/POST).

**Input URI:** `{base url}/db/TDNT`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

**Magura relaxation coefficient example (Internal/External):**

```json
{
  "Assign": {
    "1": {
      "NAME": "In_Pre_Magura",
      "TYPE": "INTERNAL",
      "MATL": 1,
      "AREA": 0.00504,
      "D_AREA": 0.0152,
      "RM": 0,
      "RV": 45,
      "US": 1860000,
      "YS": 1570000,
      "LT": "PRE"
    },
    "2": {
      "NAME": "In_Post_Magura",
      "TYPE": "INTERNAL",
      "MATL": 1,
      "AREA": 0.00504,
      "D_AREA": 0.1,
      "RM": 0,
      "RV": 45,
      "US": 1860000,
      "YS": 1570000,
      "LT": "POST",
      "ASB": 0.006,
      "ASE": 0.006,
      "bBONDED": true,
      "FF": 0.3,
      "WF": 0.0066
    },
    "3": {
      "NAME": "Ext_Magura",
      "TYPE": "EXTERNAL",
      "MATL": 1,
      "AREA": 0.00504,
      "RM": 0,
      "RV": 10,
      "US": 1860000,
      "YS": 1570000,
      "ASB": 0.006,
      "ASE": 0.006,
      "ALPHA": 3000,
      "FF": 0.3
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Tendon Name | `"NAME"` | String | - | Required |
| 2 | Tendon Type · Internal: `"INTERNAL"` · External: `"EXTERNAL"` | `"TYPE"` | String | `"EXTERNAL"` | Optional |
| 3 | Tensioning Type · Post-Tension: "POST" · Pre-Tension: "PRE" · External: Not use | `"LT"` | String | `"PRE"` | Optional |
| 4 | Tendon Material No. | `"MATL"` | Integer | - | Required |
| 5 | Total Tendon Area | `"AREA"` | Number | - | Required |
| 6 | Dimeter · Post-Tension: Duct diameter · Pre-Tension: Strand diameter · External: Not use | `"D_AREA"` | Number | - | **Required** |
| 7 | Anchorage Slip - Begin · Post-Tension/External: Use · Pre-Tension: Not use | `"ASB"` | Number | 0 | Optional |
| 8 | Anchorage Slip - End · Post-Tension/External: Use · Pre-Tension: Not use | `"ASE"` | Number | 0 | Optional |
| 9 | Bond Type · Post-Tension: Use · Pre-Tension/External: Not use | `"bBONDED"` | Boolean | `false` | Optional |
| 10 | External Cable Moment Magnifier · External: Use · Pre/Post-Tension: Not use | `"ALPHA"` | Number | 0 | Optional |
| 11 | Relaxation Coefficient – Code ¹⁾ | `"RM"` | Integer | - | Required |
| 12 | Relaxation Coefficient – Factor ¹⁾ | `"RV"` | Integer | - | Required |
| 13 | Ultimate Strength | `"US"` | Number | 0 | Optional |
| 14 | Yield Strength | `"YS"` | Number | 0 | Optional |
| 15 | Curvature Friction Factor · Post-Tension/External: Use · Pre-Tension: Not use | `"FF"` | Number | 0 | Optional |
| 16 | Wobble Friction Factor · Post-Tension: Use · Pre-Tension/External: Not use | `"WF"` | Number | 0 | Optional |
| 16 | [CEB-FIP 1978, 1990, 2010, European] Wobble Type · Wobble Fraction Factor: 0 · Unintentional Angular Disp.: 1 | `"W_TYPE"` | Integer | 0 | Optional |
| 17 | Wobble Fraction Factor (`W_TYPE`=0) | `"WF"` | Number | 0 | Optional |
| 17 | [CEB-FIP 1978, 1990, 2010, European] Unintentional Angular Disp. · "W_TYPE": 1 · Post-Tension/External: Use · Pre-Tension: Not use | `"W_ANGLE"` | Number | 0 | Optional |
| 18 | [CEB-FIP 1978, 1990, 2010, European] Relaxation Coefficient Class ¹⁾ · Only for CEB-FIP 2010 | `"TDMFK"` | Integer | 1 | Optional |
| — | [TB05, TB10092-17, Q/CR 9300-18; AS 5100.5-2017; JTJ023-85; JTG18/JTG04] Relaxation coefficient - Factor (ξ) | `"FT"` | Number | - | Required |
| — | [TB05, TB10092-17, Q/CR 9300-18] Low Relaxation | `"LR"` | Boolean | `false` | Optional |
| — | [TB05, TB10092-17, Q/CR 9300-18; JTG18/JTG04] Application of Overstress Reduction Factor | `"bOSRF"` | Boolean | `false` | Optional |
| — | [TB05, TB10092-17, Q/CR 9300-18; JTJ023-85; JTG18/JTG04] Characteristic Value of Strength (fpk) | `"FPK"` | Number | - | Required |
| — | [User Defined] Relaxation Function Name | `"TDMFNAME"` | String | - | **Required** |

> ⚠️ The official Specifications table writes the Internal value of `TYPE` as `"INTERAL"`, but all request examples in the same article use `"INTERNAL"`. The examples are followed here.

> ¹⁾ **Relaxation coefficient code (RM) and argument (RV/FT/TDMFK) table**

| Standard | RM | RV | FT | TDMFK |
|----------|----|----|-----|-------|
| Magura | `0` | `10` or `45` | - | - |
| IRC:18-2000 | `4` | Normal:`1` / Row:`2` | - | - |
| KSCE LSD15 | `6` | Ordinary:`1` / Low:`2` / Hot-rolled:`3` | - | - |
| IRC:112-2011 | `7` | Normal:`1` / Row:`2` | - | - |
| CEB-FIP 1978 | `1` | Number | - | - |
| European | `5` | Ordinary:`1` / Low:`2` / Hot-rolled:`3` | - | - |
| CEB-FIP 1990 | `8` | Number | - | - |
| CEB-FIP 2010 | `9` | Number | - | Class1-Slow:`1` / Class2-Mean:`2` / Class3-Rapid:`3` |
| TB05 | `3` | - | Number | - |
| TB10092-17 | `10` | - | Number | - |
| Q/CR 9300-18 | `12` | - | Number | - |
| AS 5100.5-2017 | `11` | - | Number | - |
| JTJ023-85 | `13` | - | Number | - |
| JTG18/JTG04 | `2` | - | `1` or `0.3` | - |
| User Defined | `100` | - | - | - |

### Python Example

```python
# 텐던 물성 정의 (POST) — KSCE LSD15 기준, 내부 Post-Tension
tdnt_data = {
    "Assign": {
        "1": {
            "NAME": "T1_Post_KSCE",
            "TYPE": "INTERNAL",
            "MATL": 1,
            "AREA": 0.00504,     # 텐던 전체 면적 (m²)
            "D_AREA": 0.1,       # 덕트 직경 (m)
            "RM": 6,             # KSCE LSD15
            "RV": 2,             # Low relaxation
            "US": 1860000,       # 극한강도 (kN/m²)
            "YS": 1570000,       # 항복강도 (kN/m²)
            "LT": "POST",
            "ASB": 0.006,        # 시점 정착 활동량 (m)
            "ASE": 0.006,        # 종점 정착 활동량 (m)
            "bBONDED": True,     # 그라우팅(부착)
            "FF": 0.3,           # 곡률 마찰계수
            "WF": 0.0066,        # 파상 마찰계수
        }
    }
}
midas_api("POST", "/db/TDNT", tdnt_data)

# 조회 (GET)
midas_api("GET", "/db/TDNT")

# 삭제 (DELETE)
midas_api("DELETE", "/db/TDNT", {"Assign": {"1": {}}})
```

<!-- om-fields:35954451663513 -->
**Additional fields from the OM source — Tendon Property ([35954451663513](https://support.midasuser.com/hc/en-us/articles/35954451663513))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `bRELAX`

<!-- /om-fields -->


---

## 7. /db/TDNA — Tendon Profile<a id="db-tdna"></a>

> Defines the tendon layout path (profile). The input structure depends on the 2D/3D and Spline/Round combination and the reference axis type (Element/Straight/Curve).

**Input URI:** `{base url}/db/TDNA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

4 of the 8 official request examples (for the rest — 2D/3D Round, 2D Spline Straight/Curve — see the official article).

**Beam Tendon - 2D Spline Type (Element):**

```json
{
  "Assign": {
    "1": {
      "NAME": "2D/Spline/Element",
      "TDN_PROP": 1,
      "ELEM": [1101, 1102, 1103, 1104, 1105, 1106, 1107, 1108, 1109, 1110, 1111, 1112, 1113, 1114, 1115, 1116, 1117, 1118, 1119, 1120, 1121, 1122, 1123, 1124, 1125, 1126, 1127, 1128, 1129, 1130],
      "BELENG": 0.3,
      "ELENG": 0.3,
      "CURVE": "SPLINE",
      "INPUT": "2D",
      "TDN_GRUP": 1,
      "LENG_OPT": "USER",
      "bTP": true,
      "CNT": 1,
      "DeBondBLEN": 0,
      "DeBondELEN": 0,
      "SHAPE": "ELEMENT",
      "INS_PT": "END-I",
      "INS_ELEM": 1101,
      "AXIS_IJ": "I-J",
      "XAR_ANGLE": 0,
      "bPJ": true,
      "OFF_YZ": [0, 0],
      "PROFY": [
        {
          "PT": [0, -0.5],
          "bFIX": true,
          "R": 1.2
        },
        {
          "PT": [30, -0.5],
          "bFIX": true,
          "R": 1.2
        }
      ],
      "PROFZ": [
        {
          "PT": [0, -0.6],
          "bFIX": true,
          "R": 1.3,
          "bBOTZ": false
        },
        {
          "PT": [30, -0.6],
          "bFIX": true,
          "R": 1.3,
          "bBOTZ": false
        }
      ]
    }
  }
}
```

**Beam Tendon - 3D Spline Type (Element):**

```json
{
  "Assign": {
    "3": {
      "NAME": "3D/Spline/Element",
      "TDN_PROP": 1,
      "ELEM": [1301, 1302, 1303, 1304, 1305, 1306, 1307, 1308, 1309, 1310, 1311, 1312, 1313, 1314, 1315, 1316, 1317, 1318, 1319, 1320, 1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1330],
      "BELENG": 0,
      "ELENG": 0,
      "CURVE": "SPLINE",
      "INPUT": "3D",
      "TDN_GRUP": 1,
      "LENG_OPT": "USER",
      "BLEN": 0,
      "ELEN": 0,
      "bTP": true,
      "CNT": 2,
      "DeBondBLEN": 1.2,
      "DeBondELEN": 1.2,
      "SHAPE": "ELEMENT",
      "INS_PT": "END-I",
      "INS_ELEM": 1301,
      "AXIS_IJ": "I-J",
      "XAR_ANGLE": 0,
      "bPJ": true,
      "OFF_YZ": [-0.5, 0],
      "PROF": [
        {
          "PT": [0, 0, -0.6],
          "bFIX": true,
          "R": [1.2, 1.2]
        },
        {
          "PT": [30, 0, -0.6],
          "bFIX": false,
          "R": [0, 0]
        }
      ]
    }
  }
}
```

**Plate Tendon - 2D Spline Type (Node, CIVIL NX HYPER-S):**

```json
{
  "Assign": {
    "1": {
      "NAME": "2D/Spline/Node/Plate",
      "TDN_PROP": 1,
      "TDN_TYPE": "PLATE",
      "NODE": [6, 7, 8, 9, 10],
      "BELENG": 0.3,
      "ELENG": 0.3,
      "CURVE": "SPLINE",
      "INPUT": "2D",
      "TDN_GRUP": 1,
      "LENG_OPT": "USER",
      "bTP": true,
      "CNT": 1,
      "DeBondBLEN": 0,
      "DeBondELEN": 0,
      "SHAPE": "NODE",
      "INS_PT": "FIRST",
      "AXIS_IJ": "FIRST-LAST",
      "XAR_ANGLE": 0,
      "bPJ": true,
      "OFF_YZ": [0, 0],
      "PROFY": [
        {
          "PT": [0, -0.5],
          "bFIX": true,
          "R": 1.2
        },
        {
          "PT": [30, -0.5],
          "bFIX": true,
          "R": 1.2
        }
      ],
      "PROFZ": [
        {
          "PT": [0, -0.6],
          "bFIX": true,
          "R": 1.3
        },
        {
          "PT": [30, -0.6],
          "bFIX": true,
          "R": 1.3
        }
      ],
      "STRT_GRUP": "All",
      "ORDER": "X"
    }
  }
}
```

**Plate Tendon - 2D Spline Type (Straight, CIVIL NX HYPER-S):**

```json
{
  "Assign": {
    "9": {
      "NAME": "2D/Spline/Straight/Plate",
      "TDN_PROP": 1,
      "TDN_TYPE": "PLATE",
      "NODE": [6, 7, 8, 9, 10],
      "BELENG": 0,
      "ELENG": 0,
      "CURVE": "SPLINE",
      "INPUT": "2D",
      "TDN_GRUP": 1,
      "LENG_OPT": "USER",
      "BLEN": 0,
      "ELEN": 0,
      "bTP": false,
      "DeBondBLEN": 0,
      "DeBondELEN": 0,
      "SHAPE": "STRAIGHT",
      "IP": [0, 0, 0],
      "AXIS": "X",
      "VEC": [0, 0],
      "XAR_ANGLE": 0,
      "bPJ": true,
      "GR_AXIS": "Y",
      "GR_ANGLE": 0,
      "PROFY": [
        {
          "PT": [0, 59.5],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [0.9996, 59.5244],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [1.9968, 59.5975],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [2.9893, 59.7191],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [3.9747, 59.889],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [4.9506, 60.1067],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [5.9147, 60.3718],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [6.8648, 60.6836],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [7.7985, 61.0413],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [8.7137, 61.4441],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [9.6081, 61.891],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [10.4797, 62.3811],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [11.3263, 62.913],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [12.146, 63.4857],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [12.9369, 64.0976],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [13.6969, 64.7473],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [14.4243, 65.4333],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [15.1175, 66.154],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [15.7746, 66.9076],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [16.3943, 67.6924],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [16.9749, 68.5064],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [17.5151, 69.3478],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [18.0137, 70.2145],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [18.4695, 71.1045],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [18.8812, 72.0157],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [19.2481, 72.9459],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [19.5692, 73.8928],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [19.8437, 74.8543],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.071, 75.828],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.2505, 76.8117],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.3819, 77.8029],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.4486, 78.5499],
          "bFIX": false,
          "R": 0
        }
      ],
      "PROFZ": [
        {
          "PT": [0, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [0.9996, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [1.9968, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [2.9893, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [3.9747, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [4.9506, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [5.9147, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [6.8648, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [7.7985, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [8.7137, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [9.6081, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [10.4797, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [11.3263, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [12.146, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [12.9369, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [13.6969, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [14.4243, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [15.1175, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [15.7746, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [16.3943, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [16.9749, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [17.5151, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [18.0137, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [18.4695, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [18.8812, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [19.2481, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [19.5692, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [19.8437, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.071, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.2505, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.3819, -0.6],
          "bFIX": false,
          "R": 0
        },
        {
          "PT": [20.4486, -0.6],
          "bFIX": false,
          "R": 0
        }
      ],
      "STRT_GRUP": "All",
      "ORDER": "X"
    }
  }
}
```

### Parameter

> **Official revision 2026-11-30:** The Specifications table was rewritten when support for CIVIL NX HYPER-S Plate tendons (`TDN_TYPE` = `"PLATE"`, `SHAPE` = `"NODE"`) was added. The table below is copied from the official table as-is, and the condition rows (**When …**) are also the official wording. The `RADIUS` type, the missing `bPJ` in the CURVE block, the duplicate numbering, and the `OPT` type/default that were annotated as source errors in the previous version have all been corrected in this revision, so those notes were removed.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 1 | Keyed object (dictionary). Each property name is an ID string (e.g., "1"). | `"Assign"` | object | - | **Required** |
| 1 | Tendon Name | `"NAME"` | string | - | **Required** |
| 2 | Tendon Group Key | `"TDN_GRUP"` | integer | 0 | Optional |
| 3 | Tendon Property Key | `"TDN_PROP"` | integer | - | **Required** |
| 4 | Tendon Type · Beam: "BEAM" · Plate/Virtual Beam: "PLATE" WHEN Product = CIVIL NX HYPER-S | `"TDN_TYPE"` | string (enum) | "BEAM" | Optional |
| 5 | Assigned Elements WHEN TDN_TYPE = "BEAM" | `"ELEM"` | array [integer] | - | Conditional |
|  | **When TDN_TYPE = "PLATE"** |  |  |  |  |
| 6 | Structure Group | `"STRT_GRUP"` | string | "All" | Optional |
| 7 | Nodes Range: 2 or more different nodes | `"NODE"` | array [integer] | - | Conditional |
| 8 | Order Reference · X-Dir.: "X" · Y-Dir.: "Y" | `"ORDER"` | string (enum) | "X" | Optional |
| 9 | Input Type · 2D: "2D" · 3D: "3D" | `"INPUT"` | string (enum) | - | **Required** |
| 10 | Curve Type · Spline: "SPLINE" · Round: "ROUND" | `"CURVE"` | string (enum) | - | **Required** |
|  | **When CURVE = "SPLINE"** |  |  |  |  |
| 11 | Straight Length of Tendon - Begin | `"BELENG"` | number | 0.0 | Optional |
| 12 | Straight Length of Tendon - End | `"ELENG"` | number | 0.0 | Optional |
| 13 | Typical Tendon | `"bTP"` | boolean | false | Optional |
| 14 | No. of Tendons WHEN bTP = true | `"CNT"` | number | - | Optional |
| 15 | Transfer Length Option · User defined Length: "USER" · Auto Calculation: "AUTO1" WHEN Tendon Property Type is not Internal (Pre-Tension) · Auto Calculation: "AUTO2" WHEN Tendon Property Type = Internal (Pre-Tension) | `"LENG_OPT"` | string (enum) | - | **Required** |
|  | **When LENG_OPT = "USER"** |  |  |  |  |
| 16 | Transfer Length - Begin | `"BLEN"` | number | 0.0 | Optional |
| 17 | Transfer Length - End | `"ELEN"` | number | 0.0 | Optional |
|  | **When TDN_TYPE = "BEAM" & Tendon Property Type = Internal (Pre-Tension)** |  |  |  |  |
| 18 | Debonded Length - Begin | `"DeBondBLEN"` | number | 0.0 | Optional |
| 19 | Debonded Length - End | `"DeBondELEN"` | number | 0.0 | Optional |
| 20 | Reference Axis · Straight Type: "STRAIGHT" · Curve Type: "CURVE" · Element Type: "ELEMENT" WHEN TDN_TYPE = "BEAM" · Node Type: "NODE" WHEN TDN_TYPE = "PLATE" | `"SHAPE"` | string (enum) | - | **Required** |
|  | **When INPUT = "2D" & CURVE = "SPLINE"** |  |  |  |  |
| 21 | Profile in x-y plane | `"PROFY"` | array [object] | - | Conditional |
| (1) | └ Coordinates | `"PT"` | array [number] | - | **Required** |
| (2) | └ Fix Option | `"bFIX"` | boolean | false | Optional |
| (3) | └ Radius (degree) | `"R"` | number | 0.0 | Optional |
| 22 | Profile in x-z plane | `"PROFZ"` | array [object] | - | Conditional |
| (1) | └ Coordinates | `"PT"` | array [number] | - | **Required** |
| (2) | └ Fix Option | `"bFIX"` | boolean | false | Optional |
| (3) | └ Radius (degree) | `"R"` | number | 0.0 | Optional |
| (4) | └ BOT Option WHEN SHAPE = "ELEMENT" | `"bBOTZ"` | boolean | false | Optional |
|  | **When INPUT = "2D" & CURVE = "ROUND"** |  |  |  |  |
| 23 | Profile in x-y plane | `"PROFY"` | array [object] | - | Conditional |
| (1) | └ Coordinates | `"PT"` | array [number] | - | **Required** |
| (2) | └ Radius (length) | `"RADIUS"` | number | 0.0 | Optional |
| (3) | └ Add Option · "NONE" · "LEFT" · "RIGHT" | `"OPT"` | string (enum) | "NONE" | Optional |
|  | **When OPT = "LEFT"** |  |  |  |  |
| (4) | └ Angle | `"ANGLE"` | number | 0.0 | Optional |
| (5) | └ Height | `"HEIGHT"` | number | 0.0 | Optional |
| (6) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
|  | **When OPT = "RIGHT"** |  |  |  |  |
| (7) | └ Angle | `"ANGLE"` | number | 0.0 | Optional |
| (8) | └ Height | `"HEIGHT"` | number | 0.0 | Optional |
| (9) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
| 24 | Profile in x-z plane | `"PROFZ"` | array [object] | - | Conditional |
| (1) | └ Coordinates | `"PT"` | array [number] | - | **Required** |
| (2) | └ Radius (length) | `"RADIUS"` | number | 0.0 | Optional |
| (3) | └ Add Option · "NONE" · "LEFT" · "RIGHT" | `"OPT"` | string (enum) | "NONE" | Optional |
| (4) | └ BOT Option WHEN SHAPE = "ELEMENT" | `"bBOTZ"` | boolean | false | Optional |
|  | **When OPT = "LEFT"** |  |  |  |  |
| (5) | └ Angle | `"ANGLE"` | number | 0.0 | Optional |
| (6) | └ Height | `"HEIGHT"` | number | 0.0 | Optional |
| (7) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
|  | **When OPT = "RIGHT"** |  |  |  |  |
| (8) | └ Angle | `"ANGLE"` | number | 0.0 | Optional |
| (9) | └ Height | `"HEIGHT"` | number | 0.0 | Optional |
| (10) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
|  | **When INPUT = "3D" & CURVE = "SPLINE"** |  |  |  |  |
| 25 | 3D Profile | `"PROF"` | array [object] | - | Conditional |
| (1) | └ Coordinates | `"PT"` | array [number] | - | **Required** |
| (2) | └ Fix Option | `"bFIX"` | boolean | - | **Required** |
| (3) | └ Radius (degree) | `"R"` | array [number] | [0.0,0.0] | Optional |
|  | **When INPUT = "3D" & CURVE = "ROUND"** |  |  |  |  |
| 26 | 3D Profile | `"PROF"` | array [object] | - | Conditional |
| (1) | └ Coordinates | `"PT"` | array [number] | - | **Required** |
| (2) | └ Radius (length) | `"RADIUS"` | number | 0 | Optional |
|  | **When SHAPE = "STRAIGHT"** |  |  |  |  |
| 27 | Profile Insertion Point | `"IP"` | array [number] | [0.0,0.0,0.0] | Optional |
| 28 | x Axis Direction Type · x direction: "X" · y direction: "Y" · Vector direction: "VECTOR" | `"AXIS"` | string (enum) | "X" | Optional |
| 29 | Vector | `"VEC"` | array [number] | [0.0,0.0] | Optional |
| 30 | x Axis Rot. Angle | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 31 | Projection | `"bPJ"` | boolean | false | Optional |
| 32 | Grad. Rot. Angle Type · x axis: "X" · y axis: "Y" | `"GR_AXIS"` | string (enum) | - | Optional |
| 33 | Grad. Rot. Angle | `"GR_ANGLE"` | number | 0.0 | Optional |
|  | **When SHAPE = "CURVE"** |  |  |  |  |
| 34 | Profile Insertion Point | `"IP"` | array [number] | [0.0,0.0,0.0] | Optional |
| 35 | Radius Center(X, Y) | `"RC"` | array [number] | [0.0,0.0] | Optional |
| 36 | Offset | `"OFFSET"` | number | 0.0 | Optional |
| 37 | Direction · Clockwise: "CW" · Counter-Clockwise: "CCW" | `"DIR"` | string (enum) | "CW" | Optional |
| 38 | x Axis Rot. Angle | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 39 | Projection | `"bPJ"` | boolean | false | Optional |
| 40 | Grad. Rot. Angle Type · x axis: "X" · y axis: "Y" | `"GR_AXIS"` | string (enum) | - | Optional |
| 41 | Grad. Rot. Angle | `"GR_ANGLE"` | number | 0.0 | Optional |
|  | **When TDN_TYPE = "BEAM" & SHAPE = "ELEMENT"** |  |  |  |  |
| 42 | Profile Insertion Point Type · End-I: "END-I" · End-J: "END-J" | `"INS_PT"` | string (enum) | - | Optional |
| 43 | Profile Insertion Point Element | `"INS_ELEM"` | integer | - | Optional |
| 44 | x Axis Direction · Direction for I to J: "I-J" · Direction for J to I: "J-I" | `"AXIS_IJ"` | string (enum) | - | Optional |
| 45 | x Axis Rot. Angle | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 46 | Projection | `"bPJ"` | boolean | false | Optional |
| 47 | Offset (y, z) | `"OFF_YZ"` | array [number] | [0.0,0.0] | Optional |
|  | **When TDN_TYPE = "PLATE" & SHAPE = "NODE"** |  |  |  |  |
| 48 | Profile Insertion Point Type · First: "FIRST" · Last: "LAST" | `"INS_PT"` | string (enum) | - | Optional |
| 49 | x Axis Direction · Direction for First Node to Last Node: "FIRST-LAST" · Direction for Last Node to First Node: "LAST-FIRST" | `"AXIS_IJ"` | string (enum) | - | Optional |
| 50 | x Axis Rot. Angle | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 51 | Projection | `"bPJ"` | boolean | false | Optional |
| 52 | Offset (y, z) | `"OFF_YZ"` | array [number] | [0.0,0.0] | Optional |

### Python Example

```python
# 2D Spline 텐던 프로파일 정의 (POST) — Element 기준축
tdna_data = {
    "Assign": {
        "1": {
            "NAME": "T1_Profile_2D",
            "TDN_PROP": 1,          # TDNT에서 정의한 텐던 물성 번호
            "ELEM": [101, 102, 103, 104, 105],  # 배치 요소 목록
            "BELENG": 0,
            "ELENG": 0,
            "CURVE": "SPLINE",
            "INPUT": "2D",
            "TDN_GRUP": 1,
            "LENG_OPT": "AUTO2",
            "bTP": False,
            "SHAPE": "ELEMENT",
            "INS_PT": "END-I",
            "INS_ELEM": 101,
            "AXIS_IJ": "I-J",
            "XAR_ANGLE": 0,
            "bPJ": True,
            "OFF_YZ": [0, 0],
            "PROFY": [
                {"PT": [0,  -0.5], "bFIX": True,  "R": 0},
                {"PT": [15, -0.3], "bFIX": False, "R": 0},
                {"PT": [30, -0.5], "bFIX": True,  "R": 0},
            ],
            "PROFZ": [
                {"PT": [0,  -0.6], "bFIX": True,  "R": 0, "bBOTZ": False},
                {"PT": [15, -0.3], "bFIX": False, "R": 0, "bBOTZ": False},
                {"PT": [30, -0.6], "bFIX": True,  "R": 0, "bBOTZ": False},
            ],
        }
    }
}
midas_api("POST", "/db/TDNA", tdna_data)

# 조회 (GET)
midas_api("GET", "/db/TDNA")
```

---

## 8. /db/TDCS — Tendon Location for Composite Section<a id="db-tdcs"></a>

> Specifies the part number to which the tendon profile belongs in a composite section (Construction Stage).

**Input URI:** `{base url}/db/TDCS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "TDNA": 1,
      "CSCS": 1,
      "PART_NUM": 1
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Tendon Profile | `"TDNA"` | Integer | - | **Required** |
| 2 | Composite Section for Concstruction Stage | `"CSCS"` | Integer | - | **Required** |
| 3 | Part Number | `"PART_NUM"` | Integer | - | Required |

### Python Example

```python
# 합성 단면 텐던 위치 지정 (POST)
tdcs_data = {
    "Assign": {
        "1": {
            "TDNA": 1,       # 텐던 프로파일 번호 (TDNA)
            "CSCS": 1,       # 시공단계 합성 단면 번호
            "PART_NUM": 1,   # 파트 번호
        }
    }
}
midas_api("POST", "/db/TDCS", tdcs_data)

# 조회 (GET)
midas_api("GET", "/db/TDCS")

# 삭제 (DELETE)
midas_api("DELETE", "/db/TDCS", {"Assign": {"1": {}}})
```

---

## 9. /db/TDPL — Tendon Prestress<a id="db-tdpl"></a>

> Applies prestress loads to tendon profiles. The key is the **tendon profile number (TDNA)**, and input is given as a tension force or a stress value.

**Input URI:** `{base url}/db/TDPL`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "2": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "PS",
          "GROUP_NAME": "LoadGroup",
          "TENDON_NAME": "2D/Round/Element",
          "TYPE": "FORCE",
          "ORDER": "BOTH",
          "BEGIN": 1360000,
          "END": 1360000,
          "GROUTING": 1
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Tendon Prestress · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Tendon Profile Name | `"TENDON_NAME"` | String | - | Required |
| (5) | Prestress Load Type · Stress: `"STRESS"` · Force: `"FORCE"` | `"TYPE"` | String | `"STRESS"` | Optional |
| (6) | Jacking Step · Begin: `"BEGIN"` · End: `"END"` · Both: `"BOTH"` | `"ORDER"` | String | `"BEGIN"` | Optional |
| (7) | Jaking Force at Begin | `"BEGIN"` | Number | - | **Required** |
| (8) | Jaking Force at End | `"END"` | Number | - | **Required** |
| (9) | Grouting Stage | `"GROUTING"` | Integer | 0 | Optional |

### Python Example

```python
# 텐던 프리스트레스 적용 (POST)
tdpl_data = {
    "Assign": {
        "1": {   # 텐던 프로파일 1번 (TDNA 번호)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "PS",
                    "GROUP_NAME": "",
                    "TENDON_NAME": "T1_Profile_2D",  # TDNA에서 정의한 이름
                    "TYPE": "FORCE",     # 인장력으로 입력
                    "ORDER": "BOTH",     # 시점·종점 동시 인장
                    "BEGIN": 1360000,    # 시점 인장력 (kN/m²)
                    "END": 1360000,      # 종점 인장력
                    "GROUTING": 1,       # 그라우팅 시공단계
                }
            ]
        }
    }
}
midas_api("POST", "/db/TDPL", tdpl_data)

# 조회 (GET)
midas_api("GET", "/db/TDPL")

# 삭제 (DELETE)
midas_api("DELETE", "/db/TDPL", {"Assign": {"1": {}}})
```

---

## 10. /db/PRST — Prestress Beam Loads<a id="db-prst"></a>

> Applies prestress loads directly to beam elements (no tendon profile required). The key is the **Element number**.

**Input URI:** `{base url}/db/PRST`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1101": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "PS",
          "GROUP_NAME": "LoadGroup",
          "DIR": 1,
          "TENSION": 1360,
          "DISTANCE_I": 0.2,
          "DISTANCE_M": 0.3,
          "DISTANCE_J": 0.4
        }
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Prestress Beam Loads · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Direction · Local y: `0` · Local z: `1` | `"DIR"` | Integer | 0 | Optional |
| (5) | Tension | `"TENSION"` | Number | - | Required |
| (6) | Distance - I (Di) | `"DISTANCE_I"` | Number | 0 | Optional |
| (7) | Distance - M (Dm) | `"DISTANCE_M"` | Number | 0 | Optional |
| (8) | Distance - J (Dj) | `"DISTANCE_J"` | Number | 0 | Optional |

### Python Example

```python
# 보 프리스트레스 하중 적용 (POST)
prst_data = {
    "Assign": {
        "1101": {   # 요소 1101번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "PS",
                    "GROUP_NAME": "",
                    "DIR": 1,             # Local z 방향
                    "TENSION": 1360,      # 인장력
                    "DISTANCE_I": 0.2,    # i단 편심거리 (m)
                    "DISTANCE_M": 0.3,    # 중앙 편심거리 (m)
                    "DISTANCE_J": 0.4,    # j단 편심거리 (m)
                }
            ]
        },
        "1102": {
            "ITEMS": [
                {"ID": 1, "LCNAME": "PS", "GROUP_NAME": "", "DIR": 1,
                 "TENSION": 1360, "DISTANCE_I": 0.2, "DISTANCE_M": 0.3, "DISTANCE_J": 0.4}
            ]
        },
    }
}
midas_api("POST", "/db/PRST", prst_data)

# 조회 (GET)
midas_api("GET", "/db/PRST")

# 삭제 (DELETE)
midas_api("DELETE", "/db/PRST", {"Assign": {"1101": {}}})
```

---

## 11. /db/PTNS — Pretension Loads<a id="db-ptns"></a>

> Applies pretension (initial tension force) to truss/cable elements. The key is the **Element number**.

**Input URI:** `{base url}/db/PTNS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "3431": {
      "ITEMS": [
        {"ID": 1, "LCNAME": "PrS1", "GROUP_NAME": "LoadGroup", "TENSION": 130}
      ]
    },
    "3432": {
      "ITEMS": [
        {"ID": 1, "LCNAME": "PrS1", "GROUP_NAME": "LoadGroup", "TENSION": 130}
      ]
    },
    "3433": {
      "ITEMS": [
        {"ID": 1, "LCNAME": "PrS2", "GROUP_NAME": "LoadGroup", "TENSION": 130}
      ]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Pretension Loads · Insert the data as an object | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | Serial Number | `"ID"` | Integer | 0 | Optional |
| (2) | Load Case Name | `"LCNAME"` | String | - | Required |
| (3) | Load Group Name | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | Pretension Load | `"TENSION"` | Number | - | Required |

### Python Example

```python
# 프리텐션 하중 적용 (POST)
# 하중 케이스 PrS1은 EXLD에서 External Type으로 별도 지정 필요
ptns_data = {
    "Assign": {
        "3431": {
            "ITEMS": [{"ID": 1, "LCNAME": "PrS1", "GROUP_NAME": "", "TENSION": 130}]
        },
        "3432": {
            "ITEMS": [{"ID": 1, "LCNAME": "PrS1", "GROUP_NAME": "", "TENSION": 130}]
        },
        "3433": {
            "ITEMS": [{"ID": 1, "LCNAME": "PrS2", "GROUP_NAME": "", "TENSION": 130}]
        },
    }
}
midas_api("POST", "/db/PTNS", ptns_data)

# 조회 (GET)
midas_api("GET", "/db/PTNS")

# 삭제 (DELETE)
midas_api("DELETE", "/db/PTNS", {"Assign": {"3431": {}}})
```

---

## 12. /db/EXLD — External Type Load Case for Pretension<a id="db-exld"></a>

> Specifies the load case used for pretension loads as an External Type. The load case name referenced by PTNS must be registered at this endpoint.

**Input URI:** `{base url}/db/EXLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### Request body structure

```json
{
  "Assign": {
    "1": {
      "LCNAME_ITEM": ["PrS1", "PrS2"]
    }
  }
}
```

### Parameter

| No. | Description | Key | Value Type | Default | Required |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Load Case Name · Only load cases with pre-tension load | `"LCNAME_ITEM"` | Array \[String\] | - | **Required** |

### Python Example

```python
# 프리텐션용 External Type 하중 케이스 등록 (POST)
# STLD에서 TYPE="PS" 등으로 정의된 케이스 중 프리텐션 케이스를 여기 등록
exld_data = {
    "Assign": {
        "1": {
            "LCNAME_ITEM": ["PrS1", "PrS2"]  # PTNS에서 사용한 하중 케이스명
        }
    }
}
midas_api("POST", "/db/EXLD", exld_data)

# 조회 (GET)
midas_api("GET", "/db/EXLD")

# 수정 (PUT) — 하중 케이스 추가
midas_api("PUT", "/db/EXLD", {
    "Assign": {"1": {"LCNAME_ITEM": ["PrS1", "PrS2", "PrS3"]}}
})

# 삭제 (DELETE)
midas_api("DELETE", "/db/EXLD", {"Assign": {"1": {}}})
```

---

## Workflow example — Modeling a prestressed concrete beam<a id="workflow-example"></a>

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
MAPI_KEY = "YOUR_MAPI_KEY_HERE"

def midas_api(method, endpoint, body=None):
    url = BASE_URL + endpoint
    headers = {"Content-Type": "application/json", "MAPI-Key": MAPI_KEY}
    r = getattr(requests, method.lower())(url, headers=headers, json=body)
    print(f"[{r.status_code}] {method.upper()} {endpoint}")
    return r.json() if r.text else {}

# 1단계: 정적 하중 케이스 생성 (STLD 참조)
midas_api("POST", "/db/STLD", {
    "Assign": {
        "1": {"NAME": "PS",    "TYPE": "PS",  "DESC": "Prestress"},
        "2": {"NAME": "Temp+", "TYPE": "T",   "DESC": "Temperature +"},
        "3": {"NAME": "PrS1",  "TYPE": "PS",  "DESC": "Pretension LC1"},
    }
})

# 2단계: 온도 하중 적용
midas_api("POST", "/db/ETMP", {
    "Assign": {
        "1": {"ITEMS": [{"ID": 1, "LCNAME": "Temp+", "GROUP_NAME": "", "TEMP": 25}]}
    }
})

# 3단계: 텐던 물성 정의
midas_api("POST", "/db/TDNT", {
    "Assign": {
        "1": {
            "NAME": "TD1_KSCE",
            "TYPE": "INTERNAL",
            "MATL": 1,
            "AREA": 0.00504,
            "D_AREA": 0.1,
            "RM": 6,         # KSCE LSD15
            "RV": 2,         # Low relaxation
            "US": 1860000,
            "YS": 1570000,
            "LT": "POST",
            "ASB": 0.006,
            "ASE": 0.006,
            "bBONDED": True,
            "FF": 0.3,
            "WF": 0.0066,
        }
    }
})

# 4단계: 텐던 프로파일 정의
midas_api("POST", "/db/TDNA", {
    "Assign": {
        "1": {
            "NAME": "TD1_Profile",
            "TDN_PROP": 1,
            "ELEM": [101, 102, 103, 104, 105],
            "BELENG": 0, "ELENG": 0,
            "CURVE": "SPLINE", "INPUT": "2D",
            "TDN_GRUP": 1, "LENG_OPT": "AUTO2",
            "bTP": False, "SHAPE": "ELEMENT",
            "INS_PT": "END-I", "INS_ELEM": 101,
            "AXIS_IJ": "I-J", "XAR_ANGLE": 0,
            "bPJ": True, "OFF_YZ": [0, 0],
            "PROFY": [
                {"PT": [0,  0],    "bFIX": True,  "R": 0},
                {"PT": [12, -0.5], "bFIX": False, "R": 0},
                {"PT": [24, 0],    "bFIX": True,  "R": 0},
            ],
            "PROFZ": [
                {"PT": [0,  -0.5], "bFIX": True,  "R": 0, "bBOTZ": False},
                {"PT": [12, -0.05],"bFIX": False, "R": 0, "bBOTZ": False},
                {"PT": [24, -0.5], "bFIX": True,  "R": 0, "bBOTZ": False},
            ],
        }
    }
})

# 5단계: 텐던 프리스트레스 하중 적용
midas_api("POST", "/db/TDPL", {
    "Assign": {
        "1": {
            "ITEMS": [{
                "ID": 1,
                "LCNAME": "PS",
                "GROUP_NAME": "",
                "TENDON_NAME": "TD1_Profile",
                "TYPE": "FORCE",
                "ORDER": "BOTH",
                "BEGIN": 1360000,
                "END": 1360000,
                "GROUTING": 1,
            }]
        }
    }
})

# 6단계: 프리텐션 External Type 등록 (필요 시)
midas_api("POST", "/db/EXLD", {
    "Assign": {"1": {"LCNAME_ITEM": ["PrS1"]}}
})

print("PSC 보 프리스트레스 하중 정의 완료")
```
