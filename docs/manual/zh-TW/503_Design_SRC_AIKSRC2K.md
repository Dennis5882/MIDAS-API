# 503. Design Code – SRC AIK-SRC2K（SRC 組合構件設計）

> **非官方參考譯文**，原文為 [503_Design_SRC_AIKSRC2K.md](../503_Design_SRC_AIKSRC2K.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Gen NX · MIDAS Civil NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>`  
> **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涵蓋 **SRC（型鋼混凝土組合構件）設計規範 AIK-SRC2K** 的 **27 個**端點。所有端點均使用通用 URI 前綴 **`{base url}/DESIGN/SRC/AIK-SRC2K/<CODE>`**。

- **`"Assign"` 方式：** 設計規範·構件參數·材料·斷面設置類端點在請求本文中使用 `"Assign"` 物件（鍵 = ID 字符串或構件編號）。
- **`"Argument"` 方式：** 檢核執行（`*-ANAL`）·結果表格（`*-TABLE`、`TABLE`）·報告（`*-REPORT`）·優化設計（`OCHECK`）端點僅支持 `POST`，通過 `"Argument"` 物件指定物件和選項。
- **方法模式：** 各端點不同（例：`DSRC`=PUT·DELETE，`DCO`=PUT·GET·DELETE，設置單例=GET·PUT·DELETE，構件參數=POST·GET·PUT·DELETE，動作=僅 POST）。請確認各節的 Active Methods。
- **`TABLE` 共用 URI：** SRC 梁/柱設計內力使用相同的 URI `DESIGN/SRC/AIK-SRC2K/TABLE`，並通過 `TABLE_TYPE`（`SRCBEAMDESIGNFORCES`/`SRCCOLUMNDESIGNFORCES`）區分。

> **參考：** 鋼結構設計請參閱 **[501_Design_Steel_KDS41302022.md](.././501_Design_Steel_KDS41302022.md)**，RC 設計請參閱 **[502_Design_RC_KDS41202022.md](.././502_Design_RC_KDS41202022.md)**。SRC 設計載重組合在第 112 章（Load Combinations）中說明。

---

## Endpoint 列表（27 個）<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 1 | [`DSRC`](#design-src-aik-src2k-dsrc) | SRC 設計規範 | `PUT` · `DELETE` |
| 2 | [`DCO`](#design-src-aik-src2k-dco) | 設計規範選項 | `PUT` · `GET` · `DELETE` |
| 3 | [`DCTL`](#design-src-aik-src2k-dctl) | 框架定義 | `GET` · `PUT` · `DELETE` |
| 4 | [`LLRF`](#design-src-aik-src2k-llrf) | 活載重折減係數 | `GET` · `PUT` · `DELETE` |
| 5 | [`LCTB`](#design-src-aik-src2k-lctb) | 非線性載重狀況載重貢獻 | `GET` · `DELETE` |
| 6 | [`LENG`](#design-src-aik-src2k-leng) | 無支撐長度(L, Lb) | `POST` · `GET` · `PUT` · `DELETE` |
| 7 | [`KFAC`](#design-src-aik-src2k-kfac) | 有效長度係數(K) | `POST` · `GET` · `PUT` · `DELETE` |
| 8 | [`LTSR`](#design-src-aik-src2k-ltsr) | 細長比限值 | `POST` · `GET` · `PUT` · `DELETE` |
| 9 | [`CMFT`](#design-src-aik-src2k-cmft) | 等效彎矩修正係數(Cm) | `POST` · `GET` · `PUT` · `DELETE` |
| 10 | [`FMAG`](#design-src-aik-src2k-fmag) | 彎矩放大係數(B1/δb, B2/δs) | `POST` · `GET` · `PUT` · `DELETE` |
| 11 | [`MLLR`](#design-src-aik-src2k-mllr) | 修改活載重折減係數 | `POST` · `GET` · `PUT` · `DELETE` |
| 12 | [`SUEQ`](#design-src-aik-src2k-sueq) | 地震放大係數 | `POST` · `GET` · `PUT` · `DELETE` |
| 13 | [`MBTP`](#design-src-aik-src2k-mbtp) | 修改構件類型 | `POST` · `GET` · `PUT` · `DELETE` |
| 14 | [`EQCT`](#design-src-aik-src2k-eqct) | 地震載重組合類型 | `POST` · `GET` · `PUT` · `DELETE` |
| 15 | [`BC-ANAL`](#design-src-aik-src2k-bc-anal) | 執行 SRC 梁檢核 | `POST` |
| 16 | [`BC-TABLE`](#design-src-aik-src2k-bc-table) | SRC 梁檢核表格 | `POST` |
| 17 | [`BC-REPORT`](#design-src-aik-src2k-bc-report) | SRC 梁檢核報告 | `POST` |
| 18 | [`CC-ANAL`](#design-src-aik-src2k-cc-anal) | 執行 SRC 柱檢核 | `POST` |
| 19 | [`CC-TABLE`](#design-src-aik-src2k-cc-table) | SRC 柱檢核表格 | `POST` |
| 20 | [`CC-REPORT`](#design-src-aik-src2k-cc-report) | SRC 柱檢核報告 | `POST` |
| 21 | [`OCHECK`](#design-src-aik-src2k-ocheck) | SRC 優化設計 | `POST` |
| 22 | [`TABLE`（梁）](#design-src-aik-src2k-table-src-beam-design-forces) | SRC 梁設計內力 | `POST` |
| 23 | [`TABLE`（柱）](#design-src-aik-src2k-table-src-column-design-forces) | SRC 柱設計內力 | `POST` |
| 24 | [`MATD`](#design-src-aik-src2k-matd) | 修改 SRC 材料 | `GET` · `PUT` · `DELETE` |
| 25 | [`MCRD`](#design-src-aik-src2k-mcrd) | 修改 SRC 柱斷面資料 | `POST` · `GET` · `PUT` · `DELETE` |
| 26 | [`MEMB`](#design-src-aik-src2k-memb) | 構件指定 | `GET` · `PUT` · `DELETE` |
| 27 | [`MRBD`](#design-src-aik-src2k-mrbd) | 修改 SRC 梁斷面資料 | `POST` · `GET` · `PUT` · `DELETE` |

---

## 1. `DESIGN/SRC/AIK-SRC2K/DSRC` — SRC Design Code（SRC 設計規範）<a id="design-src-aik-src2k-dsrc"></a>

> **功能：** 設置 SRC 設計規範（AIK-SRC2K）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `DGNCODE` | string | 設計規範 — 選填值：`AIK-SRC2K` |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 2. `DESIGN/SRC/AIK-SRC2K/DCO` — Design Code Option（設計規範選項）<a id="design-src-aik-src2k-dco"></a>

> **功能：** 設置 SRC 設計規範選項（是否適用耐震等全局設計選項）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `DGNCODE` | string | 設計規範。— `AIK-SRC2K`=AIK-SRC2K | AIK-SRC2K | **Required** |
| `SEISMIC` | boolean | 是否適用耐震設計。 | true | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 3. `DESIGN/SRC/AIK-SRC2K/DCTL` — Definition of Frame（框架定義）<a id="design-src-aik-src2k-dctl"></a>

> **功能：** 定義設計用框架（無/有側移、自動計算 K 等）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `FRAMEX` | string | X 方向框架 — `Unbraced Sway`=無側向支撐 \| Sway; `Braced Non-sway`=有側向支撐 \| Non-sway | Braced Non-sway | Optional |
| `FRAMEY` | string | Y 方向框架 — `Unbraced Sway`=無側向支撐 \| Sway; `Braced Non-sway`=有側向支撐 \| Non-sway | Braced Non-sway | Optional |
| `bAUTOKF` | boolean | 自動計算有效長度係數 | false | Optional |
| `DT` | string | 設計類型 — `3D`=3-D; `XZ`=X-Z 平面; `YZ`=Y-Z 平面; `XY`=X-Y 平面 | 3D | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 4. `DESIGN/SRC/AIK-SRC2K/LLRF` — Live Load Reduction Factor（活載重折減係數）<a id="design-src-aik-src2k-llrf"></a>

> **功能：** 設置活載重折減係數（基于構件支承樓層數/影響面積）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `CALC_RULE` | integer | — `0`=一般設計規範; `1`=中國標准 | 0 | Optional |
| `APPLIED_COMP` | Array [string] | 選擇適用分量 | ["AXIAL"] | Optional |
| `LIVE_LOAD_CASES` | Array [string] | 活載重狀況名稱（使用者自訂列表） |  | Optional |
| `REDUCTION_DATA` | Array [object] | 活載重折減係數表格資料 |  | **Required** |
| └ `STORY` | string | 樓層名稱 |  | **Required** |
| └ `XMIN` | number | X 最小座標 | 0 | Optional |
| └ `XMAX` | number | X 最大座標 | 0 | Optional |
| └ `YMIN` | number | Y 最小座標 | 0 | Optional |
| └ `YMAX` | number | Y 最大座標 | 0 | Optional |
| └ `RANGE_MAX` | number | 區間最大值（僅 General Design Code）— 選填值 11 個：`1` ~ `0.5` | 1 | Optional |
| └ `RANGE_MIN` | number | 區間最小值（僅 General Design Code）— 選填值 11 個：`1` ~ `0.5` | 0.5 | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 5. `DESIGN/SRC/AIK-SRC2K/LCTB` — Load Contribution for Nonlinear Load Case（非線性載重狀況載重貢獻）<a id="design-src-aik-src2k-lctb"></a>

> **功能：** 設置非線性載重狀況的載重貢獻（Load Contribution）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `NAME` | string | 載重貢獻名稱 |  | **Required** |
| `DESC` | string | 說明 |  | Optional |
| `BASE_ITEM` | Array [object] | 載重貢獻項 |  | **Required** |
| └ `FACTOR` | number | 係數 |  | **Required** |
| └ `LOAD_CASE_NAME` | string | 載重狀況名稱 |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 6. `DESIGN/SRC/AIK-SRC2K/LENG` — Unbraced Length (L, Lb)（無支撐長度）<a id="design-src-aik-src2k-leng"></a>

> **功能：** 設置各構件的無支撐長度（Ly, Lz, Lb）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `LY` | number | 無支撐長度 Ly | 0 | Optional |
| `LZ` | number | 無支撐長度 Lz | 0 | Optional |
| `LB` | number | 側向無支撐長度 | 0 | Optional |
| `bNOTUSE` | boolean | 不考慮側向無支撐長度 | false | Optional |
| `LT` | number | 扭轉無支撐長度 | 0 | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 7. `DESIGN/SRC/AIK-SRC2K/KFAC` — Effective Length Factor (K)（有效長度係數）<a id="design-src-aik-src2k-kfac"></a>

> **功能：** 設置各構件的有效長度係數（Ky, Kz）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `Ky` | number | Ky | 1 | Optional |
| `Kz` | number | Kz | 1 | Optional |
| `Kt` | number | Kt | 1 | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 8. `DESIGN/SRC/AIK-SRC2K/LTSR` — Limiting Slenderness Ratio（細長比限值）<a id="design-src-aik-src2k-ltsr"></a>

> **功能：** 設置各構件的受壓/受拉細長比限值。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `bNOTCHECK` | boolean | 不檢核細長比 | false | Optional |
| `COMP` | number | 受壓構件細長比限值 |  | **Required** |
| `TENS` | number | 受拉構件細長比限值 |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 9. `DESIGN/SRC/AIK-SRC2K/CMFT` — Equivalent Moment Correction Factor(Cm)（等效彎矩修正係數）<a id="design-src-aik-src2k-cmft"></a>

> **功能：** 設置各構件的等效彎矩修正係數（Cm）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `OPT_AUTO` | boolean | 自動計算 | false | Optional |
| `CMY` | number | CMy | 0 | Optional |
| `CMZ` | number | CMz | 0 | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 10. `DESIGN/SRC/AIK-SRC2K/FMAG` — Moment Magnifier(B1/Delta_b, B2/Delta_s)（彎矩放大係數）<a id="design-src-aik-src2k-fmag"></a>

> **功能：** 設置各構件的彎矩放大係數（B1/δb, B2/δs）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `B1Y_DELTA_BY` | number | B1y - Δby（1 階彎矩 Y） | 1 | Optional |
| `B1Z_DELTA_BZ` | number | B1z - Δbz（1 階彎矩 Z） | 1 | Optional |
| `B2Y_DELTA_SY` | number | B2y - Δsy（2 階彎矩 Y） | 1 | Optional |
| `B2Z_DELTA_SZ` | number | B2z - Δsz（2 階彎矩 Z） | 1 | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 11. `DESIGN/SRC/AIK-SRC2K/MLLR` — Modify Live Load Reduction Factor（修改活載重折減係數）<a id="design-src-aik-src2k-mllr"></a>

> **功能：** 修改各構件的活載重折減係數。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `FACTOR` | number | 折減係數 | 1 | Optional |
| `COMPONENTS` | object | 適用分量 |  | Optional |
| └ `AXIAL` | boolean | 軸力 | false | Optional |
| └ `MOMENT` | boolean | 彎矩 | false | Optional |
| └ `SHEAR` | boolean | 剪力 | false | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 12. `DESIGN/SRC/AIK-SRC2K/SUEQ` — Scale up Factor for Earthquake（地震放大係數）<a id="design-src-aik-src2k-sueq"></a>

> **功能：** 設置地震載重的放大係數。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `LC_AXIAL` | number | 載重狀況 - 軸力放大係數 | 1 | Optional |
| `LC_MOMENT` | number | 載重狀況 - 彎矩放大係數 | 1 | Optional |
| `LC_SHEAR` | number | 載重狀況 - 剪力放大係數 | 1 | Optional |
| `LCOM_AXIAL` | number | 載重組合 - 軸力放大係數 | 1 | Optional |
| `LCOM_MOMENT` | number | 載重組合 - 彎矩放大係數 | 1 | Optional |
| `LCOM_SHEAR` | number | 載重組合 - 剪力放大係數 | 1 | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 13. `DESIGN/SRC/AIK-SRC2K/MBTP` — Modify Member Type（修改構件類型）<a id="design-src-aik-src2k-mbtp"></a>

> **功能：** 修改構件的設計類型（梁/柱等）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `TYPE` | string | 構件類型 — `COLUMN`=柱; `BEAM`=梁; `BRACE`=支撐 |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 14. `DESIGN/SRC/AIK-SRC2K/EQCT` — Seismic Load Combination Type（地震載重組合類型）<a id="design-src-aik-src2k-eqct"></a>

> **功能：** 設置地震載重組合類型。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `TYPE` | string | 構件類型指定 — `Special Seismic Loads`=特殊地震載重; `Vertical Seismic Forces`=豎向地震作用 |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 15. `DESIGN/SRC/AIK-SRC2K/BC-ANAL` — SRC Beam Checking Perform（執行 SRC 梁檢核）<a id="design-src-aik-src2k-bc-anal"></a>

> **功能：** 執行 SRC 梁檢核（設計計算）。僅限 POST 的動作。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `PERFORM_TYPE` | string | 選擇設計計算物件類型。ELEMS：按單元編號，SECTIONS：按斷面編號，ALL：全部單元。— `ALL`=全部單元; `ELEMS`=按單元編號; `SECTIONS`=按斷面編號 | ALL | Optional |
| `ELEMS` | object | 輸入單元編號。 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定 ID |  | Optional |
| └ `TO` | string | 指定 ID 範圍（例：'1to160'） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `SECTIONS` | Array [integer] | 輸入斷面編號。 |  | Optional |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 16. `DESIGN/SRC/AIK-SRC2K/BC-TABLE` — SRC Beam Checking Table（SRC 梁檢核表格）<a id="design-src-aik-src2k-bc-table"></a>

> **功能：** 查詢 SRC 梁檢核結果表格（HEAD/DATA）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `TABLE_TYPE` | string | 結果表類型 — 選填值：`MEMB`, `PROP` |  | **Required** |
| `ELEMS` | object | 輸入單元編號。 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定單元 ID |  | Optional |
| └ `TO` | string | 指定單元 ID 範圍（例："1to160"） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `SECTIONS` | Array [integer] | 表格中包含的斷面編號列表。 |  | Optional |
| `PRI_SORT` | integer | 按構件輸出時的排序基准（斷面編號或構件編號）— `0`=SECT; `1`=MEMB | 1 | Optional |
| `RESULT` | integer | 按檢核狀態篩選結果 — `0`=全部; `1`=OK; `2`=NG | 0 | Optional |
| `TABLE_NAME` | string | 結果表標題 | SRC Checking Result | Optional |
| `EXPORT_PATH` | string | 結果表保存路徑 |  | Optional |
| `UNIT` | object | 結果單位設置 | System | Optional |
| └ `FORCE` | string | 力單位 |  | Optional |
| └ `DIST` | string | 長度/距離單位 |  | Optional |
| └ `HEAT` | string | 熱量單位 |  | Optional |
| └ `TEMP` | string | 溫度單位 |  | Optional |
| `STYLES` | object | 結果數字格式 | System | Optional |
| └ `FORMAT` | string | 數字格式 — 選填值：`Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | 小數位數 |  | Optional |
| `COMPONENTS` | Array [string] | SRC 檢核結果表組成項 |  | Optional |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 17. `DESIGN/SRC/AIK-SRC2K/BC-REPORT` — SRC Beam Checking Report（SRC 梁檢核報告）<a id="design-src-aik-src2k-bc-report"></a>

> **功能：** 生成/查詢 SRC 梁檢核報告。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `REPORT_TYPE` | string | 報告表類型 — 選填值：`MEMB`, `PROP` |  | **Required** |
| `CURRENT_MODE_MEMB` | string | 按單元報告的輸出模式 — `Graphic`=圖形（JPG 圖像）; `Detail`=詳細（DOC 文檔）; `Summary`=摘要（TXT 文本） |  | **Required** |
| `CURRENT_MODE_PROP` | string | 按特性報告的輸出模式 — `Graphic`=圖形（JPG 圖像）; `Summary`=摘要（TXT 文本） |  | **Required** |
| `ELEMS` | object | 輸入單元編號。 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定 ID |  | Optional |
| └ `TO` | string | 指定 ID 範圍（例：'1to160'） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `SECTIONS` | Array [integer] | 報告中包含的斷面編號列表。 |  | Optional |
| `DETAIL_POSITIONS` | object | 詳細報告輸出位置 |  | Optional |
| └ `END_I` | boolean | 包含 I 端位置 | true | Optional |
| └ `MID` | boolean | 包含中部位置 | false | Optional |
| └ `END_J` | boolean | 包含 J 端位置 | false | Optional |
| `EXPORT_PATH` | string | 保存報告檔案的目錄路徑 |  | **Required** |
| `OUTPUT_NAME` | string | 輸出檔案的基本名稱。單元有多個時，檔案名前會加上序號和單元編號（例：001_E859_filename.jpg, 002_E1_filename.jpg）。 |  | **Required** |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 18. `DESIGN/SRC/AIK-SRC2K/CC-ANAL` — SRC Column Checking Perform（執行 SRC 柱檢核）<a id="design-src-aik-src2k-cc-anal"></a>

> **功能：** 執行 SRC 柱檢核（設計計算）。僅限 POST 的動作。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `PERFORM_TYPE` | string | 選擇設計計算物件類型。ELEMS：按單元編號，SECTIONS：按斷面編號，ALL：全部單元。— `ALL`=全部單元; `ELEMS`=按單元編號; `SECTIONS`=按斷面編號 | ALL | Optional |
| `ELEMS` | object | 輸入單元編號。 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定 ID |  | Optional |
| └ `TO` | string | 指定 ID 範圍（例：'1to160'） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `SECTIONS` | Array [integer] | 輸入斷面編號。 |  | Optional |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 19. `DESIGN/SRC/AIK-SRC2K/CC-TABLE` — SRC Column Checking Table（SRC 柱檢核表格）<a id="design-src-aik-src2k-cc-table"></a>

> **功能：** 查詢 SRC 柱檢核結果表格（HEAD/DATA）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `TABLE_TYPE` | string | 結果表類型 — 選填值：`MEMB`, `PROP` |  | **Required** |
| `ELEMS` | object | 輸入單元編號。 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定單元 ID |  | Optional |
| └ `TO` | string | 指定單元 ID 範圍（例："1to160"） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `SECTIONS` | Array [integer] | 表格中包含的斷面特性編號列表。 |  | Optional |
| `PRI_SORT` | integer | 按構件輸出時的排序基准（斷面編號或構件編號）— `0`=SECT; `1`=MEMB | 1 | Optional |
| `RESULT` | integer | 按檢核狀態篩選結果 — `0`=全部; `1`=OK; `2`=NG | 0 | Optional |
| `TABLE_NAME` | string | 結果表標題 | SRC Column Checking Result | Optional |
| `EXPORT_PATH` | string | 結果表保存路徑 |  | Optional |
| `UNIT` | object | 結果單位設置 | System | Optional |
| └ `FORCE` | string | 力單位 |  | Optional |
| └ `DIST` | string | 長度/距離單位 |  | Optional |
| └ `HEAT` | string | 熱量單位 |  | Optional |
| └ `TEMP` | string | 溫度單位 |  | Optional |
| `STYLES` | object | 結果數字格式 | System | Optional |
| └ `FORMAT` | string | 數字格式 — 選填值：`Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | 小數位數 |  | Optional |
| `COMPONENTS` | Array [string] | SRC 柱檢核結果表組成項（SSRC79 方式）。不包含 SEL。 |  | Optional |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 20. `DESIGN/SRC/AIK-SRC2K/CC-REPORT` — SRC Column Checking Report（SRC 柱檢核報告）<a id="design-src-aik-src2k-cc-report"></a>

> **功能：** 生成/查詢 SRC 柱檢核報告。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `REPORT_TYPE` | string | 報告表類型 — 選填值：`MEMB`, `PROP` |  | **Required** |
| `CURRENT_MODE_MEMB` | string | 按單元報告的輸出模式 — `Graphic`=圖形（JPG 圖像）; `Detail`=詳細（DOC 文檔）; `Summary`=摘要（TXT 文本） |  | **Required** |
| `CURRENT_MODE_PROP` | string | 按特性報告的輸出模式 — `Graphic`=圖形（JPG 圖像）; `Summary`=摘要（TXT 文本） |  | **Required** |
| `ELEMS` | object | 輸入單元編號。 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定 ID |  | Optional |
| └ `TO` | string | 指定 ID 範圍（例：'1to160'） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `SECTIONS` | Array [integer] | 報告中包含的斷面編號列表。 |  | Optional |
| `EXPORT_PATH` | string | 保存報告檔案的目錄路徑 |  | **Required** |
| `OUTPUT_NAME` | string | 輸出檔案的基本名稱。單元有多個時，檔案名前會加上序號和單元編號（例：001_E100_filename.jpg, 002_E865_filename.jpg）。 |  | **Required** |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 21. `DESIGN/SRC/AIK-SRC2K/OCHECK` — SRC Optimal Design（SRC 優化設計）<a id="design-src-aik-src2k-ocheck"></a>

> **功能：** 執行 SRC 優化設計（Optimal Design）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `SECT_LIST` | Array [object] | 斷面列表及設計標准（SRC）。每項對應一個斷面編號及其設計標准（僅用于 POST 輸入）。 |  | **Required** |
| └ `SECT_NO` | integer | 斷面編號（輸入）。 |  | **Required** |
| └ `SECT_DB` | string | 設計標准 - 斷面 DB — `BUILT`=BUILT（焊接斷面）; `KS21`=KS21（韓國工業標准軋製斷面）; `USER`=USER（使用者自訂斷面） |  | **Required** |
| └ `ALLOW` | number | 設計標准 - 允許值 | 1 | Optional |
| └ `D1` | number | 設計標准 - D1 | 0 | Optional |
| └ `D2` | number | 設計標准 - D2 | 0 | Optional |
| └ `D3` | number | 設計標准 - D3 | 0 | Optional |
| └ `D4` | number | 設計標准 - D4 | 0 | Optional |
| └ `D5` | number | 設計標准 - D5 | 0 | Optional |
| └ `D6` | number | 設計標准 - D6 | 0 | Optional |
| `ANALYSIS_OPT` | object | 分析選項 - 重新分析疊代次數 |  | Optional |
| └ `ANAL_TIME` | integer | 重新分析疊代次數（最大 10）。不重新分析、僅選定斷面時設為 0。 | 1 | Optional |
| `PLATE_THICKNESS` | Array [number] | BUILT 斷面的板厚列表（最多 50 個） |  | Optional |
| `COLUMN_DESIGN` | object | 用于柱構件優化設計的柱設計設置 |  | Optional |
| └ `APPLIED_FORCES` | integer | 柱設計采用的內力·彎矩方法 — `0`=軸力及彎矩; `1`=僅軸力 | 0 | Optional |
| └ `JOINT_METHOD` | integer | 組合柱拼接連接方法 — `0`=Internal Const（內側固定，向外側擴展）; `1`=External Const（外側固定，內側調整） | 1 | Optional |
| `USER_DEFINED_SECT` | Array [object] | 使用者自訂斷面資料庫。每行以 No、形狀、尺寸 D1~D6 定義斷面。 |  | **Required** |
| └ `NO` | integer | 斷面編號 |  | **Required** |
| └ `SHAPE` | string | 斷面形狀（L, C, H, T, B, P, SR, SB, 2L, 2C） |  | **Required** |
| └ `D1` | number |  | 0 | Optional |
| └ `D2` | number |  | 0 | Optional |
| └ `D3` | number |  | 0 | Optional |
| └ `D4` | number |  | 0 | Optional |
| └ `D5` | number |  | 0 | Optional |
| └ `D6` | number |  | 0 | Optional |
| `OUTPUT` | object | 優化設計結果輸出選項（可同時選擇多個） |  | **Required** |
| └ `GRAPH_MAX_RATIO` | boolean | 輸出最大比值圖表 | true | Optional |
| └ `GRAPH_AVG_RATIO` | boolean | 輸出平均比值圖表 | true | Optional |
| └ `GRAPH_WEIGHT` | boolean | 輸出重量圖表 | true | Optional |
| └ `GRAPH_WEIGHT_SUM` | boolean | 輸出重量合計圖表 | true | Optional |
| └ `GRAPH_WEIGHT_RATIO` | boolean | 輸出重量比圖表 | true | Optional |
| └ `TEXT_REPORT` | boolean | 將結果以文本報告輸出到畫面及檔案 | true | Optional |
| └ `MODEL_UPDATE` | boolean | 將所選的最優斷面應用到模型 | true | Optional |
| └ `EXPORT_PATH` | string | 保存報告輸出的檔案路徑 |  | **Required** |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 22. `DESIGN/SRC/AIK-SRC2K/TABLE` — SRC Beam Design Forces（SRC 梁設計內力）<a id="design-src-aik-src2k-table-src-beam-design-forces"></a>

> **功能：** 查詢 SRC 梁設計內力（Design Forces）表格。URI 為 `TABLE` 共用，通過 `TABLE_TYPE`=`SRCBEAMDESIGNFORCES` 區分。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `TABLE_NAME` | string | 結果表標題 |  | Optional |
| `TABLE_TYPE` | string | 結果表類型 — 選填值：`SRCBEAMDESIGNFORCES` |  | **Required** |
| `EXPORT_PATH` | string | 結果表保存路徑 |  | Optional |
| `UNIT` | object | 結果單位設置 | System | Optional |
| └ `FORCE` | string | 力單位 |  | Optional |
| └ `DIST` | string | 長度/距離單位 |  | Optional |
| └ `HEAT` | string | 熱量單位 |  | Optional |
| └ `TEMP` | string | 溫度單位 |  | Optional |
| `STYLES` | object | 結果數字格式 | System | Optional |
| └ `FORMAT` | string | 數字格式 — 選填值：`Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | 小數位數 |  | Optional |
| `COMPONENTS` | Array [string] | 結果表組成項 |  | Optional |
| `NODE_ELEMS` | object | 輸入節點/單元編號 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定 ID |  | Optional |
| └ `TO` | string | 指定 ID 範圍（例：'1to160'） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `PARTS` | Array [string] | 單元位置編號 | ["All"] | Optional |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 23. `DESIGN/SRC/AIK-SRC2K/TABLE` — SRC Column Design Forces（SRC 柱設計內力）<a id="design-src-aik-src2k-table-src-column-design-forces"></a>

> **功能：** 查詢 SRC 柱設計內力（Design Forces）表格。URI 為 `TABLE` 共用，通過 `TABLE_TYPE`=`SRCCOLUMNDESIGNFORCES` 區分。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `TABLE_NAME` | string | 結果表標題 |  | Optional |
| `TABLE_TYPE` | string | 結果表類型 — 選填值：`SRCCOLUMNDESIGNFORCES` |  | **Required** |
| `EXPORT_PATH` | string | 結果表保存路徑 |  | Optional |
| `UNIT` | object | 結果單位設置 | System | Optional |
| └ `FORCE` | string | 力單位 |  | Optional |
| └ `DIST` | string | 長度/距離單位 |  | Optional |
| └ `HEAT` | string | 熱量單位 |  | Optional |
| └ `TEMP` | string | 溫度單位 |  | Optional |
| `STYLES` | object | 結果數字格式 | System | Optional |
| └ `FORMAT` | string | 數字格式 — 選填值：`Default`, `Fixed`, `Scientific`, `General` |  | Optional |
| └ `PLACE` | integer | 小數位數 |  | Optional |
| `COMPONENTS` | Array [string] | 結果表組成項 |  | Optional |
| `NODE_ELEMS` | object | 輸入節點/單元編號 |  | Optional |
| └ `KEYS` | Array [integer] | 逐個指定 ID |  | Optional |
| └ `TO` | string | 指定 ID 範圍（例：'1to160'） |  | Optional |
| └ `STRUCTURE_GROUP_NAME` | string | 指定結構群組名稱 |  | Optional |
| `PARTS` | Array [string] | 單元位置編號 | ["All"] | Optional |

> 上述字段位于 `"Argument"` 物件之下。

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

### Python 範例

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

## 24. `DESIGN/SRC/AIK-SRC2K/MATD` — Modify SRC Material（修改 SRC 材料）<a id="design-src-aik-src2k-matd"></a>

> **功能：** 修改 SRC 材料（混凝土/鋼材等級）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `STEEL` | object | 選擇鋼材材料。 |  | **Required** |
| └ `CODE` | string | 鋼材材料規範類型。— `None`=無; `Standard`=標准 |  | **Required** |
| └ `STANDARD_CODE` | string | CODE 為 Standard 時的鋼材標准規範。目前僅支持 KS22(S)。— `KS22(S)`=KS22(S) |  | **Required** |
| └ `GRADE` | string | CODE 為 Standard 時的鋼材等級。— `SS235`=SS235; `SS275`=SS275; `SS315`=SS315; `SS410`=SS410; `SS450`=SS450; `SS550`=SS550; `SM275`=SM275; `SM355`=SM355; `SM420`=SM420; `SM460`=SM460; `SM275TMC`=SM275TMC; `SM355TMC`=SM355TMC …（共 68 個） |  | **Required** |
| └ `NAME` | string | CODE 為 None 時的使用者自訂鋼材名稱。 |  | **Required** |
| └ `ES` | number | 彈性模量。CODE 為 None 時由使用者輸入，CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `FU` | number | 抗拉強度。CODE 為 None 時由使用者輸入，CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `FY` | number | CODE=None 時的降伏強度。 |  | **Required** |
| └ `FY1` | number | 降伏強度 Fy1。CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `FY2` | number | 降伏強度 Fy2。CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `FY3` | number | 降伏強度 Fy3。CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `FY4` | number | 降伏強度 Fy4。CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `FY5` | number | 降伏強度 Fy5。CODE 為 Standard 時自動輸入。 |  | Optional |
| `CONCRETE` | object | 選擇混凝土材料。 |  | **Required** |
| └ `CODE` | string | 混凝土材料規範類型。— `None`=無; `Standard`=標准 |  | **Required** |
| └ `STANDARD_CODE` | string | CODE 為 Standard 時的混凝土標准規範。目前僅支持 KS19(RC)。— `KS19(RC)`=KS19(RC) |  | **Required** |
| └ `NAME` | string | CODE 為 None 時的使用者自訂混凝土材料名稱。 |  | **Required** |
| └ `GRADE` | string | CODE 為 Standard 時的混凝土等級。— `C15`=C15; `C18`=C18; `C21`=C21; `C24`=C24; `C27`=C27; `C30`=C30; `C35`=C35; `C40`=C40; `C45`=C45; `C49`=C49; `C50`=C50; `C55`=C55 …（共 20 個） |  | **Required** |
| └ `FC` | number | 設計基准抗壓強度。CODE 為 None 時由使用者輸入，CODE 為 Standard 時自動輸入。 |  | Optional |
| `REINFORCEMENT` | object | 選擇鋼筋材料。 |  | **Required** |
| └ `CODE` | string | 鋼筋規範類型。— `None`=無; `Standard`=標准 |  | **Required** |
| └ `STANDARD_CODE` | string | CODE 為 Standard 時的鋼筋標准規範。目前僅支持 KS19(RC)。— `KS19(RC)`=KS19(RC) |  | **Required** |
| └ `MAIN_REBAR_NAME` | string | CODE 為 None 時的使用者自訂主筋名稱。 |  | **Required** |
| └ `MAIN_REBAR_GRADE` | string | CODE 為 Standard 時的主筋等級。— `SD300`=SD300; `SD400`=SD400; `SD500`=SD500; `SD600`=SD600; `SD700`=SD700; `SD400S`=SD400S; `SD500S`=SD500S; `SD600S`=SD600S |  | **Required** |
| └ `FYR` | number | 主筋降伏強度。CODE 為 None 時由使用者輸入，CODE 為 Standard 時自動輸入。 |  | Optional |
| └ `SUB_REBAR_NAME` | string | CODE 為 None 時的使用者自訂輔助鋼筋名稱。 |  | **Required** |
| └ `SUB_REBAR_GRADE` | string | CODE 為 Standard 時的輔助鋼筋等級。— `SD300`=SD300; `SD400`=SD400; `SD500`=SD500; `SD600`=SD600; `SD700`=SD700; `SD400S`=SD400S; `SD500S`=SD500S; `SD600S`=SD600S |  | **Required** |
| └ `FYS` | number | 輔助鋼筋降伏強度。CODE 為 None 時由使用者輸入，CODE 為 Standard 時自動輸入。 |  | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

> ⚠️ **2026-08-27 確認（article id `59471948895129`）：** GET/PUT 回應範例中的 `"CODE"` 值為 `"STANDARD"`（大寫），與 PUT 請求範例·JSON Schema 的 `oneOf`（"Standard"）大小寫不同 — 這是原文自身的矛盾，範例按原文保留。（與第 502 章 MATD 相同的模式。）

### Python 範例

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

## 25. `DESIGN/SRC/AIK-SRC2K/MCRD` — Modify SRC Column Section Data（修改 SRC 柱斷面資料）<a id="design-src-aik-src2k-mcrd"></a>

> **功能：** 修改 SRC 柱斷面資料（內置型鋼佈置等）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `MAIN_BAR` | object | 主筋資料。 |  | **Required** |
| └ `USE_REBAR_SPACE` | boolean | 自動計算的鋼筋間距。 | true | Optional |
| └ `REBAR_SPACE` | number | 主筋間距。USE_REBAR_SPACE 為 false 時使用。 | 0 | Optional |
| └ `NUM` | integer | 主筋總根數。必須為 4 的倍數。 |  | **Required** |
| └ `NAME` | string | 主筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ `ROW` | integer | 矩形斷面的鋼筋列數。必須為 2 的倍數。 |  | **Required** |
| └ `DO` | number | 混凝土保護層 / 中心距 d0。 |  | **Required** |
| `SHEAR_BAR` | object | 箍筋/拉筋資料。 |  | **Required** |
| └ `NAME` | string | 箍筋/拉筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ `DIST` | number | 箍筋/拉筋間距。USE_REBAR_SPACE 為 false 時使用。 |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 26. `DESIGN/SRC/AIK-SRC2K/MEMB` — Member Assignment（構件分配）<a id="design-src-aik-src2k-memb"></a>

> **功能：** 管理設計構件（單元→構件）分配。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `AELEM` | Array [integer] | 單元列表 |  | **Required** |
| `bREVERSE` | boolean | 反轉構件軸方向 | false | Optional |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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

## 27. `DESIGN/SRC/AIK-SRC2K/MRBD` — Modify SRC Beam Section Data（修改 SRC 梁斷面資料）<a id="design-src-aik-src2k-mrbd"></a>

> **功能：** 修改 SRC 梁斷面資料（內置型鋼/鋼筋佈置等）。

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

### 參數

| Key | 類型 | 說明 | 預設值 | 必填 |
|-----|------|------|--------|------|
| `BAR_SECTOR_I` | object | I 端斷面鋼筋佈置。 |  | Optional |
| └ `TOP` | object | 上部鋼筋佈置。 |  | **Required** |
| └ └ `LAYER1` | object | 上部鋼筋第 1 排。 |  | **Required** |
| └ └ └ `NAME` | string | 上部鋼筋第 1 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 上部鋼筋第 1 排的鋼筋根數。 |  | **Required** |
| └ └ `LAYER2` | object | 上部鋼筋第 2 排。 |  | Optional |
| └ └ └ `NAME` | string | 上部鋼筋第 2 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 上部鋼筋第 2 排的鋼筋根數。 |  | **Required** |
| └ `BOT` | object | 下部鋼筋佈置。 |  | **Required** |
| └ └ `LAYER1` | object | 下部鋼筋第 1 排。 |  | **Required** |
| └ └ └ `NAME` | string | 下部鋼筋第 1 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 下部鋼筋第 1 排的鋼筋根數。 |  | **Required** |
| └ └ `LAYER2` | object | 下部鋼筋第 2 排。 |  | Optional |
| └ └ └ `NAME` | string | 下部鋼筋第 2 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 下部鋼筋第 2 排的鋼筋根數。 |  | **Required** |
| └ `STIRRUP_SPACE` | number | I 端斷面箍筋間距。 |  | **Required** |
| └ `STIRRUP_NUM` | integer | I 端斷面箍筋組數。 | 2 | Optional |
| `BAR_SECTOR_M` | object | M 斷面鋼筋佈置。 |  | Optional |
| └ `TOP` | object | 上部鋼筋佈置。 |  | **Required** |
| └ └ `LAYER1` | object | 上部鋼筋第 1 排。 |  | **Required** |
| └ └ └ `NAME` | string | 上部鋼筋第 1 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 上部鋼筋第 1 排的鋼筋根數。 |  | **Required** |
| └ └ `LAYER2` | object | 上部鋼筋第 2 排。 |  | Optional |
| └ └ └ `NAME` | string | 上部鋼筋第 2 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 上部鋼筋第 2 排的鋼筋根數。 |  | **Required** |
| └ `BOT` | object | 下部鋼筋佈置。 |  | **Required** |
| └ └ `LAYER1` | object | 下部鋼筋第 1 排。 |  | **Required** |
| └ └ └ `NAME` | string | 下部鋼筋第 1 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 下部鋼筋第 1 排的鋼筋根數。 |  | **Required** |
| └ └ `LAYER2` | object | 下部鋼筋第 2 排。 |  | Optional |
| └ └ └ `NAME` | string | 下部鋼筋第 2 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 下部鋼筋第 2 排的鋼筋根數。 |  | **Required** |
| └ `STIRRUP_SPACE` | number | M 斷面箍筋間距。 |  | **Required** |
| └ `STIRRUP_NUM` | integer | M 斷面箍筋組數。 | 2 | Optional |
| `BAR_SECTOR_J` | object | J 端斷面鋼筋佈置。 |  | Optional |
| └ `TOP` | object | 上部鋼筋佈置。 |  | **Required** |
| └ └ `LAYER1` | object | 上部鋼筋第 1 排。 |  | **Required** |
| └ └ └ `NAME` | string | 上部鋼筋第 1 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 上部鋼筋第 1 排的鋼筋根數。 |  | **Required** |
| └ └ `LAYER2` | object | 上部鋼筋第 2 排。 |  | Optional |
| └ └ └ `NAME` | string | 上部鋼筋第 2 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 上部鋼筋第 2 排的鋼筋根數。 |  | **Required** |
| └ `BOT` | object | 下部鋼筋佈置。 |  | **Required** |
| └ └ `LAYER1` | object | 下部鋼筋第 1 排。 |  | **Required** |
| └ └ └ `NAME` | string | 下部鋼筋第 1 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 下部鋼筋第 1 排的鋼筋根數。 |  | **Required** |
| └ └ `LAYER2` | object | 下部鋼筋第 2 排。 |  | Optional |
| └ └ └ `NAME` | string | 下部鋼筋第 2 排的鋼筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |
| └ └ └ `NUM` | integer | 下部鋼筋第 2 排的鋼筋根數。 |  | **Required** |
| └ `STIRRUP_SPACE` | number | J 端斷面箍筋間距。 |  | **Required** |
| └ `STIRRUP_NUM` | integer | J 端斷面箍筋組數。 | 2 | Optional |
| `DT` | number | 上部鋼筋保護層厚度。 |  | **Required** |
| `DB` | number | 下部鋼筋保護層厚度。 |  | **Required** |
| `SHEAR_BAR` | string | 箍筋規格。 — `D4`=D4; `D5`=D5; `D6`=D6; `D7`=D7; `D8`=D8; `D10`=D10; `D13`=D13; `D16`=D16; `D19`=D19; `D22`=D22; `D25`=D25; `D29`=D29 …（共 19 個） |  | **Required** |

> 上述字段位于 `"Assign"` 物件的各 ID 鍵（例：`"1"`）之下。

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

### Python 範例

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
