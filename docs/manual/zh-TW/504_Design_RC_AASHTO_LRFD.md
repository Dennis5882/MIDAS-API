# 504. Design Code – RC AASHTO-LRFD24 / LRFD20（橋梁鋼筋混凝土設計）

> **非官方參考譯文**，原文為 [504_Design_RC_AASHTO_LRFD.md](../504_Design_RC_AASHTO_LRFD.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **範例 Base URL (MIDAS Civil NX)** `https://moa-engineers.midasit.com:443/civil`  
> **認證請求頭** `MAPI-Key: <발급된 키>`  
> **官方子目錄** [AASHTO-LRFD24 RC](https://support.midasuser.com/hc/en-us/articles/64738422777881) · [AASHTO-LRFD20 RC](https://support.midasuser.com/hc/en-us/articles/64738411036185)

涵蓋 AASHTO-LRFD24 和 LRFD20 橋梁鋼筋混凝土（RC）設計的**各規範 50 節和通用 DRC 1 節**。各規範節中包含兩個版本的 Input URI，包括通用 DRC 在內的唯一 URI 共 **101 個**。

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/<CODE>`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/<CODE>`
- **設計規範選擇** `{base url}/DESIGN/RC/DRC`

設置請求使用 `"Assign"` 物件，執行設計·檢核、結果表、報告請求使用 `"Argument"` 物件。兩個版本通用的表和 Schema 只列出一次，請求或回應範例不同的節中標註了版本。

---

## Endpoint 列表（51 節）<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
| --- | --- | --- | --- |
| 0 | [`DRC`](#design-rc-drc) | 設置或查詢項目的 RC 設計規範（AASHTO-LRFD24 或 AASHTO-LRFD20）。 | GET · PUT · DELETE |
| 1 | [`DCO`](#dco) | 設置 RC 設計規範、耐震特殊規定的適用、地震區、板柱的軸力·彎矩相互作用以及梁的彎矩重分配選項。 | GET · PUT · DELETE |
| 2 | [`DCTL`](#dctl) | 定義框架的設計條件。 | GET · PUT · DELETE |
| 3 | [`LCTB`](#lctb) | 查詢參與非線性載重狀況的載重及係數。 | GET · DELETE |
| 4 | [`SRDF`](#srdf) | 設置適用于受拉·受壓·受剪及受扭的強度折減係數。 | GET · PUT · DELETE |
| 5 | [`SLTC`](#sltc) | 指定短期·長期載重狀況。 | GET · PUT · DELETE |
| 6 | [`LMRR`](#lmrr) | 設置最大配筋率限值。 | GET · PUT · DELETE |
| 7 | [`MATD`](#matd) | 修改 RC 設計使用的混凝土和鋼筋材料。 | GET · PUT · DELETE |
| 8 | [`MBTP`](#mbtp) | 修改指定單元的構件類型。 | POST · GET · PUT · DELETE |
| 9 | [`MEMB`](#memb) | 管理 RC 設計物件單元的構件分配。 | POST · GET · PUT · DELETE |
| 10 | [`OPE_MEMB`](#ope_memb) | 將設計物件單元自動分配為 RC 構件。 | POST |
| 11 | [`LENG`](#leng) | 指定各構件的無支撐長度 L 和 Lb。 | POST · GET · PUT · DELETE |
| 12 | [`KFAC`](#kfac) | 指定各構件的有效長度係數 K。 | POST · GET · PUT · DELETE |
| 13 | [`CMFT`](#cmft) | 指定各構件的彎矩係數 Cm。 | POST · GET · PUT · DELETE |
| 14 | [`FMAG`](#fmag) | 指定各構件的彎矩放大係數 B1/δb 和 B2/δs。 | POST · GET · PUT · DELETE |
| 15 | [`LTSR`](#ltsr) | 設置各構件的細長比限值。 | POST · GET · PUT · DELETE |
| 16 | [`RMFR`](#rmfr) | 指定各構件的反應修正係數 R。 | POST · GET · PUT · DELETE |
| 17 | [`SUFC`](#sufc) | 指定柱的放大係數（Scale-up）。 | POST · GET · PUT · DELETE |
| 18 | [`RDGN`](#rdgn) | 輸入梁·柱斷面的設計用鋼筋資料。 | GET · PUT · DELETE |
| 19 | [`RCHK`](#rchk) | 輸入梁·柱斷面的檢核用鋼筋資料。 | GET · PUT · DELETE |
| 20 | [`REBT`](#rebt) | 輸入柱的一般斷面鋼筋。 | POST · GET · PUT · DELETE |
| 21 | [`RIPB`](#ripb) | 輸入板梁的鋼筋佈置。 | POST · GET · PUT · DELETE |
| 22 | [`RIPC`](#ripc) | 輸入板柱的鋼筋佈置。 | POST · GET · PUT · DELETE |
| 23 | [`PBDD`](#pbdd) | 輸入板梁的設計用資料。 | POST · GET · PUT · DELETE |
| 24 | [`PBDC`](#pbdc) | 輸入板梁的檢核用資料。 | POST · GET · PUT · DELETE |
| 25 | [`PCDD`](#pcdd) | 輸入板柱的設計用資料。 | POST · GET · PUT · DELETE |
| 26 | [`PCDC`](#pcdc) | 輸入板柱的檢核用資料。 | POST · GET · PUT · DELETE |
| 27 | [`BD-ANAL`](#bd-anal) | 執行梁設計。 | POST |
| 28 | [`BD-TABLE`](#bd-table) | 以表格形式返回梁設計結果。 | POST |
| 29 | [`BD-REPORT`](#bd-report) | 將梁設計結果導出為報告檔案。 | POST |
| 30 | [`BC-ANAL`](#bc-anal) | 執行梁檢核。 | POST |
| 31 | [`BC-TABLE`](#bc-table) | 以表格形式返回梁檢核結果。 | POST |
| 32 | [`BC-REPORT`](#bc-report) | 將梁檢核結果導出為報告檔案。 | POST |
| 33 | [`CD-ANAL`](#cd-anal) | 執行柱設計。 | POST |
| 34 | [`CD-TABLE`](#cd-table) | 以表格形式返回柱設計結果。 | POST |
| 35 | [`CD-REPORT`](#cd-report) | 將柱設計結果導出為報告檔案。 | POST |
| 36 | [`CC-ANAL`](#cc-anal) | 執行柱檢核。 | POST |
| 37 | [`CC-TABLE`](#cc-table) | 以表格形式返回柱檢核結果。 | POST |
| 38 | [`CC-REPORT`](#cc-report) | 將柱檢核結果導出為報告檔案。 | POST |
| 39 | [`PBD-ANAL`](#pbd-anal) | 執行板梁設計。 | POST |
| 40 | [`PBD-TABLE`](#pbd-table) | 以表格形式返回板梁設計結果。 | POST |
| 41 | [`PBD-REPORT`](#pbd-report) | 將板梁設計結果導出為報告檔案。 | POST |
| 42 | [`PBC-ANAL`](#pbc-anal) | 執行板梁檢核。 | POST |
| 43 | [`PBC-TABLE`](#pbc-table) | 以表格形式返回板梁檢核結果。 | POST |
| 44 | [`PBC-REPORT`](#pbc-report) | 將板梁檢核結果導出為報告檔案。 | POST |
| 45 | [`PCD-ANAL`](#pcd-anal) | 執行板柱設計。 | POST |
| 46 | [`PCD-TABLE`](#pcd-table) | 以表格形式返回板柱設計結果。 | POST |
| 47 | [`PCD-REPORT`](#pcd-report) | 將板柱設計結果導出為報告檔案。 | POST |
| 48 | [`PCC-ANAL`](#pcc-anal) | 執行板柱檢核。 | POST |
| 49 | [`PCC-TABLE`](#pcc-table) | 以表格形式返回板柱檢核結果。 | POST |
| 50 | [`PCC-REPORT`](#pcc-report) | 將板柱檢核結果導出為報告檔案。 | POST |

---

## 0. `DESIGN/RC/DRC` — Design Code (AASHTO-LRFD24/20)（設計規範）<a id="design-rc-drc"></a>

> **功能** 設置或查詢項目的 RC 設計規範（AASHTO-LRFD24 或 AASHTO-LRFD20）。

KDS 41 20:2022 的選項值請參考 [第 502 章 DRC](.././502_Design_RC_KDS41202022.md#design-rc-drc)。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738171212185) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738214699289)

### Input URI

```
{base url}/DESIGN/RC/DRC
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] LRFD24: RC 設計規範 · AASHTO-LRFD24<br>LRFD20: RC 設計規範 · AASHTO-LRFD20 | `"DGNCODE"` | string | LRFD24: AASHTO-LRFD24<br>LRFD20: AASHTO-LRFD20 | **Required** |

### JSON Schema

下方 JSON Schema 為 LRFD24 原文。LRFD20 的 `DGNCODE` enum 和預設值為 `"AASHTO-LRFD20"`。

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
      "propertyNames": {
        "const": "1"
      },
      "patternProperties": {
        "^[0-9]+$": {
          "title": "RC Design Code",
          "type": "object",
          "required": [
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "RC design code (Design > Design Code Option > Design Code)",
              "default": "AASHTO-LRFD24",
              "enum": [
                "AASHTO-LRFD24"
              ]
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `DCON`

> ⚠️ 兩個 LRFD 版本的回應範例在頂層 Key 中使用 `"DCON"`。KDS 24 14 21:2021 官方回應範例中顯示為 `"DRC"`。

### Request / Response JSON

**LRFD24 請求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24"
    }
  }
}
```

**LRFD24 回應**

```json
{
  "DCON": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24"
    }
  }
}
```

**LRFD20 請求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD20"
    }
  }
}
```

**LRFD20 回應**

```json
{
  "DCON": {
    "1": {
      "DGNCODE": "AASHTO-LRFD20"
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/DRC"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24"
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 1. `DCO` — Design Code Option（設計規範選項）<a id="dco"></a>

> **功能** 設置 RC 設計規範、耐震特殊規定的適用、地震區、板柱的軸力·彎矩相互作用以及梁的彎矩重分配選項。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738163367193) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738252667417)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/DCO`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/DCO`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 單條設置記錄：唯一可接受的鍵為 "1"。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] LRFD24: RC 設計規範 · AASHTO-LRFD24<br>LRFD20: RC 設計規範 · AASHTO-LRFD20 | `"DGNCODE"` | string | - | **Required** |
| 2 | [General] 適用耐震設計特殊規定 | `"SEISMIC_PROV"` | boolean | false | Optional |
| 3 | [General] 選擇地震區 · 地震區 1: 0 · 地震區 2: 1 · 地震區 3: 2 · 地震區 4: 3 | `"SEISMIC_ZONE"` | integer | 0 | Optional |
| 4 | [General] 考慮板柱的軸力-彎矩相互作用 梁的彎矩重分配係數 | `"PLATE_COLUMN_PM"` | boolean | false | Optional |
| 5 | [General] 梁的彎矩重分配係數 · 範圍: 0~1 | `"MOM_REDIST_FACT"` | number | 1 | Optional |

### JSON Schema

下方 JSON Schema 為 LRFD24 原文。LRFD20 的 `DGNCODE` enum 值為 `"AASHTO-LRFD20"`。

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
      "description": "Single settings record: the only accepted key is \"1\".",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "RC Design Code",
          "type": "object",
          "required": [
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "RC Design Code",
              "enum": [
                "AASHTO-LRFD24"
              ]
            },
            "SEISMIC_PROV": {
              "type": "boolean",
              "description": "Apply special provisions for seismic design",
              "default": false
            },
            "SEISMIC_ZONE": {
              "type": "integer",
              "description": "Select Seismic Zone. Used only when SEISMIC_PROV is true. Optional: when omitted the default is kept",
              "enum": [
                0,
                1,
                2,
                3
              ],
              "default": 0
            },
            "PLATE_COLUMN_PM": {
              "type": "boolean",
              "default": false,
              "description": "Consider Axial-Moment Interaction for Plate Column Moment Redistribution Factor for Beam"
            },
            "MOM_REDIST_FACT": {
              "type": "number",
              "exclusiveMinimum": 0,
              "maximum": 1,
              "description": "Moment redistribution factor for beams(0 < value <= 1)",
              "default": 1
            }
          }
        }
      },
      "maxProperties": 1,
      "propertyNames": {
        "const": "1"
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `DCO`

### Request / Response JSON

在 LRFD20 中，將下方 LRFD24 範例的 `DGNCODE` 改為 `"AASHTO-LRFD20"`。

**請求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24",
      "SEISMIC_PROV": true,
      "SEISMIC_ZONE": 1,
      "PLATE_COLUMN_PM": true,
      "MOM_REDIST_FACT": 0.9
    }
  }
}
```

**回應**

```json
{
  "DCO": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24",
      "SEISMIC_PROV": true,
      "SEISMIC_ZONE": 1,
      "PLATE_COLUMN_PM": true,
      "MOM_REDIST_FACT": 0.9
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/DCO"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/DCO

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24",
      "SEISMIC_PROV": true,
      "SEISMIC_ZONE": 1,
      "PLATE_COLUMN_PM": true,
      "MOM_REDIST_FACT": 0.9
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 2. `DCTL` — Definition of Frame（框架定義）<a id="dctl"></a>

> **功能** 定義框架的設計條件。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738159008665) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738241525017)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/DCTL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/DCTL`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 框架 X 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEX"` | string | Unbraced Sway | Optional |
| 2 | [General] 框架 Y 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEY"` | string | Unbraced Sway | Optional |
| 3 | [General] 設計類型 · 3-D："3D" · X-Z 平面："XZ" · Y-Z 平面："YZ" · X-Y 平面："XY" | `"DT"` | string | 3D | Optional |
| 4 | [General] 自動計算有效長度係數 | `"bAUTOKF"` | boolean | false | Optional |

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
      "propertyNames": {
        "const": "1"
      },
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Definition of Frame",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "FRAMEX": {
              "type": "string",
              "description": "X-Direction of Frame",
              "default": "Unbraced Sway",
              "enum": [
                "Unbraced Sway",
                "Braced Non-sway"
              ]
            },
            "FRAMEY": {
              "type": "string",
              "description": "Y-Direction of Frame",
              "default": "Unbraced Sway",
              "enum": [
                "Unbraced Sway",
                "Braced Non-sway"
              ]
            },
            "DT": {
              "type": "string",
              "description": "Design Type",
              "default": "3D",
              "enum": [
                "3D",
                "XZ",
                "YZ",
                "XY"
              ]
            },
            "bAUTOKF": {
              "type": "boolean",
              "description": "Auto calculate effective length factors",
              "default": false
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `DCTL`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XZ"
    }
  }
}
```

**回應**

```json
{
  "DCTL": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XZ"
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/DCTL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/DCTL

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "FRAMEX": "Braced Non-sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": false,
      "DT": "XZ"
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 3. `LCTB` — Load Contribution for Nonlinear Load Case（非線性載重狀況的載重貢獻）<a id="lctb"></a>

> **功能** 查詢參與非線性載重狀況的載重及係數。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738163908633) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738246033049)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/LCTB`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/LCTB`

### Active Methods

`GET` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 載重貢獻名稱 | `"NAME"` | string | - | **Required** |
| 2 | [General] 說明 | `"DESC"` | string |  | Optional |
| 3 | [General] 載重貢獻項 | `"BASE_ITEM"` | array [object] | - | **Required** |
| 3.1 | └ [General] 係數 | `"FACTOR"` | number | - | **Required** |
| 3.2 | └ [General] 載重狀況名稱 | `"LOAD_CASE_NAME"` | string | - | **Required** |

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

### Response HEAD

官方回應範例的頂層 Key。

- `LCTB`

> ⚠️ 兩個版本的官方 Active Methods 只列出 GET 和 DELETE。英文·韓文官方請求範例中包含的 `"Assign"` 請求本文未註明方法，因此下方僅作為範例列出。

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "NAME": "NL_cLCB1",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.25,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.75,
          "LOAD_CASE_NAME": "LL"
        }
      ]
    }
  }
}
```

**回應**

```json
{
  "LCTB": {
    "1": {
      "NAME": "NL-Sum",
      "DESC": "",
      "BASE_ITEM": [
        {
          "FACTOR": 1.0,
          "LOAD_CASE_NAME": "DL"
        },
        {
          "FACTOR": 1.0,
          "LOAD_CASE_NAME": "WS"
        }
      ]
    }
  }
}
```

### Python 範例

使用官方 Active Methods 中的 GET 查詢資料。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/LCTB"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/LCTB

response = requests.get(URI, headers=HEADERS)
response.raise_for_status()
print(response.json())
```


---

## 4. `SRDF` — Strength Reduction Factors（強度折減係數）<a id="srdf"></a>

> **功能** 設置適用于受拉·受壓·受剪及受扭的強度折減係數。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738203377305) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738260337561)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/SRDF`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/SRDF`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 受拉控制 (phi_t) · 最小值: 0 | `"PHI_T"` | number | 0.9 | Optional |
| 2 | [General] 螺旋箍筋構件 (phi_c1) · 最小值: 0 | `"PHI_C1"` | number | 0.75 | Optional |
| 3 | [General] 其他配筋構件 (phi_c2) · 最小值: 0 | `"PHI_C2"` | number | 0.75 | Optional |
| 4 | [General] 受剪和受扭 (phi_v) · 最小值: 0 | `"PHI_V"` | number | 0.9 | Optional |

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
      "propertyNames": {
        "const": "1"
      },
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Strength Reduction Factors",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "PHI_T": {
              "type": "number",
              "description": "For Tensile Control (phi_t). Must not be negative. 0 means the code default (GET returns the effective value); no upper limit is checked",
              "default": 0.9,
              "minimum": 0
            },
            "PHI_C1": {
              "type": "number",
              "description": "For Compressive Control - Member with Spiral Reinforcement (phi_c1). Must not be negative. 0 means the code default (GET returns the effective value); no upper limit is checked",
              "default": 0.75,
              "minimum": 0
            },
            "PHI_C2": {
              "type": "number",
              "description": "For Compressive Control - Other Reinforced Member (phi_c2). Must not be negative. 0 means the code default (GET returns the effective value); no upper limit is checked",
              "default": 0.75,
              "minimum": 0
            },
            "PHI_V": {
              "type": "number",
              "description": "For Shear and Torsion (phi_v). Must not be negative. 0 means the code default (GET returns the effective value); no upper limit is checked",
              "default": 0.9,
              "minimum": 0
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SRDFRC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "PHI_T": 0.8,
      "PHI_C1": 0.65,
      "PHI_C2": 0.6,
      "PHI_V": 0.6
    }
  }
}
```

**回應**

```json
{
  "SRDFRC": {
    "1": {
      "PHI_T": 0.8,
      "PHI_C1": 0.65,
      "PHI_C2": 0.6,
      "PHI_V": 0.6
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/SRDF"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/SRDF

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "PHI_T": 0.8,
      "PHI_C1": 0.65,
      "PHI_C2": 0.6,
      "PHI_V": 0.6
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 5. `SLTC` — Short/Long term Load Case（短期/長期載重狀況）<a id="sltc"></a>

> **功能** 指定短期·長期載重狀況。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738171817625) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738215365913)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/SLTC`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/SLTC`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 單條設置記錄：唯一可接受的鍵為 "1"。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 長期 | `"LONG_TERM_LOADS"` | array [object] | - | Optional |
| 1.1 | └ [General] 載重狀況 | `"LOAD_CASE_NAME"` | string | - | **Required** |
| 2 | [General] 短期 | `"SHORT_TERM_LOADS"` | array [object] | - | Optional |
| 2.1 | └ [General] 載重狀況 | `"LOAD_CASE_NAME"` | string | - | **Required** |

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
      "description": "Single settings record: the only accepted key is \"1\".",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "propertyNames": {
        "const": "1"
      },
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Short/Long term Load Case",
          "type": "object",
          "additionalProperties": false,
          "description": "Every load case of the model is in exactly one of the two dialog lists, Long-term or Short-term. PUT moves the listed load cases to the given list (like the dialog arrows); unlisted load cases keep their term. GET returns both lists. A new model starts with the long-term static load case types in Long-term",
          "properties": {
            "LONG_TERM_LOADS": {
              "type": "array",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "required": [
                  "LOAD_CASE_NAME"
                ],
                "properties": {
                  "LOAD_CASE_NAME": {
                    "type": "string",
                    "minLength": 1,
                    "description": "Name of an existing load case as shown in the dialog lists (static, response spectrum, time history or moving load case). An unknown name, or a name used by load cases of more than one type, rejects the request"
                  }
                }
              },
              "minItems": 1,
              "description": "Load cases to place in the Long-term list. Load cases not listed in either list keep their current term. A load case must not appear in both lists (rejected)"
            },
            "SHORT_TERM_LOADS": {
              "type": "array",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "required": [
                  "LOAD_CASE_NAME"
                ],
                "properties": {
                  "LOAD_CASE_NAME": {
                    "type": "string",
                    "minLength": 1,
                    "description": "Name of an existing load case as shown in the dialog lists (static, response spectrum, time history or moving load case). An unknown name, or a name used by load cases of more than one type, rejects the request"
                  }
                }
              },
              "minItems": 1,
              "description": "Load cases to place in the Short-term list. Load cases not listed in either list keep their current term. A load case must not appear in both lists (rejected)"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SLTC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "LONG_TERM_LOADS": [
        {
          "LOAD_CASE_NAME": "DW"
        }
      ],
      "SHORT_TERM_LOADS": [
        {
          "LOAD_CASE_NAME": "LL"
        }
      ]
    }
  }
}
```

**回應**

```json
{
  "SLTC": {
    "1": {
      "LONG_TERM_LOADS": [
        {
          "LOAD_CASE_NAME": "DC"
        },
        {
          "LOAD_CASE_NAME": "DW"
        }
      ],
      "SHORT_TERM_LOADS": [
        {
          "LOAD_CASE_NAME": "LL"
        },
        {
          "LOAD_CASE_NAME": "WS"
        }
      ]
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/SLTC"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/SLTC

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "LONG_TERM_LOADS": [
        {
          "LOAD_CASE_NAME": "DW"
        }
      ],
      "SHORT_TERM_LOADS": [
        {
          "LOAD_CASE_NAME": "LL"
        }
      ]
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 6. `LMRR` — Limiting Maximum Rebar Ratio（最大配筋率限值）<a id="lmrr"></a>

> **功能** 設置最大配筋率限值。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738173921177) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738260540953)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/LMRR`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/LMRR`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 單條設置記錄：唯一可接受的鍵為 "1"。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 柱的最大配筋率（>= 0）。0 表示使用規範預設值 0.08。不得為負值。0 表示規範預設值 0.08（GET 返回實際生效值）；不檢查上限 · 最小值: 0 | `"RHOC"` | number | 0.08 | Optional |

### JSON Schema

```json
{
  "type": "object",
  "additionalProperties": false,
  "required": [
    "Assign"
  ],
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Single settings record: the only accepted key is \"1\".",
      "minProperties": 1,
      "maxProperties": 1,
      "additionalProperties": false,
      "patternProperties": {
        "^[0-9]+$": {
          "additionalProperties": false,
          "type": "object",
          "properties": {
            "RHOC": {
              "type": "number",
              "description": "Maximum rebar ratio of columns (>= 0). 0 uses the code default of 0.08. Must not be negative. 0 means the code default 0.08 (GET returns the effective value); no upper limit is checked",
              "default": 0.08,
              "minimum": 0
            }
          }
        }
      },
      "propertyNames": {
        "const": "1"
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `LMRR`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "RHOC": 0.06
    }
  }
}
```

**回應**

```json
{
  "LMRR": {
    "1": {
      "RHOC": 0.06
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/LMRR"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/LMRR

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "RHOC": 0.06
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 7. `MATD` — Modify RC Materials（修改 RC 材料）<a id="matd"></a>

> **功能** 修改 RC 設計使用的混凝土和鋼筋材料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738195166233) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738255824921)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/MATD`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/MATD`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是混凝土材料 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 混凝土材料選擇 | `"CONCRETE"` | object | - | **Required** |
| 1.1 | └ [General] 規範 · None · ASTM19(RC) · ASTM(RC) · U.S.C(US)(RC) · U.S.C(SI)(RC) · NMX2023(RC) · NMX2023(MKS)(RC) · NMX NTC-2017(RC) · CSA(RC) · CSA-S6-25(RC) · BS(RC) · EN04(RC) · EN(RC) · NTC08(RC) · NTC12(RC) · NTC18(RC) · UNI(RC) · SS(RC) · GOST-SP(RC) · GOST-SNIP(RC) · JIS(RC) · JIS-Civil(RC) · JTJ023-85(RC) · Q/CR 9300-18(RC) · GB 50917-13(RC) · GB/T10(RC) · GB(RC) · GB-Civil(RC) · TB10092-17(RC) · JTG3362-18(RC) · SI 466(RC) · JTG04(RC) · TB05(RC) · KS19(RC) · KS01(RC) · KS(RC) · KSCE-LSD15(RC) · KS01-Civil(RC) · KS-Civil(RC) · PNS49(RC) · SNI(RC) · TIS(RC) · TIS(MKS)(RC) · IRC(RC) · IRS(RC) · IS(RC) · CNS560-18(RC) · CNS560(RC) · CNS(RC) · AS17(RC) · TMH7(RC) · SP63.2018(RC) · TS(RC) · NBR 6118(RC) · TCVN2018(RC) | `"CODE"` | string | - | **Required** |
| 1.2 | └ [General] 等級 | `"GRADE"` | string | - | Optional |
| 1.3 | └ [當 CODE = "None" 時] 名稱 | `"NAME"` | string | - | **Required** |
| 1.4 | └ [當 CODE = "None" 時] 規定抗壓強度 (fc'\|fck) · 最小值: 0 | `"FC"` | number | - | **Required** |
| 1.5 | └ [當 CODE = "None" 時] 輕質混凝土係數 (Lambda) | `"LIGHTWEIGHT"` | boolean | false | Optional |
| 1.6 | └ [當 CODE = "None" 時] Lambda · 範圍: 0.75~1 | `"LAMBDA"` | number | 1 | Optional |
| 2 | [General] 鋼筋選擇 | `"REBAR"` | object | - | **Required** |
| 2.1 | └ [General] 規範 · None · ASTM19(RC) · ASTM(RC) · U.S.C(US)(RC) · U.S.C(SI)(RC) · NMX2023(RC) · NMX2023(MKS)(RC) · NMX NTC-2017(RC) · CSA(RC) · CSA-S6-25(RC) · BS(RC) · EN04(RC) · EN(RC) · NTC08(RC) · NTC12(RC) · NTC18(RC) · UNI(RC) · SS(RC) · GOST-SP(RC) · GOST-SNIP(RC) · JIS(RC) · JIS-Civil(RC) · JTJ023-85(RC) · Q/CR 9300-18(RC) · GB 50917-13(RC) · GB/T10(RC) · GB(RC) · GB-Civil(RC) · TB10092-17(RC) · JTG3362-18(RC) · SI 466(RC) · JTG04(RC) · TB05(RC) · KS19(RC) · KS01(RC) · KS(RC) · KSCE-LSD15(RC) · KS01-Civil(RC) · KS-Civil(RC) · PNS49(RC) · SNI(RC) · TIS(RC) · TIS(MKS)(RC) · IRC(RC) · IRS(RC) · IS(RC) · CNS560-18(RC) · CNS560(RC) · CNS(RC) · AS17(RC) · TMH7(RC) · SP63.2018(RC) · TS(RC) · NBR 6118(RC) · TCVN2018(RC) | `"CODE"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "None" 時] 主筋（等級 / 名稱） | `"MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "None" 時] Fy · 最小值: 0 | `"FY"` | number | - | **Required** |
| 2.4 | └ [當 CODE = "None" 時] 箍筋（等級 / 名稱） | `"SUB_REBAR"` | string | - | **Required** |
| 2.5 | └ [當 CODE = "None" 時] Fys · 最小值: 0 | `"FYS"` | number | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a concrete material ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Modify Concrete Materials",
          "type": "object",
          "required": [
            "CONCRETE",
            "REBAR"
          ],
          "additionalProperties": false,
          "properties": {
            "CONCRETE": {
              "type": "object",
              "description": "Concrete material selection",
              "additionalProperties": false,
              "required": [
                "CODE"
              ],
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Concrete material DB code from the dialog Code list, or \"None\" for a user-defined concrete",
                  "enum": [
                    "None",
                    "ASTM19(RC)",
                    "ASTM(RC)",
                    "U.S.C(US)(RC)",
                    "U.S.C(SI)(RC)",
                    "NMX2023(RC)",
                    "NMX2023(MKS)(RC)",
                    "NMX NTC-2017(RC)",
                    "CSA(RC)",
                    "CSA-S6-25(RC)",
                    "BS(RC)",
                    "EN04(RC)",
                    "EN(RC)",
                    "NTC08(RC)",
                    "NTC12(RC)",
                    "NTC18(RC)",
                    "UNI(RC)",
                    "SS(RC)",
                    "GOST-SP(RC)",
                    "GOST-SNIP(RC)",
                    "JIS(RC)",
                    "JIS-Civil(RC)",
                    "JTJ023-85(RC)",
                    "Q/CR 9300-18(RC)",
                    "GB 50917-13(RC)",
                    "GB/T10(RC)",
                    "GB(RC)",
                    "GB-Civil(RC)",
                    "TB10092-17(RC)",
                    "JTG3362-18(RC)",
                    "SI 466(RC)",
                    "JTG04(RC)",
                    "TB05(RC)",
                    "KS19(RC)",
                    "KS01(RC)",
                    "KS(RC)",
                    "KSCE-LSD15(RC)",
                    "KS01-Civil(RC)",
                    "KS-Civil(RC)",
                    "PNS49(RC)",
                    "SNI(RC)",
                    "TIS(RC)",
                    "TIS(MKS)(RC)",
                    "IRC(RC)",
                    "IRS(RC)",
                    "IS(RC)",
                    "CNS560-18(RC)",
                    "CNS560(RC)",
                    "CNS(RC)",
                    "AS17(RC)",
                    "TMH7(RC)",
                    "SP63.2018(RC)",
                    "TS(RC)",
                    "NBR 6118(RC)",
                    "TCVN2018(RC)"
                  ]
                },
                "GRADE": {
                  "type": "string",
                  "description": "Concrete grade of CODE (list depends on the code). Required when CODE is not None"
                },
                "NAME": {
                  "type": "string",
                  "description": "User-defined concrete name. Required when CODE is None; it becomes the material name"
                },
                "FC": {
                  "type": "number",
                  "description": "Specified compressive strength (fc'), model stress unit, > 0. Required when CODE is None; ignored when CODE is a DB code (the grade wins)",
                  "exclusiveMinimum": 0
                },
                "LIGHTWEIGHT": {
                  "type": "boolean",
                  "description": "Apply the light weight concrete factor (Lambda)",
                  "default": false
                },
                "LAMBDA": {
                  "type": "number",
                  "description": "Concrete density modification factor lambda (0.75 to 1.0). Used only when LIGHTWEIGHT is true; stored as 1.0 otherwise",
                  "default": 1,
                  "minimum": 0.75,
                  "maximum": 1
                }
              }
            },
            "REBAR": {
              "type": "object",
              "description": "Rebar material selection",
              "additionalProperties": false,
              "required": [
                "CODE"
              ],
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Rebar material DB code from the dialog Code list, or \"None\" for a user-defined rebar",
                  "enum": [
                    "None",
                    "ASTM19(RC)",
                    "ASTM(RC)",
                    "U.S.C(US)(RC)",
                    "U.S.C(SI)(RC)",
                    "NMX2023(RC)",
                    "NMX2023(MKS)(RC)",
                    "NMX NTC-2017(RC)",
                    "CSA(RC)",
                    "CSA-S6-25(RC)",
                    "BS(RC)",
                    "EN04(RC)",
                    "EN(RC)",
                    "NTC08(RC)",
                    "NTC12(RC)",
                    "NTC18(RC)",
                    "UNI(RC)",
                    "SS(RC)",
                    "GOST-SP(RC)",
                    "GOST-SNIP(RC)",
                    "JIS(RC)",
                    "JIS-Civil(RC)",
                    "JTJ023-85(RC)",
                    "Q/CR 9300-18(RC)",
                    "GB 50917-13(RC)",
                    "GB/T10(RC)",
                    "GB(RC)",
                    "GB-Civil(RC)",
                    "TB10092-17(RC)",
                    "JTG3362-18(RC)",
                    "SI 466(RC)",
                    "JTG04(RC)",
                    "TB05(RC)",
                    "KS19(RC)",
                    "KS01(RC)",
                    "KS(RC)",
                    "KSCE-LSD15(RC)",
                    "KS01-Civil(RC)",
                    "KS-Civil(RC)",
                    "PNS49(RC)",
                    "SNI(RC)",
                    "TIS(RC)",
                    "TIS(MKS)(RC)",
                    "IRC(RC)",
                    "IRS(RC)",
                    "IS(RC)",
                    "CNS560-18(RC)",
                    "CNS560(RC)",
                    "CNS(RC)",
                    "AS17(RC)",
                    "TMH7(RC)",
                    "SP63.2018(RC)",
                    "TS(RC)",
                    "NBR 6118(RC)",
                    "TCVN2018(RC)"
                  ]
                },
                "MAIN_REBAR": {
                  "type": "string",
                  "description": "Main rebar grade of CODE, or the user-defined main rebar name when CODE is None"
                },
                "FY": {
                  "type": "number",
                  "description": "Main rebar yield strength fy, model stress unit, > 0. Required when CODE is None; ignored otherwise",
                  "exclusiveMinimum": 0
                },
                "SUB_REBAR": {
                  "type": "string",
                  "description": "Sub (shear / tie) rebar grade of CODE, or the user-defined sub-rebar name when CODE is None"
                },
                "FYS": {
                  "type": "number",
                  "description": "Sub rebar yield strength fys, model stress unit, > 0. Required when CODE is None; ignored otherwise",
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

### Response HEAD

官方回應範例的頂層 Key。

- `MATD`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "CONCRETE": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C4000",
        "LIGHTWEIGHT": false
      },
      "REBAR": {
        "CODE": "ASTM19(RC)",
        "MAIN_REBAR": "Grade 60",
        "SUB_REBAR": "Grade 60"
      }
    },
    "2": {
      "CONCRETE": {
        "CODE": "None",
        "NAME": "C35",
        "FC": 35000,
        "LIGHTWEIGHT": true,
        "LAMBDA": 0.85
      },
      "REBAR": {
        "CODE": "None",
        "MAIN_REBAR": "SD420",
        "SUB_REBAR": "SD420",
        "FY": 420000,
        "FYS": 420000
      }
    }
  }
}
```

**回應**

```json
{
  "MATD": {
    "1": {
      "CONCRETE": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C4000",
        "LIGHTWEIGHT": false
      },
      "REBAR": {
        "CODE": "ASTM19(RC)",
        "MAIN_REBAR": "Grade 60",
        "SUB_REBAR": "Grade 60"
      }
    },
    "2": {
      "CONCRETE": {
        "CODE": "None",
        "NAME": "C35",
        "FC": 35000,
        "LIGHTWEIGHT": true,
        "LAMBDA": 0.85
      },
      "REBAR": {
        "CODE": "None",
        "MAIN_REBAR": "SD420",
        "SUB_REBAR": "SD420",
        "FY": 420000,
        "FYS": 420000
      }
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/MATD"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/MATD

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "CONCRETE": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C4000",
        "LIGHTWEIGHT": false
      },
      "REBAR": {
        "CODE": "ASTM19(RC)",
        "MAIN_REBAR": "Grade 60",
        "SUB_REBAR": "Grade 60"
      }
    },
    "2": {
      "CONCRETE": {
        "CODE": "None",
        "NAME": "C35",
        "FC": 35000,
        "LIGHTWEIGHT": true,
        "LAMBDA": 0.85
      },
      "REBAR": {
        "CODE": "None",
        "MAIN_REBAR": "SD420",
        "SUB_REBAR": "SD420",
        "FY": 420000,
        "FYS": 420000
      }
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 8. `MBTP` — Modify Member Type（修改構件類型）<a id="mbtp"></a>

> **功能** 修改指定單元的構件類型。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738165226777) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738254934041)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/MBTP`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/MBTP`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 構件類型 · 梁: "BEAM" · 柱: "COLUMN" · 支撐: "BRACE" | `"TYPE"` | string | - | **Required** |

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
              "enum": [
                "BEAM",
                "COLUMN",
                "BRACE"
              ]
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `MBTP`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "934": {
      "TYPE": "BRACE"
    },
    "1058": {
      "TYPE": "COLUMN"
    },
    "1059": {
      "TYPE": "COLUMN"
    },
    "1066": {
      "TYPE": "BEAM"
    }
  }
}
```

**回應**

```json
{
  "MBTP": {
    "934": {
      "TYPE": "BRACE"
    },
    "1058": {
      "TYPE": "COLUMN"
    },
    "1059": {
      "TYPE": "COLUMN"
    },
    "1066": {
      "TYPE": "BEAM"
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/MBTP"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/MBTP

payload = json.loads(r'''
{
  "Assign": {
    "934": {
      "TYPE": "BRACE"
    },
    "1058": {
      "TYPE": "COLUMN"
    },
    "1059": {
      "TYPE": "COLUMN"
    },
    "1066": {
      "TYPE": "BEAM"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 9. `MEMB` — Member Assignment（構件分配）<a id="memb"></a>

> **功能** 管理 RC 設計物件單元的構件分配。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738202041497) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738233234201)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/MEMB`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/MEMB`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 單元列表 | `"AELEM"` | array | - | **Required** |
| 2 | [General] 反轉局部方向 | `"bREVERSE"` | boolean | false | Optional |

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
              "description": "Element numbers of the member. Beam or truss elements only",
              "items": {
                "type": "integer",
                "minimum": 1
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

### Response HEAD

官方回應範例的頂層 Key。

- `MEMB`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "AELEM": [
        885,
        888,
        891
      ],
      "bREVERSE": true
    },
    "2": {
      "AELEM": [
        919
      ],
      "bREVERSE": true
    }
  }
}
```

**回應**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [
        860,
        861,
        862,
        863,
        864
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        865,
        866
      ],
      "bREVERSE": false
    },
    "3": {
      "AELEM": [
        1020,
        1021,
        1022
      ],
      "bREVERSE": false
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/MEMB"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/MEMB

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "AELEM": [
        885,
        888,
        891
      ],
      "bREVERSE": true
    },
    "2": {
      "AELEM": [
        919
      ],
      "bREVERSE": true
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 10. `OPE_MEMB` — Auto Member Assignment（自動構件分配）<a id="ope_memb"></a>

> **功能** 將設計物件單元自動分配為 RC 構件。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738188059673) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738252454809)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/OPE_MEMB`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/OPE_MEMB`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 分配類型 · 手動: "MANUAL" · 自動: "AUTO" | `"ASSIGN_TYPE"` | string | - | **Required** |
| 2 | [General] 選擇類型 · 全部: "ALL" · 按選擇: "SELECTION" | `"SELECTION_TYPE"` | string | SELECTION | Optional |
| 3 | [General] 單元列表 | `"ELEM_LIST"` | array | - | Optional |
| 4 | [General] 允許單個單元構成構件 | `"ALLOW_SINGLE"` | boolean | - | **Required** |

### JSON Schema

下方 JSON Schema 說明中出現的規範名稱在 LRFD20 原文中為 `AASHTO-LRFD20`。

```json
{
  "type": "object",
  "description": "Member Assignment (Add/Replace) request schema (POST /DESIGN/RC/AASHTO-LRFD24/OPE_MEMB)",
  "required": [
    "Argument"
  ],
  "additionalProperties": false,
  "properties": {
    "Argument": {
      "type": "object",
      "required": [
        "ASSIGN_TYPE",
        "ALLOW_SINGLE"
      ],
      "additionalProperties": false,
      "properties": {
        "ASSIGN_TYPE": {
          "type": "string",
          "description": "Assign type",
          "enum": [
            "MANUAL",
            "AUTO"
          ]
        },
        "SELECTION_TYPE": {
          "type": "string",
          "description": "Selection type. ALL is available only with ASSIGN_TYPE AUTO.",
          "default": "SELECTION",
          "enum": [
            "ALL",
            "SELECTION"
          ]
        },
        "ELEM_LIST": {
          "type": "array",
          "description": "Element list. Required unless ASSIGN_TYPE is AUTO and SELECTION_TYPE is ALL (then all elements are used and this list is ignored). Non-frame elements are skipped.",
          "items": {
            "type": "integer"
          },
          "minItems": 1
        },
        "ALLOW_SINGLE": {
          "type": "boolean",
          "description": "Allow single element member"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `MEMB`

### Request / Response JSON

**請求 — 自動，所選單元**

```json
{
  "Argument": {
    "ASSIGN_TYPE": "AUTO",
    "SELECTION_TYPE": "SELECTION",
    "ELEM_LIST": [
      1,
      2,
      3
    ],
    "ALLOW_SINGLE": false
  }
}
```

**請求 — 自動，全部單元**

```json
{
  "Argument": {
    "ASSIGN_TYPE": "AUTO",
    "SELECTION_TYPE": "ALL",
    "ALLOW_SINGLE": true
  }
}
```

**請求 — 手動，所選單元**

```json
{
  "Argument": {
    "ASSIGN_TYPE": "MANUAL",
    "ELEM_LIST": [
      1,
      2,
      3
    ],
    "ALLOW_SINGLE": false
  }
}
```

**回應 — 自動，所選單元**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [
        1,
        2,
        3
      ],
      "bREVERSE": false
    }
  }
}
```

**回應 — 自動，全部單元**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21
      ],
      "bREVERSE": true
    }
  }
}
```

**回應 — 手動，所選單元**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [
        1,
        2,
        3
      ],
      "bREVERSE": true
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/OPE_MEMB"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/OPE_MEMB

payload = json.loads(r'''
{
  "Argument": {
    "ASSIGN_TYPE": "AUTO",
    "SELECTION_TYPE": "SELECTION",
    "ELEM_LIST": [
      1,
      2,
      3
    ],
    "ALLOW_SINGLE": false
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 11. `LENG` — Unbraced Length (L, Lb)（無支撐長度）<a id="leng"></a>

> **功能** 指定各構件的無支撐長度 L 和 Lb。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738180983961) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738216197273)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/LENG`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/LENG`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] LRFD24: 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。Element Type = Element。虛擬梁使用 /DESIGN/RC/AASHTO-LRFD24/LENG-VBEAM。<br>LRFD20: 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。Element Type = Element。虛擬梁使用 /DESIGN/RC/AASHTO-LRFD20/LENG-VBEAM。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Ly · 最小值: 0 | `"LY"` | number | 0 | Optional |
| 2 | [General] Lz · 最小值: 0 | `"LZ"` | number | 0 | Optional |
| 3 | [General] Lb · 最小值: 0 | `"LB"` | number | 0 | Optional |
| 4 | [General] 不考慮 | `"bNOTUSE"` | boolean | false | Optional |
| 3 | [當 bNOTUSE = true 時] Lb · 0 · 最小值: 0 | `"LB"` | number | 0 | Optional |

### JSON Schema

下方 JSON Schema 說明中出現的規範名稱在 LRFD20 原文中為 `AASHTO-LRFD20`。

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
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\"). Element Type = Element. Virtual beams use /DESIGN/RC/AASHTO-LRFD24/LENG-VBEAM.",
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
              "description": "Unbraced length Ly. Must not be negative",
              "default": 0,
              "minimum": 0
            },
            "LZ": {
              "type": "number",
              "description": "Unbraced length Lz. Must not be negative",
              "default": 0,
              "minimum": 0
            },
            "LB": {
              "type": "number",
              "description": "Laterally unbraced length Lb. Must be 0 (or omitted) when bNOTUSE is true. Must not be negative",
              "default": 0,
              "minimum": 0
            },
            "bNOTUSE": {
              "type": "boolean",
              "description": "Do not consider the laterally unbraced length (Lb is set to 0 and disabled)",
              "default": false
            }
          },
          "title": "Unbraced Length(L,Lb)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `LENG`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "888": {
      "LY": 1,
      "LZ": 1,
      "LB": 0,
      "bNOTUSE": true
    },
    "891": {
      "LY": 1,
      "LZ": 1,
      "LB": 2
    }
  }
}
```

**回應**

```json
{
  "LENG": {
    "888": {
      "LY": 1,
      "LZ": 1,
      "LB": 0,
      "bNOTUSE": true
    },
    "891": {
      "LY": 1,
      "LZ": 1,
      "LB": 2
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/LENG"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/LENG

payload = json.loads(r'''
{
  "Assign": {
    "888": {
      "LY": 1,
      "LZ": 1,
      "LB": 0,
      "bNOTUSE": true
    },
    "891": {
      "LY": 1,
      "LZ": 1,
      "LB": 2
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 12. `KFAC` — Effective Length Factor (K)（有效長度係數）<a id="kfac"></a>

> **功能** 指定各構件的有效長度係數 K。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738202531865) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738233665561)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/KFAC`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/KFAC`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Ky · 最小值: 0 | `"Ky"` | number | 1 | Optional |
| 2 | [General] Kz · 最小值: 0 | `"Kz"` | number | 1 | Optional |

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
              "description": "Effective length factor Ky. Must be greater than 0",
              "default": 1,
              "exclusiveMinimum": 0
            },
            "Kz": {
              "type": "number",
              "description": "Effective length factor Kz. Must be greater than 0",
              "default": 1,
              "exclusiveMinimum": 0
            }
          },
          "title": "Effective Length Factor(K)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `KFAC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "859": {
      "Ky": 1.0,
      "Kz": 1.0
    },
    "860": {
      "Ky": 1.2,
      "Kz": 0.8
    }
  }
}
```

**回應**

```json
{
  "KFAC": {
    "859": {
      "Ky": 1.0,
      "Kz": 1.0
    },
    "860": {
      "Ky": 1.2,
      "Kz": 0.8
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/KFAC"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/KFAC

payload = json.loads(r'''
{
  "Assign": {
    "859": {
      "Ky": 1.0,
      "Kz": 1.0
    },
    "860": {
      "Ky": 1.2,
      "Kz": 0.8
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 13. `CMFT` — Moment Factor (Cm)（彎矩係數）<a id="cmft"></a>

> **功能** 指定各構件的彎矩係數 Cm。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738202837273) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738216948121)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CMFT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CMFT`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] LRFD24: 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。Element Type = Element。虛擬梁使用 /DESIGN/RC/AASHTO-LRFD24/CMFT-VBEAM。<br>LRFD20: 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。Element Type = Element。虛擬梁使用 /DESIGN/RC/AASHTO-LRFD20/CMFT-VBEAM。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Cmy · 範圍: 0~1 | `"CMY"` | number | 0 | Optional |
| 2 | [General] Cmz · 範圍: 0~1 | `"CMZ"` | number | 0 | Optional |
| 3 | [General] 由程序計算 | `"OPT_AUTO"` | boolean | false | Optional |

### JSON Schema

下方 JSON Schema 說明中出現的規範名稱在 LRFD20 原文中為 `AASHTO-LRFD20`。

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\"). Element Type = Element. Virtual beams use /DESIGN/RC/AASHTO-LRFD24/CMFT-VBEAM.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Moment Factor(Cm)",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "CMY": {
              "type": "number",
              "description": "Moment factor Cmy (set to 0 and disabled when OPT_AUTO is checked). Range 0.0 to 1.0. Values outside it are rejected",
              "default": 0,
              "minimum": 0,
              "maximum": 1
            },
            "CMZ": {
              "type": "number",
              "description": "Moment factor Cmz (set to 0 and disabled when OPT_AUTO is checked). Range 0.0 to 1.0. Values outside it are rejected",
              "default": 0,
              "minimum": 0,
              "maximum": 1
            },
            "OPT_AUTO": {
              "type": "boolean",
              "description": "Calculate Cm by program",
              "default": false
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `CMFT`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "5": {
      "CMY": 0.85,
      "CMZ": 0.9
    }
  }
}
```

**回應**

```json
{
  "CMFT": {
    "5": {
      "CMY": 0.85,
      "CMZ": 0.9
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CMFT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CMFT

payload = json.loads(r'''
{
  "Assign": {
    "5": {
      "CMY": 0.85,
      "CMZ": 0.9
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 14. `FMAG` — Moment Magnifier (B1/Delta_b, B2/Delta_s)（彎矩放大係數）<a id="fmag"></a>

> **功能** 指定各構件的彎矩放大係數 B1/δb 和 B2/δs。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738194020505) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738226311193)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/FMAG`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/FMAG`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] LRFD24: 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。Element Type = Element。虛擬梁使用 /DESIGN/RC/AASHTO-LRFD24/FMAG-VBEAM。<br>LRFD20: 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。Element Type = Element。虛擬梁使用 /DESIGN/RC/AASHTO-LRFD20/FMAG-VBEAM。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] B1y\|Delta_by · 範圍: 1~100 | `"B1Y_DELTA_BY"` | number | 1 | Optional |
| 2 | [General] B1z\|Delta_bz · 範圍: 1~100 | `"B1Z_DELTA_BZ"` | number | 1 | Optional |
| 3 | [General] B2y\|Delta_sy · 範圍: 1~100 | `"B2Y_DELTA_SY"` | number | 1 | Optional |
| 4 | [General] B2z\|Delta_sz · 範圍: 1~100 | `"B2Z_DELTA_SZ"` | number | 1 | Optional |

### JSON Schema

下方 JSON Schema 說明中出現的規範名稱在 LRFD20 原文中為 `AASHTO-LRFD20`。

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\"). Element Type = Element. Virtual beams use /DESIGN/RC/AASHTO-LRFD24/FMAG-VBEAM.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Moment Magnifier(B1/Delta_b,B2/Delta_s)",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "B1Y_DELTA_BY": {
              "type": "number",
              "description": "B1y|Delta_by (dialog initial value 0). Range 1.0 <= value < 100",
              "default": 1,
              "minimum": 1,
              "exclusiveMaximum": 100
            },
            "B1Z_DELTA_BZ": {
              "type": "number",
              "description": "B1z|Delta_bz (dialog initial value 0). Range 1.0 <= value < 100",
              "default": 1,
              "minimum": 1,
              "exclusiveMaximum": 100
            },
            "B2Y_DELTA_SY": {
              "type": "number",
              "description": "B2y|Delta_sy (dialog initial value 1). Range 1.0 <= value < 100",
              "default": 1,
              "minimum": 1,
              "exclusiveMaximum": 100
            },
            "B2Z_DELTA_SZ": {
              "type": "number",
              "description": "B2z|Delta_sz (dialog initial value 1). Range 1.0 <= value < 100",
              "default": 1,
              "minimum": 1,
              "exclusiveMaximum": 100
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `FMAG`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "915": {
      "B1Y_DELTA_BY": 1.1,
      "B1Z_DELTA_BZ": 1.2
    },
    "1058": {
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1.4
    },
    "1059": {
      "B1Z_DELTA_BZ": 1.2,
      "B2Y_DELTA_SY": 1.3
    }
  }
}
```

**回應**

```json
{
  "FMAG": {
    "915": {
      "B1Y_DELTA_BY": 1.1,
      "B1Z_DELTA_BZ": 1.2,
      "B2Y_DELTA_SY": 1,
      "B2Z_DELTA_SZ": 1
    },
    "1058": {
      "B1Y_DELTA_BY": 1,
      "B1Z_DELTA_BZ": 1,
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1.4
    },
    "1059": {
      "B1Y_DELTA_BY": 1,
      "B1Z_DELTA_BZ": 1.2,
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/FMAG"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/FMAG

payload = json.loads(r'''
{
  "Assign": {
    "915": {
      "B1Y_DELTA_BY": 1.1,
      "B1Z_DELTA_BZ": 1.2
    },
    "1058": {
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1.4
    },
    "1059": {
      "B1Z_DELTA_BZ": 1.2,
      "B2Y_DELTA_SY": 1.3
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 15. `LTSR` — Limiting Slenderness Ratio（細長比限值）<a id="ltsr"></a>

> **功能** 設置各構件的細長比限值。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738193630361) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738233898521)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/LTSR`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/LTSR`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 受壓 | `"COMP"` | number | 200 | Optional |
| 2 | [General] 受拉 | `"TENS"` | number | 300 | Optional |
| 3 | [General] 不檢核 | `"bNOTCHECK"` | boolean | false | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Limiting Slenderness Ratio",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "COMP": {
              "type": "number",
              "description": "Limiting slenderness ratio for compression (set to 0 and disabled when bNOTCHECK is checked). Must be greater than 0 unless bNOTCHECK is true",
              "default": 200
            },
            "TENS": {
              "type": "number",
              "description": "Limiting slenderness ratio for tension (set to 0 and disabled when bNOTCHECK is checked). Must be greater than 0 unless bNOTCHECK is true",
              "default": 300
            },
            "bNOTCHECK": {
              "type": "boolean",
              "description": "Do not check for slenderness ratio",
              "default": false
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `LTSR`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "5": {
      "COMP": 100,
      "TENS": 200
    }
  }
}
```

**回應**

```json
{
  "LTSR": {
    "5": {
      "COMP": 100,
      "TENS": 200
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/LTSR"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/LTSR

payload = json.loads(r'''
{
  "Assign": {
    "5": {
      "COMP": 100,
      "TENS": 200
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 16. `RMFR` — Response Modification Factor (R)（反應修正係數）<a id="rmfr"></a>

> **功能** 指定各構件的反應修正係數 R。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738195017113) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738255664409)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/RMFR`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/RMFR`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Fx · 最小值: 0 | `"FX"` | number | 1 | Optional |
| 2 | [General] Fy · 最小值: 0 | `"FY"` | number | 1 | Optional |
| 3 | [General] Fz · 最小值: 0 | `"FZ"` | number | 1 | Optional |
| 4 | [General] Mx · 最小值: 0 | `"MX"` | number | 1 | Optional |
| 5 | [General] My · 最小值: 0 | `"MY"` | number | 1 | Optional |
| 6 | [General] Mz · 最小值: 0 | `"MZ"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Response Modification Factor (R)",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "FX": {
              "type": "number",
              "description": "Response modification factor for Fx. Must not be negative (0 or greater)",
              "default": 1,
              "minimum": 0
            },
            "FY": {
              "type": "number",
              "description": "Response modification factor for Fy. Must not be negative (0 or greater)",
              "default": 1,
              "minimum": 0
            },
            "FZ": {
              "type": "number",
              "description": "Response modification factor for Fz. Must not be negative (0 or greater)",
              "default": 1,
              "minimum": 0
            },
            "MX": {
              "type": "number",
              "description": "Response modification factor for Mx. Must not be negative (0 or greater)",
              "default": 1,
              "minimum": 0
            },
            "MY": {
              "type": "number",
              "description": "Response modification factor for My. Must not be negative (0 or greater)",
              "default": 1,
              "minimum": 0
            },
            "MZ": {
              "type": "number",
              "description": "Response modification factor for Mz. Must not be negative (0 or greater)",
              "default": 1,
              "minimum": 0
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `RMFR`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "FX": 1.5,
      "FY": 1.5,
      "FZ": 1.5,
      "MX": 1,
      "MY": 2,
      "MZ": 2
    }
  }
}
```

**回應**

```json
{
  "RMFR": {
    "1": {
      "FX": 1.5,
      "FY": 1.5,
      "FZ": 1.5,
      "MX": 1,
      "MY": 2,
      "MZ": 2
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/RMFR"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/RMFR

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "FX": 1.5,
      "FY": 1.5,
      "FZ": 1.5,
      "MX": 1,
      "MY": 2,
      "MZ": 2
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 17. `SUFC` — Scale-up Factor for Column（柱放大係數）<a id="sufc"></a>

> **功能** 指定柱的放大係數（Scale-up）。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738191026841) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738277463961)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/SUFC`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/SUFC`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 放大係數 · 最小值: 1 | `"FACTOR"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Scale Up Factor for Column",
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "FACTOR": {
              "type": "number",
              "description": "Scale-up factor applied to the design forces of the element (>= 1.0). Beam (frame) elements only. Optional: 1.0 when omitted",
              "default": 1,
              "minimum": 1
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUFC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "FACTOR": 1.2
    },
    "2": {
      "FACTOR": 1.5
    }
  }
}
```

**回應**

```json
{
  "SUFC": {
    "1": {
      "FACTOR": 1.2
    },
    "2": {
      "FACTOR": 1.5
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/SUFC"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/SUFC

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "FACTOR": 1.2
    },
    "2": {
      "FACTOR": 1.5
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 18. `RDGN` — Rebar Input for Design (Beam, Column Section)（設計用鋼筋輸入：梁、柱斷面）<a id="rdgn"></a>

> **功能** 輸入梁·柱斷面的設計用鋼筋資料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738166471577) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738277948569)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/RDGN`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/RDGN`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是設計斷面 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 構件類型 · 梁斷面: "BEAM" · 柱斷面: "COLUMN" | `"MEMBTYPE"` | string | - | **Required** |
| 2 | [當 MEMBTYPE = "Beam Section" 時] 梁斷面 | `"BEAM"` | object | - | **Required** |
| 2.1 | └ [當 MEMBTYPE = "Beam Section" 時] 箍筋資料 | `"STIRRUP"` | object | - | **Required** |
| 2.1.1 | 　　└ [當 MEMBTYPE = "Beam Section" 時] 規格 | `"SIZE"` | string | - | **Required** |
| 2.1.2 | 　　└ [當 MEMBTYPE = "Beam Section" 時] 數量 · 範圍: 2~99 | `"NUMBER"` | number | - | **Required** |
| 2.2 | └ [當 MEMBTYPE = "Beam Section" 時] Dt · 最小值: 0 | `"DT"` | number | - | **Required** |
| 2.3 | └ [當 MEMBTYPE = "Beam Section" 時] Db · 最小值: 0 | `"DB"` | number | - | **Required** |
| 3 | [當 MEMBTYPE = "Column Section" 時] 柱斷面 | `"COLM"` | object | - | **Required** |
| 3.1 | └ [當 MEMBTYPE = "Column Section" 時] 箍筋/螺旋箍筋 | `"TIE_SPIRAL"` | object | - | **Required** |
| 3.1.1 | 　　└ [當 MEMBTYPE = "Column Section" 時] 規格 | `"SIZE"` | string | - | **Required** |
| 3.1.2 | 　　└ [當 MEMBTYPE = "Column Section" 時] 數量 · 範圍: 2~99 | `"NUMBER"` | number | - | **Required** |
| 3.2 | └ [當 MEMBTYPE = "Column Section" 時] Dc · 最小值: 0 | `"DC"` | number | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a design section ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Rebar Input for Design",
          "type": "object",
          "required": [
            "MEMBTYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "MEMBTYPE": {
              "type": "string",
              "description": "Member type of the section record. Writing one type makes the record that type",
              "enum": [
                "BEAM",
                "COLUMN"
              ]
            },
            "BEAM": {
              "type": "object",
              "description": "Beam Section Data for Design. Used when MEMBTYPE is BEAM (not read otherwise). Rectangular, T and inverted T sections only. Torsional Reinforcement of the dialog is enabled only for SNiP 2.05.03-84 / SP 35.13330 and is not part of this record",
              "additionalProperties": false,
              "required": [
                "STIRRUP",
                "DT",
                "DB"
              ],
              "properties": {
                "STIRRUP": {
                  "type": "object",
                  "description": "Stirrup size and number of legs",
                  "additionalProperties": false,
                  "required": [
                    "SIZE",
                    "NUMBER"
                  ],
                  "properties": {
                    "SIZE": {
                      "type": "string",
                      "description": "Size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                    },
                    "NUMBER": {
                      "type": "number",
                      "description": "Number of stirrup legs, 2 to 99",
                      "minimum": 2,
                      "maximum": 99
                    }
                  }
                },
                "DT": {
                  "type": "number",
                  "description": "Cover to the top rebar, measured from the top fiber. Greater than 0; for rectangular and T sections also less than half the section height. The same value applies at the I, M and J positions",
                  "exclusiveMinimum": 0
                },
                "DB": {
                  "type": "number",
                  "description": "Cover to the bottom rebar, measured from the bottom fiber. Greater than 0; for rectangular and T sections also less than half the section height",
                  "exclusiveMinimum": 0
                }
              }
            },
            "COLM": {
              "type": "object",
              "description": "Column Section Data for Design. Used when MEMBTYPE is COLUMN (not read otherwise)",
              "additionalProperties": false,
              "required": [
                "TIE_SPIRAL",
                "DC"
              ],
              "properties": {
                "TIE_SPIRAL": {
                  "type": "object",
                  "description": "Tie or spiral size and number of legs",
                  "additionalProperties": false,
                  "required": [
                    "SIZE",
                    "NUMBER"
                  ],
                  "properties": {
                    "SIZE": {
                      "type": "string",
                      "description": "Size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                    },
                    "NUMBER": {
                      "type": "number",
                      "description": "Number of tie legs, 2 to 99",
                      "minimum": 2,
                      "maximum": 99
                    }
                  }
                },
                "DC": {
                  "type": "number",
                  "description": "Cover to the rebar. Greater than 0; below the wall thickness when the section has one, otherwise below half the section width",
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

### Response HEAD

官方回應範例的頂層 Key。

- `RDGN`

> ⚠️ 表中條件出現的 "Beam Section" 和 "Column Section" 是界面上顯示的名稱。請求的 `MEMBTYPE` 值使用 JSON Schema 中的 `"BEAM"`、`"COLUMN"`。柱資料放在 `"COLM"` 中。

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "MEMBTYPE": "BEAM",
      "BEAM": {
        "STIRRUP": {
          "SIZE": "D13",
          "NUMBER": 2
        },
        "DT": 0.05,
        "DB": 0.06
      }
    }
  }
}
```

**回應**

```json
{
  "RDGN": {
    "1": {
      "MEMBTYPE": "BEAM",
      "BEAM": {
        "STIRRUP": {
          "SIZE": "D13",
          "NUMBER": 2
        },
        "DT": 0.05,
        "DB": 0.06
      }
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/RDGN"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/RDGN

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "MEMBTYPE": "BEAM",
      "BEAM": {
        "STIRRUP": {
          "SIZE": "D13",
          "NUMBER": 2
        },
        "DT": 0.05,
        "DB": 0.06
      }
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 19. `RCHK` — Rebar Input for Checking (Beam, Column Section)（檢核用鋼筋輸入：梁、柱斷面）<a id="rchk"></a>

> **功能** 輸入梁·柱斷面的檢核用鋼筋資料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738166640537) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738261735833)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/RCHK`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/RCHK`

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是設計斷面 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 構件類型 · 梁斷面: "BEAM" · 柱斷面: "COLUMN" | `"MEMBTYPE"` | string | - | **Required** |
| 2 | [General] 裂縫檢核 · 1 類暴露條件: 0 · 2 類暴露條件: 1 | `"ENVTYPE"` | integer | - | Optional |
| 3 | [當 MEMBTYPE = "Beam Section" 時] 梁斷面 | `"BEAM"` ¹⁾ | object | - | **Required** |
| 4 | [當 MEMBTYPE = "Column Section" 時] 柱斷面 | `"COLM"` ²⁾ | object | - | **Required** |

**梁斷面 ¹⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 與 i 端相同 (I, M, J) | `"OPTION_IMJSAME"` | boolean | false | Optional |
| 2 | 主筋 | `"vMAIN"` | array [object] | - | Optional |
| 2.1 | └ 位置 · i 端: "I" · 中部: "M" · j 端: "J" | `"SECTOR"` | string | - | **Required** |
| 2.2 | └ 上部 | `"POS_TOP_LAYERS"` | array [object] | - | Optional |
| 2.2.1 | 　　└ 層 · 範圍: 1~10 | `"LAYER"` | integer | - | **Required** |
| 2.2.2 | 　　└ 根數 · 最小值: 1 | `"BAR_NUM"` | integer | - | **Required** |
| 2.2.3 | 　　└ 規格1 | `"BAR_NAME1"` | string | - | **Required** |
| 2.2.4 | 　　└ 規格2 | `"BAR_NAME2"` | string |  | Optional |
| 2.2.5 | 　　└ Dt · 最小值: 0 | `"dD"` | number | - | **Required** |
| 2.3 | └ 下部 | `"POS_BOT_LAYERS"` | array [object] | - | Optional |
| 2.3.1 | 　　└ 層 · 範圍: 1~10 | `"LAYER"` | integer | - | **Required** |
| 2.3.2 | 　　└ 根數 · 最小值: 1 | `"BAR_NUM"` | integer | - | **Required** |
| 2.3.3 | 　　└ 規格1 | `"BAR_NAME1"` | string | - | **Required** |
| 2.3.4 | 　　└ 規格2 | `"BAR_NAME2"` | string |  | Optional |
| 2.3.5 | 　　└ Db · 最小值: 0 | `"dD"` | number | - | **Required** |
| 3 | 箍筋 | `"vSUB_BAR"` | array [object] | - | Optional |
| 3.1 | └ 位置 · i 端: "I" · 中部: "M" · j 端: "J" | `"SECTOR"` | string | - | **Required** |
| 3.2 | └ 規格 | `"SUB_BARNAME"` | string | - | **Required** |
| 3.3 | └ 間距 · 最小值: 0 | `"dSUB_BARDIST"` | number | - | **Required** |
| 3.4 | └ 數量 · 範圍: 2~99 | `"dSUB_BARNUM"` | number | - | **Required** |
| 3.5 | └ 角度 | `"dSUB_BARANGLE"` | number | - | Optional |

**柱斷面 ²⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 鋼筋資料 | `"vLAYER"` | array [object] | - | Optional |
| 1.1 | └ 層 · 範圍: 1~5 | `"INDEX"` | integer | - | **Required** |
| 1.2 | └ Dc · 最小值: 0 | `"dDc"` | number | - | **Required** |
| 1.3 | └ 位置 | `"vPOSITION"` | array [object] | - | **Required** |
| 1.3.1 | 　　└ 位置 · Pos1: "P1" · Pos2: "P2" · Pos3: "P3" | `"POSITION"` | string | - | **Required** |
| 1.3.2 | 　　└ 等分數 N · 最小值: 0 | `"BAR_NUM"` | integer | - | **Required** |
| 1.3.3 | 　　└ 規格1 | `"BAR_NAME1"` | string | - | **Required** |
| 1.3.4 | 　　└ 規格2 | `"BAR_NAME2"` | string |  | Optional |
| 2 | 箍筋類型 | `"SUB_BAR"` | object | - | Optional |
| 2.1 | └ 箍筋/螺旋箍筋規格 | `"SUBBAR_NAME"` | string | - | **Required** |
| 2.2 | └ 間距 · 最小值: 0 | `"SUBBAR_DIST"` | number | - | **Required** |
| 2.3 | └ 數量 · 範圍: 2~99 | `"SUBBAR_NUM"` | number | - | Optional |
| 2.4 | └ y 向數量 · 範圍: 2~99 | `"SUBBAR_NUM_Y"` | number | - | Optional |
| 2.5 | └ z 向數量 · 範圍: 2~99 | `"SUBBAR_NUM_Z"` | number | - | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a design section ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Rebar Input for Checking",
          "type": "object",
          "required": [
            "MEMBTYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "MEMBTYPE": {
              "type": "string",
              "description": "Member type of the section record. Writing one type makes the record that type",
              "enum": [
                "BEAM",
                "COLUMN"
              ]
            },
            "ENVTYPE": {
              "type": "integer",
              "description": "Crack Checking exposure condition (AASHTO: 0 = Class 1, 1 = Class 2; Corrosion / High Corrosion are hidden for AASHTO). Omitted keeps the stored value",
              "enum": [
                0,
                1
              ]
            },
            "BEAM": {
              "type": "object",
              "description": "Beam Section Data for Checking. Required when MEMBTYPE is BEAM (not read otherwise)",
              "additionalProperties": false,
              "properties": {
                "OPTION_IMJSAME": {
                  "type": "boolean",
                  "default": false,
                  "description": "When true, after the merge the i-Node data are copied to middle and j-Node (not stored)"
                },
                "vMAIN": {
                  "type": "array",
                  "description": "Main rebar per position. Merged by SECTOR (each SECTOR at most once); positions not listed are left alone. Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back",
                  "maxItems": 3,
                  "items": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": [
                      "SECTOR"
                    ],
                    "properties": {
                      "SECTOR": {
                        "type": "string",
                        "description": "Position along the member",
                        "enum": [
                          "I",
                          "M",
                          "J"
                        ]
                      },
                      "POS_TOP_LAYERS": {
                        "type": "array",
                        "description": "Complete top layer set of this position. Omitting the array leaves the stored top layers unchanged; when present it replaces them (slots not listed are cleared). Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back",
                        "items": {
                          "type": "object",
                          "additionalProperties": false,
                          "required": [
                            "LAYER",
                            "dD",
                            "BAR_NUM",
                            "BAR_NAME1"
                          ],
                          "properties": {
                            "LAYER": {
                              "type": "integer",
                              "description": "Top layer slot 1 to 10 (slot number, not list position; a skipped number stays an empty layer)",
                              "minimum": 1,
                              "maximum": 10
                            },
                            "BAR_NUM": {
                              "type": "integer",
                              "description": "Number of bars in this layer, 1 or more",
                              "minimum": 1
                            },
                            "BAR_NAME1": {
                              "type": "string",
                              "description": "Size1 (primary bar size). Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                            },
                            "BAR_NAME2": {
                              "type": "string",
                              "description": "Size2 (secondary bar size). Optional; empty on a new record. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected",
                              "default": ""
                            },
                            "dD": {
                              "type": "number",
                              "description": "Cover to this top layer (Dt). Greater than 0 and at most the limit for the section shape",
                              "exclusiveMinimum": 0
                            }
                          }
                        }
                      },
                      "POS_BOT_LAYERS": {
                        "type": "array",
                        "description": "Complete bottom layer set of this position. Omitting the array leaves the stored bottom layers unchanged; when present it replaces them (slots not listed are cleared). Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back",
                        "items": {
                          "type": "object",
                          "additionalProperties": false,
                          "required": [
                            "LAYER",
                            "dD",
                            "BAR_NUM",
                            "BAR_NAME1"
                          ],
                          "properties": {
                            "LAYER": {
                              "type": "integer",
                              "description": "Bottom layer slot 1 to 10 (slot number, not list position; a skipped number stays an empty layer)",
                              "minimum": 1,
                              "maximum": 10
                            },
                            "BAR_NUM": {
                              "type": "integer",
                              "description": "Number of bars in this layer, 1 or more",
                              "minimum": 1
                            },
                            "BAR_NAME1": {
                              "type": "string",
                              "description": "Size1 (primary bar size). Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                            },
                            "BAR_NAME2": {
                              "type": "string",
                              "description": "Size2 (secondary bar size). Optional; empty on a new record. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected",
                              "default": ""
                            },
                            "dD": {
                              "type": "number",
                              "description": "Cover to this bottom layer (Db). Greater than 0 and at most the limit for the section shape",
                              "exclusiveMinimum": 0
                            }
                          }
                        }
                      }
                    }
                  }
                },
                "vSUB_BAR": {
                  "type": "array",
                  "description": "Stirrups per position. Merged by SECTOR (each SECTOR at most once); positions not listed are left alone. Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back",
                  "maxItems": 3,
                  "items": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": [
                      "SECTOR",
                      "dSUB_BARNUM",
                      "SUB_BARNAME",
                      "dSUB_BARDIST"
                    ],
                    "properties": {
                      "SECTOR": {
                        "type": "string",
                        "description": "Position along the member",
                        "enum": [
                          "I",
                          "M",
                          "J"
                        ]
                      },
                      "SUB_BARNAME": {
                        "type": "string",
                        "description": "Stirrup size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected",
                        "minLength": 1
                      },
                      "dSUB_BARDIST": {
                        "type": "number",
                        "description": "Stirrup spacing, greater than 0",
                        "exclusiveMinimum": 0
                      },
                      "dSUB_BARNUM": {
                        "type": "number",
                        "description": "Number of stirrup legs, 2 to 99",
                        "minimum": 2,
                        "maximum": 99
                      },
                      "dSUB_BARANGLE": {
                        "type": "number",
                        "description": "Stirrup angle in degrees (90 on a new record). Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back"
                      }
                    }
                  }
                }
              }
            },
            "COLM": {
              "type": "object",
              "description": "Column Section Data for Checking. Required when MEMBTYPE is COLUMN (not read otherwise)",
              "additionalProperties": false,
              "properties": {
                "vLAYER": {
                  "type": "array",
                  "description": "Complete layer set. Omitting the array leaves the stored layers unchanged; when present it replaces them. Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back",
                  "maxItems": 5,
                  "items": {
                    "type": "object",
                    "additionalProperties": false,
                    "required": [
                      "INDEX",
                      "dDc",
                      "vPOSITION"
                    ],
                    "properties": {
                      "INDEX": {
                        "type": "integer",
                        "description": "Layer slot 1 to 5 (slot number, not list position)",
                        "minimum": 1,
                        "maximum": 5
                      },
                      "dDc": {
                        "type": "number",
                        "description": "Cover to this layer (Dc). Greater than 0 and at most the limit for the section shape",
                        "exclusiveMinimum": 0
                      },
                      "vPOSITION": {
                        "type": "array",
                        "description": "Bars of this layer by position (each POSITION at most once). Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back",
                        "maxItems": 3,
                        "items": {
                          "type": "object",
                          "additionalProperties": false,
                          "required": [
                            "POSITION",
                            "BAR_NUM",
                            "BAR_NAME1"
                          ],
                          "properties": {
                            "POSITION": {
                              "type": "string",
                              "description": "Rebar position of the layer. Only positions the section shape provides are accepted: circular/pipe P1, SB/B/TRK/STRK/H P1-P2, others P1-P3",
                              "enum": [
                                "P1",
                                "P2",
                                "P3"
                              ]
                            },
                            "BAR_NUM": {
                              "type": "integer",
                              "description": "Number of bars at this position (Div. N), 0 or more",
                              "minimum": 0
                            },
                            "BAR_NAME1": {
                              "type": "string",
                              "description": "Size1 (primary bar size). Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                            },
                            "BAR_NAME2": {
                              "type": "string",
                              "description": "Size2 (secondary bar size). Optional; empty on a new record. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected",
                              "default": ""
                            }
                          }
                        }
                      }
                    }
                  }
                },
                "SUB_BAR": {
                  "type": "object",
                  "description": "Ties / spirals (Type of Hoop Rebar). Omitted leaves the stored value unchanged. The leg count form follows the section shape: SUBBAR_NUM for circular and pipe sections, SUBBAR_NUM_Y / SUBBAR_NUM_Z for other shapes (the other form is rejected)",
                  "additionalProperties": false,
                  "required": [
                    "SUBBAR_NAME",
                    "SUBBAR_DIST"
                  ],
                  "properties": {
                    "SUBBAR_NAME": {
                      "type": "string",
                      "description": "Ties/Spirals size (also used for the y and z directions). Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                    },
                    "SUBBAR_DIST": {
                      "type": "number",
                      "description": "Tie / spiral spacing, greater than 0",
                      "exclusiveMinimum": 0
                    },
                    "SUBBAR_NUM": {
                      "type": "number",
                      "description": "Number of tie legs, 2 to 99. Circular and pipe sections only (applied to y and z together)",
                      "minimum": 2,
                      "maximum": 99
                    },
                    "SUBBAR_NUM_Y": {
                      "type": "number",
                      "description": "Number of tie legs along y, 2 to 99. Sections other than circular and pipe only",
                      "minimum": 2,
                      "maximum": 99
                    },
                    "SUBBAR_NUM_Z": {
                      "type": "number",
                      "description": "Number of tie legs along z, 2 to 99. Sections other than circular and pipe only",
                      "minimum": 2,
                      "maximum": 99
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
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `RCHK`

> ⚠️ 表中條件出現的 "Beam Section" 和 "Column Section" 是界面上顯示的名稱。請求的 `MEMBTYPE` 值使用 JSON Schema 中的 `"BEAM"`、`"COLUMN"`。柱資料放在 `"COLM"` 中。

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 1,
      "BEAM": {
        "OPTION_IMJSAME": true,
        "vMAIN": [
          {
            "SECTOR": "I",
            "POS_TOP_LAYERS": [
              {
                "LAYER": 1,
                "dD": 0.05,
                "BAR_NUM": 4,
                "BAR_NAME1": "D22",
                "BAR_NAME2": ""
              }
            ],
            "POS_BOT_LAYERS": [
              {
                "LAYER": 1,
                "dD": 0.05,
                "BAR_NUM": 4,
                "BAR_NAME1": "D22",
                "BAR_NAME2": "D22"
              }
            ]
          }
        ],
        "vSUB_BAR": [
          {
            "SECTOR": "I",
            "dSUB_BARNUM": 2,
            "SUB_BARNAME": "D13",
            "dSUB_BARDIST": 0.15,
            "dSUB_BARANGLE": 90
          }
        ]
      }
    }
  }
}
```

**回應**

```json
{
  "RCHK": {
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 1,
      "BEAM": {
        "OPTION_IMJSAME": true,
        "vMAIN": [
          {
            "SECTOR": "I",
            "POS_TOP_LAYERS": [
              {
                "LAYER": 1,
                "dD": 0.05,
                "BAR_NUM": 4,
                "BAR_NAME1": "D22",
                "BAR_NAME2": ""
              }
            ],
            "POS_BOT_LAYERS": [
              {
                "LAYER": 1,
                "dD": 0.05,
                "BAR_NUM": 4,
                "BAR_NAME1": "D22",
                "BAR_NAME2": "D22"
              }
            ]
          }
        ],
        "vSUB_BAR": [
          {
            "SECTOR": "I",
            "dSUB_BARNUM": 2,
            "SUB_BARNAME": "D13",
            "dSUB_BARDIST": 0.15,
            "dSUB_BARANGLE": 90
          }
        ]
      }
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/RCHK"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/RCHK

payload = json.loads(r'''
{
  "Assign": {
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 1,
      "BEAM": {
        "OPTION_IMJSAME": true,
        "vMAIN": [
          {
            "SECTOR": "I",
            "POS_TOP_LAYERS": [
              {
                "LAYER": 1,
                "dD": 0.05,
                "BAR_NUM": 4,
                "BAR_NAME1": "D22",
                "BAR_NAME2": ""
              }
            ],
            "POS_BOT_LAYERS": [
              {
                "LAYER": 1,
                "dD": 0.05,
                "BAR_NUM": 4,
                "BAR_NAME1": "D22",
                "BAR_NAME2": "D22"
              }
            ]
          }
        ],
        "vSUB_BAR": [
          {
            "SECTOR": "I",
            "dSUB_BARNUM": 2,
            "SUB_BARNAME": "D13",
            "dSUB_BARDIST": 0.15,
            "dSUB_BARANGLE": 90
          }
        ]
      }
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 20. `REBT` — Column General Section Rebar（柱一般斷面鋼筋）<a id="rebt"></a>

> **功能** 輸入柱的一般斷面鋼筋。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738166885529) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738261970201)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/REBT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/REBT`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是一般斷面的斷面 ID 字符串（例："4"）。寫入斷面時會刪除使用該斷面的單元的構件級鋼筋（RBTE） | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 原點類型 · 形心: "CENTROID" · 左下: "LEFT BOTTOM" | `"ORIGIN_TYPE"` | string | CENTROID | Optional |
| 2 | [General] 鋼筋 | `"MAIN_BAR"` | array [object] | - | Optional |
| 2.1 | └ [General] 編號 · 最小值: 1 | `"NUM"` | integer | - | Optional |
| 2.2 | └ [General] 鋼筋 | `"NAME"` | string | - | Optional |
| 2.3 | └ [General] y | `"Y"` | number | - | Optional |
| 2.4 | └ [General] z | `"Z"` | number | - | Optional |
| 3 | [General] 箍筋 | `"HOOP_BAR"` | object | - | Optional |
| 3.1 | └ [General] 規格 | `"NAME"` | string | - | Optional |
| 3.2 | └ [General] y 向肢數 · 最小值: 0 | `"LEG_Y"` | integer | - | Optional |
| 3.3 | └ [General] z 向肢數 · 最小值: 0 | `"LEG_Z"` | integer | - | Optional |
| 3.4 | └ [General] 間距 · 最小值: 0 | `"DIST"` | number | - | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a section ID string (e.g., \"4\") of a general section. Writing a section deletes the member-level rebar (RBTE) of the elements that use it",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Rebar Input for General Section",
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "ORIGIN_TYPE": {
              "type": "string",
              "default": "CENTROID",
              "description": "Origin the dialog shows the coordinates in. Y and Z are always centroid-relative regardless of this value. Omitted on PUT keeps the stored value, on POST the default",
              "enum": [
                "CENTROID",
                "LEFT BOTTOM"
              ]
            },
            "MAIN_BAR": {
              "type": "array",
              "description": "Main bars, applied along the whole member (Rebar tab; AASHTO uses one set for I and J). Omitting the array leaves the stored bars unchanged; when present, entries are merged by NUM. At least one bar must remain. Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back. A bar cannot be removed with PUT: to remove bars, DELETE the record and POST the bars to keep",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "NUM": {
                    "type": "integer",
                    "description": "Bar number in this collection. Matches a stored bar to update it (bars are never removed by PUT); on POST a number that is not stored appends. Every save renumbers the collection to 1..N, so re-read the record before reusing it",
                    "minimum": 1
                  },
                  "NAME": {
                    "type": "string",
                    "description": "Bar size (Dia). Required when the bar is appended. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                  },
                  "Y": {
                    "type": "number",
                    "description": "Bar centre, section local y, from the section design centroid (current length unit). Always centroid-relative, whatever ORIGIN_TYPE is. Required when the bar is appended"
                  },
                  "Z": {
                    "type": "number",
                    "description": "Bar centre, section local z, from the section design centroid (current length unit). Always centroid-relative, whatever ORIGIN_TYPE is. Required when the bar is appended"
                  }
                }
              }
            },
            "HOOP_BAR": {
              "type": "object",
              "additionalProperties": false,
              "description": "Hoop bar, applied along the whole member (Hoop Rebar tab). Omitted leaves the stored value unchanged",
              "properties": {
                "NAME": {
                  "type": "string",
                  "description": "Hoop bar size. The empty string means no hoop bar (the state of a new record), so a GET result can be sent back unchanged. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code). An empty or unknown name is rejected"
                },
                "LEG_Y": {
                  "type": "integer",
                  "description": "Number of legs in section local y",
                  "minimum": 0
                },
                "LEG_Z": {
                  "type": "integer",
                  "description": "Number of legs in section local z",
                  "minimum": 0
                },
                "DIST": {
                  "type": "number",
                  "description": "Longitudinal hoop spacing in section local x (current length unit)",
                  "minimum": 0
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

### Response HEAD

官方回應範例的頂層 Key。

- `REBT`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "4": {
      "ORIGIN_TYPE": "CENTROID",
      "MAIN_BAR": [
        {
          "NUM": 1,
          "NAME": "#8",
          "Y": 0.22,
          "Z": 0.22
        },
        {
          "NUM": 2,
          "NAME": "#8",
          "Y": -0.22,
          "Z": 0.22
        },
        {
          "NUM": 3,
          "NAME": "#8",
          "Y": -0.22,
          "Z": -0.22
        },
        {
          "NUM": 4,
          "NAME": "#8",
          "Y": 0.22,
          "Z": -0.22
        }
      ],
      "HOOP_BAR": {
        "NAME": "#4",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 0.15
      }
    }
  }
}
```

**回應**

```json
{
  "REBT": {
    "4": {
      "ORIGIN_TYPE": "CENTROID",
      "MAIN_BAR": [
        {
          "NUM": 1,
          "NAME": "#8",
          "Y": 0.22,
          "Z": 0.22
        },
        {
          "NUM": 2,
          "NAME": "#8",
          "Y": -0.22,
          "Z": 0.22
        },
        {
          "NUM": 3,
          "NAME": "#8",
          "Y": -0.22,
          "Z": -0.22
        },
        {
          "NUM": 4,
          "NAME": "#8",
          "Y": 0.22,
          "Z": -0.22
        }
      ],
      "HOOP_BAR": {
        "NAME": "#4",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 0.15
      }
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/REBT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/REBT

payload = json.loads(r'''
{
  "Assign": {
    "4": {
      "ORIGIN_TYPE": "CENTROID",
      "MAIN_BAR": [
        {
          "NUM": 1,
          "NAME": "#8",
          "Y": 0.22,
          "Z": 0.22
        },
        {
          "NUM": 2,
          "NAME": "#8",
          "Y": -0.22,
          "Z": 0.22
        },
        {
          "NUM": 3,
          "NAME": "#8",
          "Y": -0.22,
          "Z": -0.22
        },
        {
          "NUM": 4,
          "NAME": "#8",
          "Y": 0.22,
          "Z": -0.22
        }
      ],
      "HOOP_BAR": {
        "NAME": "#4",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 0.15
      }
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 21. `RIPB` — Rebar Input for Plate Beam（板梁鋼筋輸入）<a id="ripb"></a>

> **功能** 輸入板梁的鋼筋佈置。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738205329049) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738270545945)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/RIPB`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/RIPB`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是記錄 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 名稱 | `"NAME"` | string | - | Optional |
| 2 | [一般] 主筋 | `"MAIN"` ¹⁾ | object | - | Optional |
| 3 | [General] 分佈筋 | `"DISTRIBUTION"` ²⁾ | object | - | Optional |
| 4 | [一般] 箍筋 | `"USE_STIRRUP"` | boolean | false | Optional |
| 5 | [當 USE_STIRRUP = true 時] 箍筋資料 | `"STIRRUP"` | object | - | **Required** |
| 5.1 | └ [當 USE_STIRRUP = true 時] 規格 | `"SIZE"` | string | - | Optional |
| 5.2 | └ [當 USE_STIRRUP = true 時] 間距 · 最小值: 0 | `"SPACING"` | number | - | Optional |
| 5.3 | └ [當 USE_STIRRUP = true 時] 數量 · 最小值: 0 | `"NUMBER"` | integer | - | Optional |

**主筋 ¹⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 頂部 | `"TOP"` | object | - | Optional |
| 1.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 1.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 1.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 1.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 1.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |
| 1.2.4 | 　　└ 規格2 | `"SIZE2"` | string | - | Optional |
| 1.2.5 | 　　└ Dt · 最小值: 0 | `"DT"` | number | - | Optional |
| 2 | 底部 | `"BOTTOM"` | object | - | Optional |
| 2.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 2.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 2.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 2.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 2.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |
| 2.2.4 | 　　└ 規格2 | `"SIZE2"` | string | - | Optional |
| 2.2.5 | 　　└ Db · 最小值: 0 | `"DB"` | number | - | Optional |

**分佈筋 ²⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 頂部 | `"TOP"` | object | - | Optional |
| 1.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 1.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 1.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 1.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 1.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |
| 2 | 底部 | `"BOTTOM"` | object | - | Optional |
| 2.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 2.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 2.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 2.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 2.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a record ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Rebar Input for Plate Beam",
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "NAME": {
              "type": "string",
              "minLength": 1,
              "maxLength": 20,
              "description": "Record name, 1 to 20 characters and unique. Plate beam checking data refers to the record by this name. Required for a new record"
            },
            "MAIN": {
              "type": "object",
              "description": "Main rebar. A new record starts with one empty layer in each table, as in the dialog, so send SIZE1 for it or set LAYER to 0. Changing a record clears existing design results",
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Main rebar layers on the top side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number counted from the top face, 1 to 3. Identifies the layer; properties not sent keep their stored values"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "SIZE2": {
                            "type": "string",
                            "description": "Second bar size of the layer, or empty. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "DT": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Distance from the top face to the layer, current length unit, 0 or greater and increasing with the layer number"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                },
                "BOTTOM": {
                  "type": "object",
                  "description": "Main rebar layers on the bottom side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number counted from the bottom face, 1 to 3. Identifies the layer; properties not sent keep their stored values"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "SIZE2": {
                            "type": "string",
                            "description": "Second bar size of the layer, or empty. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "DB": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Distance from the bottom face to the layer, current length unit, 0 or greater and increasing with the layer number"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                }
              }
            },
            "DISTRIBUTION": {
              "type": "object",
              "description": "Distribution bar. A new record starts with one empty layer in each table, as in the dialog, so send SIZE1 for it or set LAYER to 0",
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Distribution bar layers on the top side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number, 1 to 3. Identifies the layer; properties not sent keep their stored values. The design uses the cover of the main rebar layer with the same number"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                },
                "BOTTOM": {
                  "type": "object",
                  "description": "Distribution bar layers on the bottom side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number, 1 to 3. Identifies the layer; properties not sent keep their stored values. The design uses the cover of the main rebar layer with the same number"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                }
              }
            },
            "USE_STIRRUP": {
              "type": "boolean",
              "default": false,
              "description": "Use stirrups (Stirrup checkbox) in the shear design. A new record starts with false"
            },
            "STIRRUP": {
              "type": "object",
              "additionalProperties": false,
              "properties": {
                "SIZE": {
                  "type": "string",
                  "description": "Stirrup bar size. Returned and accepted only when USE_STIRRUP is true. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                },
                "SPACING": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Stirrup spacing, current length unit, greater than 0. Returned and accepted only when USE_STIRRUP is true"
                },
                "NUMBER": {
                  "type": "integer",
                  "minimum": 0,
                  "description": "Number of stirrup legs, greater than 0. Returned and accepted only when USE_STIRRUP is true"
                }
              },
              "description": "Stirrup size, spacing and number of legs. Used only when USE_STIRRUP is true. Deleting a record also deletes the plate beam checking data that refer to it"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `RIPB`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "NAME": "PB-1",
      "MAIN": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#5",
              "SIZE2": "",
              "DT": 0.05
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 2,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "SIZE2": "#5",
              "DB": 0.05
            },
            {
              "LAYER": 2,
              "CTC": 0.4,
              "SIZE1": "#6",
              "DB": 0.1
            }
          ]
        }
      },
      "DISTRIBUTION": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        }
      },
      "STIRRUP": {
        "SIZE": "#4",
        "SPACING": 0.3,
        "NUMBER": 2
      },
      "USE_STIRRUP": true
    }
  }
}
```

**回應**

```json
{
  "RIPB": {
    "1": {
      "NAME": "PB-1",
      "MAIN": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#5",
              "SIZE2": "",
              "DT": 0.05
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 2,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "SIZE2": "#5",
              "DB": 0.05
            },
            {
              "LAYER": 2,
              "CTC": 0.4,
              "SIZE1": "#6",
              "DB": 0.1
            }
          ]
        }
      },
      "DISTRIBUTION": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        }
      },
      "STIRRUP": {
        "SIZE": "#4",
        "SPACING": 0.3,
        "NUMBER": 2
      },
      "USE_STIRRUP": true
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/RIPB"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/RIPB

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "NAME": "PB-1",
      "MAIN": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#5",
              "SIZE2": "",
              "DT": 0.05
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 2,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "SIZE2": "#5",
              "DB": 0.05
            },
            {
              "LAYER": 2,
              "CTC": 0.4,
              "SIZE1": "#6",
              "DB": 0.1
            }
          ]
        }
      },
      "DISTRIBUTION": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        }
      },
      "STIRRUP": {
        "SIZE": "#4",
        "SPACING": 0.3,
        "NUMBER": 2
      },
      "USE_STIRRUP": true
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 22. `RIPC` — Rebar Input for Plate Column（板柱鋼筋輸入）<a id="ripc"></a>

> **功能** 輸入板柱的鋼筋佈置。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738206001433) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738257757081)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/RIPC`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/RIPC`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是記錄 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 名稱 | `"NAME"` | string | - | Optional |
| 2 | [一般] 主筋 | `"MAIN"` ¹⁾ | object | - | Optional |
| 3 | [General] 分佈筋 | `"DISTRIBUTION"` ²⁾ | object | - | Optional |
| 4 | [一般] 箍筋 | `"USE_STIRRUP"` | boolean | false | Optional |
| 5 | [General] 箍筋資料 | `"STIRRUP"` | object | - | Optional |
| 5.1 | └ [General] 規格 | `"SIZE"` | string | - | Optional |
| 5.2 | └ [General] 間距 · 最小值: 0 | `"SPACING"` | number | - | Optional |
| 5.3 | └ [General] 數量 · 最小值: 0 | `"NUMBER"` | integer | - | Optional |

**主筋 ¹⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 頂部 | `"TOP"` | object | - | Optional |
| 1.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 1.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 1.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 1.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 1.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |
| 1.2.4 | 　　└ 規格2 | `"SIZE2"` | string | - | Optional |
| 1.2.5 | 　　└ Dt · 最小值: 0 | `"DT"` | number | - | Optional |
| 2 | 底部 | `"BOTTOM"` | object | - | Optional |
| 2.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 2.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 2.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 2.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 2.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |
| 2.2.4 | 　　└ 規格2 | `"SIZE2"` | string | - | Optional |
| 2.2.5 | 　　└ Db · 最小值: 0 | `"DB"` | number | - | Optional |

**分佈筋 ²⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 頂部 | `"TOP"` | object | - | Optional |
| 1.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 1.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 1.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 1.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 1.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |
| 2 | 底部 | `"BOTTOM"` | object | - | Optional |
| 2.1 | └ 層數 · 範圍: 0~3 | `"LAYER"` | integer | - | Optional |
| 2.2 | └ 各層 | `"LAYERS"` | array [object] | - | Optional |
| 2.2.1 | 　　└ 層 · 範圍: 1~3 | `"LAYER"` | integer | - | **Required** |
| 2.2.2 | 　　└ CTC · 最小值: 0 | `"CTC"` | number | - | Optional |
| 2.2.3 | 　　└ 規格1 | `"SIZE1"` | string | - | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a record ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Rebar Input for Plate Column",
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "NAME": {
              "type": "string",
              "minLength": 1,
              "maxLength": 20,
              "description": "Record name, 1 to 20 characters and unique. Plate column checking data refers to the record by this name. Required for a new record"
            },
            "MAIN": {
              "type": "object",
              "description": "Main rebar. A new record starts with one empty layer in each table, as in the dialog, so send SIZE1 for it or set LAYER to 0. Changing a record clears existing design results",
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Main rebar layers on the top side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number counted from the top face, 1 to 3. Identifies the layer; properties not sent keep their stored values"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "SIZE2": {
                            "type": "string",
                            "description": "Second bar size of the layer, or empty. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "DT": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Distance from the top face to the layer, current length unit, 0 or greater and increasing with the layer number"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                },
                "BOTTOM": {
                  "type": "object",
                  "description": "Main rebar layers on the bottom side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number counted from the bottom face, 1 to 3. Identifies the layer; properties not sent keep their stored values"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "SIZE2": {
                            "type": "string",
                            "description": "Second bar size of the layer, or empty. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          },
                          "DB": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Distance from the bottom face to the layer, current length unit, 0 or greater and increasing with the layer number"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                }
              }
            },
            "DISTRIBUTION": {
              "type": "object",
              "description": "Distribution bar. A new record starts with one empty layer in each table, as in the dialog, so send SIZE1 for it or set LAYER to 0",
              "additionalProperties": false,
              "properties": {
                "TOP": {
                  "type": "object",
                  "description": "Distribution bar layers on the top side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number, 1 to 3. Identifies the layer; properties not sent keep their stored values. The design uses the cover of the main rebar layer with the same number"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                },
                "BOTTOM": {
                  "type": "object",
                  "description": "Distribution bar layers on the bottom side",
                  "additionalProperties": false,
                  "properties": {
                    "LAYER": {
                      "type": "integer",
                      "minimum": 0,
                      "maximum": 3,
                      "description": "Number of layers, 0 to 3. Lowering it clears the layers above the new count"
                    },
                    "LAYERS": {
                      "type": "array",
                      "maxItems": 3,
                      "items": {
                        "type": "object",
                        "additionalProperties": false,
                        "required": [
                          "LAYER"
                        ],
                        "properties": {
                          "LAYER": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 3,
                            "description": "Layer number, 1 to 3. Identifies the layer; properties not sent keep their stored values. The design uses the cover of the main rebar layer with the same number"
                          },
                          "CTC": {
                            "type": "number",
                            "minimum": 0,
                            "description": "Bar spacing (CTC), current length unit, 0 or greater"
                          },
                          "SIZE1": {
                            "type": "string",
                            "description": "Bar size. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                          }
                        }
                      },
                      "description": "Layers matched by LAYER. Layers that are not listed keep their stored values, and an empty list changes nothing. A layer number above the layer count is rejected"
                    }
                  }
                }
              }
            },
            "USE_STIRRUP": {
              "type": "boolean",
              "default": false,
              "description": "Use stirrups (Stirrup checkbox) in the shear check. A new record starts with false"
            },
            "STIRRUP": {
              "type": "object",
              "additionalProperties": false,
              "properties": {
                "SIZE": {
                  "type": "string",
                  "description": "Stirrup bar size. Always returned and stored, because the column hoop check uses it even when USE_STIRRUP is false. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                },
                "SPACING": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Stirrup spacing, current length unit. Greater than 0 when USE_STIRRUP is true, 0 or greater otherwise"
                },
                "NUMBER": {
                  "type": "integer",
                  "minimum": 0,
                  "description": "Number of stirrup legs. Greater than 0 when USE_STIRRUP is true, 0 or greater otherwise"
                }
              },
              "description": "Stirrup size, spacing and number of legs. Stored even when USE_STIRRUP is false (the column hoop check uses it). Deleting a record also deletes the plate column checking data that refer to it"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `RIPC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "NAME": "PC-1",
      "MAIN": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "DT": 0.05
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "DB": 0.05
            }
          ]
        }
      },
      "DISTRIBUTION": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        }
      },
      "STIRRUP": {
        "SIZE": "#4",
        "SPACING": 0.15,
        "NUMBER": 2
      },
      "USE_STIRRUP": false
    }
  }
}
```

**回應**

```json
{
  "RIPC": {
    "1": {
      "NAME": "PC-1",
      "MAIN": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "DT": 0.05
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "DB": 0.05
            }
          ]
        }
      },
      "DISTRIBUTION": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        }
      },
      "STIRRUP": {
        "SIZE": "#4",
        "SPACING": 0.15,
        "NUMBER": 2
      },
      "USE_STIRRUP": false
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/RIPC"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/RIPC

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "NAME": "PC-1",
      "MAIN": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "DT": 0.05
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.2,
              "SIZE1": "#6",
              "DB": 0.05
            }
          ]
        }
      },
      "DISTRIBUTION": {
        "TOP": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        },
        "BOTTOM": {
          "LAYER": 1,
          "LAYERS": [
            {
              "LAYER": 1,
              "CTC": 0.3,
              "SIZE1": "#4"
            }
          ]
        }
      },
      "STIRRUP": {
        "SIZE": "#4",
        "SPACING": 0.15,
        "NUMBER": 2
      },
      "USE_STIRRUP": false
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 23. `PBDD` — Plate Beam Data for Design（板梁設計資料）<a id="pbdd"></a>

> **功能** 輸入板梁的設計用資料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738195863065) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738256740633)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBDD`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBDD`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是資料列表的行 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 子域 · 最小值: 1 | `"SUB_DOMAIN"` | integer | - | **Required** |
| 2 | [General] 板內力選項 · 單元: "ELEMENT" · 節點平均: "AVG. NODAL" | `"FORCE_OPTION"` | string | ELEMENT | Optional |
| 3 | [General] 主筋方向 · 方向 1: "DIR. 1" · 方向 2: "DIR. 2" | `"DIRECTION"` | string | DIR. 1 | Optional |
| 4 | [General] 箍筋資料 | `"STIRRUP"` | object | - | Optional |
| 4.1 | └ [General] 規格 | `"SIZE"` | string | - | Optional |
| 4.2 | └ [General] 數量 · 最小值: 0 | `"NUMBER"` | integer | 0 | Optional |
| 5 | [General] Dt · 最小值: 0 | `"DT"` | number | - | **Required** |
| 6 | [General] Db · 最小值: 0 | `"DB"` | number | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a row ID string (e.g., \"1\") of the data list.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Plate Beam Data for Design",
          "type": "object",
          "required": [
            "SUB_DOMAIN",
            "DT",
            "DB"
          ],
          "additionalProperties": false,
          "properties": {
            "SUB_DOMAIN": {
              "type": "integer",
              "minimum": 1,
              "description": "Sub-domain number (key of an existing plate beam sub-domain of the model, e.g. 1, 2, 3). The sub-domain must exist and be a plate beam sub-domain; at most one row per sub-domain, whatever the direction"
            },
            "FORCE_OPTION": {
              "type": "string",
              "description": "Plate force option",
              "default": "ELEMENT",
              "enum": [
                "ELEMENT",
                "AVG. NODAL"
              ]
            },
            "DIRECTION": {
              "type": "string",
              "description": "Main reinforcement direction",
              "default": "DIR. 1",
              "enum": [
                "DIR. 1",
                "DIR. 2"
              ]
            },
            "STIRRUP": {
              "type": "object",
              "description": "Stirrups: bar size and number of legs",
              "additionalProperties": false,
              "properties": {
                "SIZE": {
                  "type": "string",
                  "description": "Stirrup bar size. May be empty when NUMBER is 0. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                },
                "NUMBER": {
                  "type": "integer",
                  "minimum": 0,
                  "default": 0,
                  "description": "Number of stirrup legs (>= 0). 0 means no stirrups"
                }
              }
            },
            "DT": {
              "type": "number",
              "exclusiveMinimum": 0,
              "description": "Distance Dt from the top fiber to the centroid of the top reinforcement (> 0, model length unit)"
            },
            "DB": {
              "type": "number",
              "exclusiveMinimum": 0,
              "description": "Distance Db from the bottom fiber to the centroid of the bottom reinforcement (> 0, model length unit)"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `PBDD`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 1,
      "FORCE_OPTION": "ELEMENT",
      "DIRECTION": "DIR. 1",
      "STIRRUP": {
        "SIZE": "#4",
        "NUMBER": 2
      },
      "DT": 0.05,
      "DB": 0.05
    }
  }
}
```

**回應**

```json
{
  "PBDD": {
    "1": {
      "SUB_DOMAIN": 1,
      "FORCE_OPTION": "ELEMENT",
      "DIRECTION": "DIR. 1",
      "STIRRUP": {
        "SIZE": "#4",
        "NUMBER": 2
      },
      "DT": 0.05,
      "DB": 0.05
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBDD"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBDD

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 1,
      "FORCE_OPTION": "ELEMENT",
      "DIRECTION": "DIR. 1",
      "STIRRUP": {
        "SIZE": "#4",
        "NUMBER": 2
      },
      "DT": 0.05,
      "DB": 0.05
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 24. `PBDC` — Plate Beam Data for Checking（板梁檢核資料）<a id="pbdc"></a>

> **功能** 輸入板梁的檢核用資料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738205576857) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738262829209)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBDC`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBDC`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是資料列表的行 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 子域 · 最小值: 1 | `"SUB_DOMAIN"` | integer | - | **Required** |
| 2 | [General] 板內力選項 · 單元: "ELEMENT" · 節點平均: "AVG. NODAL" | `"FORCE_OPTION"` | string | ELEMENT | Optional |
| 3 | [General] 檢核方向 · 方向 1: "DIR. 1" · 方向 2: "DIR. 2" | `"DIRECTION"` | string | DIR. 1 | Optional |
| 4 | [General] 鋼筋資料 | `"REINFORCEMENT"` | string | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a row ID string (e.g., \"1\") of the data list.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Plate Beam Data for Checking",
          "type": "object",
          "required": [
            "SUB_DOMAIN",
            "REINFORCEMENT"
          ],
          "additionalProperties": false,
          "properties": {
            "SUB_DOMAIN": {
              "type": "integer",
              "minimum": 1,
              "description": "Sub-domain number (key of an existing plate beam sub-domain of the model, e.g. 1, 2, 3). The sub-domain must exist and be a plate beam sub-domain; at most one row per sub-domain, whatever the direction"
            },
            "FORCE_OPTION": {
              "type": "string",
              "description": "Plate force option",
              "default": "ELEMENT",
              "enum": [
                "ELEMENT",
                "AVG. NODAL"
              ]
            },
            "DIRECTION": {
              "type": "string",
              "description": "Checking direction",
              "default": "DIR. 1",
              "enum": [
                "DIR. 1",
                "DIR. 2"
              ]
            },
            "REINFORCEMENT": {
              "type": "string",
              "description": "Name of the plate beam rebar input (RIPB) to check against"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `PBDC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 1,
      "FORCE_OPTION": "AVG. NODAL",
      "DIRECTION": "DIR. 2",
      "REINFORCEMENT": "PB-1"
    }
  }
}
```

**回應**

```json
{
  "PBDC": {
    "1": {
      "SUB_DOMAIN": 1,
      "FORCE_OPTION": "AVG. NODAL",
      "DIRECTION": "DIR. 2",
      "REINFORCEMENT": "PB-1"
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBDC"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBDC

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 1,
      "FORCE_OPTION": "AVG. NODAL",
      "DIRECTION": "DIR. 2",
      "REINFORCEMENT": "PB-1"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 25. `PCDD` — Plate Column Data for Design（板柱設計資料）<a id="pcdd"></a>

> **功能** 輸入板柱的設計用資料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738205789081) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738263039641)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCDD`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCDD`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是資料列表的行 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 子域 · 最小值: 1 | `"SUB_DOMAIN"` | integer | - | **Required** |
| 2 | [General] 板內力選項 · 單元: "ELEMENT" · 節點平均: "AVG. NODAL" | `"FORCE_OPTION"` | string | ELEMENT | Optional |
| 3 | [General] 主筋方向 · 方向 1: "DIR. 1" · 方向 2: "DIR. 2" | `"DIRECTION"` | string | DIR. 1 | Optional |
| 4 | [General] 箍筋資料 | `"STIRRUP"` | object | - | Optional |
| 4.1 | └ [General] 規格 | `"SIZE"` | string | - | Optional |
| 4.2 | └ [General] 數量 · 最小值: 0 | `"NUMBER"` | integer | 0 | Optional |
| 5 | [General] Dt · 最小值: 0 | `"DT"` | number | - | **Required** |
| 6 | [General] Db · 最小值: 0 | `"DB"` | number | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a row ID string (e.g., \"1\") of the data list.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Plate Column Data for Design",
          "type": "object",
          "required": [
            "SUB_DOMAIN",
            "DT",
            "DB"
          ],
          "additionalProperties": false,
          "properties": {
            "SUB_DOMAIN": {
              "type": "integer",
              "minimum": 1,
              "description": "Sub-domain number (key of an existing plate column sub-domain of the model, e.g. 1, 2, 3). The sub-domain must exist and be a plate column sub-domain; at most one row per sub-domain, whatever the direction"
            },
            "FORCE_OPTION": {
              "type": "string",
              "description": "Plate force option",
              "default": "ELEMENT",
              "enum": [
                "ELEMENT",
                "AVG. NODAL"
              ]
            },
            "DIRECTION": {
              "type": "string",
              "description": "Main reinforcement direction",
              "default": "DIR. 1",
              "enum": [
                "DIR. 1",
                "DIR. 2"
              ]
            },
            "STIRRUP": {
              "type": "object",
              "description": "Stirrups: bar size and number of legs",
              "additionalProperties": false,
              "properties": {
                "SIZE": {
                  "type": "string",
                  "description": "Stirrup bar size. May be empty when NUMBER is 0. Rebar designation from the model's concrete rebar size list (not a fixed enum: one list per model, chosen by the concrete rebar material code)"
                },
                "NUMBER": {
                  "type": "integer",
                  "minimum": 0,
                  "default": 0,
                  "description": "Number of stirrup legs (>= 0). 0 means no stirrups"
                }
              }
            },
            "DT": {
              "type": "number",
              "exclusiveMinimum": 0,
              "description": "Distance Dt from the top fiber to the centroid of the top reinforcement (> 0, model length unit)"
            },
            "DB": {
              "type": "number",
              "exclusiveMinimum": 0,
              "description": "Distance Db from the bottom fiber to the centroid of the bottom reinforcement (> 0, model length unit)"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `PCDD`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 2,
      "FORCE_OPTION": "AVG. NODAL",
      "DIRECTION": "DIR. 2",
      "DT": 0.05,
      "DB": 0.05
    }
  }
}
```

**回應**

```json
{
  "PCDD": {
    "1": {
      "SUB_DOMAIN": 2,
      "FORCE_OPTION": "AVG. NODAL",
      "DIRECTION": "DIR. 2",
      "DT": 0.05,
      "DB": 0.05
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCDD"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCDD

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 2,
      "FORCE_OPTION": "AVG. NODAL",
      "DIRECTION": "DIR. 2",
      "DT": 0.05,
      "DB": 0.05
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 26. `PCDC` — Plate Column Data for Checking（板柱檢核資料）<a id="pcdc"></a>

> **功能** 輸入板柱的檢核用資料。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738209928473) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738258023577)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCDC`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCDC`

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是資料列表的行 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 子域 · 最小值: 1 | `"SUB_DOMAIN"` | integer | - | **Required** |
| 2 | [General] 板內力選項 · 單元: "ELEMENT" · 節點平均: "AVG. NODAL" | `"FORCE_OPTION"` | string | ELEMENT | Optional |
| 3 | [General] 檢核方向 · 方向 1: "DIR. 1" · 方向 2: "DIR. 2" | `"DIRECTION"` | string | DIR. 1 | Optional |
| 4 | [General] 鋼筋資料 | `"REINFORCEMENT"` | string | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a row ID string (e.g., \"1\") of the data list.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Plate Column Data for Checking",
          "type": "object",
          "required": [
            "SUB_DOMAIN",
            "REINFORCEMENT"
          ],
          "additionalProperties": false,
          "properties": {
            "SUB_DOMAIN": {
              "type": "integer",
              "minimum": 1,
              "description": "Sub-domain number (key of an existing plate column sub-domain of the model, e.g. 1, 2, 3). The sub-domain must exist and be a plate column sub-domain; at most one row per sub-domain, whatever the direction"
            },
            "FORCE_OPTION": {
              "type": "string",
              "description": "Plate force option",
              "default": "ELEMENT",
              "enum": [
                "ELEMENT",
                "AVG. NODAL"
              ]
            },
            "DIRECTION": {
              "type": "string",
              "description": "Checking direction",
              "default": "DIR. 1",
              "enum": [
                "DIR. 1",
                "DIR. 2"
              ]
            },
            "REINFORCEMENT": {
              "type": "string",
              "description": "Name of the plate column rebar input (RIPC) to check against"
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `PCDC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 2,
      "REINFORCEMENT": "PC-1"
    }
  }
}
```

**回應**

```json
{
  "PCDC": {
    "1": {
      "SUB_DOMAIN": 2,
      "REINFORCEMENT": "PC-1"
    }
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCDC"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCDC

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SUB_DOMAIN": 2,
      "REINFORCEMENT": "PC-1"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 27. `BD-ANAL` — Beam Design Perform（執行梁設計）<a id="bd-anal"></a>

> **功能** 執行梁設計。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738197210521) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738251141273)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/BD-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/BD-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行梁設計（RC 規範設計） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元："ALL" · 按單元號："ELEMS" · 按斷面號："SECTIONS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Section No." 時] 斷面編號 | `"SECTIONS"` | array | - | **Required** |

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
      "description": "Beam Design perform (RC Code Design)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all elements, ELEMS: by element numbers, SECTIONS: by section numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SECTIONS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section No. input. Required when PERFORM_TYPE is SECTIONS.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- **按單元編號 (ELEMS)** — `message`
- **全部單元 (ALL)** — `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`
- **按斷面編號 (SECTIONS)** — `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`, `DETAILS`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        79,
        80,
        81
      ]
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按斷面編號 (SECTIONS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SECTIONS",
    "SECTIONS": [
      1
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "message": "success"
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按斷面編號 (SECTIONS)**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/BD-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/BD-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        79,
        80,
        81
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 28. `BD-TABLE` — Beam Design Table（梁設計結果表）<a id="bd-table"></a>

> **功能** 以表格形式返回梁設計結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738212961433) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738296500505)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/BD-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/BD-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 梁設計結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"TABLE_TYPE"` | string | - | **Required** |
| 2 | [General] 主排序選項 · SECT: 0 · MEMB: 1 | `"PRI_SORT"` | integer | 1 | Optional |
| 3 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 4 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 4.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 4.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 5 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Beam Design result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "required": [
        "TABLE_TYPE"
      ],
      "properties": {
        "TABLE_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "PRI_SORT": {
          "type": "integer",
          "description": "Primary sorting option (Member sort): 0 = SECT, 1 = MEMB",
          "default": 1,
          "enum": [
            0,
            1
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive; any other name is rejected). Empty or omitted = all columns. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "MEMB",
              "SECT",
              "Span",
              "Section",
              "Bc",
              "Hc",
              "bf",
              "hf",
              "fc",
              "fy",
              "fys",
              "POS",
              "CHK",
              "N_Mu",
              "N_LCB",
              "AsTop",
              "P_Mu",
              "P_LCB",
              "AsBot",
              "Vu",
              "V_LCB",
              "Av",
              "Tu",
              "T_LCB",
              "St",
              "Stirrups"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Result Table` — `MEMB`, `SECT`, `Section`, `POS`, `CHK`, `N_Mu`, `N_LCB`, `AsTop`, `P_Mu`, `P_LCB`, `AsBot`, `Vu`, `V_LCB`, `Av`, `Stirrups`

### Request / Response JSON

**請求 — 構件 (MEMB)**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_LCB",
      "AsTop",
      "P_Mu",
      "P_LCB",
      "AsBot",
      "Vu",
      "V_LCB",
      "Av",
      "Stirrups"
    ]
  }
}
```

**請求 — 斷面 (PROP)**

```json
{
  "Argument": {
    "TABLE_TYPE": "PROP",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_LCB",
      "AsTop",
      "P_Mu",
      "P_LCB",
      "AsBot",
      "Vu",
      "V_LCB",
      "Av",
      "Stirrups"
    ]
  }
}
```

**回應 — 構件 (MEMB)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_LCB",
      "AsTop",
      "P_Mu",
      "P_LCB",
      "AsBot",
      "Vu",
      "V_LCB",
      "Av",
      "Stirrups"
    ],
    "DATA": [
      [
        "1",
        "1",
        "Beam",
        "I",
        "**V*",
        "492.613",
        "3-MY",
        "0.0024",
        "0.00000",
        "2+FY",
        "0.0000",
        "678.803",
        "5-FZ",
        "0.0020",
        "2.0-P10 @0.080"
      ],
      [
        "1",
        "1",
        "Beam",
        "M",
        "**V*",
        "410.563",
        "3-MY",
        "0.0020",
        "0.00000",
        "2+FY",
        "0.0000",
        "646.103",
        "5-FZ",
        "0.0020",
        "2.0-P10 @0.080"
      ],
      [
        "1",
        "1",
        "Beam",
        "J",
        "OK",
        "263.933",
        "3-MY",
        "0.0012",
        "52.3710",
        "4+MY",
        "0.0003",
        "341.177",
        "5+MY",
        "0.0020",
        "2.0-P10 @0.078"
      ]
    ]
  }
}
```

**回應 — 斷面 (PROP)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_LCB",
      "AsTop",
      "P_Mu",
      "P_LCB",
      "AsBot",
      "Vu",
      "V_LCB",
      "Av",
      "Stirrups"
    ],
    "DATA": [
      [
        "0",
        "1",
        "B400x700",
        "I",
        "OK",
        "316.364",
        "1",
        "0.0014",
        "0.00000",
        "1",
        "0.0000",
        "342.988",
        "1",
        "0.0012",
        "2.0-#4  @0.208"
      ],
      [
        "0",
        "1",
        "B400x700",
        "M",
        "OK",
        "16.2488",
        "1",
        "0.0001",
        "326.740",
        "1",
        "0.0014",
        "257.241",
        "1",
        "0.0012",
        "2.0-#4  @0.208"
      ],
      [
        "0",
        "1",
        "B400x700",
        "J",
        "OK",
        "0.00000",
        "1",
        "0.0000",
        "369.613",
        "1",
        "0.0016",
        "85.7471",
        "1",
        "0.0017",
        "2.0-#4  @0.156"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/BD-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/BD-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_LCB",
      "AsTop",
      "P_Mu",
      "P_LCB",
      "AsBot",
      "Vu",
      "V_LCB",
      "Av",
      "Stirrups"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 29. `BD-REPORT` — Beam Design Report（梁設計報告）<a id="bd-report"></a>

> **功能** 將梁設計結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738210302361) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738251423129)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/BD-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/BD-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 梁設計報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"REPORT_TYPE"` | string | - | **Required** |
| 2 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" | `"CURRENT_MODE_MEMB"` | string | - | Optional |
| 3 | [General] 報告模式 · Graphic: "Graphic" · Summary: "Summary" | `"CURRENT_MODE_PROP"` | string | - | Optional |
| 4 | [General] 報告模式（通用） · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" | `"CURRENT_MODE"` | string | - | Optional |
| 5 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 5.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 5.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 6 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 7 | [General] 詳細輸出位置選項 | `"DETAIL_POSITIONS"` | object | - | Optional |
| 7.1 | └ [General] I | `"END_I"` | boolean | true | Optional |
| 7.2 | └ [General] M | `"MID"` | boolean | false | Optional |
| 7.3 | └ [General] J | `"END_J"` | boolean | false | Optional |
| 8 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 9 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Beam Design report",
      "additionalProperties": false,
      "required": [
        "REPORT_TYPE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "REPORT_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "CURRENT_MODE_MEMB": {
          "type": "string",
          "description": "Output when sorted by member (buttons of the result dialog) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB"
          ]
        },
        "CURRENT_MODE_PROP": {
          "type": "string",
          "description": "Output when sorted by section (Detail and Summary By LCB are disabled in section order) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Summary"
          ]
        },
        "CURRENT_MODE": {
          "type": "string",
          "description": "Report kind used when the mode of the REPORT_TYPE (CURRENT_MODE_MEMB / CURRENT_MODE_PROP) is not given; matched without regard to case",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "DETAIL_POSITIONS": {
          "type": "object",
          "description": "Option for Detail print position (I / M / J check boxes of the beam result dialog)",
          "additionalProperties": false,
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
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- **Member - Graphic / Member - Detail / Member - Summary By LCB / Member - Summary** — `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`
- **Section - Graphic / Section - Summary** — `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`, `DETAILS`

### Request / Response JSON

**LRFD24 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_MEMB_Detail",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_PROP_Graphic.jpg",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD24 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_PROP_Summary",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD24 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_24_MEMB_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_24_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_24_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_24_PROP_Graphic.jpg",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

**LRFD24 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_24_PROP_Summary.txt",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

**LRFD20 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_20_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_20_MEMB_Detail",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_20_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_20_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_20_PROP_Graphic.jpg",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD20 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_20_PROP_Summary",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD20 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_20_MEMB_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_20_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_20_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_20_PROP_Graphic.jpg",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

**LRFD20 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BD_20_PROP_Summary.txt",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/BD-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/BD-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BD_24_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 30. `BC-ANAL` — Beam Checking Perform（執行梁檢核）<a id="bc-anal"></a>

> **功能** 執行梁檢核。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738237317657) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738274149657)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/BC-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/BC-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行檢核計算 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元："ALL" · 按單元號："ELEMS" · 按斷面號："SECTIONS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Section No." 時] 斷面編號 | `"SECTIONS"` | array | - | **Required** |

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
      "description": "Execute checking calculation",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for checking. ALL: all elements, ELEMS: by element numbers, SECTIONS: by section numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SECTIONS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section No. input. Required when PERFORM_TYPE is SECTIONS.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- **全部單元 (ALL)** — `message`
- **按單元編號 (ELEMS)** — `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`
- **按斷面編號 (SECTIONS)** — `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`, `DETAILS`

### Request / Response JSON

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**請求 — 按斷面編號 (SECTIONS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SECTIONS",
    "SECTIONS": [
      1
    ]
  }
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "message": "success"
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按斷面編號 (SECTIONS)**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/BC-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/BC-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 31. `BC-TABLE` — Beam Checking Table（梁檢核結果表）<a id="bc-table"></a>

> **功能** 以表格形式返回梁檢核結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738222854937) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738311943577)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/BC-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/BC-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 梁檢核結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"TABLE_TYPE"` | string | - | **Required** |
| 2 | [General] 主排序選項 · SECT: 0 · MEMB: 1 | `"PRI_SORT"` | integer | 1 | Optional |
| 3 | [General] 結果 · 強度: "STRENGTH" · 正常使用: "SERVICEABILITY" | `"LIMIT_STATE"` | string | - | **Required** |
| 4 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 5 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 5.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 5.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 6 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 7 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 8 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 9 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 9.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 9.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 9.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 9.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 10 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 10.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 10.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 11 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Beam Checking result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "required": [
        "TABLE_TYPE",
        "LIMIT_STATE"
      ],
      "properties": {
        "TABLE_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "PRI_SORT": {
          "type": "integer",
          "description": "Primary sorting option (Member sort): 0 = SECT, 1 = MEMB",
          "default": 1,
          "enum": [
            0,
            1
          ]
        },
        "LIMIT_STATE": {
          "type": "string",
          "description": "Results view of the check dialog: Strength or Serviceability columns",
          "enum": [
            "STRENGTH",
            "SERVICEABILITY"
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive). Only the columns of the LIMIT_STATE view are accepted: STRENGTH = common + strength columns, SERVICEABILITY = common + serviceability columns. Empty or omitted = all columns of the view. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "MEMB",
              "SECT",
              "Span",
              "Section",
              "Bc",
              "Hc",
              "bf",
              "hf",
              "fc",
              "fy",
              "fys",
              "POS",
              "CHK",
              "AsTop",
              "AsBot",
              "N_Mu",
              "N_Mr",
              "N_LCB",
              "Rat_N",
              "P_Mu",
              "P_Mr",
              "P_LCB",
              "Rat_P",
              "Vu",
              "pV",
              "V_LCB",
              "Rat_V",
              "Tu",
              "Tn",
              "T_LCB",
              "Rat_T",
              "Top_S",
              "Top_Sa",
              "Bot_S",
              "Bot_Sa"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- **構件 (MEMB) / 斷面 (PROP)** — `RC Beam Checking Result` — `MEMB`, `SECT`, `Section`, `POS`, `CHK`, `N_Mu`, `N_Mr`, `N_LCB`, `Rat_N`, `P_Mu`, `P_Mr`, `P_LCB`, `Rat_P`, `Vu`, `pV`, `V_LCB`, `Rat_V`
- **正常使用 (SERVICEABILITY)** — `RC Beam Checking Result` — `MEMB`, `SECT`, `Span`, `Section`, `Bc`, `Hc`, `bf`, `hf`, `fc`, `fy`, `fys`, `POS`, `CHK`, `Top_S`, `Top_Sa`, `Bot_S`, `Bot_Sa`

### Request / Response JSON

**請求 — 構件 (MEMB)**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "LIMIT_STATE": "STRENGTH",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "TABLE_NAME": "RC Beam Checking Result",
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_Mr",
      "N_LCB",
      "Rat_N",
      "P_Mu",
      "P_Mr",
      "P_LCB",
      "Rat_P",
      "Vu",
      "pV",
      "V_LCB",
      "Rat_V"
    ]
  }
}
```

**請求 — 斷面 (PROP)**

```json
{
  "Argument": {
    "TABLE_TYPE": "PROP",
    "LIMIT_STATE": "STRENGTH",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "TABLE_NAME": "RC Beam Checking Result",
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_Mr",
      "N_LCB",
      "Rat_N",
      "P_Mu",
      "P_Mr",
      "P_LCB",
      "Rat_P",
      "Vu",
      "pV",
      "V_LCB",
      "Rat_V"
    ]
  }
}
```

**請求 — 正常使用 (SERVICEABILITY)**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "LIMIT_STATE": "SERVICEABILITY",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "TABLE_NAME": "RC Beam Checking Result"
  }
}
```

**回應 — 構件 (MEMB)**

```json
{
  "RC Beam Checking Result": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_Mr",
      "N_LCB",
      "Rat_N",
      "P_Mu",
      "P_Mr",
      "P_LCB",
      "Rat_P",
      "Vu",
      "pV",
      "V_LCB",
      "Rat_V"
    ],
    "DATA": [
      [
        "1",
        "1",
        "Beam",
        "I",
        "**V*",
        "492.613",
        "601.781",
        "3-MY",
        "0.819",
        "0.00000",
        "601.781",
        "2+FY",
        "0.000",
        "678.803",
        "562.289",
        "5-FZ",
        "1.207"
      ],
      [
        "1",
        "1",
        "Beam",
        "M",
        "**V*",
        "410.563",
        "601.781",
        "3-MY",
        "0.682",
        "0.00000",
        "601.781",
        "2+FY",
        "0.000",
        "646.103",
        "595.366",
        "5-FZ",
        "1.085"
      ],
      [
        "1",
        "1",
        "Beam",
        "J",
        "OK",
        "263.933",
        "601.781",
        "3-MY",
        "0.439",
        "52.3710",
        "601.781",
        "4+MY",
        "0.087",
        "596.044",
        "618.483",
        "5-FZ",
        "0.964"
      ]
    ]
  }
}
```

**回應 — 斷面 (PROP)**

```json
{
  "RC Beam Checking Result": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_Mr",
      "N_LCB",
      "Rat_N",
      "P_Mu",
      "P_Mr",
      "P_LCB",
      "Rat_P",
      "Vu",
      "pV",
      "V_LCB",
      "Rat_V"
    ],
    "DATA": [
      [
        "0",
        "1",
        "B400x700",
        "I",
        "OK",
        "316.364",
        "2784.82",
        "1",
        "0.114",
        "0.00000",
        "2784.82",
        "1",
        "0.000",
        "342.988",
        "641.230",
        "1",
        "0.535"
      ],
      [
        "0",
        "1",
        "B400x700",
        "M",
        "OK",
        "16.2488",
        "2784.82",
        "1",
        "0.006",
        "326.740",
        "2784.82",
        "1",
        "0.117",
        "257.241",
        "672.003",
        "1",
        "0.383"
      ],
      [
        "0",
        "1",
        "B400x700",
        "J",
        "OK",
        "0.00000",
        "2784.82",
        "1",
        "0.000",
        "369.613",
        "2784.82",
        "1",
        "0.133",
        "85.7471",
        "657.935",
        "1",
        "0.130"
      ]
    ]
  }
}
```

**回應 — 正常使用 (SERVICEABILITY)**

```json
{
  "RC Beam Checking Result": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Span",
      "Section",
      "Bc",
      "Hc",
      "bf",
      "hf",
      "fc",
      "fy",
      "fys",
      "POS",
      "CHK",
      "Top_S",
      "Top_Sa",
      "Bot_S",
      "Bot_Sa"
    ],
    "DATA": [
      [
        "1",
        "1",
        "4.0000",
        "B400x700",
        "0.4000",
        "0.7000",
        "0.0000",
        "0.0000",
        "27579.0",
        "413686",
        "275790",
        "I",
        "OK",
        "0.1200",
        "0.4572",
        "0.0000",
        "0.4572"
      ],
      [
        "1",
        "1",
        "4.0000",
        "B400x700",
        "0.4000",
        "0.7000",
        "0.0000",
        "0.0000",
        "27579.0",
        "413686",
        "275790",
        "M",
        "OK",
        "0.1200",
        "0.4572",
        "0.1200",
        "0.4572"
      ],
      [
        "1",
        "1",
        "4.0000",
        "B400x700",
        "0.4000",
        "0.7000",
        "0.0000",
        "0.0000",
        "27579.0",
        "413686",
        "275790",
        "J",
        "OK",
        "0.0000",
        "0.4572",
        "0.1200",
        "0.4572"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/BC-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/BC-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "LIMIT_STATE": "STRENGTH",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        1
      ]
    },
    "TABLE_NAME": "RC Beam Checking Result",
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "POS",
      "CHK",
      "N_Mu",
      "N_Mr",
      "N_LCB",
      "Rat_N",
      "P_Mu",
      "P_Mr",
      "P_LCB",
      "Rat_P",
      "Vu",
      "pV",
      "V_LCB",
      "Rat_V"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 32. `BC-REPORT` — Beam Checking Report（梁檢核報告）<a id="bc-report"></a>

> **功能** 將梁檢核結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738237510809) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738274509337)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/BC-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/BC-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 梁檢核報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"REPORT_TYPE"` | string | - | **Required** |
| 2 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" | `"CURRENT_MODE_MEMB"` | string | - | Optional |
| 3 | [General] 報告模式 · Graphic: "Graphic" · Summary: "Summary" | `"CURRENT_MODE_PROP"` | string | - | Optional |
| 4 | [General] 報告模式（通用） · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" | `"CURRENT_MODE"` | string | - | Optional |
| 5 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 5.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 5.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 6 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 7 | [General] 詳細輸出位置選項 | `"DETAIL_POSITIONS"` | object | - | Optional |
| 7.1 | └ [General] I | `"END_I"` | boolean | true | Optional |
| 7.2 | └ [General] M | `"MID"` | boolean | false | Optional |
| 7.3 | └ [General] J | `"END_J"` | boolean | false | Optional |
| 8 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 9 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Beam Checking report",
      "additionalProperties": false,
      "required": [
        "REPORT_TYPE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "REPORT_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "CURRENT_MODE_MEMB": {
          "type": "string",
          "description": "Output when sorted by member (buttons of the result dialog) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB"
          ]
        },
        "CURRENT_MODE_PROP": {
          "type": "string",
          "description": "Output when sorted by section (Detail and Summary By LCB are disabled in section order) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Summary"
          ]
        },
        "CURRENT_MODE": {
          "type": "string",
          "description": "Report kind used when the mode of the REPORT_TYPE (CURRENT_MODE_MEMB / CURRENT_MODE_PROP) is not given; matched without regard to case",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "DETAIL_POSITIONS": {
          "type": "object",
          "description": "Option for Detail print position (I / M / J check boxes of the beam result dialog)",
          "additionalProperties": false,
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
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- **Member - Detail / Member - Graphic / Member - Summary By LCB / Member - Summary** — `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`
- **Section - Graphic / Section - Summary** — `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`, `DETAILS`

### Request / Response JSON

**LRFD24 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_Detail",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    },
    "DETAIL_POSITIONS": {
      "END_I": false,
      "MID": false,
      "END_J": true
    }
  }
}
```

**LRFD24 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_MEMB_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD24 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_PROP_Graphic.jpg",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD24 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_PROP_Summary",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD24 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_24_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_24_MEMB_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_24_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_24_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_24_PROP_Graphic.jpg",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

**LRFD24 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_24_PROP_Summary.txt",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

**LRFD20 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_20_Detail",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    },
    "DETAIL_POSITIONS": {
      "END_I": false,
      "MID": false,
      "END_J": true
    }
  }
}
```

**LRFD20 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_20_MEMB_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_20_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_20_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    }
  }
}
```

**LRFD20 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_20_PROP_Graphic.jpg",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD20 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_20_PROP_Summary",
    "SECTIONS": [
      1
    ]
  }
}
```

**LRFD20 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_20_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_20_MEMB_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_20_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_20_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_20_PROP_Graphic.jpg",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

**LRFD20 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "PARTIAL_SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\BC_20_PROP_Summary.txt",
  "MESSAGE": "Some elements were skipped. See DETAILS.",
  "DETAILS": [
    "Elem 7: Not an RC beam (the member type is not Beam)."
  ]
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/BC-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/BC-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "BC_24_Detail",
    "ELEMS": {
      "KEYS": [
        1,
        2
      ]
    },
    "DETAIL_POSITIONS": {
      "END_I": false,
      "MID": false,
      "END_J": true
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 33. `CD-ANAL` — Column Design Perform（執行柱設計）<a id="cd-anal"></a>

> **功能** 執行柱設計。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738236128793) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738251691033)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CD-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CD-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行柱設計（RC 規範設計） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元："ALL" · 按單元號："ELEMS" · 按斷面號："SECTIONS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Section No." 時] 斷面編號 | `"SECTIONS"` | array | - | **Required** |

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
      "description": "Column Design perform (RC Code Design)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all elements, ELEMS: by element numbers, SECTIONS: by section numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SECTIONS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section No. input. Required when PERFORM_TYPE is SECTIONS.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- **按單元編號 (ELEMS)** — `message`
- **全部單元 (ALL) / 按斷面編號 (SECTIONS)** — `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        105,
        915
      ]
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按斷面編號 (SECTIONS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SECTIONS",
    "SECTIONS": [
      2
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "message": "success"
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按斷面編號 (SECTIONS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CD-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CD-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        105,
        915
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 34. `CD-TABLE` — Column Design Table（柱設計結果表）<a id="cd-table"></a>

> **功能** 以表格形式返回柱設計結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738230363929) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738292710681)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CD-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CD-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 柱設計結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"TABLE_TYPE"` | string | - | **Required** |
| 2 | [General] 主排序選項 · SECT: 0 · MEMB: 1 | `"PRI_SORT"` | integer | 1 | Optional |
| 3 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 4 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 4.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 4.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 5 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Column Design result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "required": [
        "TABLE_TYPE"
      ],
      "properties": {
        "TABLE_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "PRI_SORT": {
          "type": "integer",
          "description": "Primary sorting option (Member sort): 0 = SECT, 1 = MEMB",
          "default": 1,
          "enum": [
            0,
            1
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive; any other name is rejected). Empty or omitted = all columns. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "MEMB",
              "SECT",
              "Section",
              "t",
              "Bc",
              "a",
              "Hc",
              "b",
              "fc",
              "Height",
              "fy",
              "fys",
              "CHK",
              "LCB",
              "POS",
              "Pu",
              "Rat_P",
              "Mc",
              "Rat_M",
              "Ast",
              "V_LCB",
              "V_POS",
              "Asvy",
              "Asvz",
              "Ties_Spirals",
              "Vu",
              "Rat_V"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Result Table` — `MEMB`, `SECT`, `Section`, `t`, `Bc`, `a`, `Hc`, `b`, `fc`, `Height`, `fy`, `fys`, `CHK`, `LCB`, `POS`, `Pu`, `Rat_P`, `Mc`, `Rat_M`, `Ast`, `V_LCB`, `V_POS`, `Asvy`, `Asvz`, `Ties_Spirals`, `Vu`, `Rat_V`

### Request / Response JSON

**請求 — 構件 (MEMB)**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**請求 — 斷面 (PROP)**

```json
{
  "Argument": {
    "TABLE_TYPE": "PROP",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**回應 — 構件 (MEMB)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "t",
      "Bc",
      "a",
      "Hc",
      "b",
      "fc",
      "Height",
      "fy",
      "fys",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Rat_P",
      "Mc",
      "Rat_M",
      "Ast",
      "V_LCB",
      "V_POS",
      "Asvy",
      "Asvz",
      "Ties_Spirals",
      "Vu",
      "Rat_V"
    ],
    "DATA": [
      [
        "5",
        "2",
        "C500x500",
        "0.0000",
        "0.5000",
        "0.0000",
        "0.5000",
        "0.0000",
        "27579.0",
        "3.0000",
        "413686",
        "275790",
        "**V",
        "1",
        "J",
        "367.972",
        "0.959",
        "316.364",
        "0.959",
        "0.0034",
        "1",
        "J",
        "0.0000",
        "0.0000",
        "2.0-#4  @0.304",
        "311.311",
        "1.146"
      ],
      [
        "6",
        "2",
        "C500x500",
        "0.0000",
        "0.5000",
        "0.0000",
        "0.5000",
        "0.0000",
        "27579.0",
        "3.0000",
        "413686",
        "275790",
        "**V",
        "1",
        "J",
        "367.972",
        "0.959",
        "316.364",
        "0.959",
        "0.0034",
        "1",
        "J",
        "0.0000",
        "0.0000",
        "2.0-#4  @0.304",
        "370.958",
        "1.178"
      ]
    ]
  }
}
```

**回應 — 斷面 (PROP)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "t",
      "Bc",
      "a",
      "Hc",
      "b",
      "fc",
      "Height",
      "fy",
      "fys",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Rat_P",
      "Mc",
      "Rat_M",
      "Ast",
      "V_LCB",
      "V_POS",
      "Asvy",
      "Asvz",
      "Ties_Spirals",
      "Vu",
      "Rat_V"
    ],
    "DATA": [
      [
        "0",
        "2",
        "C500x500",
        "0.0000",
        "0.5000",
        "0.0000",
        "0.5000",
        "0.0000",
        "27579.0",
        "3.0000",
        "413686",
        "275790",
        "**V",
        "1",
        "J",
        "367.972",
        "0.959",
        "316.364",
        "0.959",
        "0.0034",
        "1",
        "J",
        "0.0000",
        "0.0000",
        "2.0-#4  @0.304",
        "370.958",
        "1.178"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CD-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CD-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 35. `CD-REPORT` — Column Design Report（柱設計報告）<a id="cd-report"></a>

> **功能** 將柱設計結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738227830297) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738280917785)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CD-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CD-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 柱設計報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"REPORT_TYPE"` | string | - | **Required** |
| 2 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" · Draw PM Curve: "PMCurve" | `"CURRENT_MODE_MEMB"` | string | - | Optional |
| 3 | [General] 報告模式 · Graphic: "Graphic" · Summary: "Summary" · Draw PM Curve: "PMCurve" | `"CURRENT_MODE_PROP"` | string | - | Optional |
| 4 | [General] 報告模式（通用） · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" · Draw PM Curve: "PMCurve" | `"CURRENT_MODE"` | string | - | Optional |
| 5 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 5.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 5.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 6 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 7 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 8 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Column Design report",
      "additionalProperties": false,
      "required": [
        "REPORT_TYPE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "REPORT_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "CURRENT_MODE_MEMB": {
          "type": "string",
          "description": "Output when sorted by member (buttons of the result dialog) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB",
            "PMCurve"
          ]
        },
        "CURRENT_MODE_PROP": {
          "type": "string",
          "description": "Output when sorted by section (Detail and Summary By LCB are disabled in section order) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Summary",
            "PMCurve"
          ]
        },
        "CURRENT_MODE": {
          "type": "string",
          "description": "Report kind used when the mode of the REPORT_TYPE (CURRENT_MODE_MEMB / CURRENT_MODE_PROP) is not given; matched without regard to case",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB",
            "PMCurve"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`

