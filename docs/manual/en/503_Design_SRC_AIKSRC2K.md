# 503. Design Code – SRC AIK-SRC2K (SRC Composite Member Design)

> **Unofficial reference translation** of [503_Design_SRC_AIKSRC2K.md](../503_Design_SRC_AIKSRC2K.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

This part covers **27 endpoints** of the **SRC (steel reinforced concrete composite member) design code AIK-SRC2K**. All endpoints use the common URI prefix **`{base url}/DESIGN/SRC/AIK-SRC2K/<CODE>`**.

- **`"Assign"` style:** Design code, member parameter, material and section setting endpoints use an `"Assign"` object in the request body (key = ID string or member number).
- **`"Argument"` style:** Check execution (`*-ANAL`), result table (`*-TABLE`, `TABLE`), report (`*-REPORT`) and optimal design (`OCHECK`) endpoints are `POST`-only and specify targets and options with an `"Argument"` object.
- **Method patterns:** Differ per endpoint (e.g. `DSRC`=PUT·DELETE, `DCO`=PUT·GET·DELETE, settings singletons=GET·PUT·DELETE, member parameters=POST·GET·PUT·DELETE, actions=POST only). Check the Active Methods of each section.
- **Shared `TABLE` URI:** SRC beam/column design forces use the same URI `DESIGN/SRC/AIK-SRC2K/TABLE` and are distinguished by `TABLE_TYPE` (`SRCBEAMDESIGNFORCES`/`SRCCOLUMNDESIGNFORCES`).

> **Note:** For steel design see **[501_Design_Steel_KDS41302022.md](.././501_Design_Steel_KDS41302022.md)**, and for RC design see **[502_Design_RC_KDS41202022.md](.././502_Design_RC_KDS41202022.md)**. SRC design load combinations are covered in Chapter 112 (Load Combinations).

---

## Endpoint list (27)<a id="endpoints"></a>

| No. | Endpoint | Function | Active Methods |
|-----|----------|------|----------------|
| 1 | [`DSRC`](#design-src-aik-src2k-dsrc) | SRC design code | `PUT` · `DELETE` |
| 2 | [`DCO`](#design-src-aik-src2k-dco) | Design code option | `PUT` · `GET` · `DELETE` |
| 3 | [`DCTL`](#design-src-aik-src2k-dctl) | Definition of frame | `GET` · `PUT` · `DELETE` |
| 4 | [`LLRF`](#design-src-aik-src2k-llrf) | Live load reduction factor | `GET` · `PUT` · `DELETE` |
| 5 | [`LCTB`](#design-src-aik-src2k-lctb) | Load contribution for nonlinear load case | `GET` · `DELETE` |
| 6 | [`LENG`](#design-src-aik-src2k-leng) | Unbraced length (L, Lb) | `POST` · `GET` · `PUT` · `DELETE` |
| 7 | [`KFAC`](#design-src-aik-src2k-kfac) | Effective length factor (K) | `POST` · `GET` · `PUT` · `DELETE` |
| 8 | [`LTSR`](#design-src-aik-src2k-ltsr) | Limiting slenderness ratio | `POST` · `GET` · `PUT` · `DELETE` |
| 9 | [`CMFT`](#design-src-aik-src2k-cmft) | Equivalent moment correction factor (Cm) | `POST` · `GET` · `PUT` · `DELETE` |
| 10 | [`FMAG`](#design-src-aik-src2k-fmag) | Moment magnifier (B1/δb, B2/δs) | `POST` · `GET` · `PUT` · `DELETE` |
| 11 | [`MLLR`](#design-src-aik-src2k-mllr) | Modify live load reduction factor | `POST` · `GET` · `PUT` · `DELETE` |
| 12 | [`SUEQ`](#design-src-aik-src2k-sueq) | Scale up factor for earthquake | `POST` · `GET` · `PUT` · `DELETE` |
| 13 | [`MBTP`](#design-src-aik-src2k-mbtp) | Modify member type | `POST` · `GET` · `PUT` · `DELETE` |
| 14 | [`EQCT`](#design-src-aik-src2k-eqct) | Seismic load combination type | `POST` · `GET` · `PUT` · `DELETE` |
| 15 | [`BC-ANAL`](#design-src-aik-src2k-bc-anal) | SRC beam checking perform | `POST` |
| 16 | [`BC-TABLE`](#design-src-aik-src2k-bc-table) | SRC beam checking table | `POST` |
| 17 | [`BC-REPORT`](#design-src-aik-src2k-bc-report) | SRC beam checking report | `POST` |
| 18 | [`CC-ANAL`](#design-src-aik-src2k-cc-anal) | SRC column checking perform | `POST` |
| 19 | [`CC-TABLE`](#design-src-aik-src2k-cc-table) | SRC column checking table | `POST` |
| 20 | [`CC-REPORT`](#design-src-aik-src2k-cc-report) | SRC column checking report | `POST` |
| 21 | [`OCHECK`](#design-src-aik-src2k-ocheck) | SRC optimal design | `POST` |
| 22 | [`TABLE` (beam)](#design-src-aik-src2k-table-src-beam-design-forces) | SRC beam design forces | `POST` |
| 23 | [`TABLE` (column)](#design-src-aik-src2k-table-src-column-design-forces) | SRC column design forces | `POST` |
| 24 | [`MATD`](#design-src-aik-src2k-matd) | Modify SRC material | `GET` · `PUT` · `DELETE` |
| 25 | [`MCRD`](#design-src-aik-src2k-mcrd) | Modify SRC column section data | `POST` · `GET` · `PUT` · `DELETE` |
| 26 | [`MEMB`](#design-src-aik-src2k-memb) | Member assignment | `GET` · `PUT` · `DELETE` |
| 27 | [`MRBD`](#design-src-aik-src2k-mrbd) | Modify SRC beam section data | `POST` · `GET` · `PUT` · `DELETE` |

---

## 1. `DESIGN/SRC/AIK-SRC2K/DSRC` — SRC Design Code<a id="design-src-aik-src2k-dsrc"></a>

> **Function:** Sets the SRC design code (AIK-SRC2K).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/DSRC
```

### Active Methods

`PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "Design Code",
              "enum": [
                "AIK-SRC2K"
              ]
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `DGNCODE` | string | Design code — possible value: `AIK-SRC2K` |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AIK-SRC2K"
    }
  }
}
```

**Response Body**

```json
{
  "DSRC": {
    "1": {
      "DGNCODE": "AIK-SRC2K"
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "1": {
            "DGNCODE": "AIK-SRC2K"
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DSRC", json=payload, headers=HEADERS)
res.raise_for_status()

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DSRC", headers=HEADERS)
```

---

## 2. `DESIGN/SRC/AIK-SRC2K/DCO` — Design Code Option<a id="design-src-aik-src2k-dco"></a>

> **Function:** Sets SRC design code options (global design options such as seismic application).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/DCO
```

### Active Methods

`PUT` · `GET` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "minProperties": 1,
      "maxProeprties": 1,
      "additionalProperties": false,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "DGNCODE",
            "SEISMIC"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "Design code.",
              "default": "AIK-SRC2K",
              "oneOf": [
                {
                  "const": "AIK-SRC2K",
                  "title": "AIK-SRC2K"
                }
              ]
            },
            "SEISMIC": {
              "type": "boolean",
              "description": "Whether seismic design is applied.",
              "default": true
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `DGNCODE` | string | Design code. — `AIK-SRC2K`=AIK-SRC2K | AIK-SRC2K | **Required** |
| `SEISMIC` | boolean | Whether seismic design applies. | true | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AIK-SRC2K",
      "SEISMIC": true
    }
  }
}
```

**Response Body**

```json
{
  "SRCDCO": {
    "1": {
      "DGNCODE": "AIK-SRC2K",
      "SEISMIC": true
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "1": {
            "DGNCODE": "AIK-SRC2K",
            "SEISMIC": true
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DCO", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DCO", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DCO", headers=HEADERS)
```

---

## 3. `DESIGN/SRC/AIK-SRC2K/DCTL` — Definition of Frame<a id="design-src-aik-src2k-dctl"></a>

> **Function:** Defines the design frame (sway/non-sway, automatic K calculation, etc.).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/DCTL
```

### Active Methods

`GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "description": "Definition of Frame (shared structure: T_DCTL_D). Supported methods: GET, PUT.",
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "FRAMEX": {
              "type": "string",
              "description": "X-Direction of Frame",
              "default": "Braced Non-sway",
              "oneOf": [
                {
                  "title": "Unbraced | Sway",
                  "const": "Unbraced Sway"
                },
                {
                  "title": "Braced | Non-sway",
                  "const": "Braced Non-sway"
                }
              ]
            },
            "FRAMEY": {
              "type": "string",
              "description": "Y-Direction of Frame",
              "default": "Braced Non-sway",
              "oneOf": [
                {
                  "title": "Unbraced | Sway",
                  "const": "Unbraced Sway"
                },
                {
                  "title": "Braced | Non-sway",
                  "const": "Braced Non-sway"
                }
              ]
            },
            "bAUTOKF": {
              "type": "boolean",
              "description": "Auto Calculate Effective Length Factor",
              "default": false
            },
            "DT": {
              "type": "string",
              "description": "Design Type",
              "default": "3D",
              "oneOf": [
                {
                  "title": "3-D",
                  "const": "3D"
                },
                {
                  "title": "X-Z Plane",
                  "const": "XZ"
                },
                {
                  "title": "Y-Z Plane",
                  "const": "YZ"
                },
                {
                  "title": "X-Y Plane",
                  "const": "XY"
                }
              ]
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `FRAMEX` | string | X-direction frame — `Unbraced Sway`=Unbraced \| Sway; `Braced Non-sway`=Braced \| Non-sway | Braced Non-sway | Optional |
| `FRAMEY` | string | Y-direction frame — `Unbraced Sway`=Unbraced \| Sway; `Braced Non-sway`=Braced \| Non-sway | Braced Non-sway | Optional |
| `bAUTOKF` | boolean | Automatic calculation of effective length factor | false | Optional |
| `DT` | string | Design type — `3D`=3-D; `XZ`=X-Z plane; `YZ`=Y-Z plane; `XY`=X-Y plane | 3D | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": true,
      "DT": "XZ"
    }
  }
}
```

**Response Body**

```json
{
  "DCTL": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": true,
      "DT": "XZ"
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "1": {
            "FRAMEX": "Braced Non-sway",
            "FRAMEY": "Braced Non-sway",
            "bAUTOKF": true,
            "DT": "XZ"
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DCTL", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DCTL", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/DCTL", headers=HEADERS)
```

---

## 4. `DESIGN/SRC/AIK-SRC2K/LLRF` — Live Load Reduction Factor<a id="design-src-aik-src2k-llrf"></a>

> **Function:** Sets the live load reduction factor (based on number of supported stories/influence area).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/LLRF
```

### Active Methods

`GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "REDUCTION_DATA"
          ],
          "additionalProperties": false,
          "properties": {
            "CALC_RULE": {
              "type": "integer",
              "default": 0,
              "oneOf": [
                {
                  "title": "by General Design Code",
                  "const": 0
                },
                {
                  "title": "by Chinese Standard",
                  "const": 1
                }
              ]
            },
            "APPLIED_COMP": {
              "type": "array",
              "description": "Applied Components Selection",
              "items": {
                "type": "string",
                "enum": [
                  "ALL",
                  "AXIAL",
                  "MOMENTS",
                  "SHEAR"
                ]
              },
              "default": [
                "AXIAL"
              ]
            },
            "LIVE_LOAD_CASES": {
              "type": "array",
              "description": "Live Load Case Names (user defined list)",
              "items": {
                "type": "string"
              }
            },
            "REDUCTION_DATA": {
              "type": "array",
              "description": "Live Load Reduction Factor Table Data",
              "items": {
                "type": "object",
                "required": [
                  "STORY"
                ],
                "properties": {
                  "STORY": {
                    "type": "string",
                    "description": "Story Name"
                  },
                  "XMIN": {
                    "type": "number",
                    "default": 0,
                    "description": "X Min coordinate"
                  },
                  "XMAX": {
                    "type": "number",
                    "default": 0,
                    "description": "X Max coordinate"
                  },
                  "YMIN": {
                    "type": "number",
                    "default": 0,
                    "description": "Y Min coordinate"
                  },
                  "YMAX": {
                    "type": "number",
                    "default": 0,
                    "description": "Y Max coordinate"
                  },
                  "RANGE_MAX": {
                    "type": "number",
                    "description": "Range Max value (only for General Design Code)",
                    "enum": [
                      1,
                      0.95,
                      0.9,
                      0.85,
                      0.8,
                      "...(전체 11개)"
                    ],
                    "default": 1
                  },
                  "RANGE_MIN": {
                    "type": "number",
                    "description": "Range Min value (only for General Design Code)",
                    "enum": [
                      1,
                      0.95,
                      0.9,
                      0.85,
                      0.8,
                      "...(전체 11개)"
                    ],
                    "default": 0.5
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `CALC_RULE` | integer | — `0`=general design code; `1`=Chinese standard | 0 | Optional |
| `APPLIED_COMP` | Array [string] | Select applied components | ["AXIAL"] | Optional |
| `LIVE_LOAD_CASES` | Array [string] | Live load case names (user-defined list) |  | Optional |
| `REDUCTION_DATA` | Array [object] | Live load reduction factor table data |  | **Required** |
| └ `STORY` | string | Story name |  | **Required** |
| └ `XMIN` | number | X min coordinate | 0 | Optional |
| └ `XMAX` | number | X max coordinate | 0 | Optional |
| └ `YMIN` | number | Y min coordinate | 0 | Optional |
| └ `YMAX` | number | Y max coordinate | 0 | Optional |
| └ `RANGE_MAX` | number | Range maximum (General Design Code only) — 11 possible values: `1` ~ `0.5` | 1 | Optional |
| └ `RANGE_MIN` | number | Range minimum (General Design Code only) — 11 possible values: `1` ~ `0.5` | 0.5 | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "1": {
      "CALC_RULE": 0,
      "APPLIED_COMP": [
        "AXIAL",
        "SHEAR",
        "MOMENTS",
        "ALL"
      ],
      "LIVE_LOAD_CASES": [
        "LL2"
      ],
      "REDUCTION_DATA": [
        {
          "STORY": "B2",
          "XMIN": -7.5,
          "XMAX": 1.15,
          "YMIN": -7.45,
          "YMAX": -7.45,
          "RANGE_MAX": 0.9,
          "RANGE_MIN": 0.6
        },
        {
          "STORY": "B2",
          "XMIN": -7.5,
          "XMAX": 1.15,
          "YMIN": -7.45,
          "YMAX": -7.45
        }
      ]
    }
  }
}
```

**Response Body**

```json
{
  "LLRF": {
    "1": {
      "CALC_RULE": 0,
      "APPLIED_COMP": [
        "AXIAL",
        "SHEAR",
        "MOMENTS",
        "ALL"
      ],
      "LIVE_LOAD_CASES": [
        "LL2"
      ],
      "REDUCTION_DATA": [
        {
          "STORY": "B2",
          "XMIN": -7.5,
          "XMAX": 1.15,
          "YMIN": -7.45,
          "YMAX": -7.45,
          "RANGE_MAX": 0.9,
          "RANGE_MIN": 0.6
        },
        {
          "STORY": "B2",
          "XMIN": -7.5,
          "XMAX": 1.15,
          "YMIN": -7.45,
          "YMAX": -7.45
        }
      ]
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "1": {
            "CALC_RULE": 0,
            "APPLIED_COMP": [
                "AXIAL",
                "SHEAR",
                "MOMENTS",
                "ALL"
            ],
            "LIVE_LOAD_CASES": [
                "LL2"
            ],
            "REDUCTION_DATA": [
                {
                    "STORY": "B2",
                    "XMIN": -7.5,
                    "XMAX": 1.15,
                    "YMIN": -7.45,
                    "YMAX": -7.45,
                    "RANGE_MAX": 0.9,
                    "RANGE_MIN": 0.6
                },
                {
                    "STORY": "B2",
                    "XMIN": -7.5,
                    "XMAX": 1.15,
                    "YMIN": -7.45,
                    "YMAX": -7.45
                }
            ]
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LLRF", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LLRF", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LLRF", headers=HEADERS)
```

---

## 5. `DESIGN/SRC/AIK-SRC2K/LCTB` — Load Contribution for Nonlinear Load Case<a id="design-src-aik-src2k-lctb"></a>

> **Function:** Sets the Load Contribution for nonlinear load cases.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/LCTB
```

### Active Methods

`GET` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "NAME",
            "BASE_ITEM"
          ],
          "additionalProperties": false,
          "properties": {
            "NAME": {
              "type": "string",
              "description": "Load Contribution Name"
            },
            "DESC": {
              "type": "string",
              "description": "Description",
              "default": ""
            },
            "BASE_ITEM": {
              "type": "array",
              "description": "Load Contribution Items",
              "items": {
                "type": "object",
                "required": [
                  "FACTOR",
                  "LOAD_CASE_NAME"
                ],
                "additionalProperties": false,
                "properties": {
                  "FACTOR": {
                    "type": "number",
                    "description": "Factor"
                  },
                  "LOAD_CASE_NAME": {
                    "type": "string",
                    "description": "Load Case Name"
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `NAME` | string | Load contribution name |  | **Required** |
| `DESC` | string | Description |  | Optional |
| `BASE_ITEM` | Array [object] | Load contribution items |  | **Required** |
| └ `FACTOR` | number | Factor |  | **Required** |
| └ `LOAD_CASE_NAME` | string | Load case name |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Response Body**

```json
{
  "LCTB": {
    "1": {
      "NAME": "NgLCB6",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.2,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.6,
          "LOAD_CASE_NAME": "LL"
        },
        {
          "FACTOR": 0.5,
          "LOAD_CASE_NAME": "SL"
        }
      ]
    },
    "2": {
      "NAME": "NgLCB7",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.2,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.6,
          "LOAD_CASE_NAME": "SL"
        },
        {
          "FACTOR": 1,
          "LOAD_CASE_NAME": "LL"
        }
      ]
    },
    "3": {
      "NAME": "NgLCB8",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.2,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.6,
          "LOAD_CASE_NAME": "SL"
        },
        {
          "FACTOR": 0.65,
          "LOAD_CASE_NAME": "WX"
        },
        {
          "FACTOR": 0.65,
          "LOAD_CASE_NAME": "WX(A)"
        }
      ]
    },
    "4": {
      "NAME": "NgLCB9",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.2,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.6,
          "LOAD_CASE_NAME": "SL"
        },
        {
          "FACTOR": 0.65,
          "LOAD_CASE_NAME": "WX"
        },
        {
          "FACTOR": -0.65,
          "LOAD_CASE_NAME": "WX(A)"
        }
      ]
    },
    "5": {
      "NAME": "NgLCB10",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.2,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.6,
          "LOAD_CASE_NAME": "SL"
        },
        {
          "FACTOR": 0.65,
          "LOAD_CASE_NAME": "WY"
        },
        {
          "FACTOR": 0.65,
          "LOAD_CASE_NAME": "WY(A)"
        }
      ]
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (GET)
payload = {}
res = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LCTB", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LCTB", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LCTB", headers=HEADERS)
```

---

## 6. `DESIGN/SRC/AIK-SRC2K/LENG` — Unbraced Length (L, Lb)<a id="design-src-aik-src2k-leng"></a>

> **Function:** Sets the unbraced lengths (Ly, Lz, Lb) per member.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/LENG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "LY": {
              "type": "number",
              "description": "Unbraced Length Ly",
              "default": 0
            },
            "LZ": {
              "type": "number",
              "description": "Unbraced Length Lz",
              "default": 0
            },
            "LB": {
              "type": "number",
              "description": "Laterally Unbraced Length",
              "default": 0
            },
            "bNOTUSE": {
              "type": "boolean",
              "description": "Do not consider of laterally unbraced length",
              "default": false
            },
            "LT": {
              "type": "number",
              "description": "Torsional Unbraced Length",
              "default": 0
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `LY` | number | Unbraced length Ly | 0 | Optional |
| `LZ` | number | Unbraced length Lz | 0 | Optional |
| `LB` | number | Laterally unbraced length | 0 | Optional |
| `bNOTUSE` | boolean | Do not consider laterally unbraced length | false | Optional |
| `LT` | number | Torsional unbraced length | 0 | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "LZ": 2,
      "LY": 1
    },
    "874": {
      "LY": 1,
      "LZ": 1
    }
  }
}
```

**Response Body**

```json
{
  "LENG": {
    "868": {
      "LY": 1,
      "LZ": 2
    },
    "874": {
      "LY": 1,
      "LZ": 1
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "LZ": 2,
            "LY": 1
        },
        "874": {
            "LY": 1,
            "LZ": 1
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LENG", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LENG", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LENG", headers=HEADERS)
```

---

## 7. `DESIGN/SRC/AIK-SRC2K/KFAC` — Effective Length Factor (K)<a id="design-src-aik-src2k-kfac"></a>

> **Function:** Sets the effective length factors (Ky, Kz) per member.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/KFAC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "Ky": {
              "type": "number",
              "description": "Ky",
              "default": 1
            },
            "Kz": {
              "type": "number",
              "description": "Kz",
              "default": 1
            },
            "Kt": {
              "type": "number",
              "description": "Kt",
              "default": 1
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `Ky` | number | Ky | 1 | Optional |
| `Kz` | number | Kz | 1 | Optional |
| `Kt` | number | Kt | 1 | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "Ky": 1
    },
    "874": {
      "Ky": 2,
      "Kz": 2
    },
    "885": {
      "Kz": 3,
      "Kt": 3
    }
  }
}
```

**Response Body**

```json
{
  "KFAC": {
    "868": {
      "Ky": 1
    },
    "874": {
      "Ky": 2,
      "Kz": 2
    },
    "885": {
      "Kz": 3,
      "Kt": 3
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "Ky": 1
        },
        "874": {
            "Ky": 2,
            "Kz": 2
        },
        "885": {
            "Kz": 3,
            "Kt": 3
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/KFAC", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/KFAC", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/KFAC", headers=HEADERS)
```

---

## 8. `DESIGN/SRC/AIK-SRC2K/LTSR` — Limiting Slenderness Ratio<a id="design-src-aik-src2k-ltsr"></a>

> **Function:** Sets the compression/tension slenderness ratio limits per member.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/LTSR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "COMP",
            "TENS"
          ],
          "additionalProperties": false,
          "properties": {
            "bNOTCHECK": {
              "type": "boolean",
              "description": "Do not check for Slenderness Ratio",
              "default": false
            },
            "COMP": {
              "type": "number",
              "description": "Limiting Slenderness Ratio for Compression"
            },
            "TENS": {
              "type": "number",
              "description": "Limiting Slenderness Ratio for Tension"
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `bNOTCHECK` | boolean | Do not check slenderness ratio | false | Optional |
| `COMP` | number | Slenderness ratio limit for compression members |  | **Required** |
| `TENS` | number | Slenderness ratio limit for tension members |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "COMP": 300,
      "TENS": 200
    },
    "874": {
      "COMP": 300,
      "TENS": 200
    },
    "885": {
      "COMP": 300,
      "TENS": 200
    }
  }
}
```

**Response Body**

```json
{
  "LTSR": {
    "868": {
      "COMP": 300,
      "TENS": 200
    },
    "874": {
      "COMP": 300,
      "TENS": 200
    },
    "885": {
      "COMP": 300,
      "TENS": 200
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "COMP": 300,
            "TENS": 200
        },
        "874": {
            "COMP": 300,
            "TENS": 200
        },
        "885": {
            "COMP": 300,
            "TENS": 200
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LTSR", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LTSR", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/LTSR", headers=HEADERS)
```

---

## 9. `DESIGN/SRC/AIK-SRC2K/CMFT` — Equivalent Moment Correction Factor(Cm)<a id="design-src-aik-src2k-cmft"></a>

> **Function:** Sets the equivalent moment correction factor (Cm) per member.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/CMFT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "OPT_AUTO": {
              "type": "boolean",
              "description": "Auto Calculate",
              "default": false
            },
            "CMY": {
              "type": "number",
              "description": "CMy",
              "default": 0
            },
            "CMZ": {
              "type": "number",
              "description": "CMz",
              "default": 0
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `OPT_AUTO` | boolean | Automatic calculation | false | Optional |
| `CMY` | number | CMy | 0 | Optional |
| `CMZ` | number | CMz | 0 | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "OPT_AUTO": true
    },
    "874": {
      "OPT_AUTO": true
    },
    "885": {
      "CMY": 0.7,
      "CMZ": 0.6
    }
  }
}
```

**Response Body**

```json
{
  "CMFT": {
    "868": {
      "OPT_AUTO": true
    },
    "874": {
      "OPT_AUTO": true
    },
    "885": {
      "CMY": 0.7,
      "CMZ": 0.6
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "OPT_AUTO": true
        },
        "874": {
            "OPT_AUTO": true
        },
        "885": {
            "CMY": 0.7,
            "CMZ": 0.6
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/CMFT", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/CMFT", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/CMFT", headers=HEADERS)
```

---

## 10. `DESIGN/SRC/AIK-SRC2K/FMAG` — Moment Magnifier(B1/Delta_b, B2/Delta_s)<a id="design-src-aik-src2k-fmag"></a>

> **Function:** Sets the moment magnifiers (B1/δb, B2/δs) per member.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/FMAG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "B1Y_DELTA_BY": {
              "type": "number",
              "description": "B1y - Delta by (First Order Moment Y)",
              "default": 1
            },
            "B1Z_DELTA_BZ": {
              "type": "number",
              "description": "B1z - Delta bz (First Order Moment Z)",
              "default": 1
            },
            "B2Y_DELTA_SY": {
              "type": "number",
              "description": "B2y - Delta sy (Second Order Moment Y)",
              "default": 1
            },
            "B2Z_DELTA_SZ": {
              "type": "number",
              "description": "B2z - Delta sz (Second Order Moment Z)",
              "default": 1
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `B1Y_DELTA_BY` | number | B1y - Δby (1st-order moment Y) | 1 | Optional |
| `B1Z_DELTA_BZ` | number | B1z - Δbz (1st-order moment Z) | 1 | Optional |
| `B2Y_DELTA_SY` | number | B2y - Δsy (2nd-order moment Y) | 1 | Optional |
| `B2Z_DELTA_SZ` | number | B2z - Δsz (2nd-order moment Z) | 1 | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "B1Y_DELTA_BY": 1.1,
      "B1Z_DELTA_BZ": 1.2
    },
    "874": {
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1.4
    },
    "885": {
      "B1Z_DELTA_BZ": 1.2,
      "B2Y_DELTA_SY": 1.3
    }
  }
}
```

**Response Body**

```json
{
  "FMAG": {
    "868": {
      "B1Y_DELTA_BY": 1.1,
      "B1Z_DELTA_BZ": 1.2
    },
    "874": {
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1.4
    },
    "885": {
      "B1Z_DELTA_BZ": 1.2,
      "B2Y_DELTA_SY": 1.3
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "B1Y_DELTA_BY": 1.1,
            "B1Z_DELTA_BZ": 1.2
        },
        "874": {
            "B2Y_DELTA_SY": 1.3,
            "B2Z_DELTA_SZ": 1.4
        },
        "885": {
            "B1Z_DELTA_BZ": 1.2,
            "B2Y_DELTA_SY": 1.3
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/FMAG", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/FMAG", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/FMAG", headers=HEADERS)
```

---

## 11. `DESIGN/SRC/AIK-SRC2K/MLLR` — Modify Live Load Reduction Factor<a id="design-src-aik-src2k-mllr"></a>

> **Function:** Modifies the live load reduction factor per member.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/MLLR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "FACTOR": {
              "type": "number",
              "description": "Reduction Factor",
              "default": 1,
              "minimum": 0.3,
              "maximum": 1
            },
            "COMPONENTS": {
              "type": "object",
              "description": "Applied Components",
              "additionalProperties": false,
              "properties": {
                "AXIAL": {
                  "type": "boolean",
                  "description": "Axial Force",
                  "default": false
                },
                "MOMENT": {
                  "type": "boolean",
                  "description": "Moments",
                  "default": false
                },
                "SHEAR": {
                  "type": "boolean",
                  "description": "Shear Forces",
                  "default": false
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `FACTOR` | number | Reduction factor | 1 | Optional |
| `COMPONENTS` | object | Applied components |  | Optional |
| └ `AXIAL` | boolean | Axial force | false | Optional |
| └ `MOMENT` | boolean | Moment | false | Optional |
| └ `SHEAR` | boolean | Shear force | false | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "COMPONENTS": {
        "AXIAL": false,
        "MOMENT": true,
        "SHEAR": false
      }
    },
    "874": {
      "FACTOR": 0.9,
      "COMPONENTS": {
        "AXIAL": true,
        "SHEAR": false
      }
    }
  }
}
```

**Response Body**

```json
{
  "MLLR": {
    "868": {
      "COMPONENTS": {
        "AXIAL": false,
        "MOMENT": true,
        "SHEAR": false
      }
    },
    "874": {
      "FACTOR": 0.9,
      "COMPONENTS": {
        "AXIAL": true,
        "SHEAR": false
      }
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "COMPONENTS": {
                "AXIAL": false,
                "MOMENT": true,
                "SHEAR": false
            }
        },
        "874": {
            "FACTOR": 0.9,
            "COMPONENTS": {
                "AXIAL": true,
                "SHEAR": false
            }
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MLLR", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MLLR", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MLLR", headers=HEADERS)
```

---

## 12. `DESIGN/SRC/AIK-SRC2K/SUEQ` — Scale up Factor for Earthquake<a id="design-src-aik-src2k-sueq"></a>

> **Function:** Sets the scale-up factors for seismic loads.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/SUEQ
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "LC_AXIAL": {
              "type": "number",
              "description": "Load Case - Axial Scale Factor",
              "default": 1
            },
            "LC_MOMENT": {
              "type": "number",
              "description": "Load Case - Moment Scale Factor",
              "default": 1
            },
            "LC_SHEAR": {
              "type": "number",
              "description": "Load Case - Shear Scale Factor",
              "default": 1
            },
            "LCOM_AXIAL": {
              "type": "number",
              "description": "Load Combination - Axial Scale Factor",
              "default": 1
            },
            "LCOM_MOMENT": {
              "type": "number",
              "description": "Load Combination - Moment Scale Factor",
              "default": 1
            },
            "LCOM_SHEAR": {
              "type": "number",
              "description": "Load Combination - Shear Scale Factor",
              "default": 1
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `LC_AXIAL` | number | Load case - axial force scale-up factor | 1 | Optional |
| `LC_MOMENT` | number | Load case - moment scale-up factor | 1 | Optional |
| `LC_SHEAR` | number | Load case - shear scale-up factor | 1 | Optional |
| `LCOM_AXIAL` | number | Load combination - axial force scale-up factor | 1 | Optional |
| `LCOM_MOMENT` | number | Load combination - moment scale-up factor | 1 | Optional |
| `LCOM_SHEAR` | number | Load combination - shear scale-up factor | 1 | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "LC_AXIAL": 1.2,
      "LC_MOMENT": 1.2,
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    },
    "874": {
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    }
  }
}
```

**Response Body**

```json
{
  "SUEQ": {
    "868": {
      "LC_AXIAL": 1.2,
      "LC_MOMENT": 1.2,
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    },
    "874": {
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "LC_AXIAL": 1.2,
            "LC_MOMENT": 1.2,
            "LC_SHEAR": 1.2,
            "LCOM_AXIAL": 1.2,
            "LCOM_MOMENT": 1.2,
            "LCOM_SHEAR": 1.2
        },
        "874": {
            "LC_SHEAR": 1.2,
            "LCOM_AXIAL": 1.2,
            "LCOM_MOMENT": 1.2,
            "LCOM_SHEAR": 1.2
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/SUEQ", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/SUEQ", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/SUEQ", headers=HEADERS)
```

---

## 13. `DESIGN/SRC/AIK-SRC2K/MBTP` — Modify Member Type<a id="design-src-aik-src2k-mbtp"></a>

> **Function:** Modifies the design type of members (beam/column, etc.).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/MBTP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "TYPE": {
              "type": "string",
              "description": "Member Type",
              "oneOf": [
                {
                  "title": "Column",
                  "const": "COLUMN"
                },
                {
                  "title": "Beam",
                  "const": "BEAM"
                },
                {
                  "title": "Brace",
                  "const": "BRACE"
                }
              ]
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `TYPE` | string | Member type — `COLUMN`=Column; `BEAM`=Beam; `BRACE`=Brace |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "TYPE": "BRACE"
    },
    "874": {
      "TYPE": "COLUMN"
    }
  }
}
```

**Response Body**

```json
{
  "MBTP": {
    "868": {
      "TYPE": "BRACE"
    },
    "874": {
      "TYPE": "COLUMN"
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "TYPE": "BRACE"
        },
        "874": {
            "TYPE": "COLUMN"
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MBTP", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MBTP", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MBTP", headers=HEADERS)
```

---

## 14. `DESIGN/SRC/AIK-SRC2K/EQCT` — Seismic Load Combination Type<a id="design-src-aik-src2k-eqct"></a>

> **Function:** Sets the seismic load combination type.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/EQCT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "TYPE": {
              "type": "string",
              "description": "Assign Member Type",
              "oneOf": [
                {
                  "title": "Special Seismic Loads",
                  "const": "Special Seismic Loads"
                },
                {
                  "title": "Vertical Seismic Forces",
                  "const": "Vertical Seismic Forces"
                }
              ]
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `TYPE` | string | Member type assignment — `Special Seismic Loads`=Special Seismic Loads; `Vertical Seismic Forces`=Vertical Seismic Forces |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "868": {
      "TYPE": "Special Seismic Loads"
    },
    "874": {
      "TYPE": "Vertical Seismic Forces"
    }
  }
}
```

**Response Body**

```json
{
  "EQCT": {
    "868": {
      "TYPE": "Special Seismic Loads"
    },
    "874": {
      "TYPE": "Vertical Seismic Forces"
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "868": {
            "TYPE": "Special Seismic Loads"
        },
        "874": {
            "TYPE": "Vertical Seismic Forces"
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/EQCT", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/EQCT", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/EQCT", headers=HEADERS)
```

---

## 15. `DESIGN/SRC/AIK-SRC2K/BC-ANAL` — SRC Beam Checking Perform<a id="design-src-aik-src2k-bc-anal"></a>

> **Function:** Performs the SRC beam check (design calculation). POST-only action.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/BC-ANAL
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "description": "Execute design calculation",
      "additionalProperties": false,
      "oneOf": [
        {
          "required": [
            "ELEMS"
          ]
        },
        {
          "required": [
            "SECTIONS"
          ]
        }
      ],
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ELEMS: by element numbers, SECTIONS: by section numbers, ALL: all elements.",
          "oneOf": [
            {
              "title": "All Elements",
              "const": "ALL"
            },
            {
              "title": "By Element No.",
              "const": "ELEMS"
            },
            {
              "title": "By Section No.",
              "const": "SECTIONS"
            }
          ],
          "default": "ALL"
        },
        "ELEMS": {
          "type": "object",
          "description": "Element No. Input.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to160')"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify Structure Group Name"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section No. Input.",
          "items": {
            "type": "integer"
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `PERFORM_TYPE` | string | Select the design calculation target type. ELEMS: by element number, SECTIONS: by section number, ALL: all elements. — `ALL`=All elements; `ELEMS`=By element number; `SECTIONS`=By section number | ALL | Optional |
| `ELEMS` | object | Enter element numbers. |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual IDs |  | Optional |
| └ `TO` | string | Specify an ID range (e.g. '1to160') |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `SECTIONS` | Array [integer] | Enter section numbers. |  | Optional |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL",
    "ELEMS": {
      "KEYS": [
        922
      ]
    }
  }
}
```

**Response Body**

```json
{
  "message": "success"
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "PERFORM_TYPE": "ALL",
        "ELEMS": {
            "KEYS": [
                922
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/BC-ANAL", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 16. `DESIGN/SRC/AIK-SRC2K/BC-TABLE` — SRC Beam Checking Table<a id="design-src-aik-src2k-bc-table"></a>

> **Function:** Retrieves the SRC beam check result table (HEAD/DATA).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/BC-TABLE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "TABLE_TYPE"
      ],
      "additionalProperties": false,
      "oneOf": [
        {
          "required": [
            "ELEMS"
          ]
        },
        {
          "required": [
            "SECTIONS"
          ]
        }
      ],
      "properties": {
        "TABLE_TYPE": {
          "type": "string",
          "description": "Result Table Type",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element number input.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify each element ID",
              "items": {
                "type": "integer"
              },
              "minItems": 1
            },
            "TO": {
              "type": "string",
              "description": "Specify element ID range (e.g., \"1to160\")"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify structure group name"
            }
          },
          "oneOf": [
            {
              "required": [
                "KEYS"
              ],
              "not": {
                "anyOf": [
                  {
                    "required": [
                      "TO"
                    ]
                  },
                  {
                    "required": [
                      "STRUCTURE_GROUP_NAME"
                    ]
                  }
                ]
              }
            },
            {
              "required": [
                "TO"
              ],
              "not": {
                "anyOf": [
                  {
                    "required": [
                      "KEYS"
                    ]
                  },
                  {
                    "required": [
                      "STRUCTURE_GROUP_NAME"
                    ]
                  }
                ]
              }
            },
            {
              "required": [
                "STRUCTURE_GROUP_NAME"
              ],
              "not": {
                "anyOf": [
                  {
                    "required": [
                      "KEYS"
                    ]
                  },
                  {
                    "required": [
                      "TO"
                    ]
                  }
                ]
              }
            }
          ]
        },
        "SECTIONS": {
          "type": "array",
          "description": "List of section numbers to include in the table.",
          "items": {
            "type": "integer"
          }
        },
        "PRI_SORT": {
          "type": "integer",
          "description": "Sorting criteria for member-based output (by Section No. or Member No.)",
          "default": 1,
          "oneOf": [
            {
              "title": "SECT",
              "const": 0
            },
            {
              "title": "MEMB",
              "const": 1
            }
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Filter results by checking status",
          "default": 0,
          "oneOf": [
            {
              "title": "All",
              "const": 0
            },
            {
              "title": "OK",
              "const": 1
            },
            {
              "title": "NG",
              "const": 2
            }
          ]
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response Table Title",
          "default": "SRC Checking Result"
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result Table Save Path"
        },
        "UNIT": {
          "type": "object",
          "description": "Response Unit Setting",
          "additionalProperties": false,
          "properties": {
            "FORCE": {
              "type": "string",
              "description": "Force unit"
            },
            "DIST": {
              "type": "string",
              "description": "Length/Distance unit"
            },
            "HEAT": {
              "type": "string",
              "description": "Heat unit"
            },
            "TEMP": {
              "type": "string",
              "description": "Temperature unit"
            }
          }
        },
        "STYLES": {
          "type": "object",
          "description": "Response Number Format",
          "additionalProperties": false,
          "properties": {
            "FORMAT": {
              "type": "string",
              "description": "Number format",
              "enum": [
                "Default",
                "Fixed",
                "Scientific",
                "General"
              ]
            },
            "PLACE": {
              "type": "integer",
              "description": "Digit place",
              "minimum": 0,
              "maximum": 15
            }
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Components of SRC Checking Result Table",
          "items": {
            "type": "string",
            "enum": [
              "MEMB",
              "SECT",
              "Span",
              "Section",
              "Bc",
              "...(전체 27개)"
            ]
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `TABLE_TYPE` | string | Result table type — possible values: `MEMB`, `PROP` |  | **Required** |
| `ELEMS` | object | Enter element numbers. |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual element IDs |  | Optional |
| └ `TO` | string | Specify an element ID range (e.g. "1to160") |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `SECTIONS` | Array [integer] | List of section numbers to include in the table. |  | Optional |
| `PRI_SORT` | integer | Sort basis for member-based output (section number or member number) — `0`=SECT; `1`=MEMB | 1 | Optional |
| `RESULT` | integer | Filter results by check status — `0`=All; `1`=OK; `2`=NG | 0 | Optional |
| `TABLE_NAME` | string | Result table title | SRC Checking Result | Optional |
| `EXPORT_PATH` | string | Result table save path |  | Optional |
| `UNIT` | object | Result unit settings | System | Optional |
| └ `FORCE` | string | Force unit |  | Optional |
| └ `DIST` | string | Length/distance unit |  | Optional |
| └ `HEAT` | string | Heat unit |  | Optional |
| └ `TEMP` | string | Temperature unit |  | Optional |
| `STYLES` | object | Result number format | System | Optional |
| └ `FORMAT` | string | Number format — possible values: `Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | Decimal places |  | Optional |
| `COMPONENTS` | Array [string] | SRC check result table components |  | Optional |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Span",
      "Section",
      "Bc",
      "Hc",
      "Material",
      "Fy",
      "fc",
      "Fyr",
      "Fys",
      "POS",
      "CHK",
      "AsTop",
      "AsBot",
      "N_M",
      "LCB_N",
      "N_Mrs",
      "Rat_N",
      "P_M",
      "LCB_P",
      "P_Mrs",
      "Rat_P",
      "V",
      "LCB_V",
      "Vrs",
      "Rat_V"
    ],
    "ELEMS": {
      "KEYS": [
        922
      ]
    }
  }
}
```

**Response Body**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "MM",
    "HEAD": [
      "MEMB",
      "SECT",
      "Span",
      "Section",
      "Bc",
      "Hc",
      "Material",
      "Fy",
      "fc",
      "Fyr",
      "Fys",
      "POS",
      "CHK",
      "AsTop",
      "AsBot",
      "N_M",
      "LCB_N",
      "N_Mrs",
      "Rat_N",
      "P_M",
      "LCB_P",
      "P_Mrs",
      "Rat_P",
      "V",
      "LCB_V",
      "Vrs",
      "Rat_V"
    ],
    "DATA": [
      [
        "922",
        "3",
        "4460.0",
        "H src200x100x5.5/8, H 200x100x5.5/8",
        "400.00",
        "400.00",
        "SS410",
        "0.4100",
        "0.03000",
        "0.40000",
        "0.40000",
        "I",
        "OK",
        "253.40",
        "774.20",
        "62068.5",
        "7",
        "68471.1",
        "0.91",
        "7082.47",
        "7",
        "105831",
        "0.07",
        "68.6914",
        "7",
        "251.879",
        "0.27"
      ],
      [
        "922",
        "3",
        "4460.0",
        "H src200x100x5.5/8, H 200x100x5.5/8",
        "400.00",
        "400.00",
        "SS410",
        "0.4100",
        "0.03000",
        "0.40000",
        "0.40000",
        "M",
        "OK",
        "397.20",
        "28.100",
        "0.00000",
        "7",
        "78786.7",
        "0.00",
        "43273.9",
        "7",
        "52309.1",
        "0.83",
        "51.2916",
        "7",
        "251.879",
        "0.20"
      ],
      [
        "922",
        "3",
        "4460.0",
        "H src200x100x5.5/8, H 200x100x5.5/8",
        "400.00",
        "400.00",
        "SS410",
        "0.4100",
        "0.03000",
        "0.40000",
        "0.40000",
        "J",
        "OK",
        "573.00",
        "573.00",
        "35970.5",
        "7",
        "91397.9",
        "0.39",
        "25750.1",
        "7",
        "91397.9",
        "0.28",
        "67.3729",
        "7",
        "251.879",
        "0.27"
      ]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "TABLE_TYPE": "MEMB",
        "PRI_SORT": 1,
        "RESULT": 0,
        "COMPONENTS": [
            "MEMB",
            "SECT",
            "Span",
            "Section",
            "Bc",
            "Hc",
            "Material",
            "Fy",
            "fc",
            "Fyr",
            "Fys",
            "POS",
            "CHK",
            "AsTop",
            "AsBot",
            "N_M",
            "LCB_N",
            "N_Mrs",
            "Rat_N",
            "P_M",
            "LCB_P",
            "P_Mrs",
            "Rat_P",
            "V",
            "LCB_V",
            "Vrs",
            "Rat_V"
        ],
        "ELEMS": {
            "KEYS": [
                922
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/BC-TABLE", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 17. `DESIGN/SRC/AIK-SRC2K/BC-REPORT` — SRC Beam Checking Report<a id="design-src-aik-src2k-bc-report"></a>

> **Function:** Creates/retrieves the SRC beam check report.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/BC-REPORT
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "REPORT_TYPE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "additionalProperties": false,
      "oneOf": [
        {
          "required": [
            "ELEMS"
          ]
        },
        {
          "required": [
            "SECTIONS"
          ]
        }
      ],
      "properties": {
        "REPORT_TYPE": {
          "type": "string",
          "description": "Report Table Type",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "CURRENT_MODE_MEMB": {
          "type": "string",
          "description": "Report output mode for element-based report",
          "oneOf": [
            {
              "title": "Graphic (JPG image)",
              "const": "Graphic"
            },
            {
              "title": "Detail (DOC document)",
              "const": "Detail"
            },
            {
              "title": "Summary (TXT text)",
              "const": "Summary"
            }
          ]
        },
        "CURRENT_MODE_PROP": {
          "type": "string",
          "description": "Report output mode for property-based report",
          "oneOf": [
            {
              "title": "Graphic (JPG image)",
              "const": "Graphic"
            },
            {
              "title": "Summary (TXT text)",
              "const": "Summary"
            }
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element No. Input.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to160')"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify Structure Group Name"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "List of section numbers to include in the report.",
          "items": {
            "type": "integer"
          }
        },
        "DETAIL_POSITIONS": {
          "type": "object",
          "description": "Print positions for Detail report",
          "properties": {
            "END_I": {
              "type": "boolean",
              "description": "Include End I position",
              "default": true
            },
            "MID": {
              "type": "boolean",
              "description": "Include Mid position",
              "default": false
            },
            "END_J": {
              "type": "boolean",
              "description": "Include End J position",
              "default": false
            }
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "Output file base name. For multiple elements, files are prefixed with index and element number (e.g. 001_E859_filename.jpg, 002_E1_filename.jpg)"
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `REPORT_TYPE` | string | Report table type — possible values: `MEMB`, `PROP` |  | **Required** |
| `CURRENT_MODE_MEMB` | string | Output mode for element-based reports — `Graphic`=Graphic (JPG image); `Detail`=Detail (DOC document); `Summary`=Summary (TXT text) |  | **Required** |
| `CURRENT_MODE_PROP` | string | Output mode for property-based reports — `Graphic`=Graphic (JPG image); `Summary`=Summary (TXT text) |  | **Required** |
| `ELEMS` | object | Enter element numbers. |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual IDs |  | Optional |
| └ `TO` | string | Specify an ID range (e.g. '1to160') |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `SECTIONS` | Array [integer] | List of section numbers to include in the report. |  | Optional |
| `DETAIL_POSITIONS` | object | Detail report output positions |  | Optional |
| └ `END_I` | boolean | Include I-end position | true | Optional |
| └ `MID` | boolean | Include middle position | false | Optional |
| └ `END_J` | boolean | Include J-end position | false | Optional |
| `EXPORT_PATH` | string | Directory path to save report files |  | **Required** |
| `OUTPUT_NAME` | string | Base name of output files. With several elements, a sequence number and element number are prefixed to the file name (e.g. 001_E859_filename.jpg, 002_E1_filename.jpg). |  | **Required** |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\",
    "OUTPUT_NAME": "GRAPHIC.jpg",
    "CURRENT_MODE_MEMB": "Graphic"
  }
}
```

**Response Body**

```json
{
  "SUCCESS": true,
  "FILE_PATH": "C:\\MIDAS\\Result\\GRAPHIC.jpg",
  "MESSAGE": ""
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "REPORT_TYPE": "MEMB",
        "EXPORT_PATH": "C:\\MIDAS\\Result\\",
        "OUTPUT_NAME": "GRAPHIC.jpg",
        "CURRENT_MODE_MEMB": "Graphic"
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/BC-REPORT", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 18. `DESIGN/SRC/AIK-SRC2K/CC-ANAL` — SRC Column Checking Perform<a id="design-src-aik-src2k-cc-anal"></a>

> **Function:** Performs the SRC column check (design calculation). POST-only action.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/CC-ANAL
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "description": "Execute design calculation",
      "additionalProperties": false,
      "oneOf": [
        {
          "required": [
            "ELEMS"
          ]
        },
        {
          "required": [
            "SECTIONS"
          ]
        }
      ],
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ELEMS: by element numbers, SECTIONS: by section numbers, ALL: all elements.",
          "oneOf": [
            {
              "title": "All Elements",
              "const": "ALL"
            },
            {
              "title": "By Element No.",
              "const": "ELEMS"
            },
            {
              "title": "By Section No.",
              "const": "SECTIONS"
            }
          ],
          "default": "ALL"
        },
        "ELEMS": {
          "type": "object",
          "description": "Element No. Input.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to160')"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify Structure Group Name"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section No. Input.",
          "items": {
            "type": "integer"
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `PERFORM_TYPE` | string | Select the design calculation target type. ELEMS: by element number, SECTIONS: by section number, ALL: all elements. — `ALL`=All elements; `ELEMS`=By element number; `SECTIONS`=By section number | ALL | Optional |
| `ELEMS` | object | Enter element numbers. |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual IDs |  | Optional |
| └ `TO` | string | Specify an ID range (e.g. '1to160') |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `SECTIONS` | Array [integer] | Enter section numbers. |  | Optional |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL",
    "ELEMS": {
      "KEYS": [
        1062
      ]
    }
  }
}
```

**Response Body**

```json
{
  "message": "success"
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "PERFORM_TYPE": "ALL",
        "ELEMS": {
            "KEYS": [
                1062
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/CC-ANAL", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 19. `DESIGN/SRC/AIK-SRC2K/CC-TABLE` — SRC Column Checking Table<a id="design-src-aik-src2k-cc-table"></a>

> **Function:** Retrieves the SRC column check result table (HEAD/DATA).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/CC-TABLE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "TABLE_TYPE"
      ],
      "additionalProperties": false,
      "oneOf": [
        {
          "required": [
            "ELEMS"
          ]
        },
        {
          "required": [
            "SECTIONS"
          ]
        }
      ],
      "properties": {
        "TABLE_TYPE": {
          "type": "string",
          "description": "Result Table Type",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element number input.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify each element ID",
              "items": {
                "type": "integer"
              },
              "minItems": 1
            },
            "TO": {
              "type": "string",
              "description": "Specify element ID range (e.g., \"1to160\")"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify structure group name"
            }
          },
          "anyOf": [
            {
              "required": [
                "KEYS"
              ]
            },
            {
              "required": [
                "TO"
              ]
            },
            {
              "required": [
                "STRUCTURE_GROUP_NAME"
              ]
            }
          ]
        },
        "SECTIONS": {
          "type": "array",
          "description": "List of section property numbers to include in the table.",
          "items": {
            "type": "integer"
          },
          "minItems": 1
        },
        "PRI_SORT": {
          "type": "integer",
          "description": "Sorting criteria for member-based output (by Section No. or Member No.)",
          "default": 1,
          "oneOf": [
            {
              "title": "SECT",
              "const": 0
            },
            {
              "title": "MEMB",
              "const": 1
            }
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Filter results by checking status",
          "default": 0,
          "oneOf": [
            {
              "title": "All",
              "const": 0
            },
            {
              "title": "OK",
              "const": 1
            },
            {
              "title": "NG",
              "const": 2
            }
          ]
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response Table Title",
          "default": "SRC Column Checking Result"
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result Table Save Path"
        },
        "UNIT": {
          "type": "object",
          "description": "Response Unit Setting",
          "additionalProperties": false,
          "properties": {
            "FORCE": {
              "type": "string",
              "description": "Force unit"
            },
            "DIST": {
              "type": "string",
              "description": "Length/Distance unit"
            },
            "HEAT": {
              "type": "string",
              "description": "Heat unit"
            },
            "TEMP": {
              "type": "string",
              "description": "Temperature unit"
            }
          }
        },
        "STYLES": {
          "type": "object",
          "description": "Response Number Format",
          "additionalProperties": false,
          "properties": {
            "FORMAT": {
              "type": "string",
              "description": "Number format",
              "enum": [
                "Default",
                "Fixed",
                "Scientific",
                "General"
              ]
            },
            "PLACE": {
              "type": "integer",
              "description": "Digit place",
              "minimum": 0,
              "maximum": 15
            }
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Components of SRC Column Checking Result Table (SSRC79 style). SEL is not included.",
          "items": {
            "type": "string",
            "enum": [
              "CHK",
              "MEMB",
              "SECT",
              "COM",
              "SHR",
              "...(전체 31개)"
            ]
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `TABLE_TYPE` | string | Result table type — possible values: `MEMB`, `PROP` |  | **Required** |
| `ELEMS` | object | Enter element numbers. |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual element IDs |  | Optional |
| └ `TO` | string | Specify an element ID range (e.g. "1to160") |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `SECTIONS` | Array [integer] | List of section property numbers to include in the table. |  | Optional |
| `PRI_SORT` | integer | Sort basis for member-based output (section number or member number) — `0`=SECT; `1`=MEMB | 1 | Optional |
| `RESULT` | integer | Filter results by check status — `0`=All; `1`=OK; `2`=NG | 0 | Optional |
| `TABLE_NAME` | string | Result table title | SRC Column Checking Result | Optional |
| `EXPORT_PATH` | string | Result table save path |  | Optional |
| `UNIT` | object | Result unit settings | System | Optional |
| └ `FORCE` | string | Force unit |  | Optional |
| └ `DIST` | string | Length/distance unit |  | Optional |
| └ `HEAT` | string | Heat unit |  | Optional |
| └ `TEMP` | string | Temperature unit |  | Optional |
| `STYLES` | object | Result number format | System | Optional |
| └ `FORMAT` | string | Number format — possible values: `Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | Decimal places |  | Optional |
| `COMPONENTS` | Array [string] | SRC column check result table components (SSRC79 method). SEL is not included. |  | Optional |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "COMPONENTS": [
      "CHK",
      "MEMB",
      "SECT",
      "COM",
      "SHR",
      "Type",
      "Rebar",
      "Section",
      "Material",
      "Fys",
      "Fyr",
      "fc",
      "Bc",
      "Hc",
      "LCB",
      "Len",
      "Ly",
      "Lz",
      "Ky",
      "Kz",
      "Cmy",
      "Cmz",
      "Pa",
      "My",
      "Mz",
      "fa",
      "fby",
      "fbz",
      "Fa",
      "FBy",
      "FBz"
    ],
    "ELEMS": {
      "KEYS": [
        1062
      ]
    }
  }
}
```

**Response Body**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "MM",
    "HEAD": [
      "CHK",
      "MEMB",
      "SECT",
      "COM",
      "SHR",
      "Type",
      "Rebar",
      "Section",
      "Material",
      "Fys",
      "Fyr",
      "fc",
      "Bc",
      "Hc",
      "LCB",
      "Len",
      "Ly",
      "Lz",
      "Ky",
      "Kz",
      "Cmy",
      "Cmz",
      "Pa",
      "My",
      "Mz",
      "fa",
      "fby",
      "fbz",
      "Fa",
      "FBy",
      "FBz"
    ],
    "DATA": [
      [
        "OK",
        "1062",
        "4",
        "0.394",
        "0.039",
        "RHB",
        "4-2-D4",
        "C src200x100x5.5/8, H 200x100x5.5/8",
        "SS410",
        "0.41000",
        "0.40000",
        "0.03000",
        "400.00",
        "400.00",
        "7",
        "4512.08",
        "4512.08",
        "4512.08",
        "1.000",
        "1.000",
        "0.850",
        "0.850",
        "-651.51",
        "26932.7",
        "2822.88",
        "0.2399",
        "0.0700",
        "0.0124",
        "0.7894",
        "0.2733",
        "0.2733"
      ]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "TABLE_TYPE": "MEMB",
        "PRI_SORT": 1,
        "RESULT": 0,
        "COMPONENTS": [
            "CHK",
            "MEMB",
            "SECT",
            "COM",
            "SHR",
            "Type",
            "Rebar",
            "Section",
            "Material",
            "Fys",
            "Fyr",
            "fc",
            "Bc",
            "Hc",
            "LCB",
            "Len",
            "Ly",
            "Lz",
            "Ky",
            "Kz",
            "Cmy",
            "Cmz",
            "Pa",
            "My",
            "Mz",
            "fa",
            "fby",
            "fbz",
            "Fa",
            "FBy",
            "FBz"
        ],
        "ELEMS": {
            "KEYS": [
                1062
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/CC-TABLE", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 20. `DESIGN/SRC/AIK-SRC2K/CC-REPORT` — SRC Column Checking Report<a id="design-src-aik-src2k-cc-report"></a>

> **Function:** Creates/retrieves the SRC column check report.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/CC-REPORT
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "REPORT_TYPE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "additionalProperties": false,
      "oneOf": [
        {
          "required": [
            "ELEMS"
          ]
        },
        {
          "required": [
            "SECTIONS"
          ]
        }
      ],
      "properties": {
        "REPORT_TYPE": {
          "type": "string",
          "description": "Report Table Type",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "CURRENT_MODE_MEMB": {
          "type": "string",
          "description": "Report output mode for element-based report",
          "oneOf": [
            {
              "title": "Graphic (JPG image)",
              "const": "Graphic"
            },
            {
              "title": "Detail (DOC document)",
              "const": "Detail"
            },
            {
              "title": "Summary (TXT text)",
              "const": "Summary"
            }
          ]
        },
        "CURRENT_MODE_PROP": {
          "type": "string",
          "description": "Report output mode for property-based report",
          "oneOf": [
            {
              "title": "Graphic (JPG image)",
              "const": "Graphic"
            },
            {
              "title": "Summary (TXT text)",
              "const": "Summary"
            }
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element No. Input.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to160')"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify Structure Group Name"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "List of section numbers to include in the report.",
          "items": {
            "type": "integer"
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "Output file base name. For multiple elements, files are prefixed with index and element number (e.g. 001_E100_filename.jpg, 002_E865_filename.jpg)"
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `REPORT_TYPE` | string | Report table type — possible values: `MEMB`, `PROP` |  | **Required** |
| `CURRENT_MODE_MEMB` | string | Output mode for element-based reports — `Graphic`=Graphic (JPG image); `Detail`=Detail (DOC document); `Summary`=Summary (TXT text) |  | **Required** |
| `CURRENT_MODE_PROP` | string | Output mode for property-based reports — `Graphic`=Graphic (JPG image); `Summary`=Summary (TXT text) |  | **Required** |
| `ELEMS` | object | Enter element numbers. |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual IDs |  | Optional |
| └ `TO` | string | Specify an ID range (e.g. '1to160') |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `SECTIONS` | Array [integer] | List of section numbers to include in the report. |  | Optional |
| `EXPORT_PATH` | string | Directory path to save report files |  | **Required** |
| `OUTPUT_NAME` | string | Base name of output files. With several elements, a sequence number and element number are prefixed to the file name (e.g. 001_E100_filename.jpg, 002_E865_filename.jpg). |  | **Required** |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\",
    "OUTPUT_NAME": "Detail.txt",
    "ELEMS": {
      "KEYS": [
        1062
      ]
    }
  }
}
```

**Response Body**

```json
{
  "SUCCESS": true,
  "FILE_PATH": "C:\\MIDAS\\Result\\Detail.txt",
  "MESSAGE": ""
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "REPORT_TYPE": "MEMB",
        "CURRENT_MODE_MEMB": "Detail",
        "EXPORT_PATH": "C:\\MIDAS\\Result\\",
        "OUTPUT_NAME": "Detail.txt",
        "ELEMS": {
            "KEYS": [
                1062
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/CC-REPORT", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 21. `DESIGN/SRC/AIK-SRC2K/OCHECK` — SRC Optimal Design<a id="design-src-aik-src2k-ocheck"></a>

> **Function:** Performs SRC Optimal Design.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/OCHECK
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "SECT_LIST",
        "OUTPUT"
      ],
      "properties": {
        "SECT_LIST": {
          "type": "array",
          "description": "Section List & Design Criteria (SRC). Each item corresponds to one Section No entry and its design criteria (POST input only).",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "SECT_NO",
              "SECT_DB"
            ],
            "properties": {
              "SECT_NO": {
                "type": "integer",
                "description": "Section Number (input)."
              },
              "SECT_DB": {
                "type": "string",
                "description": "Design Criteria - SectDB",
                "oneOf": [
                  {
                    "title": "BUILT (Welded sections)",
                    "const": "BUILT"
                  },
                  {
                    "title": "KS21 (Korean Standard rolled sections)",
                    "const": "KS21"
                  },
                  {
                    "title": "USER (User-defined sections)",
                    "const": "USER"
                  }
                ]
              },
              "ALLOW": {
                "type": "number",
                "description": "Design Criteria - Allow",
                "default": 1
              },
              "D1": {
                "type": "number",
                "description": "Design Criteria - D1",
                "default": 0
              },
              "D2": {
                "type": "number",
                "description": "Design Criteria - D2",
                "default": 0
              },
              "D3": {
                "type": "number",
                "description": "Design Criteria - D3",
                "default": 0
              },
              "D4": {
                "type": "number",
                "description": "Design Criteria - D4",
                "default": 0
              },
              "D5": {
                "type": "number",
                "description": "Design Criteria - D5",
                "default": 0
              },
              "D6": {
                "type": "number",
                "description": "Design Criteria - D6",
                "default": 0
              }
            }
          }
        },
        "ANALYSIS_OPT": {
          "type": "object",
          "description": "Analysis option - number of re-analysis iterations",
          "additionalProperties": false,
          "properties": {
            "ANAL_TIME": {
              "type": "integer",
              "description": "Number of re-analysis iterations (max 10). Set 0 for section selection only without re-analysis.",
              "default": 1,
              "minimum": 0,
              "maximum": 10
            }
          }
        },
        "PLATE_THICKNESS": {
          "type": "array",
          "description": "Plate thickness list for BUILT sections (max 50 entries)",
          "items": {
            "type": "number"
          }
        },
        "COLUMN_DESIGN": {
          "type": "object",
          "description": "Column design settings for optimal design of column members",
          "additionalProperties": false,
          "properties": {
            "APPLIED_FORCES": {
              "type": "integer",
              "description": "Applied forces and moments method for column design",
              "default": 0,
              "oneOf": [
                {
                  "title": "Axial Forces and Moments",
                  "const": 0
                },
                {
                  "title": "Axial Forces Only",
                  "const": 1
                }
              ]
            },
            "JOINT_METHOD": {
              "type": "integer",
              "description": "Joint method of built-up column splices",
              "default": 1,
              "oneOf": [
                {
                  "title": "Internal Const (Fixed inside, expand outward)",
                  "const": 0
                },
                {
                  "title": "External Const (Fixed outside, adjust inward)",
                  "const": 1
                }
              ]
            }
          }
        },
        "USER_DEFINED_SECT": {
          "type": "array",
          "description": "User-defined section database. Each row defines a section with No, Shape, and dimensions D1-D6.",
          "items": {
            "type": "object",
            "required": [
              "NO",
              "SHAPE"
            ],
            "additionalProperties": false,
            "properties": {
              "NO": {
                "type": "integer",
                "description": "Section No."
              },
              "SHAPE": {
                "type": "string",
                "description": "Section shape (L, C, H, T, B, P, SR, SB, 2L, 2C)"
              },
              "D1": {
                "type": "number",
                "default": 0
              },
              "D2": {
                "type": "number",
                "default": 0
              },
              "D3": {
                "type": "number",
                "default": 0
              },
              "D4": {
                "type": "number",
                "default": 0
              },
              "D5": {
                "type": "number",
                "default": 0
              },
              "D6": {
                "type": "number",
                "default": 0
              }
            }
          }
        },
        "OUTPUT": {
          "type": "object",
          "description": "Output options for optimal design results (can select multiple simultaneously)",
          "required": [
            "EXPORT_PATH"
          ],
          "additionalProperties": false,
          "properties": {
            "GRAPH_MAX_RATIO": {
              "type": "boolean",
              "description": "Output Max. Ratio graph",
              "default": true
            },
            "GRAPH_AVG_RATIO": {
              "type": "boolean",
              "description": "Output Average Ratio graph",
              "default": true
            },
            "GRAPH_WEIGHT": {
              "type": "boolean",
              "description": "Output Weight graph",
              "default": true
            },
            "GRAPH_WEIGHT_SUM": {
              "type": "boolean",
              "description": "Output Weight Sum graph",
              "default": true
            },
            "GRAPH_WEIGHT_RATIO": {
              "type": "boolean",
              "description": "Output Weight Ratio graph",
              "default": true
            },
            "TEXT_REPORT": {
              "type": "boolean",
              "description": "Output results as text report to screen and file",
              "default": true
            },
            "MODEL_UPDATE": {
              "type": "boolean",
              "description": "Apply selected optimal sections to the model",
              "default": true
            },
            "EXPORT_PATH": {
              "type": "string",
              "description": "File path to save report output"
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `SECT_LIST` | Array [object] | Section list and design criteria (SRC). Each item corresponds to one section number and its design criteria (POST input only). |  | **Required** |
| └ `SECT_NO` | integer | Section number (input). |  | **Required** |
| └ `SECT_DB` | string | Design criteria - section DB — `BUILT`=BUILT (built-up section); `KS21`=KS21 (Korean Industrial Standard rolled section); `USER`=USER (user-defined section) |  | **Required** |
| └ `ALLOW` | number | Design criteria - tolerance | 1 | Optional |
| └ `D1` | number | Design criteria - D1 | 0 | Optional |
| └ `D2` | number | Design criteria - D2 | 0 | Optional |
| └ `D3` | number | Design criteria - D3 | 0 | Optional |
| └ `D4` | number | Design criteria - D4 | 0 | Optional |
| └ `D5` | number | Design criteria - D5 | 0 | Optional |
| └ `D6` | number | Design criteria - D6 | 0 | Optional |
| `ANALYSIS_OPT` | object | Analysis option - number of reanalysis iterations |  | Optional |
| └ `ANAL_TIME` | integer | Number of reanalysis iterations (max 10). Set to 0 to only select sections without reanalysis. | 1 | Optional |
| `PLATE_THICKNESS` | Array [number] | Plate thickness list for BUILT sections (max 50) |  | Optional |
| `COLUMN_DESIGN` | object | Column design settings for optimal design of column members |  | Optional |
| └ `APPLIED_FORCES` | integer | Applied member force/moment method for column design — `0`=Axial force and moment; `1`=Axial force only | 0 | Optional |
| └ `JOINT_METHOD` | integer | Splice connection method for built-up columns — `0`=Internal Const (inside fixed, expands outward); `1`=External Const (outside fixed, adjusts inward) | 1 | Optional |
| `USER_DEFINED_SECT` | Array [object] | User-defined section database. Each row defines a section by No, shape and dimensions D1~D6. |  | **Required** |
| └ `NO` | integer | Section number |  | **Required** |
| └ `SHAPE` | string | Section shape (L, C, H, T, B, P, SR, SB, 2L, 2C) |  | **Required** |
| └ `D1` | number |  | 0 | Optional |
| └ `D2` | number |  | 0 | Optional |
| └ `D3` | number |  | 0 | Optional |
| └ `D4` | number |  | 0 | Optional |
| └ `D5` | number |  | 0 | Optional |
| └ `D6` | number |  | 0 | Optional |
| `OUTPUT` | object | Optimal design result output options (multiple can be selected) |  | **Required** |
| └ `GRAPH_MAX_RATIO` | boolean | Output max ratio graph | true | Optional |
| └ `GRAPH_AVG_RATIO` | boolean | Output average ratio graph | true | Optional |
| └ `GRAPH_WEIGHT` | boolean | Output weight graph | true | Optional |
| └ `GRAPH_WEIGHT_SUM` | boolean | Output total weight graph | true | Optional |
| └ `GRAPH_WEIGHT_RATIO` | boolean | Output weight ratio graph | true | Optional |
| └ `TEXT_REPORT` | boolean | Output results as a text report to screen and file | true | Optional |
| └ `MODEL_UPDATE` | boolean | Apply the selected optimal sections to the model | true | Optional |
| └ `EXPORT_PATH` | string | File path to save the report output |  | **Required** |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "SECT_LIST": [
      {
        "SECT_NO": 4,
        "SECT_DB": "KS21",
        "ALLOW": 1,
        "D1": 0,
        "D2": 0,
        "D3": 0,
        "D4": 0,
        "D5": 0,
        "D6": 0
      }
    ],
    "OUTPUT": {
      "GRAPH_MAX_RATIO": true,
      "GRAPH_AVG_RATIO": true,
      "GRAPH_WEIGHT": true,
      "GRAPH_WEIGHT_SUM": true,
      "GRAPH_WEIGHT_RATIO": true,
      "TEXT_REPORT": true,
      "MODEL_UPDATE": true,
      "EXPORT_PATH": "C:\\MIDAS\\Result\\"
    }
  }
}
```

**Response Body**

```json
{
  "ODSR_RUN_RESPONSE": {
    "FORCE": "KN",
    "DIST": "MM",
    "HEAD": [
      "No",
      "Name",
      "SteelSize",
      "Astl",
      "COM",
      "Axial",
      "Ben-y",
      "Ben-z",
      "Shear"
    ],
    "DATA": [
      [
        "4",
        "C src200x100x5.5/8",
        "LH 150x75x3.2/4.5",
        "1126.00",
        "0.511",
        "0.339",
        "0.330",
        "0.047",
        "0.086"
      ]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "SECT_LIST": [
            {
                "SECT_NO": 4,
                "SECT_DB": "KS21",
                "ALLOW": 1,
                "D1": 0,
                "D2": 0,
                "D3": 0,
                "D4": 0,
                "D5": 0,
                "D6": 0
            }
        ],
        "OUTPUT": {
            "GRAPH_MAX_RATIO": true,
            "GRAPH_AVG_RATIO": true,
            "GRAPH_WEIGHT": true,
            "GRAPH_WEIGHT_SUM": true,
            "GRAPH_WEIGHT_RATIO": true,
            "TEXT_REPORT": true,
            "MODEL_UPDATE": true,
            "EXPORT_PATH": "C:\\MIDAS\\Result\\"
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/OCHECK", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 22. `DESIGN/SRC/AIK-SRC2K/TABLE` — SRC Beam Design Forces<a id="design-src-aik-src2k-table-src-beam-design-forces"></a>

> **Function:** Retrieves the SRC beam Design Forces table. The URI is the shared `TABLE` and is distinguished by `TABLE_TYPE`=`SRCBEAMDESIGNFORCES`.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/TABLE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "TABLE_TYPE"
      ],
      "additionalProperties": false,
      "properties": {
        "TABLE_NAME": {
          "type": "string",
          "description": "Response Table Title",
          "default": ""
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "Result Table Type",
          "enum": [
            "SRCBEAMDESIGNFORCES"
          ]
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result Table Save Path"
        },
        "UNIT": {
          "type": "object",
          "description": "Response Unit Setting",
          "properties": {
            "FORCE": {
              "type": "string",
              "description": "Force unit"
            },
            "DIST": {
              "type": "string",
              "description": "Length/Distance unit"
            },
            "HEAT": {
              "type": "string",
              "description": "Heat unit"
            },
            "TEMP": {
              "type": "string",
              "description": "Temperature unit"
            }
          },
          "default": "System"
        },
        "STYLES": {
          "type": "object",
          "description": "Response Number Format",
          "properties": {
            "FORMAT": {
              "type": "string",
              "description": "Number format",
              "enum": [
                "Default",
                "Fixed",
                "Scientific",
                "General"
              ]
            },
            "PLACE": {
              "type": "integer",
              "description": "Digit place",
              "minimum": 0,
              "maximum": 15
            }
          },
          "default": "System"
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Components of Result Table",
          "items": {
            "type": "string",
            "enum": [
              "Memb",
              "Part",
              "LComName",
              "Type",
              "Fz",
              "Mx",
              "My(+)",
              "My(-)"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to160')"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify Structure Group Name"
            }
          }
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "PartI",
              "Part1/4",
              "Part2/4",
              "Part3/4",
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `TABLE_NAME` | string | Result table title |  | Optional |
| `TABLE_TYPE` | string | Result table type — possible value: `SRCBEAMDESIGNFORCES` |  | **Required** |
| `EXPORT_PATH` | string | Result table save path |  | Optional |
| `UNIT` | object | Result unit settings | System | Optional |
| └ `FORCE` | string | Force unit |  | Optional |
| └ `DIST` | string | Length/distance unit |  | Optional |
| └ `HEAT` | string | Heat unit |  | Optional |
| └ `TEMP` | string | Temperature unit |  | Optional |
| `STYLES` | object | Result number format | System | Optional |
| └ `FORMAT` | string | Number format — possible values: `Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | Decimal places |  | Optional |
| `COMPONENTS` | Array [string] | Result table components |  | Optional |
| `NODE_ELEMS` | object | Enter node/element numbers |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual IDs |  | Optional |
| └ `TO` | string | Specify an ID range (e.g. '1to160') |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `PARTS` | Array [string] | Element part number | ["All"] | Optional |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "SRCBEAMDESIGNFORCES",
    "COMPONENTS": [
      "Memb",
      "Part",
      "LComName",
      "Type",
      "Fz",
      "Mx",
      "My(+)",
      "My(-)"
    ],
    "PARTS": [
      "PartI",
      "PartJ"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        926
      ]
    }
  }
}
```

**Response Body**

```json
{
  "empty": {
    "FORCE": "KN",
    "DIST": "MM",
    "HEAD": [
      "Index",
      "Memb",
      "Part",
      "LComName",
      "Type",
      "Fz",
      "Mx",
      "My(+)",
      "My(-)"
    ],
    "DATA": [
      [
        "1",
        "926",
        "I",
        "gLCB5",
        "Max",
        "1.2976",
        "0.0000",
        "349.6767",
        "0.0000"
      ],
      [
        "2",
        "926",
        "I",
        "gLCB6",
        "Max",
        "1.3023",
        "0.0000",
        "364.0208",
        "0.0000"
      ],
      [
        "3",
        "926",
        "I",
        "gLCB7",
        "Max",
        "1.8279",
        "0.0000",
        "548.4875",
        "0.0000"
      ],
      [
        "4",
        "926",
        "J",
        "gLCB5",
        "Max",
        "1.5838",
        "0.0000",
        "341.5056",
        "0.0000"
      ],
      [
        "5",
        "926",
        "J",
        "gLCB6",
        "Max",
        "1.9019",
        "0.0000",
        "338.3354",
        "0.0000"
      ],
      [
        "6",
        "926",
        "J",
        "gLCB7",
        "Max",
        "2.3987",
        "0.0000",
        "535.9536",
        "0.0000"
      ]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "TABLE_TYPE": "SRCBEAMDESIGNFORCES",
        "COMPONENTS": [
            "Memb",
            "Part",
            "LComName",
            "Type",
            "Fz",
            "Mx",
            "My(+)",
            "My(-)"
        ],
        "PARTS": [
            "PartI",
            "PartJ"
        ],
        "NODE_ELEMS": {
            "KEYS": [
                926
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/TABLE", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 23. `DESIGN/SRC/AIK-SRC2K/TABLE` — SRC Column Design Forces<a id="design-src-aik-src2k-table-src-column-design-forces"></a>

> **Function:** Retrieves the SRC column Design Forces table. The URI is the shared `TABLE` and is distinguished by `TABLE_TYPE`=`SRCCOLUMNDESIGNFORCES`.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/TABLE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "TABLE_TYPE"
      ],
      "additionalProperties": false,
      "properties": {
        "TABLE_NAME": {
          "type": "string",
          "description": "Response Table Title",
          "default": ""
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "Result Table Type",
          "enum": [
            "SRCCOLUMNDESIGNFORCES"
          ]
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result Table Save Path"
        },
        "UNIT": {
          "type": "object",
          "description": "Response Unit Setting",
          "properties": {
            "FORCE": {
              "type": "string",
              "description": "Force unit"
            },
            "DIST": {
              "type": "string",
              "description": "Length/Distance unit"
            },
            "HEAT": {
              "type": "string",
              "description": "Heat unit"
            },
            "TEMP": {
              "type": "string",
              "description": "Temperature unit"
            }
          },
          "default": "System"
        },
        "STYLES": {
          "type": "object",
          "description": "Response Number Format",
          "properties": {
            "FORMAT": {
              "type": "string",
              "description": "Number format",
              "enum": [
                "Default",
                "Fixed",
                "Scientific",
                "General"
              ]
            },
            "PLACE": {
              "type": "integer",
              "description": "Digit place",
              "minimum": 0,
              "maximum": 15
            }
          },
          "default": "System"
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Components of Result Table",
          "items": {
            "type": "string",
            "enum": [
              "Memb",
              "Part",
              "LComName",
              "Type",
              "Fx",
              "...(전체 10개)"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to160')"
            },
            "STRUCTURE_GROUP_NAME": {
              "type": "string",
              "description": "Specify Structure Group Name"
            }
          }
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "PartI",
              "Part1/4",
              "Part2/4",
              "Part3/4",
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `TABLE_NAME` | string | Result table title |  | Optional |
| `TABLE_TYPE` | string | Result table type — possible value: `SRCCOLUMNDESIGNFORCES` |  | **Required** |
| `EXPORT_PATH` | string | Result table save path |  | Optional |
| `UNIT` | object | Result unit settings | System | Optional |
| └ `FORCE` | string | Force unit |  | Optional |
| └ `DIST` | string | Length/distance unit |  | Optional |
| └ `HEAT` | string | Heat unit |  | Optional |
| └ `TEMP` | string | Temperature unit |  | Optional |
| `STYLES` | object | Result number format | System | Optional |
| └ `FORMAT` | string | Number format — possible values: `Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | Decimal places |  | Optional |
| `COMPONENTS` | Array [string] | Result table components |  | Optional |
| `NODE_ELEMS` | object | Enter node/element numbers |  | Optional |
| └ `KEYS` | Array [integer] | Specify individual IDs |  | Optional |
| └ `TO` | string | Specify an ID range (e.g. '1to160') |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | Specify a structure group name |  | Optional |
| `PARTS` | Array [string] | Element part number | ["All"] | Optional |

> The fields above are located under the `"Argument"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "SRCCOLUMNDESIGNFORCES",
    "COMPONENTS": [],
    "PARTS": [
      "PartI",
      "PartJ"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        1062
      ]
    }
  }
}
```

**Response Body**

```json
{
  "empty": {
    "FORCE": "KN",
    "DIST": "MM",
    "HEAD": [
      "Index",
      "Memb",
      "Part",
      "LComName",
      "Type",
      "Fx",
      "Fy",
      "Fz",
      "Mx",
      "My",
      "Mz"
    ],
    "DATA": [
      [
        "1",
        "1062",
        "I",
        "gLCB5",
        "Max",
        "-471.0683",
        "-0.3080",
        "-3.9955",
        "0.0000",
        "-0.0044",
        "-570.8548"
      ],
      [
        "2",
        "1062",
        "I",
        "gLCB6",
        "Max",
        "-527.5717",
        "-0.2221",
        "-5.1406",
        "0.0000",
        "-0.0058",
        "-547.2386"
      ],
      [
        "3",
        "1062",
        "I",
        "gLCB7",
        "Max",
        "-672.6419",
        "-1.0422",
        "-6.7439",
        "0.0000",
        "-0.0077",
        "-1879.5452"
      ],
      [
        "4",
        "1062",
        "J",
        "gLCB5",
        "Max",
        "-446.4142",
        "-0.3080",
        "-2.1875",
        "0.0000",
        "13949.2064",
        "818.9043"
      ],
      [
        "5",
        "1062",
        "J",
        "gLCB6",
        "Max",
        "-506.4395",
        "-0.2221",
        "-3.5909",
        "0.0000",
        "19698.7242",
        "454.9329"
      ],
      [
        "6",
        "1062",
        "J",
        "gLCB7",
        "Max",
        "-651.5098",
        "-1.0422",
        "-5.1942",
        "0.0000",
        "26932.6614",
        "2822.8793"
      ]
    ]
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 설계 수행/결과 조회 (POST 액션)
payload = {
    "Argument": {
        "TABLE_TYPE": "SRCCOLUMNDESIGNFORCES",
        "COMPONENTS": [],
        "PARTS": [
            "PartI",
            "PartJ"
        ],
        "NODE_ELEMS": {
            "KEYS": [
                1062
            ]
        }
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/TABLE", json=payload, headers=HEADERS)
res.raise_for_status()
print(res.json())
```

---

## 24. `DESIGN/SRC/AIK-SRC2K/MATD` — Modify SRC Material<a id="design-src-aik-src2k-matd"></a>

> **Function:** Modifies SRC materials (concrete/steel grades).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/MATD
```

### Active Methods

`GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is a material ID string (e.g., \"1\").",
      "minProperties": 1,
      "additionalProperties": false,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "STEEL",
            "CONCRETE",
            "REINFORCEMENT"
          ],
          "additionalProperties": false,
          "properties": {
            "STEEL": {
              "type": "object",
              "description": "Steel material selection.",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Steel material code type.",
                  "oneOf": [
                    {
                      "const": "None",
                      "title": "None"
                    },
                    {
                      "const": "Standard",
                      "title": "Standard"
                    }
                  ]
                },
                "STANDARD_CODE": {
                  "type": "string",
                  "description": "Steel standard code when CODE is Standard. Currently only KS22(S) is supported.",
                  "oneOf": [
                    {
                      "const": "KS22(S)",
                      "title": "KS22(S)"
                    }
                  ]
                },
                "GRADE": {
                  "type": "string",
                  "description": "Steel grade when CODE is Standard.",
                  "oneOf": [
                    {
                      "const": "SS235",
                      "title": "SS235"
                    },
                    {
                      "const": "SS275",
                      "title": "SS275"
                    },
                    {
                      "const": "SS315",
                      "title": "SS315"
                    },
                    {
                      "const": "SS410",
                      "title": "SS410"
                    },
                    {
                      "const": "SS450",
                      "title": "SS450"
                    },
                    "...(전체 68개)"
                  ]
                },
                "NAME": {
                  "type": "string",
                  "description": "User-defined steel material name when CODE is None."
                },
                "ES": {
                  "type": "number",
                  "description": "Modulus of Elasticity. User input when CODE is None. Auto-filled when CODE is Standard."
                },
                "FU": {
                  "type": "number",
                  "description": "Tensile Strength. User input when CODE is None. Auto-filled when CODE is Standard."
                },
                "FY": {
                  "type": "number",
                  "description": "Yield Strength for CODE=None."
                },
                "FY1": {
                  "type": "number",
                  "description": "Yield Strength Fy1. Auto-filled when CODE is Standard."
                },
                "FY2": {
                  "type": "number",
                  "description": "Yield Strength Fy2. Auto-filled when CODE is Standard."
                },
                "FY3": {
                  "type": "number",
                  "description": "Yield Strength Fy3. Auto-filled when CODE is Standard."
                },
                "FY4": {
                  "type": "number",
                  "description": "Yield Strength Fy4. Auto-filled when CODE is Standard."
                },
                "FY5": {
                  "type": "number",
                  "description": "Yield Strength Fy5. Auto-filled when CODE is Standard."
                }
              },
              "allOf": [
                {
                  "if": {
                    "properties": {
                      "CODE": {
                        "const": "None"
                      }
                    },
                    "required": [
                      "CODE"
                    ]
                  },
                  "then": {
                    "required": [
                      "NAME",
                      "ES",
                      "FU",
                      "FY"
                    ]
                  }
                },
                {
                  "if": {
                    "properties": {
                      "CODE": {
                        "const": "Standard"
                      }
                    },
                    "required": [
                      "CODE"
                    ]
                  },
                  "then": {
                    "required": [
                      "STANDARD_CODE",
                      "GRADE"
                    ]
                  }
                }
              ]
            },
            "CONCRETE": {
              "type": "object",
              "description": "Concrete material selection.",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Concrete material code type.",
                  "oneOf": [
                    {
                      "const": "None",
                      "title": "None"
                    },
                    {
                      "const": "Standard",
                      "title": "Standard"
                    }
                  ]
                },
                "STANDARD_CODE": {
                  "type": "string",
                  "description": "Concrete standard code when CODE is Standard. Currently only KS19(RC) is supported.",
                  "oneOf": [
                    {
                      "const": "KS19(RC)",
                      "title": "KS19(RC)"
                    }
                  ]
                },
                "NAME": {
                  "type": "string",
                  "description": "User-defined concrete material name when CODE is None."
                },
                "GRADE": {
                  "type": "string",
                  "description": "Concrete grade when CODE is Standard.",
                  "oneOf": [
                    {
                      "const": "C15",
                      "title": "C15"
                    },
                    {
                      "const": "C18",
                      "title": "C18"
                    },
                    {
                      "const": "C21",
                      "title": "C21"
                    },
                    {
                      "const": "C24",
                      "title": "C24"
                    },
                    {
                      "const": "C27",
                      "title": "C27"
                    },
                    "...(전체 20개)"
                  ]
                },
                "FC": {
                  "type": "number",
                  "description": "Specified Compressive Strength. User input when CODE is None. Auto-filled when CODE is Standard."
                }
              },
              "allOf": [
                {
                  "if": {
                    "properties": {
                      "CODE": {
                        "const": "None"
                      }
                    },
                    "required": [
                      "CODE"
                    ]
                  },
                  "then": {
                    "required": [
                      "NAME",
                      "FC"
                    ]
                  }
                },
                {
                  "if": {
                    "properties": {
                      "CODE": {
                        "const": "Standard"
                      }
                    },
                    "required": [
                      "CODE"
                    ]
                  },
                  "then": {
                    "required": [
                      "STANDARD_CODE",
                      "GRADE"
                    ]
                  }
                }
              ]
            },
            "REINFORCEMENT": {
              "type": "object",
              "description": "Reinforcement material selection.",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Reinforcement code type.",
                  "oneOf": [
                    {
                      "const": "None",
                      "title": "None"
                    },
                    {
                      "const": "Standard",
                      "title": "Standard"
                    }
                  ]
                },
                "STANDARD_CODE": {
                  "type": "string",
                  "description": "Reinforcement standard code when CODE is Standard. Currently only KS19(RC) is supported.",
                  "oneOf": [
                    {
                      "const": "KS19(RC)",
                      "title": "KS19(RC)"
                    }
                  ]
                },
                "MAIN_REBAR_NAME": {
                  "type": "string",
                  "description": "User-defined main rebar name when CODE is None."
                },
                "MAIN_REBAR_GRADE": {
                  "type": "string",
                  "description": "Grade of main rebar when CODE is Standard.",
                  "oneOf": [
                    {
                      "const": "SD300",
                      "title": "SD300"
                    },
                    {
                      "const": "SD400",
                      "title": "SD400"
                    },
                    {
                      "const": "SD500",
                      "title": "SD500"
                    },
                    {
                      "const": "SD600",
                      "title": "SD600"
                    },
                    {
                      "const": "SD700",
                      "title": "SD700"
                    },
                    {
                      "const": "SD400S",
                      "title": "SD400S"
                    },
                    {
                      "const": "SD500S",
                      "title": "SD500S"
                    },
                    {
                      "const": "SD600S",
                      "title": "SD600S"
                    }
                  ]
                },
                "FYR": {
                  "type": "number",
                  "description": "Yield Strength of main rebar. User input when CODE is None. Auto-filled when CODE is Standard."
                },
                "SUB_REBAR_NAME": {
                  "type": "string",
                  "description": "User-defined sub-rebar name when CODE is None."
                },
                "SUB_REBAR_GRADE": {
                  "type": "string",
                  "description": "Grade of sub-rebar when CODE is Standard.",
                  "oneOf": [
                    {
                      "const": "SD300",
                      "title": "SD300"
                    },
                    {
                      "const": "SD400",
                      "title": "SD400"
                    },
                    {
                      "const": "SD500",
                      "title": "SD500"
                    },
                    {
                      "const": "SD600",
                      "title": "SD600"
                    },
                    {
                      "const": "SD700",
                      "title": "SD700"
                    },
                    {
                      "const": "SD400S",
                      "title": "SD400S"
                    },
                    {
                      "const": "SD500S",
                      "title": "SD500S"
                    },
                    {
                      "const": "SD600S",
                      "title": "SD600S"
                    }
                  ]
                },
                "FYS": {
                  "type": "number",
                  "description": "Yield Strength of sub-rebar. User input when CODE is None. Auto-filled when CODE is Standard."
                }
              },
              "allOf": [
                {
                  "if": {
                    "properties": {
                      "CODE": {
                        "const": "None"
                      }
                    },
                    "required": [
                      "CODE"
                    ]
                  },
                  "then": {
                    "required": [
                      "MAIN_REBAR_NAME",
                      "FYR",
                      "SUB_REBAR_NAME",
                      "FYS"
                    ]
                  }
                },
                {
                  "if": {
                    "properties": {
                      "CODE": {
                        "const": "Standard"
                      }
                    },
                    "required": [
                      "CODE"
                    ]
                  },
                  "then": {
                    "required": [
                      "STANDARD_CODE",
                      "MAIN_REBAR_GRADE",
                      "SUB_REBAR_GRADE"
                    ]
                  }
                }
              ]
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `STEEL` | object | Select steel material. |  | **Required** |
| └ `CODE` | string | Steel material code type. — `None`=None; `Standard`=Standard |  | **Required** |
| └ `STANDARD_CODE` | string | Steel standard code when CODE is Standard. Currently only KS22(S) is supported. — `KS22(S)`=KS22(S) |  | **Required** |
| └ `GRADE` | string | Steel grade when CODE is Standard. — `SS235`=SS235; `SS275`=SS275; `SS315`=SS315; `SS410`=SS410; `SS450`=SS450; `SS550`=SS550; `SM275`=SM275; `SM355`=SM355; `SM420`=SM420; `SM460`=SM460; `SM275TMC`=SM275TMC; `SM355TMC`=SM355TMC …(68 in total) |  | **Required** |
| └ `NAME` | string | User-defined steel name when CODE is None. |  | **Required** |
| └ `ES` | number | Modulus of elasticity. User input when CODE is None; filled automatically when CODE is Standard. |  | Optional |
| └ `FU` | number | Tensile strength. User input when CODE is None; filled automatically when CODE is Standard. |  | Optional |
| └ `FY` | number | Yield strength when CODE=None. |  | **Required** |
| └ `FY1` | number | Yield strength Fy1. Filled automatically when CODE is Standard. |  | Optional |
| └ `FY2` | number | Yield strength Fy2. Filled automatically when CODE is Standard. |  | Optional |
| └ `FY3` | number | Yield strength Fy3. Filled automatically when CODE is Standard. |  | Optional |
| └ `FY4` | number | Yield strength Fy4. Filled automatically when CODE is Standard. |  | Optional |
| └ `FY5` | number | Yield strength Fy5. Filled automatically when CODE is Standard. |  | Optional |
| `CONCRETE` | object | Select concrete material. |  | **Required** |
| └ `CODE` | string | Concrete material code type. — `None`=None; `Standard`=Standard |  | **Required** |
| └ `STANDARD_CODE` | string | Concrete standard code when CODE is Standard. Currently only KS19(RC) is supported. — `KS19(RC)`=KS19(RC) |  | **Required** |
| └ `NAME` | string | User-defined concrete material name when CODE is None. |  | **Required** |
| └ `GRADE` | string | Concrete grade when CODE is Standard. — `C15`=C15; `C18`=C18; `C21`=C21; `C24`=C24; `C27`=C27; `C30`=C30; `C35`=C35; `C40`=C40; `C45`=C45; `C49`=C49; `C50`=C50; `C55`=C55 …(20 in total) |  | **Required** |
| └ `FC` | number | Specified compressive strength. User input when CODE is None; filled automatically when CODE is Standard. |  | Optional |
| `REINFORCEMENT` | object | Select rebar material. |  | **Required** |
| └ `CODE` | string | Rebar code type. — `None`=None; `Standard`=Standard |  | **Required** |
| └ `STANDARD_CODE` | string | Rebar standard code when CODE is Standard. Currently only KS19(RC) is supported. — `KS19(RC)`=KS19(RC) |  | **Required** |
| └ `MAIN_REBAR_NAME` | string | User-defined main rebar name when CODE is None. |  | **Required** |
| └ `MAIN_REBAR_GRADE` | string | Main rebar grade when CODE is Standard. — `SD300`=SD300; `SD400`=SD400; `SD500`=SD500; `SD600`=SD600; `SD700`=SD700; `SD400S`=SD400S; `SD500S`=SD500S; `SD600S`=SD600S |  | **Required** |
| └ `FYR` | number | Main rebar yield strength. User input when CODE is None; filled automatically when CODE is Standard. |  | Optional |
| └ `SUB_REBAR_NAME` | string | User-defined sub-rebar name when CODE is None. |  | **Required** |
| └ `SUB_REBAR_GRADE` | string | Sub-rebar grade when CODE is Standard. — `SD300`=SD300; `SD400`=SD400; `SD500`=SD500; `SD600`=SD600; `SD700`=SD700; `SD400S`=SD400S; `SD500S`=SD500S; `SD600S`=SD600S |  | **Required** |
| └ `FYS` | number | Sub-rebar yield strength. User input when CODE is None; filled automatically when CODE is Standard. |  | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "5": {
      "STEEL": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS22(S)",
        "GRADE": "SM275TMC"
      },
      "CONCRETE": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "GRADE": "C65"
      },
      "REINFORCEMENT": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "MAIN_REBAR_GRADE": "SD700",
        "SUB_REBAR_GRADE": "SD700"
      }
    }
  }
}
```

**Response Body**

```json
{
  "MATD": {
    "5": {
      "STEEL": {
        "CODE": "STANDARD",
        "STANDARD_CODE": "KS22(S)",
        "GRADE": "SM275TMC"
      },
      "CONCRETE": {
        "CODE": "STANDARD",
        "STANDARD_CODE": "KS19(RC)",
        "GRADE": "C65"
      },
      "REINFORCEMENT": {
        "CODE": "STANDARD",
        "STANDARD_CODE": "KS19(RC)",
        "MAIN_REBAR_GRADE": "SD700",
        "SUB_REBAR_GRADE": "SD700"
      }
    }
  }
}
```

> ⚠️ **Checked 2026-08-27 (article id `59471948895129`):** The `"CODE"` value in the GET/PUT response examples is `"STANDARD"` (upper case), which differs in case from the PUT request example and the JSON Schema `oneOf` ("Standard") — a contradiction in the source itself; the source example is kept as is. (Same pattern as MATD in Chapter 502.)

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "5": {
            "STEEL": {
                "CODE": "Standard",
                "STANDARD_CODE": "KS22(S)",
                "GRADE": "SM275TMC"
            },
            "CONCRETE": {
                "CODE": "Standard",
                "STANDARD_CODE": "KS19(RC)",
                "GRADE": "C65"
            },
            "REINFORCEMENT": {
                "CODE": "Standard",
                "STANDARD_CODE": "KS19(RC)",
                "MAIN_REBAR_GRADE": "SD700",
                "SUB_REBAR_GRADE": "SD700"
            }
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MATD", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MATD", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MATD", headers=HEADERS)
```

---

## 25. `DESIGN/SRC/AIK-SRC2K/MCRD` — Modify SRC Column Section Data<a id="design-src-aik-src2k-mcrd"></a>

> **Function:** Modifies SRC column section data (embedded steel arrangement, etc.).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/MCRD
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is a section ID string.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "MAIN_BAR",
            "SHEAR_BAR"
          ],
          "additionalProperties": false,
          "properties": {
            "MAIN_BAR": {
              "type": "object",
              "required": [
                "NUM",
                "NAME",
                "ROW",
                "DO"
              ],
              "description": "Main rebar data.",
              "additionalProperties": false,
              "properties": {
                "USE_REBAR_SPACE": {
                  "type": "boolean",
                  "description": "Auto-calculated rebar spacing.",
                  "default": true
                },
                "REBAR_SPACE": {
                  "type": "number",
                  "description": "Main rebar spacing. Used when USE_REBAR_SPACE is false.",
                  "default": 0,
                  "minimum": 0
                },
                "NUM": {
                  "type": "integer",
                  "description": "Total number of main rebars. Must be a multiple of 4.",
                  "minimum": 4,
                  "multipleOf": 4
                },
                "NAME": {
                  "type": "string",
                  "description": "Main rebar size designation.",
                  "oneOf": [
                    {
                      "title": "D4",
                      "const": "D4"
                    },
                    {
                      "title": "D5",
                      "const": "D5"
                    },
                    {
                      "title": "D6",
                      "const": "D6"
                    },
                    {
                      "title": "D7",
                      "const": "D7"
                    },
                    {
                      "title": "D8",
                      "const": "D8"
                    },
                    "...(전체 19개)"
                  ]
                },
                "ROW": {
                  "type": "integer",
                  "description": "Number of rebar rows for rectangular section. Must be a multiple of 2.",
                  "minimum": 2,
                  "multipleOf": 2
                },
                "DO": {
                  "type": "number",
                  "description": "Concrete cover / center distance d0.",
                  "minimum": 0
                }
              }
            },
            "SHEAR_BAR": {
              "type": "object",
              "required": [
                "NAME",
                "DIST"
              ],
              "description": "Hoop/tie rebar data.",
              "additionalProperties": false,
              "properties": {
                "NAME": {
                  "type": "string",
                  "description": "Hoop/tie rebar size designation.",
                  "oneOf": [
                    {
                      "title": "D4",
                      "const": "D4"
                    },
                    {
                      "title": "D5",
                      "const": "D5"
                    },
                    {
                      "title": "D6",
                      "const": "D6"
                    },
                    {
                      "title": "D7",
                      "const": "D7"
                    },
                    {
                      "title": "D8",
                      "const": "D8"
                    },
                    "...(전체 19개)"
                  ]
                },
                "DIST": {
                  "type": "number",
                  "description": "Hoop/tie rebar spacing. Used when USE_REBAR_SPACE is false.",
                  "exclusiveMinimum": 0
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `MAIN_BAR` | object | Main rebar data. |  | **Required** |
| └ `USE_REBAR_SPACE` | boolean | Automatically calculated rebar spacing. | true | Optional |
| └ `REBAR_SPACE` | number | Main rebar spacing. Used when USE_REBAR_SPACE is false. | 0 | Optional |
| └ `NUM` | integer | Total number of main bars. Must be a multiple of 4. |  | **Required** |
| └ `NAME` | string | Main rebar size. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ `ROW` | integer | Number of rebar rows in a rectangular section. Must be a multiple of 2. |  | **Required** |
| └ `DO` | number | Concrete cover / center distance d0. |  | **Required** |
| `SHEAR_BAR` | object | Hoop/tie rebar data. |  | **Required** |
| └ `NAME` | string | Hoop/tie rebar size. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ `DIST` | number | Hoop/tie rebar spacing. Used when USE_REBAR_SPACE is false. |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "4": {
      "MAIN_BAR": {
        "USE_REBAR_SPACE": true,
        "REBAR_SPACE": 0,
        "NUM": 4,
        "NAME": "D4",
        "ROW": 2,
        "DO": 0.05
      },
      "SHEAR_BAR": {
        "NAME": "D4",
        "DIST": 300
      }
    }
  }
}
```

**Response Body**

```json
{
  "MCRD": {
    "4": {
      "MAIN_BAR": {
        "USE_REBAR_SPACE": true,
        "NUM": 4,
        "NAME": "D4",
        "ROW": 2,
        "DO": 0.05,
        "REBAR_SPACE": 0
      },
      "SHEAR_BAR": {
        "NAME": "D4",
        "DIST": 300
      }
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "4": {
            "MAIN_BAR": {
                "USE_REBAR_SPACE": true,
                "REBAR_SPACE": 0,
                "NUM": 4,
                "NAME": "D4",
                "ROW": 2,
                "DO": 0.05
            },
            "SHEAR_BAR": {
                "NAME": "D4",
                "DIST": 300
            }
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MCRD", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MCRD", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MCRD", headers=HEADERS)
```

---

## 26. `DESIGN/SRC/AIK-SRC2K/MEMB` — Member Assignment<a id="design-src-aik-src2k-memb"></a>

> **Function:** Manages design member (element→member) assignment.

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/MEMB
```

### Active Methods

`GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "AELEM"
          ],
          "additionalProperties": false,
          "properties": {
            "AELEM": {
              "type": "array",
              "description": "Element Lists",
              "items": {
                "type": "integer"
              }
            },
            "bREVERSE": {
              "type": "boolean",
              "description": "Reverse Local Direction",
              "default": false
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `AELEM` | Array [integer] | Element list |  | **Required** |
| `bREVERSE` | boolean | Reverse member axis direction | false | Optional |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "1": {
      "AELEM": [
        859,
        860,
        861
      ],
      "bREVERSE": true
    },
    "2": {
      "AELEM": [
        883,
        868
      ],
      "bREVERSE": true
    }
  }
}
```

**Response Body**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [
        859,
        860,
        861
      ],
      "bREVERSE": true
    },
    "2": {
      "AELEM": [
        883,
        868
      ],
      "bREVERSE": true
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "1": {
            "AELEM": [
                859,
                860,
                861
            ],
            "bREVERSE": true
        },
        "2": {
            "AELEM": [
                883,
                868
            ],
            "bREVERSE": true
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MEMB", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MEMB", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MEMB", headers=HEADERS)
```

---

## 27. `DESIGN/SRC/AIK-SRC2K/MRBD` — Modify SRC Beam Section Data<a id="design-src-aik-src2k-mrbd"></a>

> **Function:** Modifies SRC beam section data (embedded steel/rebar arrangement, etc.).

### Input URI

```
{base url}/DESIGN/SRC/AIK-SRC2K/MRBD
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is a Section ID.",
      "minProperties": 1,
      "additionalProperties": false,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "DT",
            "DB",
            "SHEAR_BAR"
          ],
          "anyOf": [
            {
              "required": [
                "BAR_SECTOR_I"
              ]
            },
            {
              "required": [
                "BAR_SECTOR_M"
              ]
            },
            {
              "required": [
                "BAR_SECTOR_J"
              ]
            }
          ],
          "additionalProperties": false,
          "properties": {
            "BAR_SECTOR_I": {
              "type": "object",
              "description": "Rebar configuration at I-section.",
              "required": [
                "TOP",
                "BOT",
                "STIRRUP_SPACE"
              ],
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Top rebar configuration.",
                  "required": [
                    "LAYER1"
                  ],
                  "additionalProperties": false,
                  "properties": {
                    "LAYER1": {
                      "type": "object",
                      "description": "First layer of top rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the first layer of top rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the first layer of top rebars.",
                          "minimum": 1
                        }
                      }
                    },
                    "LAYER2": {
                      "type": "object",
                      "description": "Second layer of top rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the second layer of top rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the second layer of top rebars.",
                          "minimum": 1
                        }
                      }
                    }
                  }
                },
                "BOT": {
                  "type": "object",
                  "description": "Bottom rebar configuration.",
                  "required": [
                    "LAYER1"
                  ],
                  "additionalProperties": false,
                  "properties": {
                    "LAYER1": {
                      "type": "object",
                      "description": "First layer of bottom rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the first layer of bottom rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the first layer of bottom rebars.",
                          "minimum": 1
                        }
                      }
                    },
                    "LAYER2": {
                      "type": "object",
                      "description": "Second layer of bottom rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the second layer of bottom rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the second layer of bottom rebars.",
                          "minimum": 1
                        }
                      }
                    }
                  }
                },
                "STIRRUP_SPACE": {
                  "type": "number",
                  "description": "Stirrup spacing at I-section.",
                  "exclusiveMinimum": 0
                },
                "STIRRUP_NUM": {
                  "type": "integer",
                  "description": "Number of stirrup sets at I-section.",
                  "default": 2,
                  "minimum": 2,
                  "maximum": 20
                }
              }
            },
            "BAR_SECTOR_M": {
              "type": "object",
              "description": "Rebar configuration at M-section.",
              "required": [
                "TOP",
                "BOT",
                "STIRRUP_SPACE"
              ],
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Top rebar configuration.",
                  "required": [
                    "LAYER1"
                  ],
                  "additionalProperties": false,
                  "properties": {
                    "LAYER1": {
                      "type": "object",
                      "description": "First layer of top rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the first layer of top rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the first layer of top rebars.",
                          "minimum": 1
                        }
                      }
                    },
                    "LAYER2": {
                      "type": "object",
                      "description": "Second layer of top rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the second layer of top rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the second layer of top rebars.",
                          "minimum": 1
                        }
                      }
                    }
                  }
                },
                "BOT": {
                  "type": "object",
                  "description": "Bottom rebar configuration.",
                  "required": [
                    "LAYER1"
                  ],
                  "additionalProperties": false,
                  "properties": {
                    "LAYER1": {
                      "type": "object",
                      "description": "First layer of bottom rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the first layer of bottom rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the first layer of bottom rebars.",
                          "minimum": 1
                        }
                      }
                    },
                    "LAYER2": {
                      "type": "object",
                      "description": "Second layer of bottom rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the second layer of bottom rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the second layer of bottom rebars.",
                          "minimum": 1
                        }
                      }
                    }
                  }
                },
                "STIRRUP_SPACE": {
                  "type": "number",
                  "description": "Stirrup spacing at M-section.",
                  "exclusiveMinimum": 0
                },
                "STIRRUP_NUM": {
                  "type": "integer",
                  "description": "Number of stirrup sets at M-section.",
                  "default": 2,
                  "minimum": 2,
                  "maximum": 20
                }
              }
            },
            "BAR_SECTOR_J": {
              "type": "object",
              "description": "Rebar configuration at J-section.",
              "required": [
                "TOP",
                "BOT",
                "STIRRUP_SPACE"
              ],
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Top rebar configuration.",
                  "required": [
                    "LAYER1"
                  ],
                  "additionalProperties": false,
                  "properties": {
                    "LAYER1": {
                      "type": "object",
                      "description": "First layer of top rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the first layer of top rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the first layer of top rebars.",
                          "minimum": 1
                        }
                      }
                    },
                    "LAYER2": {
                      "type": "object",
                      "description": "Second layer of top rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the second layer of top rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the second layer of top rebars.",
                          "minimum": 1
                        }
                      }
                    }
                  }
                },
                "BOT": {
                  "type": "object",
                  "description": "Bottom rebar configuration.",
                  "required": [
                    "LAYER1"
                  ],
                  "additionalProperties": false,
                  "properties": {
                    "LAYER1": {
                      "type": "object",
                      "description": "First layer of bottom rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the first layer of bottom rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the first layer of bottom rebars.",
                          "minimum": 1
                        }
                      }
                    },
                    "LAYER2": {
                      "type": "object",
                      "description": "Second layer of bottom rebars.",
                      "required": [
                        "NAME",
                        "NUM"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "NAME": {
                          "type": "string",
                          "description": "Rebar size designation for the second layer of bottom rebars.",
                          "oneOf": [
                            {
                              "title": "D4",
                              "const": "D4"
                            },
                            {
                              "title": "D5",
                              "const": "D5"
                            },
                            {
                              "title": "D6",
                              "const": "D6"
                            },
                            {
                              "title": "D7",
                              "const": "D7"
                            },
                            {
                              "title": "D8",
                              "const": "D8"
                            },
                            "...(전체 19개)"
                          ]
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars in the second layer of bottom rebars.",
                          "minimum": 1
                        }
                      }
                    }
                  }
                },
                "STIRRUP_SPACE": {
                  "type": "number",
                  "description": "Stirrup spacing at J-section.",
                  "exclusiveMinimum": 0
                },
                "STIRRUP_NUM": {
                  "type": "integer",
                  "description": "Number of stirrup sets at J-section.",
                  "default": 2,
                  "minimum": 2,
                  "maximum": 20
                }
              }
            },
            "DT": {
              "type": "number",
              "description": "Top rebar cover thickness.",
              "exclusiveMinimum": 0
            },
            "DB": {
              "type": "number",
              "description": "Bottom rebar cover thickness.",
              "exclusiveMinimum": 0
            },
            "SHEAR_BAR": {
              "type": "string",
              "description": "Stirrup rebar size designation.",
              "oneOf": [
                {
                  "title": "D4",
                  "const": "D4"
                },
                {
                  "title": "D5",
                  "const": "D5"
                },
                {
                  "title": "D6",
                  "const": "D6"
                },
                {
                  "title": "D7",
                  "const": "D7"
                },
                {
                  "title": "D8",
                  "const": "D8"
                },
                "...(전체 19개)"
              ]
            }
          }
        }
      }
    }
  }
}
```

### Parameter

| Key | Type | Description | Default | Required |
|-----|------|------|--------|------|
| `BAR_SECTOR_I` | object | I-section rebar arrangement. |  | Optional |
| └ `TOP` | object | Top rebar arrangement. |  | **Required** |
| └ └ `LAYER1` | object | Top rebar layer 1. |  | **Required** |
| └ └ └ `NAME` | string | Rebar size of top layer 1. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in top layer 1. |  | **Required** |
| └ └ `LAYER2` | object | Top rebar layer 2. |  | Optional |
| └ └ └ `NAME` | string | Rebar size of top layer 2. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in top layer 2. |  | **Required** |
| └ `BOT` | object | Bottom rebar arrangement. |  | **Required** |
| └ └ `LAYER1` | object | Bottom rebar layer 1. |  | **Required** |
| └ └ └ `NAME` | string | Rebar size of bottom layer 1. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in bottom layer 1. |  | **Required** |
| └ └ `LAYER2` | object | Bottom rebar layer 2. |  | Optional |
| └ └ └ `NAME` | string | Rebar size of bottom layer 2. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in bottom layer 2. |  | **Required** |
| └ `STIRRUP_SPACE` | number | I-section stirrup spacing. |  | **Required** |
| └ `STIRRUP_NUM` | integer | Number of I-section stirrup sets. | 2 | Optional |
| `BAR_SECTOR_M` | object | M-section rebar arrangement. |  | Optional |
| └ `TOP` | object | Top rebar arrangement. |  | **Required** |
| └ └ `LAYER1` | object | Top rebar layer 1. |  | **Required** |
| └ └ └ `NAME` | string | Rebar size of top layer 1. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in top layer 1. |  | **Required** |
| └ └ `LAYER2` | object | Top rebar layer 2. |  | Optional |
| └ └ └ `NAME` | string | Rebar size of top layer 2. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in top layer 2. |  | **Required** |
| └ `BOT` | object | Bottom rebar arrangement. |  | **Required** |
| └ └ `LAYER1` | object | Bottom rebar layer 1. |  | **Required** |
| └ └ └ `NAME` | string | Rebar size of bottom layer 1. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in bottom layer 1. |  | **Required** |
| └ └ `LAYER2` | object | Bottom rebar layer 2. |  | Optional |
| └ └ └ `NAME` | string | Rebar size of bottom layer 2. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in bottom layer 2. |  | **Required** |
| └ `STIRRUP_SPACE` | number | M-section stirrup spacing. |  | **Required** |
| └ `STIRRUP_NUM` | integer | Number of M-section stirrup sets. | 2 | Optional |
| `BAR_SECTOR_J` | object | J-section rebar arrangement. |  | Optional |
| └ `TOP` | object | Top rebar arrangement. |  | **Required** |
| └ └ `LAYER1` | object | Top rebar layer 1. |  | **Required** |
| └ └ └ `NAME` | string | Rebar size of top layer 1. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in top layer 1. |  | **Required** |
| └ └ `LAYER2` | object | Top rebar layer 2. |  | Optional |
| └ └ └ `NAME` | string | Rebar size of top layer 2. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in top layer 2. |  | **Required** |
| └ `BOT` | object | Bottom rebar arrangement. |  | **Required** |
| └ └ `LAYER1` | object | Bottom rebar layer 1. |  | **Required** |
| └ └ └ `NAME` | string | Rebar size of bottom layer 1. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in bottom layer 1. |  | **Required** |
| └ └ `LAYER2` | object | Bottom rebar layer 2. |  | Optional |
| └ └ └ `NAME` | string | Rebar size of bottom layer 2. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |
| └ └ └ `NUM` | integer | Number of bars in bottom layer 2. |  | **Required** |
| └ `STIRRUP_SPACE` | number | J-section stirrup spacing. |  | **Required** |
| └ `STIRRUP_NUM` | integer | Number of J-section stirrup sets. | 2 | Optional |
| `DT` | number | Top rebar cover thickness. |  | **Required** |
| `DB` | number | Bottom rebar cover thickness. |  | **Required** |
| `SHEAR_BAR` | string | Stirrup rebar size. — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …(19 in total) |  | **Required** |

> The fields above are located under each ID key (e.g. `"1"`) of the `"Assign"` object.

### Request / Response JSON

**Request Body**

```json
{
  "Assign": {
    "3": {
      "DT": 0.1,
      "DB": 0.1,
      "SHEAR_BAR": "D4",
      "BAR_SECTOR_I": {
        "STIRRUP_SPACE": 150,
        "STIRRUP_NUM": 2,
        "TOP": {
          "LAYER1": {
            "NAME": "D32",
            "NUM": 2
          },
          "LAYER2": {
            "NAME": "D32",
            "NUM": 2
          }
        },
        "BOT": {
          "LAYER1": {
            "NAME": "D35",
            "NUM": 1
          },
          "LAYER2": {
            "NAME": "D35",
            "NUM": 3
          }
        }
      },
      "BAR_SECTOR_M": {
        "STIRRUP_SPACE": 150,
        "TOP": {
          "LAYER1": {
            "NAME": "D43",
            "NUM": 1
          }
        },
        "BOT": {
          "LAYER1": {
            "NAME": "D43",
            "NUM": 2
          }
        }
      },
      "BAR_SECTOR_J": {
        "STIRRUP_SPACE": 150,
        "TOP": {
          "LAYER1": {
            "NAME": "D51",
            "NUM": 2
          }
        },
        "BOT": {
          "LAYER1": {
            "NAME": "D43",
            "NUM": 2
          }
        }
      }
    }
  }
}
```

**Response Body**

```json
{
  "MRBD": {
    "3": {
      "BAR_SECTOR_I": {
        "TOP": {
          "LAYER1": {
            "NAME": "D32",
            "NUM": 2
          },
          "LAYER2": {
            "NAME": "D32",
            "NUM": 2
          }
        },
        "BOT": {
          "LAYER1": {
            "NAME": "D35",
            "NUM": 1
          },
          "LAYER2": {
            "NAME": "D35",
            "NUM": 3
          }
        },
        "STIRRUP_SPACE": 150,
        "STIRRUP_NUM": 2
      },
      "BAR_SECTOR_M": {
        "TOP": {
          "LAYER1": {
            "NAME": "D43",
            "NUM": 1
          }
        },
        "BOT": {
          "LAYER1": {
            "NAME": "D43",
            "NUM": 2
          }
        },
        "STIRRUP_SPACE": 150
      },
      "BAR_SECTOR_J": {
        "TOP": {
          "LAYER1": {
            "NAME": "D51",
            "NUM": 2
          }
        },
        "BOT": {
          "LAYER1": {
            "NAME": "D43",
            "NUM": 2
          }
        },
        "STIRRUP_SPACE": 150
      },
      "DT": 0.1,
      "DB": 0.1,
      "SHEAR_BAR": "D4"
    }
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "여기에_발급받은_키_입력", "Content-Type": "application/json"}

# 데이터 설정 (PUT)
payload = {
    "Assign": {
        "3": {
            "DT": 0.1,
            "DB": 0.1,
            "SHEAR_BAR": "D4",
            "BAR_SECTOR_I": {
                "STIRRUP_SPACE": 150,
                "STIRRUP_NUM": 2,
                "TOP": {
                    "LAYER1": {
                        "NAME": "D32",
                        "NUM": 2
                    },
                    "LAYER2": {
                        "NAME": "D32",
                        "NUM": 2
                    }
                },
                "BOT": {
                    "LAYER1": {
                        "NAME": "D35",
                        "NUM": 1
                    },
                    "LAYER2": {
                        "NAME": "D35",
                        "NUM": 3
                    }
                }
            },
            "BAR_SECTOR_M": {
                "STIRRUP_SPACE": 150,
                "TOP": {
                    "LAYER1": {
                        "NAME": "D43",
                        "NUM": 1
                    }
                },
                "BOT": {
                    "LAYER1": {
                        "NAME": "D43",
                        "NUM": 2
                    }
                }
            },
            "BAR_SECTOR_J": {
                "STIRRUP_SPACE": 150,
                "TOP": {
                    "LAYER1": {
                        "NAME": "D51",
                        "NUM": 2
                    }
                },
                "BOT": {
                    "LAYER1": {
                        "NAME": "D43",
                        "NUM": 2
                    }
                }
            }
        }
    }
}
res = requests.put(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MRBD", json=payload, headers=HEADERS)
res.raise_for_status()

# 설정값 조회 (GET)
got = requests.get(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MRBD", headers=HEADERS)
print(got.json())

# 삭제: requests.delete(f"{BASE_URL}/DESIGN/SRC/AIK-SRC2K/MRBD", headers=HEADERS)
```