### Request / Response JSON

**LRFD24 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_MEMB_Detail",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_MEMB_PMCurve",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_PROP_Graphic.jpg",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD24 請求 — Section - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_PROP_PMCurve",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD24 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_PROP_Summary",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD24 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_MEMB_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_MEMB_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_PROP_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_PROP_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_24_PROP_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD20 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_MEMB_Detail",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_MEMB_PMCurve",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_PROP_Graphic.jpg",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD20 請求 — Section - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_PROP_PMCurve",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD20 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_20_PROP_Summary",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD20 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_MEMB_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_MEMB_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_PROP_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_PROP_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CD_20_PROP_Summary.txt",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CD-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CD-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CD_24_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 36. `CC-ANAL` — Column Checking Perform（執行柱檢核）<a id="cc-anal"></a>

> **功能** 執行柱檢核。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738211981849) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738283304089)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CC-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CC-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行柱檢核（RC 規範檢核） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元："ALL" · 按單元號："ELEMS" · 按斷面號："SECTIONS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Section No." 時] 斷面編號 | `"SECTIONS"` | array | - | **Required** |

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
      "description": "Column Checking perform (RC Code Check)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all elements, ELEMS: by element numbers, SECTIONS: by section numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SECTIONS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section No. input. Required when PERFORM_TYPE is SECTIONS.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- **按單元編號 (ELEMS)** — `message`
- **全部單元 (ALL) / 按斷面編號 (SECTIONS)** — `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        1059
      ]
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按斷面編號 (SECTIONS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SECTIONS",
    "SECTIONS": [
      2
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "message": "success"
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按斷面編號 (SECTIONS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CC-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CC-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        1059
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 37. `CC-TABLE` — Column Checking Table（柱檢核結果表）<a id="cc-table"></a>

> **功能** 以表格形式返回柱檢核結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738213884953) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738327706777)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CC-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CC-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 柱檢核結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"TABLE_TYPE"` | string | - | **Required** |
| 2 | [General] 主排序選項 · SECT: 0 · MEMB: 1 | `"PRI_SORT"` | integer | 1 | Optional |
| 3 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 4 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 4.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 4.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 5 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Column Checking result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "required": [
        "TABLE_TYPE"
      ],
      "properties": {
        "TABLE_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "PRI_SORT": {
          "type": "integer",
          "description": "Primary sorting option (Member sort): 0 = SECT, 1 = MEMB",
          "default": 1,
          "enum": [
            0,
            1
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive; any other name is rejected). Empty or omitted = all columns. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "MEMB",
              "SECT",
              "Section",
              "t",
              "Bc",
              "a",
              "Hc",
              "b",
              "fc",
              "Height",
              "fy",
              "fys",
              "CHK",
              "LCB",
              "POS",
              "Ast",
              "Rho",
              "Pr_max",
              "Pu",
              "Mc",
              "Pr",
              "Mr",
              "Rat_P",
              "Rat_M",
              "V_LCB",
              "Asvy",
              "Asvz",
              "Vu",
              "Rat_V"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- **構件 (MEMB)** — `Result Table` — `MEMB`, `SECT`, `Section`, `Bc`, `Hc`, `Height`, `fc`, `fy`, `CHK`, `LCB`, `POS`, `Pu`, `Pr`, `Rat_P`, `Mc`, `Mr`, `Rat_M`, `V_LCB`, `Vu`, `Rat_V`
- **斷面 (PROP)** — `Result Table` — `MEMB`, `SECT`, `Section`, `Bc`, `Hc`, `fc`, `Height`, `fy`, `CHK`, `LCB`, `POS`, `Pu`, `Mc`, `Pr`, `Mr`, `Rat_P`, `Rat_M`, `V_LCB`, `Vu`, `Rat_V`

### Request / Response JSON

**請求 — 構件 (MEMB)**

```json
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        2
      ]
    },
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "Bc",
      "Hc",
      "Height",
      "fc",
      "fy",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Pr",
      "Rat_P",
      "Mc",
      "Mr",
      "Rat_M",
      "V_LCB",
      "Vu",
      "Rat_V"
    ]
  }
}
```

**請求 — 斷面 (PROP)**

```json
{
  "Argument": {
    "TABLE_TYPE": "PROP",
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    },
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "Bc",
      "Hc",
      "Height",
      "fc",
      "fy",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Pr",
      "Rat_P",
      "Mc",
      "Mr",
      "Rat_M",
      "V_LCB",
      "Vu",
      "Rat_V"
    ]
  }
}
```

**回應 — 構件 (MEMB)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "Bc",
      "Hc",
      "Height",
      "fc",
      "fy",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Pr",
      "Rat_P",
      "Mc",
      "Mr",
      "Rat_M",
      "V_LCB",
      "Vu",
      "Rat_V"
    ],
    "DATA": [
      [
        "2",
        "2",
        "Column",
        "0.5000",
        "0.5000",
        "3.0000",
        "32000.0",
        "460000",
        "OK",
        "3+MY",
        "J",
        "619.122",
        "740.828",
        "0.836",
        "492.613",
        "589.449",
        "0.836",
        "5-FZ",
        "257.958",
        "0.347"
      ]
    ]
  }
}
```

**回應 — 斷面 (PROP)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "MEMB",
      "SECT",
      "Section",
      "Bc",
      "Hc",
      "fc",
      "Height",
      "fy",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Mc",
      "Pr",
      "Mr",
      "Rat_P",
      "Rat_M",
      "V_LCB",
      "Vu",
      "Rat_V"
    ],
    "DATA": [
      [
        "0",
        "2",
        "C500x500",
        "0.5000",
        "0.5000",
        "27579.0",
        "3.0000",
        "413686",
        "**V",
        "1",
        "J",
        "367.972",
        "316.364",
        "605.258",
        "520.370",
        "0.608",
        "0.608",
        "1",
        "528.959",
        "1.360"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CC-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CC-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_TYPE": "MEMB",
    "PRI_SORT": 1,
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        2
      ]
    },
    "COMPONENTS": [
      "MEMB",
      "SECT",
      "Section",
      "Bc",
      "Hc",
      "Height",
      "fc",
      "fy",
      "CHK",
      "LCB",
      "POS",
      "Pu",
      "Pr",
      "Rat_P",
      "Mc",
      "Mr",
      "Rat_M",
      "V_LCB",
      "Vu",
      "Rat_V"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 38. `CC-REPORT` — Column Checking Report（柱檢核報告）<a id="cc-report"></a>

> **功能** 將柱檢核結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738229302169) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738275205657)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/CC-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/CC-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 柱檢核報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 排序依據 · 構件: "MEMB" · 斷面: "PROP" | `"REPORT_TYPE"` | string | - | **Required** |
| 2 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" · Draw PM Curve: "PMCurve" | `"CURRENT_MODE_MEMB"` | string | - | Optional |
| 3 | [General] 報告模式 · Graphic: "Graphic" · Summary: "Summary" · Draw PM Curve: "PMCurve" | `"CURRENT_MODE_PROP"` | string | - | Optional |
| 4 | [General] 報告模式（通用） · Graphic: "Graphic" · Detail: "Detail" · Summary: "Summary" · Summary By LCB: "SUMMARY BY LCB" · Draw PM Curve: "PMCurve" | `"CURRENT_MODE"` | string | - | Optional |
| 5 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 5.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 5.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 6 | [General] 斷面編號 | `"SECTIONS"` | array | - | Optional |
| 7 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 8 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Column Checking report",
      "additionalProperties": false,
      "required": [
        "REPORT_TYPE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "REPORT_TYPE": {
          "type": "string",
          "description": "Sorted by: MEMB (Member) or PROP (Section)",
          "enum": [
            "MEMB",
            "PROP"
          ]
        },
        "CURRENT_MODE_MEMB": {
          "type": "string",
          "description": "Output when sorted by member (buttons of the result dialog) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB",
            "PMCurve"
          ]
        },
        "CURRENT_MODE_PROP": {
          "type": "string",
          "description": "Output when sorted by section (Detail and Summary By LCB are disabled in section order) Takes precedence over CURRENT_MODE.",
          "enum": [
            "Graphic",
            "Summary",
            "PMCurve"
          ]
        },
        "CURRENT_MODE": {
          "type": "string",
          "description": "Report kind used when the mode of the REPORT_TYPE (CURRENT_MODE_MEMB / CURRENT_MODE_PROP) is not given; matched without regard to case",
          "enum": [
            "Graphic",
            "Detail",
            "Summary",
            "SUMMARY BY LCB",
            "PMCurve"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Element selection. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SECTIONS": {
          "type": "array",
          "description": "Section numbers. Use either ELEMS or SECTIONS, not both. Omit both for all elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`

### Request / Response JSON

**LRFD24 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_MEMB_Detail",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_MEMB_PMCurve",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD24 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_PROP_Graphic.jpg",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD24 請求 — Section - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_PROP_PMCurve",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD24 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_PROP_Summary",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD24 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_MEMB_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_MEMB_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_PROP_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_PROP_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_24_PROP_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD20 請求 — Member - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Detail**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_MEMB_Detail",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_MEMB_PMCurve",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary By LCB**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "SUMMARY BY LCB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_MEMB_SUMMARY_BY_LCB",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Member - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE_MEMB": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_MEMB_Summary",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
```

**LRFD20 請求 — Section - Graphic**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_PROP_Graphic.jpg",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD20 請求 — Section - Draw PM Curve**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "PMCurve",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_PROP_PMCurve",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD20 請求 — Section - Summary**

```json
{
  "Argument": {
    "REPORT_TYPE": "PROP",
    "CURRENT_MODE_PROP": "Summary",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_20_PROP_Summary",
    "SECTIONS": [
      2
    ]
  }
}
```

**LRFD20 回應 — Member - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_MEMB_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_MEMB_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary By LCB**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_MEMB_SUMMARY_BY_LCB.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Member - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_MEMB_Summary.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_PROP_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Draw PM Curve**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_PROP_PMCurve.txt",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Section - Summary**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\CC_20_PROP_Summary.txt",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/CC-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/CC-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "CC_24_Graphic.jpg",
    "CURRENT_MODE_MEMB": "Graphic",
    "ELEMS": {
      "KEYS": [
        5,
        6
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 39. `PBD-ANAL` — Plate Beam Design Perform（執行板梁設計）<a id="pbd-anal"></a>

> **功能** 執行板梁設計。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738236498585) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738288802201)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBD-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBD-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行板梁設計（RC 規範設計） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元: "ALL" · 按單元編號: "ELEMS" · 按子域編號: "SUB_DOMAINS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Sub-Domain No." 時] 子域編號 | `"SUB_DOMAINS"` | array | - | **Required** |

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
      "description": "Plate Beam Design perform (RC Code Design)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all plate elements, ELEMS: by element numbers, SUB_DOMAINS: by sub-domain numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SUB_DOMAINS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Element numbers to perform. When both selectors are given, KEYS is used",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Element number range, e.g. \"1to10\""
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "TO": "101to120"
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SUB_DOMAINS",
    "SUB_DOMAINS": [
      1
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBD-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBD-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "TO": "101to120"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 40. `PBD-TABLE` — Plate Beam Design Table（板梁設計結果表）<a id="pbd-table"></a>

> **功能** 以表格形式返回板梁設計結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738230566041) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738293137433)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBD-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBD-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板梁設計結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 2 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 2.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 4 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 5 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 6 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 6.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 6.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 6.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 6.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 7 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 7.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 7.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 8 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Plate Beam Design result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "properties": {
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive; any other name is rejected). Empty or omitted = all columns. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "Sub-Domain_No",
              "Sub_Domain",
              "Major_Dir",
              "CHK",
              "Pos_Req_As",
              "Pos_Elem",
              "Pos_Node",
              "Pos_LCB_M",
              "Pos_Mu",
              "Pos_Mr",
              "Pos_Ratio_M",
              "Neg_Req_As",
              "Neg_Elem",
              "Neg_Node",
              "Neg_LCB_M",
              "Neg_Mu",
              "Neg_Mr",
              "Neg_Ratio_M",
              "V_Elem",
              "V_Node",
              "LCB_V",
              "Vu",
              "Vr",
              "Ratio_V",
              "As_V",
              "Stirrup"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Result Table` — `Sub-Domain_No`, `Sub_Domain`, `Major_Dir`, `CHK`

### Request / Response JSON

**請求**

```json
{
  "Argument": {
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    },
    "COMPONENTS": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK"
    ]
  }
}
```

**回應**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK"
    ],
    "DATA": [
      [
        "1",
        "SDB",
        "Dir1",
        "OK"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBD-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBD-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    },
    "COMPONENTS": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 41. `PBD-REPORT` — Plate Beam Design Report（板梁設計報告）<a id="pbd-report"></a>

> **功能** 將板梁設計結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738228204825) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738265135641)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBD-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBD-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板梁設計報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" | `"CURRENT_MODE"` | string | - | **Required** |
| 2 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 2.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 5 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Plate Beam Design report",
      "additionalProperties": false,
      "required": [
        "CURRENT_MODE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "CURRENT_MODE": {
          "type": "string",
          "description": "Output (buttons of the plate result dialog)",
          "enum": [
            "Graphic",
            "Detail"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`

### Request / Response JSON

**LRFD24 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBD_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD24 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBD_24_Detail",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD24 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBD_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBD_24_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBD_20_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD20 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBD_20_Detail",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD20 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBD_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBD_20_Detail.doc",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBD-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBD-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBD_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 42. `PBC-ANAL` — Plate Beam Checking Perform（執行板梁檢核）<a id="pbc-anal"></a>

> **功能** 執行板梁檢核。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738229428889) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738284070809)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBC-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBC-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行板梁檢核（RC 規範檢核） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元: "ALL" · 按單元編號: "ELEMS" · 按子域編號: "SUB_DOMAINS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Sub-Domain No." 時] 子域編號 | `"SUB_DOMAINS"` | array | - | **Required** |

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
      "description": "Plate Beam Checking perform (RC Code Check)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all plate elements, ELEMS: by element numbers, SUB_DOMAINS: by sub-domain numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SUB_DOMAINS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Element numbers to perform. When both selectors are given, KEYS is used",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Element number range, e.g. \"1to10\""
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "TO": "101to120"
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SUB_DOMAINS",
    "SUB_DOMAINS": [
      1
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBC-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBC-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "TO": "101to120"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 43. `PBC-TABLE` — Plate Beam Checking Table（板梁檢核結果表）<a id="pbc-table"></a>

> **功能** 以表格形式返回板梁檢核結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738240093849) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738298647833)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBC-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBC-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板梁檢核結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 結果 · 強度: "STRENGTH" · 正常使用: "SERVICEABILITY" | `"LIMIT_STATE"` | string | - | **Required** |
| 2 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 3 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 3.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 3.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 4 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 5 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 6 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 7 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 7.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 7.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 7.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 7.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 8 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 8.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 8.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 9 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Plate Beam Checking result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "required": [
        "LIMIT_STATE"
      ],
      "properties": {
        "LIMIT_STATE": {
          "type": "string",
          "description": "Results view of the check dialog: Strength or Serviceability columns",
          "enum": [
            "STRENGTH",
            "SERVICEABILITY"
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive). Only the columns of the LIMIT_STATE view are accepted: STRENGTH = common + strength columns, SERVICEABILITY = common + serviceability columns. Empty or omitted = all columns of the view. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "Sub-Domain_No",
              "Sub_Domain",
              "Major_Dir",
              "CHK",
              "Pos_Use_As",
              "Pos_Elem",
              "Pos_Node",
              "Pos_LCB_M",
              "Pos_Mu",
              "Pos_Mr",
              "Pos_Ratio_M",
              "Neg_Use_As",
              "Neg_Elem",
              "Neg_Node",
              "Neg_LCB_M",
              "Neg_Mu",
              "Neg_Mr",
              "Neg_Ratio_M",
              "V_Elem",
              "V_Node",
              "LCB_V",
              "Vu",
              "Vr",
              "Ratio_V",
              "Top_Elem",
              "Top_Node",
              "Top_LCB",
              "Top_S",
              "Top_Sa",
              "Bot_Elem",
              "Bot_Node",
              "Bot_LCB",
              "Bot_S",
              "Bot_Sa"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- **正常使用 (SERVICEABILITY)** — `Result Table` — `Sub-Domain_No`, `CHK`, `Top_S`
- **強度 (STRENGTH)** — `Result Table` — `Sub-Domain_No`, `Sub_Domain`, `Major_Dir`, `CHK`, `Pos_Use_As`, `Pos_Elem`, `Pos_Node`, `Pos_LCB_M`, `Pos_Mu`, `Pos_Mr`, `Pos_Ratio_M`, `Neg_Use_As`, `Neg_Elem`, `Neg_Node`, `Neg_LCB_M`, `Neg_Mu`, `Neg_Mr`, `Neg_Ratio_M`, `V_Elem`, `V_Node`, `LCB_V`, `Vu`, `Vr`, `Ratio_V`

### Request / Response JSON

**請求 — 正常使用 (SERVICEABILITY)**

```json
{
  "Argument": {
    "LIMIT_STATE": "SERVICEABILITY",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    },
    "COMPONENTS": [
      "Sub-Domain_No",
      "CHK",
      "Top_S"
    ]
  }
}
```

**請求 — 強度 (STRENGTH)**

```json
{
  "Argument": {
    "LIMIT_STATE": "STRENGTH",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**回應 — 正常使用 (SERVICEABILITY)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "CHK",
      "Top_S"
    ],
    "DATA": [
      [
        "1",
        "OK*",
        "0.2000"
      ]
    ]
  }
}
```

**回應 — 強度 (STRENGTH)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK",
      "Pos_Use_As",
      "Pos_Elem",
      "Pos_Node",
      "Pos_LCB_M",
      "Pos_Mu",
      "Pos_Mr",
      "Pos_Ratio_M",
      "Neg_Use_As",
      "Neg_Elem",
      "Neg_Node",
      "Neg_LCB_M",
      "Neg_Mu",
      "Neg_Mr",
      "Neg_Ratio_M",
      "V_Elem",
      "V_Node",
      "LCB_V",
      "Vu",
      "Vr",
      "Ratio_V"
    ],
    "DATA": [
      [
        "1",
        "SDB",
        "Dir1",
        "OK",
        "0.0019",
        "9",
        "14",
        "2",
        "0.00000",
        "153.338",
        "0.0000",
        "0.0010",
        "8",
        "13",
        "1",
        "63.7335",
        "89.7941",
        "0.7098",
        "8",
        "13",
        "1",
        "34.5023",
        "408.883",
        "0.0844"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBC-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBC-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "LIMIT_STATE": "SERVICEABILITY",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    },
    "COMPONENTS": [
      "Sub-Domain_No",
      "CHK",
      "Top_S"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 44. `PBC-REPORT` — Plate Beam Checking Report（板梁檢核報告）<a id="pbc-report"></a>

> **功能** 將板梁檢核結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738209117081) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738275892761)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PBC-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PBC-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板梁檢核報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" | `"CURRENT_MODE"` | string | - | **Required** |
| 2 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 2.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 5 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Plate Beam Checking report",
      "additionalProperties": false,
      "required": [
        "CURRENT_MODE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "CURRENT_MODE": {
          "type": "string",
          "description": "Output (buttons of the plate result dialog)",
          "enum": [
            "Graphic",
            "Detail"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`

### Request / Response JSON

**LRFD24 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBC_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD24 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBC_24_Detail",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD24 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBC_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBC_24_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBC_20_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD20 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBC_20_Detail",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
```

**LRFD20 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBC_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PBC_20_Detail.doc",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PBC-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PBC-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PBC_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        8,
        9
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 45. `PCD-ANAL` — Plate Column Design Perform（執行板柱設計）<a id="pcd-anal"></a>

> **功能** 執行板柱設計。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738236921881) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738303295641)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCD-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCD-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行板柱設計（RC 規範設計） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元: "ALL" · 按單元編號: "ELEMS" · 按子域編號: "SUB_DOMAINS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Sub-Domain No." 時] 子域編號 | `"SUB_DOMAINS"` | array | - | **Required** |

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
      "description": "Plate Column Design perform (RC Code Design)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all plate elements, ELEMS: by element numbers, SUB_DOMAINS: by sub-domain numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SUB_DOMAINS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Element numbers to perform. When both selectors are given, KEYS is used",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Element number range, e.g. \"1to10\""
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        10,
        11,
        12
      ]
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SUB_DOMAINS",
    "SUB_DOMAINS": [
      2
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCD-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCD-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        10,
        11,
        12
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 46. `PCD-TABLE` — Plate Column Design Table（板柱設計結果表）<a id="pcd-table"></a>

> **功能** 以表格形式返回板柱設計結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738230818969) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738336880153)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCD-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCD-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板柱設計結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 2 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 2.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 4 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 5 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 6 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 6.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 6.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 6.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 6.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 7 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 7.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 7.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 8 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Plate Column Design result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "properties": {
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive; any other name is rejected). Empty or omitted = all columns. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "Sub-Domain_No",
              "Sub_Domain",
              "Major_Dir",
              "CHK",
              "Pos_Req_As",
              "Pos_Elem",
              "Pos_Node",
              "Pos_LCB_M",
              "Pos_Mu",
              "Pos_Mr",
              "Pos_Pu",
              "Pos_Pr",
              "Pos_Ratio_M",
              "Neg_Req_As",
              "Neg_Elem",
              "Neg_Node",
              "Neg_LCB_M",
              "Neg_Mu",
              "Neg_Mr",
              "Neg_Pu",
              "Neg_Pr",
              "Neg_Ratio_M",
              "V_Elem",
              "V_Node",
              "LCB_V",
              "Vu",
              "Vr",
              "Ratio_V",
              "As_V",
              "Stirrup"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Result Table` — `Sub-Domain_No`, `Sub_Domain`, `Major_Dir`, `CHK`, `Pos_Req_As`, `Pos_Elem`, `Pos_Node`, `Pos_LCB_M`, `Pos_Mu`, `Pos_Mr`, `Pos_Pu`, `Pos_Pr`, `Pos_Ratio_M`, `Neg_Req_As`, `Neg_Elem`, `Neg_Node`, `Neg_LCB_M`, `Neg_Mu`, `Neg_Mr`, `Neg_Pu`, `Neg_Pr`, `Neg_Ratio_M`, `V_Elem`, `V_Node`, `LCB_V`, `Vu`, `Vr`, `Ratio_V`, `As_V`, `Stirrup`

### Request / Response JSON

兩個版本的請求和 `HEAD` 列相同。官方回應範例的記錄和數值不同，因此同時列出兩個回應。

**請求**

```json
{
  "Argument": {
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD24 回應**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK",
      "Pos_Req_As",
      "Pos_Elem",
      "Pos_Node",
      "Pos_LCB_M",
      "Pos_Mu",
      "Pos_Mr",
      "Pos_Pu",
      "Pos_Pr",
      "Pos_Ratio_M",
      "Neg_Req_As",
      "Neg_Elem",
      "Neg_Node",
      "Neg_LCB_M",
      "Neg_Mu",
      "Neg_Mr",
      "Neg_Pu",
      "Neg_Pr",
      "Neg_Ratio_M",
      "V_Elem",
      "V_Node",
      "LCB_V",
      "Vu",
      "Vr",
      "Ratio_V",
      "As_V",
      "Stirrup"
    ],
    "DATA": [
      [
        "2",
        "SDC",
        "Dir1",
        "OK",
        "0.0000",
        "10",
        "16",
        "2",
        "0.00000",
        "0.00000",
        "0.00000",
        "4529.69",
        "0.0000",
        "0.0000",
        "10",
        "13",
        "2",
        "45.8882",
        "66.5227",
        "0.00000",
        "0.00000",
        "0.6898",
        "10",
        "14",
        "1",
        "34.5023",
        "599.247",
        "0.0576",
        "0.0521",
        "2-#4@0.1951"
      ]
    ]
  }
}
```

**LRFD20 回應**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK",
      "Pos_Req_As",
      "Pos_Elem",
      "Pos_Node",
      "Pos_LCB_M",
      "Pos_Mu",
      "Pos_Mr",
      "Pos_Pu",
      "Pos_Pr",
      "Pos_Ratio_M",
      "Neg_Req_As",
      "Neg_Elem",
      "Neg_Node",
      "Neg_LCB_M",
      "Neg_Mu",
      "Neg_Mr",
      "Neg_Pu",
      "Neg_Pr",
      "Neg_Ratio_M",
      "V_Elem",
      "V_Node",
      "LCB_V",
      "Vu",
      "Vr",
      "Ratio_V",
      "As_V",
      "Stirrup"
    ],
    "DATA": [
      [
        "2",
        "SDC",
        "Dir1",
        "OK",
        "0.0000",
        "10",
        "16",
        "1",
        "0.00000",
        "0.00000",
        "0.00000",
        "4529.69",
        "0.0000",
        "0.0000",
        "10",
        "13",
        "1",
        "63.7335",
        "66.5227",
        "0.00000",
        "0.00000",
        "0.9581",
        "10",
        "14",
        "1",
        "34.5023",
        "599.247",
        "0.0576",
        "0.0521",
        "2-#4@0.1951"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCD-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCD-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "RESULT": 0,
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 47. `PCD-REPORT` — Plate Column Design Report（板柱設計報告）<a id="pcd-report"></a>

> **功能** 將板柱設計結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738228543385) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738265747993)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCD-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCD-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板柱設計報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" | `"CURRENT_MODE"` | string | - | **Required** |
| 2 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 2.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 5 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Plate Column Design report",
      "additionalProperties": false,
      "required": [
        "CURRENT_MODE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "CURRENT_MODE": {
          "type": "string",
          "description": "Output (buttons of the plate result dialog)",
          "enum": [
            "Graphic",
            "Detail"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`

### Request / Response JSON

**LRFD24 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCD_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD24 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCD_24_Detail",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD24 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCD_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCD_24_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCD_20_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD20 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCD_20_Detail",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD20 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCD_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCD_20_Detail.doc",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCD-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCD-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCD_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 48. `PCC-ANAL` — Plate Column Checking Perform（執行板柱檢核）<a id="pcc-anal"></a>

> **功能** 執行板柱檢核。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738229803801) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738291830681)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCC-ANAL`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCC-ANAL`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 執行板柱檢核（RC 規範檢核） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行物件 · 全部單元: "ALL" · 按單元編號: "ELEMS" · 按子域編號: "SUB_DOMAINS" | `"PERFORM_TYPE"` | string | ALL | Optional |
| 2 | [當 PERFORM_TYPE = "By Element No." 時] 單元編號 | `"ELEMS"` | object | - | **Required** |
| 2.1 | └ [當 PERFORM_TYPE = "By Element No." 時] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [當 PERFORM_TYPE = "By Element No." 時] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [當 PERFORM_TYPE = "By Sub-Domain No." 時] 子域編號 | `"SUB_DOMAINS"` | array | - | **Required** |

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
      "description": "Plate Column Checking perform (RC Code Check)",
      "additionalProperties": false,
      "properties": {
        "PERFORM_TYPE": {
          "type": "string",
          "description": "Select target type for design calculation. ALL: all plate elements, ELEMS: by element numbers, SUB_DOMAINS: by sub-domain numbers.",
          "default": "ALL",
          "enum": [
            "ALL",
            "ELEMS",
            "SUB_DOMAINS"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate element selection. Give one of KEYS or TO (when both are given the product uses KEYS).",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Element numbers to perform. When both selectors are given, KEYS is used",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Element number range, e.g. \"1to10\""
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `MESSAGE`

### Request / Response JSON

**請求 — 按單元編號 (ELEMS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        10,
        11,
        12
      ]
    }
  }
}
```

**請求 — 全部單元 (ALL)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**請求 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "Argument": {
    "PERFORM_TYPE": "SUB_DOMAINS",
    "SUB_DOMAINS": [
      2
    ]
  }
}
```

**回應 — 按單元編號 (ELEMS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 全部單元 (ALL)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

**回應 — 按子域編號 (SUB_DOMAINS)**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCC-ANAL"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCC-ANAL

payload = json.loads(r'''
{
  "Argument": {
    "PERFORM_TYPE": "ELEMS",
    "ELEMS": {
      "KEYS": [
        10,
        11,
        12
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 49. `PCC-TABLE` — Plate Column Checking Table（板柱檢核結果表）<a id="pcc-table"></a>

> **功能** 以表格形式返回板柱檢核結果。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738240305945) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738313020697)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCC-TABLE`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCC-TABLE`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板柱檢核結果表（結果對話方塊的 Copy Table） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 結果 · 強度: "STRENGTH" · 正常使用: "SERVICEABILITY" | `"LIMIT_STATE"` | string | - | **Required** |
| 2 | [General] 結果顯示選項 · 全部: 0 · OK: 1 · NG: 2 | `"RESULT"` | integer | 0 | Optional |
| 3 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 3.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 3.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 4 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 5 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 6 | [一般] 表格名稱 | `"TABLE_NAME"` | string | - | Optional |
| 7 | [一般] 單位設置 | `"UNIT"` | object | - | Optional |
| 7.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 7.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 7.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 7.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 8 | [一般] 數字格式 | `"STYLES"` | object | - | Optional |
| 8.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 8.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 9 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |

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
      "description": "Plate Column Checking result table (Copy Table of the result dialog)",
      "additionalProperties": false,
      "required": [
        "LIMIT_STATE"
      ],
      "properties": {
        "LIMIT_STATE": {
          "type": "string",
          "description": "Results view of the check dialog: Strength or Serviceability columns",
          "enum": [
            "STRENGTH",
            "SERVICEABILITY"
          ]
        },
        "RESULT": {
          "type": "integer",
          "description": "Result view option: All / OK / NG",
          "default": 0,
          "enum": [
            0,
            1,
            2
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Columns to return, by column name (exact, case-sensitive). Only the columns of the LIMIT_STATE view are accepted: STRENGTH = common + strength columns, SERVICEABILITY = common + serviceability columns. Empty or omitted = all columns of the view. x-enum-labels gives the dialog caption of each name.",
          "items": {
            "type": "string",
            "enum": [
              "Sub-Domain_No",
              "Sub_Domain",
              "Major_Dir",
              "CHK",
              "Pos_Use_As",
              "Pos_Elem",
              "Pos_Node",
              "Pos_LCB_M",
              "Pos_Mu",
              "Pos_Mr",
              "Pos_Pu",
              "Pos_Pr",
              "Pos_Ratio_M",
              "Neg_Use_As",
              "Neg_Elem",
              "Neg_Node",
              "Neg_LCB_M",
              "Neg_Mu",
              "Neg_Mr",
              "Neg_Pu",
              "Neg_Pr",
              "Neg_Ratio_M",
              "P_Elem",
              "P_Node",
              "LCB_P",
              "Pu",
              "Pr",
              "Ratio_P",
              "V_Elem",
              "V_Node",
              "LCB_V",
              "Vu",
              "Vr",
              "Ratio_V",
              "Top_Elem",
              "Top_Node",
              "Top_LCB",
              "Top_S",
              "Top_Sa",
              "Bot_Elem",
              "Bot_Node",
              "Bot_LCB",
              "Bot_S",
              "Bot_Sa"
            ]
          }
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response table title"
        },
        "UNIT": {
          "type": "object",
          "description": "Response unit setting. Omitted = model unit system.",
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
          "description": "Response number format",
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
        "EXPORT_PATH": {
          "type": "string",
          "description": "Result table save path (optional)"
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- **正常使用 (SERVICEABILITY)** — `Result Table` — `Sub-Domain_No`, `CHK`, `Top_S`
- **強度 (STRENGTH)** — `Result Table` — `Sub-Domain_No`, `Sub_Domain`, `Major_Dir`, `CHK`, `Pos_Use_As`, `Pos_Elem`, `Pos_Node`, `Pos_LCB_M`, `Pos_Mu`, `Pos_Mr`, `Pos_Pu`, `Pos_Pr`, `Pos_Ratio_M`, `Neg_Use_As`, `Neg_Elem`, `Neg_Node`, `Neg_LCB_M`, `Neg_Mu`, `Neg_Mr`, `Neg_Pu`, `Neg_Pr`, `Neg_Ratio_M`, `P_Elem`, `P_Node`, `LCB_P`, `Pu`, `Pr`, `Ratio_P`, `V_Elem`, `V_Node`, `LCB_V`, `Vu`, `Vr`, `Ratio_V`

### Request / Response JSON

**請求 — 正常使用 (SERVICEABILITY)**

```json
{
  "Argument": {
    "LIMIT_STATE": "SERVICEABILITY",
    "ELEMS": {
      "KEYS": [
        10
      ]
    },
    "COMPONENTS": [
      "Sub-Domain_No",
      "CHK",
      "Top_S"
    ]
  }
}
```

**請求 — 強度 (STRENGTH)**

```json
{
  "Argument": {
    "LIMIT_STATE": "STRENGTH",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**回應 — 正常使用 (SERVICEABILITY)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "CHK",
      "Top_S"
    ],
    "DATA": [
      [
        "2",
        "OK*",
        "0.2000"
      ]
    ]
  }
}
```

**回應 — 強度 (STRENGTH)**

```json
{
  "Result Table": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Sub-Domain_No",
      "Sub_Domain",
      "Major_Dir",
      "CHK",
      "Pos_Use_As",
      "Pos_Elem",
      "Pos_Node",
      "Pos_LCB_M",
      "Pos_Mu",
      "Pos_Mr",
      "Pos_Pu",
      "Pos_Pr",
      "Pos_Ratio_M",
      "Neg_Use_As",
      "Neg_Elem",
      "Neg_Node",
      "Neg_LCB_M",
      "Neg_Mu",
      "Neg_Mr",
      "Neg_Pu",
      "Neg_Pr",
      "Neg_Ratio_M",
      "P_Elem",
      "P_Node",
      "LCB_P",
      "Pu",
      "Pr",
      "Ratio_P",
      "V_Elem",
      "V_Node",
      "LCB_V",
      "Vu",
      "Vr",
      "Ratio_V"
    ],
    "DATA": [
      [
        "2",
        "SDC",
        "Dir1",
        "OK",
        "0.0014",
        "10",
        "16",
        "2",
        "0.00000",
        "0.00000",
        "0.00000",
        "4884.26",
        "0.0000",
        "0.0014",
        "10",
        "13",
        "2",
        "45.8882",
        "129.132",
        "0.00000",
        "0.00000",
        "0.3554",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "10",
        "13",
        "1",
        "34.5023",
        "186.215",
        "0.1853"
      ]
    ]
  }
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCC-TABLE"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCC-TABLE

payload = json.loads(r'''
{
  "Argument": {
    "LIMIT_STATE": "SERVICEABILITY",
    "ELEMS": {
      "KEYS": [
        10
      ]
    },
    "COMPONENTS": [
      "Sub-Domain_No",
      "CHK",
      "Top_S"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 50. `PCC-REPORT` — Plate Column Checking Report（板柱檢核報告）<a id="pcc-report"></a>

> **功能** 將板柱檢核結果導出為報告檔案。

**原文** [LRFD24](https://support.midasuser.com/hc/en-us/articles/64738199945625) · [LRFD20](https://support.midasuser.com/hc/en-us/articles/64738276563225)

### Input URI

- **LRFD24** `{base url}/DESIGN/RC/AASHTO-LRFD24/PCC-REPORT`
- **LRFD20** `{base url}/DESIGN/RC/AASHTO-LRFD20/PCC-REPORT`

### Active Methods

`POST`

### Specifications

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 板柱檢核報告 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 報告模式 · Graphic: "Graphic" · Detail: "Detail" | `"CURRENT_MODE"` | string | - | **Required** |
| 2 | [一般] 單元號 | `"ELEMS"` | object | - | Optional |
| 2.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 2.2 | └ [General] 指定 ID 範圍 | `"TO"` | string | - | Optional |
| 3 | [General] 子域編號 | `"SUB_DOMAINS"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | **Required** |
| 5 | [一般] 輸出檔案名 | `"OUTPUT_NAME"` | string | - | **Required** |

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
      "description": "Plate Column Checking report",
      "additionalProperties": false,
      "required": [
        "CURRENT_MODE",
        "EXPORT_PATH",
        "OUTPUT_NAME"
      ],
      "properties": {
        "CURRENT_MODE": {
          "type": "string",
          "description": "Output (buttons of the plate result dialog)",
          "enum": [
            "Graphic",
            "Detail"
          ]
        },
        "ELEMS": {
          "type": "object",
          "description": "Plate elements to include. When both selectors are given, KEYS is used. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "additionalProperties": false,
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID (element numbers)",
              "items": {
                "type": "integer",
                "minimum": 1
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g. '1to160'; '1-10' is also accepted)"
            }
          }
        },
        "SUB_DOMAINS": {
          "type": "array",
          "description": "Sub-domain numbers (keys of /DB/SBDO). The plate elements of these sub-domains are selected. Use either ELEMS or SUB_DOMAINS, not both. Omit both for all plate elements.",
          "items": {
            "type": "integer",
            "minimum": 1
          }
        },
        "EXPORT_PATH": {
          "type": "string",
          "description": "Directory path to save the report files"
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "File name in EXPORT_PATH. Graphic: must end with .bmp, .emf or .jpg (otherwise INVALID_EXPORT_PATH). Detail: .doc is added when missing. Summary / SUMMARY BY LCB / PMCurve: .txt is added when there is no extension. An existing file of that name is replaced",
          "minLength": 1
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `SUCCESS`, `RESULT`, `CATEGORY`, `FILE_PATH`, `MESSAGE`

### Request / Response JSON

**LRFD24 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCC_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD24 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCC_24_Detail",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD24 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCC_24_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD24 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCC_24_Detail.doc",
  "MESSAGE": ""
}
```

**LRFD20 請求 — Graphic**

```json
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCC_20_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD20 請求 — Detail**

```json
{
  "Argument": {
    "CURRENT_MODE": "Detail",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCC_20_Detail",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
```

**LRFD20 回應 — Graphic**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCC_20_Graphic.jpg",
  "MESSAGE": ""
}
```

**LRFD20 回應 — Detail**

```json
{
  "SUCCESS": true,
  "RESULT": "SUCCESS",
  "CATEGORY": "NONE",
  "FILE_PATH": "C:\\MIDAS\\Report\\PCC_20_Detail.doc",
  "MESSAGE": ""
}
```

### Python 範例

選擇與要調用的設計規範一致的 URI 後，使用上方官方請求範例的 JSON。

```python
import json

import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/AASHTO-LRFD24/PCC-REPORT"
# LRFD20 URI: {base url}/DESIGN/RC/AASHTO-LRFD20/PCC-REPORT

# 보고서 예제의 EXPORT_PATH는 사용할 저장 경로로 바꿉니다.
payload = json.loads(r'''
{
  "Argument": {
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PCC_24_Graphic.jpg",
    "ELEMS": {
      "KEYS": [
        10
      ]
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```
