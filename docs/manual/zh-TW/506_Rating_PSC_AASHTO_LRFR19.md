# 506. Rating – PSC AASHTO-LRFR19（橋梁預力混凝土承載能力評定）

> **非官方參考譯文**，原文為 [506_Rating_PSC_AASHTO_LRFR19.md](../506_Rating_PSC_AASHTO_LRFR19.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **範例 Base URL (MIDAS Civil NX)** `https://moa-engineers.midasit.com:443/civil`  
> **認證請求頭** `MAPI-Key: <발급된 키>`  
> **官方子目錄** [AASHTO-LRFR19 PSC 評定](https://support.midasuser.com/hc/en-us/articles/64738444883737)

涵蓋 PSC 橋梁的評定規範與評定工況設置、承載能力評定執行、結果表格及報告。共涉及唯一 URI **23 個**、正文 **34 節**。通用 URI 前綴為 `{base url}/RATING/PSC/AASHTO-LRFR19/<CODE>`。選擇規範使用 `{base url}/RATING/PSC/DSRPSC`。通用 `TABLE` URI 下的 12 個結果節以 `TABLE_TYPE` 區分。

---

## Endpoint 列表（34 節）<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
| --- | --- | --- | --- |
| 0 | [`DSRPSC`](#dsrpsc) | 選擇 PSC 承載能力評定所采用的規範。 | GET · PUT · DELETE |
| 1 | [`RCO`](#rco) | 設置評定規範和評定選項。 | GET · PUT · DELETE |
| 2 | [`DCTL`](#dctl) | 設置評定物件框架的條件。 | GET · PUT · DELETE |
| 3 | [`MEMB`](#memb) | 將評定物件單元分配為構件。 | POST · GET · PUT · DELETE |
| 4 | [`OPE_MEMB`](#ope_memb) | 自動將評定物件單元分配為構件。 | POST |
| 5 | [`LENG`](#leng) | 設置構件的無支撐長度 L 和 Lb。 | POST · GET · PUT · DELETE |
| 6 | [`SPLT`](#splt) | 設置構件的跨距。 | POST · GET · PUT · DELETE |
| 7 | [`KFAC`](#kfac) | 設置構件的有效長度係數 K。 | POST · GET · PUT · DELETE |
| 8 | [`LTSR`](#ltsr) | 設置構件的細長比限值。 | POST · GET · PUT · DELETE |
| 9 | [`RPSC`](#rpsc) | 輸入評定所用的配筋資訊。 | POST · GET · DELETE · PUT |
| 10 | [`DATR`](#datr) | 輸入承載能力評定所用的診斷試驗結果。 | POST · GET · PUT · DELETE |
| 11 | [`MATD`](#matd) | 修改評定所用的混凝土及鋼筋材料。 | GET · PUT · DELETE |
| 12 | [`DFRC`](#dfrc) | 定義評定工況。 | POST · GET · PUT · DELETE |
| 13 | [`RTGS`](#rtgs) | 設置評定組。 | POST · GET · PUT · DELETE |
| 14 | [`PFRO`](#pfro) | 指定評定結果的輸出位置。 | POST · GET · PUT · DELETE |
| 15 | [`RPSC-ANAL`](#rpsc-anal) | 執行 PSC 承載能力評定。 | POST |
| 16 | [`TABLE` · `PSC_RATING_SVC_SUM_DGN`, `PSC_RATING_SVC_SUM_LEG`, `PSC_RATING_SVC_SUM_DGN_VBEAM`, `PSC_RATING_SVC_SUM_LEG_VBEAM`](#table-psc_rating_svc_sum_dgn) | 查詢設計活載重及法定載重的正常使用極限狀態評定彙總。 | POST |
| 17 | [`TABLE` · `PSC_RATING_SVC_SUM_PER`, `PSC_RATING_SVC_SUM_PER_VBEAM`](#table-psc_rating_svc_sum_per) | 查詢許可載重的正常使用極限狀態評定彙總。 | POST |
| 18 | [`TABLE` · `PSC_RATING_STR_SUM_FLEX`, `PSC_RATING_STR_SUM_FLEX_VBEAM`](#table-psc_rating_str_sum_flex) | 查詢受彎承載能力極限狀態評定彙總。 | POST |
| 19 | [`TABLE` · `PSC_RATING_STR_SUM_SHEAR`, `PSC_RATING_STR_SUM_SHEAR_VBEAM`](#table-psc_rating_str_sum_shear) | 查詢受剪承載能力極限狀態評定彙總。 | POST |
| 20 | [`TABLE` · `PSC_RATING_STRESS_DGN`, `PSC_RATING_STRESS_LEG`, `PSC_RATING_STRESS_DGN_VBEAM`, `PSC_RATING_STRESS_LEG_VBEAM`](#table-psc_rating_stress_dgn) | 查詢設計活載重及法定載重的應力評定係數。 | POST |
| 21 | [`TABLE` · `PSC_RATING_STRESS_PER`, `PSC_RATING_STRESS_PER_VBEAM`](#table-psc_rating_stress_per) | 查詢許可載重的應力評定係數。 | POST |
| 22 | [`TABLE` · `PSC_RATING_FLEXURE`, `PSC_RATING_FLEXURE_VBEAM`](#table-psc_rating_flexure) | 查詢抗彎強度評定係數。 | POST |
| 23 | [`TABLE` · `PSC_RATING_SHEAR`, `PSC_RATING_SHEAR_VBEAM`](#table-psc_rating_shear) | 查詢抗剪強度評定係數。 | POST |
| 24 | [`TABLE` · `PSC_RATING_STRESS_DETAIL_DGN`, `PSC_RATING_STRESS_DETAIL_LEG`, `PSC_RATING_STRESS_DETAIL_DGN_VBEAM`, `PSC_RATING_STRESS_DETAIL_LEG_VBEAM`](#table-psc_rating_stress_detail_dgn) | 查詢設計活載重及法定載重的應力評定詳細結果。 | POST |
| 25 | [`TABLE` · `PSC_RATING_STRESS_DETAIL_PER`, `PSC_RATING_STRESS_DETAIL_PER_VBEAM`](#table-psc_rating_stress_detail_per) | 查詢許可載重的應力評定詳細結果。 | POST |
| 26 | [`TABLE` · `PSC_RATING_FLEXURE_DETAIL`, `PSC_RATING_FLEXURE_DETAIL_VBEAM`](#table-psc_rating_flexure_detail) | 查詢抗彎強度評定詳細結果。 | POST |
| 27 | [`TABLE` · `PSC_RATING_SHEAR_DETAIL`, `PSC_RATING_SHEAR_DETAIL_VBEAM`](#table-psc_rating_shear_detail) | 查詢抗剪強度評定詳細結果。 | POST |
| 28 | [`REPORT`](#report) | 將承載能力評定結果導出為報告。 | POST |
| 29 | [`LENG-VBEAM`](#leng-vbeam) | 設置虛擬梁的無支撐長度 L 和 Lb。 | POST · GET · PUT · DELETE |
| 30 | [`SPLT-VBEAM`](#splt-vbeam) | 設置虛擬梁的跨距。 | POST · GET · PUT · DELETE |
| 31 | [`RPSC-VBEAM`](#rpsc-vbeam) | 輸入虛擬梁評定所用的配筋資訊。 | POST · GET · PUT · DELETE |
| 32 | [`DATR-VBEAM`](#datr-vbeam) | 輸入虛擬梁評定所用的診斷試驗結果。 | POST · GET · PUT · DELETE |
| 33 | [`PFRO-VBEAM`](#pfro-vbeam) | 指定虛擬梁評定結果的輸出位置。 | POST · GET · PUT · DELETE |

---

## 0. `DSRPSC` — Rating Code（評定規範）<a id="dsrpsc"></a>

> **功能** 選擇 PSC 承載能力評定所采用的規範。

### Input URI

```
{base url}/RATING/PSC/DSRPSC
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738316306713](https://support.midasuser.com/hc/en-us/articles/64738316306713)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。鍵必須為 "1"（單條記錄）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] PSC 評定規範 · AASHTO-LRFR19 | `"DGNCODE"` | string | - | **Required** |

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
      "description": "Keyed object (dictionary). The key must be \"1\" (single record).",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "patternProperties": {
        "^1$": {
          "type": "object",
          "required": [
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "PSC Rating Code",
              "enum": [
                "AASHTO-LRFR19"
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

- `DSRPSC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFR19"
    }
  }
}
```

**回應**

```json
{
  "DSRPSC": {
    "1": {
      "DGNCODE": "AASHTO-LRFR19"
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/DSRPSC"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFR19"
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 1. `RCO` — Rating Code Option（評定規範選項）<a id="rco"></a>

> **功能** 設置評定規範和評定選項。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/RCO
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738346390041](https://support.midasuser.com/hc/en-us/articles/64738346390041)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。鍵必須為 "1"（單條記錄）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 承載能力極限狀態 - 受彎 | `"SLS_FLEX"` | boolean | true | Optional |
| 2 | [General] 名義抗彎承載力類型 · 規範: 0 · 應變協調: 1 | `"NOMINAL_FLEX_RESIST"` | integer | 0 | Optional |
| 3 | [General] 承載能力極限狀態 - 受剪 | `"SLS_SHEAR"` | boolean | true | Optional |
| 4 | [General] 承載能力極限狀態受剪類型 · 非節段橋: 0 · 節段橋: 1 | `"SLS_SHEAR_TYPE"` | integer | 0 | Optional |
| 5 | [General] 設計載重應力 | `"DESIGN_LOAD_STRESS"` | boolean | true | Optional |
| 6 | [General] 壓應力 - 設計載重 | `"COMP_STRESS_DESIGN"` | number | 0 | Optional |
| 7 | [General] 拉應力 - 設計載重 | `"TENSILE_STRESS_DESIGN"` | number | 0 | Optional |
| 8 | [General] 組合斷面（板）應力 - 設計載重 | `"STRESS_COMPSITE_SECTION_DESIGN"` | boolean | false | Optional |
| 9 | [General] 壓應力（板）- 設計載重 | `"COMP_STRESS_SLAB_DESIGN"` | number | 0 | Optional |
| 10 | [General] 拉應力（板）- 設計載重 | `"TENSILE_STRESS_SLAB_DESIGN"` | number | 0 | Optional |
| 11 | [General] 法定載重應力 | `"LEGAL_LOAD_STRESS"` | boolean | true | Optional |
| 12 | [General] 壓應力 - 法定載重 | `"COMP_STRESS_LEGAL"` | number | 0 | Optional |
| 13 | [General] 拉應力 - 法定載重 | `"TENSILE_STRESS_LEGAL"` | number | 0 | Optional |
| 14 | [General] 組合斷面（板）應力 - 法定載重 | `"STRESS_COMPSITE_SECTION_LEGAL"` | boolean | false | Optional |
| 15 | [General] 壓應力（板）- 法定載重 | `"COMP_STRESS_SLAB_LEGAL"` | number | 0 | Optional |
| 16 | [General] 拉應力（板）- 法定載重 | `"TENSILE_STRESS_SLAB_LEGAL"` | number | 0 | Optional |
| 17 | [General] 許可載重應力 | `"PERMIT_LOAD_STRESS"` | boolean | true | Optional |
| 18 | [General] 預力鋼筋應力 - 許可載重 | `"PRESTRESSING_STEEL"` | number | 0 | Optional |
| 19 | [General] 普通鋼筋應力 - 許可載重 | `"REINFORCEMENT"` | number | 0 | Optional |
| 20 | [General] 載重試驗測量 · 應變: 0 · 位移: 1 | `"LOAD_TEST_MEASUREMENT"` | integer | 0 | Optional |
| 21 | [General] 系統係數 · 最小值: 0 | `"SYSTEM_FACTOR"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). The key must be \"1\" (single record).",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "patternProperties": {
        "^1$": {
          "title": "PSC Rating Code Option",
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "SLS_FLEX": {
              "type": "boolean",
              "description": "Strength Limit State Flexure",
              "default": true
            },
            "NOMINAL_FLEX_RESIST": {
              "type": "integer",
              "description": "Nominal Flexural Resistance",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "SLS_SHEAR": {
              "type": "boolean",
              "description": "Strength Limit State Shear",
              "default": true
            },
            "SLS_SHEAR_TYPE": {
              "type": "integer",
              "description": "Strength Limit State Shear Type",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "DESIGN_LOAD_STRESS": {
              "type": "boolean",
              "description": "Design Load Stress",
              "default": true
            },
            "COMP_STRESS_DESIGN": {
              "type": "number",
              "description": "Compressive Stress - Design Load",
              "default": 0
            },
            "TENSILE_STRESS_DESIGN": {
              "type": "number",
              "description": "Tensile Stress - Design Load",
              "default": 0
            },
            "STRESS_COMPSITE_SECTION_DESIGN": {
              "type": "boolean",
              "description": "Stress for Composite Section(Slab) - Design Load",
              "default": false
            },
            "COMP_STRESS_SLAB_DESIGN": {
              "type": "number",
              "description": "Compressive Stress (Slab) - Design Load",
              "default": 0
            },
            "TENSILE_STRESS_SLAB_DESIGN": {
              "type": "number",
              "description": "Tensile Stress (Slab) - Design Load",
              "default": 0
            },
            "LEGAL_LOAD_STRESS": {
              "type": "boolean",
              "description": "Legal Load Stress",
              "default": true
            },
            "COMP_STRESS_LEGAL": {
              "type": "number",
              "description": "Compressive Stress - Legal Load",
              "default": 0
            },
            "TENSILE_STRESS_LEGAL": {
              "type": "number",
              "description": "Tensile Stress - Legal Load",
              "default": 0
            },
            "STRESS_COMPSITE_SECTION_LEGAL": {
              "type": "boolean",
              "description": "Stress for Composite Section(Slab) - Legal Load",
              "default": false
            },
            "COMP_STRESS_SLAB_LEGAL": {
              "type": "number",
              "description": "Compressive Stress (Slab) - Legal Load",
              "default": 0
            },
            "TENSILE_STRESS_SLAB_LEGAL": {
              "type": "number",
              "description": "Tensile Stress (Slab) - Legal Load",
              "default": 0
            },
            "PERMIT_LOAD_STRESS": {
              "type": "boolean",
              "description": "Permit Load Stress",
              "default": true
            },
            "PRESTRESSING_STEEL": {
              "type": "number",
              "description": "Prestressing Steel Stress - Permit Load",
              "default": 0
            },
            "REINFORCEMENT": {
              "type": "number",
              "description": "Reinforcement Stress - Permit Load",
              "default": 0
            },
            "LOAD_TEST_MEASUREMENT": {
              "type": "integer",
              "description": "Load Test Measurement",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "SYSTEM_FACTOR": {
              "type": "number",
              "description": "System Factor",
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

- `RCO`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SLS_FLEX": true,
      "NOMINAL_FLEX_RESIST": 1,
      "SLS_SHEAR": true,
      "SLS_SHEAR_TYPE": 1,
      "DESIGN_LOAD_STRESS": true,
      "COMP_STRESS_DESIGN": 16547423,
      "TENSILE_STRESS_DESIGN": 3102641,
      "STRESS_COMPSITE_SECTION_DESIGN": true,
      "COMP_STRESS_SLAB_DESIGN": 12410567,
      "TENSILE_STRESS_SLAB_DESIGN": 2068428,
      "LEGAL_LOAD_STRESS": true,
      "COMP_STRESS_LEGAL": 16547423,
      "TENSILE_STRESS_LEGAL": 3102641,
      "STRESS_COMPSITE_SECTION_LEGAL": true,
      "COMP_STRESS_SLAB_LEGAL": 12410567,
      "TENSILE_STRESS_SLAB_LEGAL": 2068428,
      "PERMIT_LOAD_STRESS": true,
      "PRESTRESSING_STEEL": 1675000000,
      "REINFORCEMENT": 330000000,
      "LOAD_TEST_MEASUREMENT": 0,
      "SYSTEM_FACTOR": 1.0
    }
  }
}
```

**回應**

```json
{
  "RCO": {
    "1": {
      "SLS_FLEX": true,
      "NOMINAL_FLEX_RESIST": 1,
      "SLS_SHEAR": true,
      "SLS_SHEAR_TYPE": 1,
      "DESIGN_LOAD_STRESS": true,
      "COMP_STRESS_DESIGN": 16547423.0,
      "TENSILE_STRESS_DESIGN": 3102641.0,
      "STRESS_COMPSITE_SECTION_DESIGN": true,
      "COMP_STRESS_SLAB_DESIGN": 12410567.0,
      "TENSILE_STRESS_SLAB_DESIGN": 2068428.0,
      "LEGAL_LOAD_STRESS": true,
      "COMP_STRESS_LEGAL": 16547423.0,
      "TENSILE_STRESS_LEGAL": 3102641.0,
      "STRESS_COMPSITE_SECTION_LEGAL": true,
      "COMP_STRESS_SLAB_LEGAL": 12410567.0,
      "TENSILE_STRESS_SLAB_LEGAL": 2068428.0,
      "PERMIT_LOAD_STRESS": true,
      "PRESTRESSING_STEEL": 1675000000.0,
      "REINFORCEMENT": 330000000.0,
      "LOAD_TEST_MEASUREMENT": 0,
      "SYSTEM_FACTOR": 1.0
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/RCO"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SLS_FLEX": true,
      "NOMINAL_FLEX_RESIST": 1,
      "SLS_SHEAR": true,
      "SLS_SHEAR_TYPE": 1,
      "DESIGN_LOAD_STRESS": true,
      "COMP_STRESS_DESIGN": 16547423,
      "TENSILE_STRESS_DESIGN": 3102641,
      "STRESS_COMPSITE_SECTION_DESIGN": true,
      "COMP_STRESS_SLAB_DESIGN": 12410567,
      "TENSILE_STRESS_SLAB_DESIGN": 2068428,
      "LEGAL_LOAD_STRESS": true,
      "COMP_STRESS_LEGAL": 16547423,
      "TENSILE_STRESS_LEGAL": 3102641,
      "STRESS_COMPSITE_SECTION_LEGAL": true,
      "COMP_STRESS_SLAB_LEGAL": 12410567,
      "TENSILE_STRESS_SLAB_LEGAL": 2068428,
      "PERMIT_LOAD_STRESS": true,
      "PRESTRESSING_STEEL": 1675000000,
      "REINFORCEMENT": 330000000,
      "LOAD_TEST_MEASUREMENT": 0,
      "SYSTEM_FACTOR": 1.0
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

> **功能** 設置評定物件框架的條件。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/DCTL
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738342143513](https://support.midasuser.com/hc/en-us/articles/64738342143513)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。鍵必須為 "1"（單條記錄）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 框架 X 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEX"` | string | Braced Non-sway | Optional |
| 2 | [General] 框架 Y 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEY"` | string | Braced Non-sway | Optional |
| 3 | [General] 自動計算有效長度係數 | `"bAUTOKF"` | boolean | false | Optional |
| 4 | [General] 設計類型 · 3-D："3D" · X-Z 平面："XZ" · Y-Z 平面："YZ" · X-Y 平面："XY" | `"DT"` | string | 3D | Optional |

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "description": "Definition of Frame (shared structure: T_DCTL_D). Supported methods: GET, PUT, DELETE.",
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). The key must be \"1\" (single record).",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "patternProperties": {
        "^1$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "FRAMEX": {
              "type": "string",
              "description": "X-Direction of Frame",
              "default": "Braced Non-sway",
              "enum": [
                "Unbraced Sway",
                "Braced Non-sway"
              ]
            },
            "FRAMEY": {
              "type": "string",
              "description": "Y-Direction of Frame",
              "default": "Braced Non-sway",
              "enum": [
                "Unbraced Sway",
                "Braced Non-sway"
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
              "enum": [
                "3D",
                "XZ",
                "YZ",
                "XY"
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

- `DCTL`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "FRAMEX": "Unbraced Sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": true,
      "DT": "3D"
    }
  }
}
```

**回應**

```json
{
  "DCTL": {
    "1": {
      "FRAMEX": "Unbraced Sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": true,
      "DT": "3D"
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/DCTL"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "FRAMEX": "Unbraced Sway",
      "FRAMEY": "Braced Non-sway",
      "bAUTOKF": true,
      "DT": "3D"
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 3. `MEMB` — Member Assignment（構件分配）<a id="memb"></a>

> **功能** 將評定物件單元分配為構件。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/MEMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738326098585](https://support.midasuser.com/hc/en-us/articles/64738326098585)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是構件 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 單元列表。單元必須相互連接，且不得屬于其他構件。 | `"AELEM"` | array | - | **Required** |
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
      "description": "Keyed object (dictionary). Each property name is a member ID string (e.g., \"1\").",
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
              "description": "Element Lists. Elements must be connected and must not belong to another member.",
              "minItems": 1,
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
        1,
        2,
        3,
        4,
        5,
        6,
        7
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        8,
        9,
        10,
        11,
        12,
        13,
        14
      ],
      "bREVERSE": true
    },
    "3": {
      "AELEM": [
        15,
        16,
        17,
        18,
        19,
        20,
        21
      ],
      "bREVERSE": false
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
        1,
        2,
        3,
        4,
        5,
        6,
        7
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        8,
        9,
        10,
        11,
        12,
        13,
        14
      ],
      "bREVERSE": true
    },
    "3": {
      "AELEM": [
        15,
        16,
        17,
        18,
        19,
        20,
        21
      ],
      "bREVERSE": false
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/MEMB"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "AELEM": [
        1,
        2,
        3,
        4,
        5,
        6,
        7
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        8,
        9,
        10,
        11,
        12,
        13,
        14
      ],
      "bREVERSE": true
    },
    "3": {
      "AELEM": [
        15,
        16,
        17,
        18,
        19,
        20,
        21
      ],
      "bREVERSE": false
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 4. `OPE_MEMB` — Auto Member Assignment（自動構件分配）<a id="ope_memb"></a>

> **功能** 自動將評定物件單元分配為構件。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/OPE_MEMB
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738333001241](https://support.midasuser.com/hc/en-us/articles/64738333001241)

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

```json
{
  "type": "object",
  "description": "Member Assignment (Add/Replace) request schema (POST /RATING/PSC/AASHTO-LRFR19/OPE_MEMB)",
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
    "ALLOW_SINGLE": true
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
      3,
      4,
      5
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
        3,
        4,
        5
      ],
      "bREVERSE": true
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/OPE_MEMB"

payload = json.loads(r'''
{
  "Argument": {
    "ASSIGN_TYPE": "AUTO",
    "SELECTION_TYPE": "SELECTION",
    "ELEM_LIST": [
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
    "ALLOW_SINGLE": true
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 5. `LENG` — Unbraced Length(L,Lb)（無支撐長度(L,Lb)）<a id="leng"></a>

> **功能** 設置構件的無支撐長度 L 和 Lb。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/LENG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738317990681](https://support.midasuser.com/hc/en-us/articles/64738317990681)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元編號（例如 "1"）。該單元必須存在于模型中。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 無支撐長度 Ly · 最小值: 0 | `"LY"` | number | 0 | Optional |
| 2 | [General] 無支撐長度 Lz · 最小值: 0 | `"LZ"` | number | 0 | Optional |
| 3 | [General] 側向無支撐長度。僅當 bNOTUSE 為 false 時使用。 · 最小值: 0 | `"LB"` | number | 0 | Optional |
| 4 | [General] 不考慮側向無支撐長度 | `"bNOTUSE"` | boolean | false | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element number (e.g., \"1\"). The element must exist in the model.",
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
              "default": 0,
              "minimum": 0
            },
            "LZ": {
              "type": "number",
              "description": "Unbraced Length Lz",
              "default": 0,
              "minimum": 0
            },
            "LB": {
              "type": "number",
              "description": "Laterally Unbraced Length. Used only when bNOTUSE is false.",
              "default": 0,
              "minimum": 0
            },
            "bNOTUSE": {
              "type": "boolean",
              "description": "Do not consider of laterally unbraced length",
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

- `LENG`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "2": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "3": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "4": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "5": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "6": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "7": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": true
    }
  }
}
```

**回應**

```json
{
  "LENG": {
    "1": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "2": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "3": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "4": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "5": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "6": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "7": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": true
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/LENG"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "2": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "3": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "4": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "5": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "6": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": false
    },
    "7": {
      "LY": 4.5,
      "LZ": 4.5,
      "LB": 9.0,
      "bNOTUSE": true
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 6. `SPLT` — Span Length（跨距）<a id="splt"></a>

> **功能** 設置構件的跨距。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/SPLT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738318269209](https://support.midasuser.com/hc/en-us/articles/64738318269209)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元編號（例如 "1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 跨距 · 最小值: 0 | `"SPAN_LENGTH"` | number | 0 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element number (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "SPAN_LENGTH": {
              "type": "number",
              "description": "Span Length",
              "default": 0,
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

- `SPLT`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SPAN_LENGTH": 30.0
    },
    "2": {
      "SPAN_LENGTH": 30.0
    },
    "3": {
      "SPAN_LENGTH": 30.0
    },
    "4": {
      "SPAN_LENGTH": 30.0
    },
    "5": {
      "SPAN_LENGTH": 30.0
    },
    "6": {
      "SPAN_LENGTH": 30.0
    },
    "7": {
      "SPAN_LENGTH": 30.0
    }
  }
}
```

**回應**

```json
{
  "SPLT": {
    "1": {
      "SPAN_LENGTH": 30.0
    },
    "2": {
      "SPAN_LENGTH": 30.0
    },
    "3": {
      "SPAN_LENGTH": 30.0
    },
    "4": {
      "SPAN_LENGTH": 30.0
    },
    "5": {
      "SPAN_LENGTH": 30.0
    },
    "6": {
      "SPAN_LENGTH": 30.0
    },
    "7": {
      "SPAN_LENGTH": 30.0
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/SPLT"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SPAN_LENGTH": 30.0
    },
    "2": {
      "SPAN_LENGTH": 30.0
    },
    "3": {
      "SPAN_LENGTH": 30.0
    },
    "4": {
      "SPAN_LENGTH": 30.0
    },
    "5": {
      "SPAN_LENGTH": 30.0
    },
    "6": {
      "SPAN_LENGTH": 30.0
    },
    "7": {
      "SPAN_LENGTH": 30.0
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 7. `KFAC` — Effective Length Factor (K)（有效長度係數）<a id="kfac"></a>

> **功能** 設置構件的有效長度係數 K。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/KFAC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738333862297](https://support.midasuser.com/hc/en-us/articles/64738333862297)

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
              "description": "Ky",
              "default": 1,
              "exclusiveMinimum": 0
            },
            "Kz": {
              "type": "number",
              "description": "Kz",
              "default": 1,
              "exclusiveMinimum": 0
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

- `KFAC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "2": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "3": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "4": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "5": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "6": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "7": {
      "Ky": 1.0,
      "Kz": 1.2
    }
  }
}
```

**回應**

```json
{
  "KFAC": {
    "1": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "2": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "3": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "4": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "5": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "6": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "7": {
      "Ky": 1.0,
      "Kz": 1.2
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/KFAC"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "2": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "3": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "4": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "5": {
      "Ky": 1.0,
      "Kz": 1.2
    },
    "6": {
      "Ky": 0.8,
      "Kz": 1.0
    },
    "7": {
      "Ky": 1.0,
      "Kz": 1.2
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 8. `LTSR` — Limiting Slenderness Ratio（細長比限值）<a id="ltsr"></a>

> **功能** 設置構件的細長比限值。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/LTSR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738369226009](https://support.midasuser.com/hc/en-us/articles/64738369226009)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 不檢核細長比 | `"bNOTCHECK"` | boolean | false | Optional |
| 2 | [General] 受壓極限細長比。僅當 bNOTCHECK 為 false 時使用。 · 最小值: 0 | `"COMP"` | number | 200 | Optional |
| 3 | [General] 受拉極限細長比。僅當 bNOTCHECK 為 false 時使用。 · 最小值: 0 | `"TENS"` | number | 300 | Optional |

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
            "bNOTCHECK": {
              "type": "boolean",
              "description": "Do not check for Slenderness Ratio",
              "default": false
            },
            "COMP": {
              "type": "number",
              "description": "Limiting Slenderness Ratio for Compression. Used only when bNOTCHECK is false.",
              "default": 200,
              "exclusiveMinimum": 0
            },
            "TENS": {
              "type": "number",
              "description": "Limiting Slenderness Ratio for Tension. Used only when bNOTCHECK is false.",
              "default": 300,
              "exclusiveMinimum": 0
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

- `PSCLTSR`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "2": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "3": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "4": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "5": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "6": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "7": {
      "bNOTCHECK": true,
      "COMP": 120,
      "TENS": 240
    }
  }
}
```

**回應**

```json
{
  "PSCLTSR": {
    "1": {
      "bNOTCHECK": false,
      "COMP": 120.0,
      "TENS": 240.0
    },
    "2": {
      "bNOTCHECK": false,
      "COMP": 120.0,
      "TENS": 240.0
    },
    "3": {
      "bNOTCHECK": false,
      "COMP": 120.0,
      "TENS": 240.0
    },
    "4": {
      "bNOTCHECK": false,
      "COMP": 120.0,
      "TENS": 240.0
    },
    "5": {
      "bNOTCHECK": false,
      "COMP": 120.0,
      "TENS": 240.0
    },
    "6": {
      "bNOTCHECK": false,
      "COMP": 120.0,
      "TENS": 240.0
    },
    "7": {
      "bNOTCHECK": true,
      "COMP": 120.0,
      "TENS": 240.0
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/LTSR"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "2": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "3": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "4": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "5": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "6": {
      "bNOTCHECK": false,
      "COMP": 120,
      "TENS": 240
    },
    "7": {
      "bNOTCHECK": true,
      "COMP": 120,
      "TENS": 240
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 9. `RPSC` — Reinforcement Information（配筋資訊）<a id="rpsc"></a>

> **功能** 輸入評定所用的配筋資訊。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/RPSC
```

### Active Methods

`POST` · `GET` · `DELETE` · `PUT`

### Specifications

**原文** [英文 64738361256985](https://support.midasuser.com/hc/en-us/articles/64738361256985)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是斷面 ID（例如 "1"）。斷面必須是 PSC 斷面或組合斷面。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] I/J 端縱向鋼筋相同 | `"OPT_MBAR_J"` | boolean | - | **Required** |
| 2 | [General] I/J 端抗剪鋼筋相同 | `"OPT_SBAR_J"` | boolean | - | **Required** |
| 3 | [General] 開裂斷面 | `"OPT_CRACKED"` | boolean | - | Optional |
| 4 | [General] 抗剪鋼筋項 | `"SBAR_ITEMS"` | array [object] | - | **Required** |
| 4.1 | └ [General] 斜向鋼筋 | `"OPT_DR"` | boolean | false | Optional |
| 4.2 | └ [當 OPT_DR = true 時] [DR] 間距 · 最小值: 0 | `"DR_PITCH"` | number | - | **Required** |
| 4.3 | └ [當 OPT_DR = true 時] [DR] 角度 | `"DR_THETA"` | number | - | Optional |
| 4.4 | └ [當 OPT_DR = true 時] [DR] 面積 · 最小值: 0 | `"DR_AW"` | number | - | **Required** |
| 4.5 | └ [當 OPT_DR = true 時] 腹板用鋼筋 | `"OPT_SBW"` | boolean | false | Optional |
| 4.6 | └ [當 OPT_SBW = true 時] [SBW] 間距 · 最小值: 0 | `"SBW_PITCH"` | number | - | **Required** |
| 4.7 | └ [當 OPT_SBW = true 時] [SBW] 角度 | `"SBW_ANGLE"` | number | - | Optional |
| 4.8 | └ [當 OPT_SBW = true 時] [SBW] 面積 · 最小值: 0 | `"SBW_AP"` | number | - | **Required** |
| 4.9 | └ [當 OPT_SBW = true 時] [SBW] 預加力 · 最小值: 0 | `"SBW_PS"` | number | - | **Required** |
| 4.10 | └ [當 OPT_SBW = true 時] [SBW] 抗剪折減係數 · 最小值: 0 | `"SBW_FACTOR"` | number | - | **Required** |
| 4.11 | └ [當 OPT_SBW = true 時] 抗扭鋼筋 | `"OPT_TR"` | boolean | false | Optional |
| 4.12 | └ [當 OPT_TR = true 時] [TR] 間距 · 最小值: 0 | `"TR_PITCH"` | number | - | **Required** |
| 4.13 | └ [當 OPT_TR = true 時] [TR] 面積（腹板） · 最小值: 0 | `"TR_AWT"` | number | - | **Required** |
| 4.14 | └ [當 OPT_TR = true 時] [TR] 面積（縱向） · 最小值: 0 | `"TR_ALT"` | number | - | **Required** |
| 4.15 | └ [當 OPT_TR = true 時] 有箍筋 | `"OPT_SR"` | boolean | false | Optional |
| 4.16 | └ [當 OPT_SR = true 時] [SR] 間距 · 最小值: 0 | `"SR_PITCH"` | number | - | **Required** |
| 4.17 | └ [當 OPT_SR = true 時] [SR] 面積 · 最小值: 0 | `"SR_AW"` | number | - | **Required** |
| 4.18 | └ [當 OPT_SR = true 時] 封閉箍筋 | `"OPT_LBAR_FLG"` | boolean | false | Optional |
| 4.19 | └ [當 OPT_LBAR_FLG = true 時] 保護層厚度 · 最小值: 0 | `"LBAR_THICK"` | number | - | **Required** |
| 4.20 | └ [當 OPT_LBAR_FLG = true 時] 包含翼緣/懸臂 | `"LBAR_INC_FC"` | boolean | - | Optional |
| 5 | [General] 縱向鋼筋 | `"MBARS"` | array [object] | - | **Required** |
| 5.1 | └ [General] 縱向鋼筋項 | `"MBAR_ITEMS"` | array [object] | - | Optional |
| 5.1.1 | 　　└ [General] 斷面位置 - I / J · I · J | `"IJ"` | string | - | **Required** |
| 5.1.2 | 　　└ [General] 鋼筋名稱 | `"NAME"` | string | - | **Required** |
| 5.1.3 | 　　└ [General] 參考 Y · 形心: 0 · 左: 1 | `"REF_Y"` | integer | - | **Required** |
| 5.1.4 | 　　└ [General] 距 Y 方向參考點的距離 | `"Y"` | number | 0 | Optional |
| 5.1.5 | 　　└ [General] 參考 Z · 頂部: 0 · 底部: 1 | `"REF_Z"` | integer | - | **Required** |
| 5.1.6 | 　　└ [General] 距 Z 方向參考點的距離 | `"Z"` | number | 0 | Optional |
| 5.1.7 | 　　└ [General] 鋼筋根數 · 最小值: 0 | `"NUM"` | integer | - | **Required** |
| 5.1.8 | 　　└ [General] 間距 · 最小值: 0 | `"SPACING"` | number | 0 | Optional |
| 5.1.9 | 　　└ [General] Part · 0 · 1 · 2 | `"PART"` | integer | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a section ID (e.g., \"1\"). The section must be a PSC or composite section.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "RPSC Longitudinal Rebar",
          "type": "object",
          "description": "Section Manager - Reinforcements (longitudinal and shear reinforcement).",
          "required": [
            "OPT_MBAR_J",
            "OPT_SBAR_J",
            "SBAR_ITEMS",
            "MBARS"
          ],
          "additionalProperties": false,
          "properties": {
            "OPT_MBAR_J": {
              "type": "boolean",
              "description": "Same rebar data at I-end and J-end for longitudinal reinforcement."
            },
            "OPT_SBAR_J": {
              "type": "boolean",
              "description": "Same shear rebar data at I-end and J-end."
            },
            "OPT_CRACKED": {
              "type": "boolean",
              "description": "Cracked section option. Applies only to composite sections; when omitted the stored value is kept (false for a new record)."
            },
            "SBAR_ITEMS": {
              "type": "array",
              "description": "Shear reinforcement data. Index 0: I-section, index 1: J-section (when OPT_SBAR_J is false).",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "OPT_DR": {
                    "type": "boolean",
                    "description": "Diagonal reinforcement.",
                    "default": false
                  },
                  "DR_PITCH": {
                    "type": "number",
                    "description": "[DR] Pitch."
                  },
                  "DR_THETA": {
                    "type": "number",
                    "description": "[DR] Angle."
                  },
                  "DR_AW": {
                    "type": "number",
                    "description": "[DR] Area."
                  },
                  "OPT_SBW": {
                    "type": "boolean",
                    "description": "Steel bar for web.",
                    "default": false
                  },
                  "SBW_PITCH": {
                    "type": "number",
                    "description": "[SBW] Pitch."
                  },
                  "SBW_ANGLE": {
                    "type": "number",
                    "description": "[SBW] Angle."
                  },
                  "SBW_AP": {
                    "type": "number",
                    "description": "[SBW] Area."
                  },
                  "SBW_PS": {
                    "type": "number",
                    "description": "[SBW] Pre-force."
                  },
                  "SBW_FACTOR": {
                    "type": "number",
                    "description": "[SBW] Shear reduction factor."
                  },
                  "OPT_TR": {
                    "type": "boolean",
                    "description": "Torsional reinforcement.",
                    "default": false
                  },
                  "TR_PITCH": {
                    "type": "number",
                    "description": "[TR] Pitch."
                  },
                  "TR_AWT": {
                    "type": "number",
                    "description": "[TR] Area (web)."
                  },
                  "TR_ALT": {
                    "type": "number",
                    "description": "[TR] Area (longitudinal)."
                  },
                  "OPT_SR": {
                    "type": "boolean",
                    "description": "Stirrup exists.",
                    "default": false
                  },
                  "SR_PITCH": {
                    "type": "number",
                    "description": "[SR] Pitch."
                  },
                  "SR_AW": {
                    "type": "number",
                    "description": "[SR] Area."
                  },
                  "OPT_LBAR_FLG": {
                    "type": "boolean",
                    "description": "Enclosing stirrup.",
                    "default": false
                  },
                  "LBAR_THICK": {
                    "type": "number",
                    "description": "Cover thickness for enclosed section area."
                  },
                  "LBAR_INC_FC": {
                    "type": "boolean",
                    "description": "Include flange/cantilever."
                  }
                }
              },
              "minItems": 1,
              "maxItems": 2
            },
            "MBARS": {
              "type": "array",
              "description": "Longitudinal reinforcement. Index 0: I-section, index 1: J-section (when OPT_MBAR_J is false). On PUT, [] or a group without MBAR_ITEMS ({}, the GET form) keeps the existing rebar of that section; {\"MBAR_ITEMS\": []} deletes it. For shear reinforcement only, send any of the three.",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "MBAR_ITEMS": {
                    "type": "array",
                    "description": "Longitudinal reinforcement property details. Omit to keep the existing rebar of this section (PUT); [] deletes it.",
                    "items": {
                      "type": "object",
                      "required": [
                        "IJ",
                        "NAME",
                        "REF_Y",
                        "REF_Z",
                        "NUM",
                        "PART"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "IJ": {
                          "type": "string",
                          "description": "Section position.",
                          "enum": [
                            "I",
                            "J"
                          ]
                        },
                        "NAME": {
                          "type": "string",
                          "description": "Bar name. Must be a rebar name of the model's concrete rebar material code (e.g. D16); otherwise the request is rejected (400).",
                          "minLength": 1
                        },
                        "REF_Y": {
                          "type": "integer",
                          "description": "Reference Y. 0: centroid, 1: left.",
                          "enum": [
                            0,
                            1
                          ]
                        },
                        "Y": {
                          "type": "number",
                          "description": "Distance from reference in Y direction.",
                          "default": 0
                        },
                        "REF_Z": {
                          "type": "integer",
                          "description": "Reference Z. 0: top, 1: bottom.",
                          "enum": [
                            0,
                            1
                          ]
                        },
                        "Z": {
                          "type": "number",
                          "description": "Distance from reference in Z direction.",
                          "default": 0
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars.",
                          "minimum": 0
                        },
                        "SPACING": {
                          "type": "number",
                          "description": "Spacing between rebars.",
                          "default": 0,
                          "minimum": 0
                        },
                        "PART": {
                          "type": "integer",
                          "description": "Part. Allowed values depend on the section: non-composite 0, 1 or 2; concrete composite 1 or 2; steel composite 2.",
                          "enum": [
                            0,
                            1,
                            2
                          ]
                        }
                      }
                    },
                    "minItems": 0
                  }
                }
              },
              "minItems": 0,
              "maxItems": 2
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

- `RPSC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "11": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.08,
              "NUM": 12,
              "SPACING": 0.15,
              "PART": 0
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.2,
              "NUM": 6,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#9",
              "REF_Y": 0,
              "Y": 0.12,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 10,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.08,
              "NUM": 12,
              "SPACING": 0.15,
              "PART": 0
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.2,
              "NUM": 6,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#9",
              "REF_Y": 0,
              "Y": 0.12,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 10,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    },
    "12": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": true,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    }
  }
}
```

**回應**

```json
{
  "RPSC": {
    "11": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.08,
              "NUM": 12,
              "SPACING": 0.15,
              "PART": 0
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.2,
              "NUM": 6,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#9",
              "REF_Y": 0,
              "Y": 0.12,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 10,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.08,
              "NUM": 12,
              "SPACING": 0.15,
              "PART": 0
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.2,
              "NUM": 6,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#9",
              "REF_Y": 0,
              "Y": 0.12,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 10,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    },
    "12": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": true,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/RPSC"

payload = json.loads(r'''
{
  "Assign": {
    "11": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.08,
              "NUM": 12,
              "SPACING": 0.15,
              "PART": 0
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.2,
              "NUM": 6,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#9",
              "REF_Y": 0,
              "Y": 0.12,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 10,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.08,
              "NUM": 12,
              "SPACING": 0.15,
              "PART": 0
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.2,
              "NUM": 6,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#9",
              "REF_Y": 0,
              "Y": 0.12,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 10,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    },
    "12": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": true,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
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

## 10. `DATR` — Diagnostic Test Result（診斷試驗結果）<a id="datr"></a>

> **功能** 輸入承載能力評定所用的診斷試驗結果。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/DATR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738334701593](https://support.midasuser.com/hc/en-us/articles/64738334701593)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元編號（例如 "1"）。該單元必須存在于模型中。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 位置類型 · I: 0 · J: 1 · I & J: 2 | `"POSITION"` | integer | 0 | **Required** |
| 2 | [General] 載重試驗測量類型 · 自動計算: 0 · 使用者輸入: 1 | `"LTM_TYPE"` | integer | 0 | **Required** |
| 3 | [General] 應變(I) | `"STRAIN_I"` | number | 1e-05 | Optional |
| 4 | [General] 應變(J) | `"STRAIN_J"` | number | 1e-05 | Optional |
| 5 | [General] Kb | `"KB"` | number | 1 | Optional |
| 6 | [General] K | `"K"` | number | 1 | Optional |
| 3 | [當 LTM_TYPE = "Auto Calculation"，POSITION 為 ["I", "I & J"] 之一時] 應變(I) · 最小值: 0 | `"STRAIN_I"` | number | 1e-05 | Optional |
| 4 | [當 LTM_TYPE = "Auto Calculation"，POSITION 為 ["J", "I & J"] 之一時] 應變(J) · 最小值: 0 | `"STRAIN_J"` | number | 1e-05 | Optional |
| 5 | [當 LTM_TYPE = "Auto Calculation" 時] Kb · 最小值: 0 | `"KB"` | number | 1 | Optional |
| 6 | [當 LTM_TYPE = "User Input" 時] K · 最小值: 0 | `"K"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element number (e.g., \"1\"). The element must exist in the model.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Load Test Measurements",
          "type": "object",
          "required": [
            "POSITION",
            "LTM_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "POSITION": {
              "type": "integer",
              "description": "Position Type",
              "default": 0,
              "enum": [
                0,
                1,
                2
              ]
            },
            "LTM_TYPE": {
              "type": "integer",
              "description": "Load Test Measurement Type",
              "default": 0,
              "enum": [
                0,
                1
              ]
            },
            "STRAIN_I": {
              "type": "number",
              "description": "Strain at I-End. Required when LTM_TYPE is Auto Calculation(0) and POSITION is I(0) or I & J(2).",
              "default": 1e-05
            },
            "STRAIN_J": {
              "type": "number",
              "description": "Strain at J-End. Required when LTM_TYPE is Auto Calculation(0) and POSITION is J(1) or I & J(2).",
              "default": 1e-05
            },
            "KB": {
              "type": "number",
              "description": "Load Test Measurement Benefit Factor. Required when LTM_TYPE is Auto Calculation(0).",
              "default": 1
            },
            "K": {
              "type": "number",
              "description": "Adjustment Factor. Required when LTM_TYPE is User Input(1).",
              "default": 1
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

- `DATR`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "POSITION": 0,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "KB": 0.8
    },
    "2": {
      "POSITION": 1,
      "LTM_TYPE": 0,
      "STRAIN_J": 0.00011,
      "KB": 0.8
    },
    "3": {
      "POSITION": 2,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "STRAIN_J": 0.0001,
      "KB": 0.5
    },
    "4": {
      "POSITION": 2,
      "LTM_TYPE": 1,
      "K": 1.1
    }
  }
}
```

**回應**

```json
{
  "DATR": {
    "1": {
      "POSITION": 0,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "KB": 0.8
    },
    "2": {
      "POSITION": 1,
      "LTM_TYPE": 0,
      "STRAIN_J": 0.00011,
      "KB": 0.8
    },
    "3": {
      "POSITION": 2,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "STRAIN_J": 0.0001,
      "KB": 0.5
    },
    "4": {
      "POSITION": 2,
      "LTM_TYPE": 1,
      "K": 1.1
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/DATR"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "POSITION": 0,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "KB": 0.8
    },
    "2": {
      "POSITION": 1,
      "LTM_TYPE": 0,
      "STRAIN_J": 0.00011,
      "KB": 0.8
    },
    "3": {
      "POSITION": 2,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "STRAIN_J": 0.0001,
      "KB": 0.5
    },
    "4": {
      "POSITION": 2,
      "LTM_TYPE": 1,
      "K": 1.1
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 11. `MATD` — Modify Material（修改材料）<a id="matd"></a>

> **功能** 修改評定所用的混凝土及鋼筋材料。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/MATD
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738369976729](https://support.midasuser.com/hc/en-us/articles/64738369976729)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是混凝土材料 ID（例如 "1"）。僅支持混凝土（type C）材料。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 主梁材料類型 | `"GIRDER_MATL_PROP"` | object | - | **Required** |
| 1.1 | └ [General] 規範 · 無: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 1.2 | └ [當 CODE = "None" 時] 名稱 | `"NAME"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["ASTM19(RC)", "ASTM(RC)", "U.S.C(US)(RC)"] 之一時] 等級 · Grade C2500: "Grade C2500" · Grade C3000: "Grade C3000" · Grade C3500: "Grade C3500" · Grade C4000: "Grade C4000" · Grade C4500: "Grade C4500" · Grade C5000: "Grade C5000" · Grade C6000: "Grade C6000" · Grade C7000: "Grade C7000" · Grade C8000: "Grade C8000" · Grade C9000: "Grade C9000" · Grade C10000: "Grade C10000" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["U.S.C(SI)(RC)", "PNS49(RC)"] 之一時] 等級 · Grade C18: "Grade C18" · Grade C21: "Grade C21" · Grade C25: "Grade C25" · Grade C28: "Grade C28" · Grade C32: "Grade C32" · Grade C35: "Grade C35" · Grade C42: "Grade C42" · Grade C49: "Grade C49" · Grade C56: "Grade C56" · Grade C63: "Grade C63" · Grade C69: "Grade C69" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)"] 之一時] 等級 · 250-C1A(C): "250-C1A(C)" · 250-C1A(B): "250-C1A(B)" · 300-C1A(C): "300-C1A(C)" · 300-C1A(B): "300-C1A(B)" · 350-C1A(C): "350-C1A(C)" · 350-C1A(B): "350-C1A(B)" · 400-C1B(C): "400-C1B(C)" · 400-C1B(B): "400-C1B(B)" · 450-C1B(C): "450-C1B(C)" · 450-C1B(B): "450-C1B(B)" · 500-C1B(C): "500-C1B(C)" · 500-C1B(B): "500-C1B(B)" · 550-C1B(C): "550-C1B(C)" · 550-C1B(B): "550-C1B(B)" · 600-C1B(C): "600-C1B(C)" · 600-C1B(B): "600-C1B(B)" · 650-C1B(C): "650-C1B(C)" · 650-C1B(B): "650-C1B(B)" · 700-C1B(C): "700-C1B(C)" · 700-C1B(B): "700-C1B(B)" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 350-C2: "350-C2" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "NMX NTC-2017(RC)" 時] 等級 · 200-C1C: "200-C1C" · 250-C1C: "250-C1C" · 300-C1C: "300-C1C" · 350-C1C: "350-C1C" · 400-C1C: "400-C1C" · 450-C1C: "450-C1C" · 500-C1C: "500-C1C" · 550-C1C: "550-C1C" · 600-C1C: "600-C1C" · 650-C1C: "650-C1C" · 700-C1C: "700-C1C" · 750-C1C: "750-C1C" · 800-C1C: "800-C1C" · 200-C1B: "200-C1B" · 250-C1B: "250-C1B" · 300-C1B: "300-C1B" · 350-C1B: "350-C1B" · 400-C1B: "400-C1B" · 450-C1B: "450-C1B" · 500-C1B: "500-C1B" · 550-C1B: "550-C1B" · 600-C1B: "600-C1B" · 650-C1B: "650-C1B" · 700-C1B: "700-C1B" · 750-C1B: "750-C1B" · 800-C1B: "800-C1B" · 150-C2: "150-C2" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 400-C2: "400-C2" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "CSA(RC)" 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "BS(RC)" 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "EN(RC)" 時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 等級 · C8/10: "C8/10" · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C28/35: "C28/35" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "UNI(RC)" 時] 等級 · Rck10: "Rck10" · Rck15: "Rck15" · Rck20: "Rck20" · Rck25: "Rck25" · Rck30: "Rck30" · Rck35: "Rck35" · Rck40: "Rck40" · Rck45: "Rck45" · Rck50: "Rck50" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["GOST-SP(RC)", "GOST-SNIP(RC)"] 之一時] 等級 · B20: "B20" · B22.5: "B22.5" · B25: "B25" · B27.5: "B27.5" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JIS(RC)" 時] 等級 · Fc18: "Fc18" · Fc21: "Fc21" · Fc24: "Fc24" · Fc27: "Fc27" · Fc30: "Fc30" · Fc33: "Fc33" · Fc36: "Fc36" · Fc39: "Fc39" · Fc42: "Fc42" · Fc45: "Fc45" · Fc48: "Fc48" · Fc51: "Fc51" · Fc54: "Fc54" · Fc57: "Fc57" · Fc60: "Fc60" · Fc18(LT1): "Fc18(LT1)" · Fc21(LT1): "Fc21(LT1)" · Fc24(LT1): "Fc24(LT1)" · Fc27(LT1): "Fc27(LT1)" · Fc30(LT1): "Fc30(LT1)" · Fc33(LT1): "Fc33(LT1)" · Fc36(LT1): "Fc36(LT1)" · Fc18(LT2): "Fc18(LT2)" · Fc21(LT2): "Fc21(LT2)" · Fc24(LT2): "Fc24(LT2)" · Fc27(LT2): "Fc27(LT2)" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JIS-Civil(RC)" 時] 等級 · Fc21: "Fc21" · Fc24: "Fc24" · Fc27: "Fc27" · Fc30: "Fc30" · Fc36: "Fc36" · Fc40: "Fc40" · Fc50: "Fc50" · Fc60: "Fc60" · Fc70: "Fc70" · Fc80: "Fc80" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JTJ023-85(RC)" 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C40: "C40" · C50: "C50" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "GB 50917-13(RC)" 時] 等級 · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["GB/T10(RC)", "GB(RC)", "JTG04(RC)"] 之一時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "GB-Civil(RC)" 時] 等級 · 15: "15" · 20: "20" · 25: "25" · 30: "30" · 40: "40" · 50: "50" · 60: "60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JTG3362-18(RC)" 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "TB05(RC)" 時] 等級 · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["KS19(RC)", "KS01(RC)", "KS01-Civil(RC)"] 之一時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C49: "C49" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C270: "C270" · C300: "C300" · C350: "C350" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "KSCE-LSD15(RC)" 時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "SNI(RC)" 時] 等級 · fc17: "fc17" · fc21: "fc21" · fc25: "fc25" · fc30: "fc30" · fc35: "fc35" · fc40: "fc40" · fc45: "fc45" · fc50: "fc50" · fc55: "fc55" · fc60: "fc60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C250: "C250" · C280: "C280" · C300: "C300" · C320: "C320" · C350: "C350" · C380: "C380" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "IRC(RC)" 時] 等級 · M15: "M15" · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" · M65: "M65" · M70: "M70" · M75: "M75" · M80: "M80" · M85: "M85" · M90: "M90" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "IRS(RC)" 時] 等級 · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "IS(RC)" 時] 等級 · M10: "M10" · M15: "M15" · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" · M65: "M65" · M70: "M70" · M75: "M75" · M80: "M80" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "CNS560-18(RC)" 時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" · C490: "C490" · C560: "C560" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE 為 ["CNS560(RC)", "CNS(RC)"] 之一時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "AS17(RC)" 時] 等級 · C20: "C20" · C25: "C25" · C32: "C32" · C40: "C40" · C50: "C50" · C65: "C65" · C80: "C80" · C100: "C100" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "TMH7(RC)" 時] 等級 · Grade 20: "Grade 20" · Grade 25: "Grade 25" · Grade 30: "Grade 30" · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "SP63.2018(RC)" 時] 等級 · B3.5: "B3.5" · B5: "B5" · B7.5: "B7.5" · B10: "B10" · B12.5: "B12.5" · B15: "B15" · B20: "B20" · B25: "B25" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" · B70: "B70" · B80: "B80" · B90: "B90" · B100: "B100" · B3.5A: "B3.5A" · B5A: "B5A" · B7.5A: "B7.5A" · B10A: "B10A" · B12.5A: "B12.5A" · B15A: "B15A" · B20A: "B20A" · B25A: "B25A" · B30A: "B30A" · B35A: "B35A" · B40A: "B40A" · B15B: "B15B" · B20B: "B20B" · B25B: "B25B" · B30B: "B30B" · B35B: "B35B" · B40B: "B40B" · B45B: "B45B" · B50B: "B50B" · B55B: "B55B" · B60B: "B60B" · LB2.5D800: "LB2.5D800" · LB3.5D800: "LB3.5D800" · LB5D800: "LB5D800" · LB7.5D800: "LB7.5D800" · LB2.5D1000: "LB2.5D1000" · LB3.5D1000: "LB3.5D1000" · LB5D1000: "LB5D1000" · LB7.5D1000: "LB7.5D1000" · LB10D1000: "LB10D1000" · LB12.5D1000: "LB12.5D1000" · LB2.5D1200: "LB2.5D1200" · LB3.5D1200: "LB3.5D1200" · LB5D1200: "LB5D1200" · LB7.5D1200: "LB7.5D1200" · LB10D1200: "LB10D1200" · LB12.5D1200: "LB12.5D1200" · LB15D1200: "LB15D1200" · LB2.5D1400: "LB2.5D1400" · LB3.5D1400: "LB3.5D1400" · LB5D1400: "LB5D1400" · LB7.5D1400: "LB7.5D1400" · LB10D1400: "LB10D1400" · LB12.5D1400: "LB12.5D1400" · LB15D1400: "LB15D1400" · LB20D1400: "LB20D1400" · LB25D1400: "LB25D1400" · LB30D1400: "LB30D1400" · LB3.5D1600: "LB3.5D1600" · LB5D1600: "LB5D1600" · LB7.5D1600: "LB7.5D1600" · LB10D1600: "LB10D1600" · LB12.5D1600: "LB12.5D1600" · LB15D1600: "LB15D1600" · LB20D1600: "LB20D1600" · LB25D1600: "LB25D1600" · LB30D1600: "LB30D1600" · LB35D1600: "LB35D1600" · LB5D1800: "LB5D1800" · LB7.5D1800: "LB7.5D1800" · LB10D1800: "LB10D1800" · LB12.5D1800: "LB12.5D1800" · LB15D1800: "LB15D1800" · LB20D1800: "LB20D1800" · LB25D1800: "LB25D1800" · LB30D1800: "LB30D1800" · LB35D1800: "LB35D1800" · LB40D1800: "LB40D1800" · LB7.5D2000: "LB7.5D2000" · LB10D2000: "LB10D2000" · LB12.5D2000: "LB12.5D2000" · LB15D2000: "LB15D2000" · LB20D2000: "LB20D2000" · LB25D2000: "LB25D2000" · LB30D2000: "LB30D2000" · LB35D2000: "LB35D2000" · LB40D2000: "LB40D2000" · CB1.5D500: "CB1.5D500" · CB1.5D600: "CB1.5D600" · CB2D600: "CB2D600" · CB2.5D600: "CB2.5D600" · CB1.5D700: "CB1.5D700" · CB2D700: "CB2D700" · CB2.5D700: "CB2.5D700" · CB3.5D700: "CB3.5D700" · CB2.5D800: "CB2.5D800" · CB3.5D800: "CB3.5D800" · CB5D800: "CB5D800" · CB3.5D900: "CB3.5D900" · CB5D900: "CB5D900" · CB7.5D900: "CB7.5D900" · CB5D1000: "CB5D1000" · CB7.5D1000: "CB7.5D1000" · CB10D1000: "CB10D1000" · CB7.5D1100: "CB7.5D1100" · CB10D1100: "CB10D1100" · CB12.5D1100: "CB12.5D1100" · CB15D1100: "CB15D1100" · CB10D1200: "CB10D1200" · CB12.5D1200: "CB12.5D1200" · CB15D1200: "CB15D1200" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "TS(RC)" 時] 等級 · C16: "C16" · C18: "C18" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "NBR 6118(RC)" 時] 等級 · C20BD: "C20BD" · C20GG: "C20GG" · C20LS: "C20LS" · C20SS: "C20SS" · C25BD: "C25BD" · C25GG: "C25GG" · C25LS: "C25LS" · C25SS: "C25SS" · C30BD: "C30BD" · C30GG: "C30GG" · C30LS: "C30LS" · C30SS: "C30SS" · C35BD: "C35BD" · C35GG: "C35GG" · C35LS: "C35LS" · C35SS: "C35SS" · C40BD: "C40BD" · C40GG: "C40GG" · C40LS: "C40LS" · C40SS: "C40SS" · C45BD: "C45BD" · C45GG: "C45GG" · C45LS: "C45LS" · C45SS: "C45SS" · C50BD: "C50BD" · C50GG: "C50GG" · C50LS: "C50LS" · C50SS: "C50SS" · C55BD: "C55BD" · C55GG: "C55GG" · C55LS: "C55LS" · C55SS: "C55SS" · C60BD: "C60BD" · C60GG: "C60GG" · C60LS: "C60LS" · C60SS: "C60SS" · C65BD: "C65BD" · C65GG: "C65GG" · C65LS: "C65LS" · C65SS: "C65SS" · C70BD: "C70BD" · C70GG: "C70GG" · C70LS: "C70LS" · C70SS: "C70SS" · C75BD: "C75BD" · C75GG: "C75GG" · C75LS: "C75LS" · C75SS: "C75SS" · C80BD: "C80BD" · C80GG: "C80GG" · C80LS: "C80LS" · C80SS: "C80SS" · C85BD: "C85BD" · C85GG: "C85GG" · C85LS: "C85LS" · C85SS: "C85SS" · C90BD: "C90BD" · C90GG: "C90GG" · C90LS: "C90LS" · C90SS: "C90SS" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "TCVN2018(RC)" 時] 等級 · B3.5: "B3.5" · B5: "B5" · B7.5: "B7.5" · B10: "B10" · B12.5: "B12.5" · B15: "B15" · B20: "B20" · B25: "B25" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" · B70: "B70" · B80: "B80" · B90: "B90" · B100: "B100" | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "CSA-S6-25(RC)" 時] 等級 · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" | `"GRADE"` | string | - | **Required** |
| 1.4 | └ [當 CODE = "None" 時] 混凝土抗壓強度標准值 (fc\|fck) · 最小值: 0 | `"COMP_STRENGTH"` | number | - | **Required** |
| 1.5 | └ [當 CODE = "None" 時] 輕質混凝土係數 | `"LIGHT_WEIGHT_FACTOR"` | boolean | - | Optional |
| 1.6 | └ [當 LIGHT_WEIGHT_FACTOR = true 時] 輕質係數值 · 範圍: 0.75~1 | `"FACTOR_VALUE"` | number | - | **Required** |
| 2 | [一般] 主梁鋼筋選擇 | `"GIRDER_REBAR_PROP"` | object | - | **Required** |
| 2.1 | └ [General] 規範 · 無: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "ASTM19(RC)" 時] 主筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "ASTM19(RC)" 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "ASTM(RC)" 時] 主筋等級 · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" · Grade 75: "Grade 75" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "ASTM(RC)" 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" · Grade 75: "Grade 75" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "U.S.C(US)(RC)" 時] 主筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 75: "Grade 75" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "U.S.C(US)(RC)" 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 75: "Grade 75" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "U.S.C(SI)(RC)" 時] 主筋等級 · Grade 280: "Grade 280" · Grade 420: "Grade 420" · Grade 520: "Grade 520" · Grade 550: "Grade 550" · Grade 690: "Grade 690" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "U.S.C(SI)(RC)" 時] 次要鋼筋等級 · Grade 280: "Grade 280" · Grade 420: "Grade 420" · Grade 520: "Grade 520" · Grade 550: "Grade 550" · Grade 690: "Grade 690" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 主筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 次要鋼筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "CSA(RC)" 時] 主筋等級 · 300R: "300R" · 400R: "400R" · 500R: "500R" · 400W: "400W" · 500W: "500W" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "CSA(RC)" 時] 次要鋼筋等級 · 300R: "300R" · 400R: "400R" · 500R: "500R" · 400W: "400W" · 500W: "500W" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "BS(RC)" 時] 主筋等級 · S250: "S250" · S460: "S460" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "BS(RC)" 時] 次要鋼筋等級 · S250: "S250" · S460: "S460" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 主筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 次要鋼筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "EN(RC)" 時] 主筋等級 · S220: "S220" · S250: "S250" · S300: "S300" · S400: "S400" · S460: "S460" · S500: "S500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "EN(RC)" 時] 次要鋼筋等級 · S220: "S220" · S250: "S250" · S300: "S300" · S400: "S400" · S460: "S460" · S500: "S500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 主筋等級 · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 次要鋼筋等級 · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "UNI(RC)" 時] 主筋等級 · FeB22k: "FeB22k" · FeB32k: "FeB32k" · FeB38k: "FeB38k" · FeB44k: "FeB44k" · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "UNI(RC)" 時] 次要鋼筋等級 · FeB22k: "FeB22k" · FeB32k: "FeB32k" · FeB38k: "FeB38k" · FeB44k: "FeB44k" · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "GOST-SP(RC)" 時] 主筋等級 · A240: "A240" · A300: "A300" · A400: "A400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "GOST-SP(RC)" 時] 次要鋼筋等級 · A240: "A240" · A300: "A300" · A400: "A400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "GOST-SNIP(RC)" 時] 主筋等級 · A-I: "A-I" · A-II: "A-II" · A-III: "A-III" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "GOST-SNIP(RC)" 時] 次要鋼筋等級 · A-I: "A-I" · A-II: "A-II" · A-III: "A-III" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "JIS(RC)" 時] 主筋等級 · SR235: "SR235" · SR295: "SR295" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "JIS(RC)" 時] 次要鋼筋等級 · SR235: "SR235" · SR295: "SR295" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "JIS-Civil(RC)" 時] 主筋等級 · SR235: "SR235" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "JIS-Civil(RC)" 時] 次要鋼筋等級 · SR235: "SR235" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE in ["JTJ023-85(RC)", "GB-Civil(RC)"] 時] 主筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE in ["JTJ023-85(RC)", "GB-Civil(RC)"] 時] 次要鋼筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE in ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE in ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "GB 50917-13(RC)" 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "GB 50917-13(RC)" 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "GB/T10(RC)" 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" · RRB500: "RRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "GB/T10(RC)" 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" · RRB500: "RRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "GB(RC)" 時] 主筋等級 · HPB235: "HPB235" · HRB335: "HRB335" · HRB400: "HRB400" · RRB400: "RRB400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "GB(RC)" 時] 次要鋼筋等級 · HPB235: "HPB235" · HRB335: "HRB335" · HRB400: "HRB400" · RRB400: "RRB400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "JTG3362-18(RC)" 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "JTG3362-18(RC)" 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "JTG04(RC)" 時] 主筋等級 · R235: "R235" · HRB335: "HRB335" · HRB400: "HRB400" · KL400: "KL400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "JTG04(RC)" 時] 次要鋼筋等級 · R235: "R235" · HRB335: "HRB335" · HRB400: "HRB400" · KL400: "KL400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "TB05(RC)" 時] 主筋等級 · Q235: "Q235" · HRB335: "HRB335" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "TB05(RC)" 時] 次要鋼筋等級 · Q235: "Q235" · HRB335: "HRB335" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "KS19(RC)" 時] 主筋等級 · SD300: "SD300" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" · SD700: "SD700" · SD400S: "SD400S" · SD500S: "SD500S" · SD600S: "SD600S" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "KS19(RC)" 時] 次要鋼筋等級 · SD300: "SD300" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" · SD700: "SD700" · SD400S: "SD400S" · SD500S: "SD500S" · SD600S: "SD600S" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE in ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 時] 主筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE in ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 時] 次要鋼筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE in ["KS(RC)", "KS-Civil(RC)"] 時] 主筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE in ["KS(RC)", "KS-Civil(RC)"] 時] 次要鋼筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "PNS49(RC)" 時] 主筋等級 · 230R: "230R" · 280R: "280R" · 420R: "420R" · 520R: "520R" · 550R: "550R" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "PNS49(RC)" 時] 次要鋼筋等級 · 230R: "230R" · 280R: "280R" · 420R: "420R" · 520R: "520R" · 550R: "550R" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "SNI(RC)" 時] 主筋等級 · BjTP 280: "BjTP 280" · BjTS 280: "BjTS 280" · BjTS 420A: "BjTS 420A" · BjTS 420B: "BjTS 420B" · BjTS 520: "BjTS 520" · BjTS 550: "BjTS 550" · BjTS 700: "BjTS 700" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "SNI(RC)" 時] 次要鋼筋等級 · BjTP 280: "BjTP 280" · BjTS 280: "BjTS 280" · BjTS 420A: "BjTS 420A" · BjTS 420B: "BjTS 420B" · BjTS 520: "BjTS 520" · BjTS 550: "BjTS 550" · BjTS 700: "BjTS 700" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE in ["TIS(RC)", "TIS(MKS)(RC)"] 時] 主筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE in ["TIS(RC)", "TIS(MKS)(RC)"] 時] 次要鋼筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE in ["IRC(RC)", "IRS(RC)"] 時] 主筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE in ["IRC(RC)", "IRS(RC)"] 時] 次要鋼筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "IS(RC)" 時] 主筋等級 · Fe240: "Fe240" · Fe250: "Fe250" · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "IS(RC)" 時] 次要鋼筋等級 · Fe240: "Fe240" · Fe250: "Fe250" · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "CNS560-18(RC)" 時] 主筋等級 · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490W: "SD490W" · SD550W: "SD550W" · SD690: "SD690" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "CNS560-18(RC)" 時] 次要鋼筋等級 · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490W: "SD490W" · SD550W: "SD550W" · SD690: "SD690" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "CNS560(RC)" 時] 主筋等級 · SR240: "SR240" · SR300: "SR300" · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "CNS560(RC)" 時] 次要鋼筋等級 · SR240: "SR240" · SR300: "SR300" · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "CNS(RC)" 時] 主筋等級 · SD24: "SD24" · SD28: "SD28" · SD30: "SD30" · SD35: "SD35" · SD42: "SD42" · SD42W: "SD42W" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "CNS(RC)" 時] 次要鋼筋等級 · SD24: "SD24" · SD28: "SD28" · SD30: "SD30" · SD35: "SD35" · SD42: "SD42" · SD42W: "SD42W" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "AS17(RC)" 時] 主筋等級 · D500L: "D500L" · D500N: "D500N" · D500E: "D500E" · D500LP: "D500LP" · D600N: "D600N" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "AS17(RC)" 時] 次要鋼筋等級 · D500L: "D500L" · D500N: "D500N" · D500E: "D500E" · D500LP: "D500LP" · D600N: "D600N" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "TMH7(RC)" 時] 主筋等級 · Type A: "Type A" · Type B: "Type B" · Type C: "Type C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "TMH7(RC)" 時] 次要鋼筋等級 · Type A: "Type A" · Type B: "Type B" · Type C: "Type C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "SP63.2018(RC)" 時] 主筋等級 · A240: "A240" · A240_sw: "A240_sw" · A400: "A400" · A400_sw: "A400_sw" · A500: "A500" · A500_sw: "A500_sw" · A600: "A600" · A800: "A800" · A1000: "A1000" · B500: "B500" · B500_sw: "B500_sw" · BP500: "BP500" · BP1200: "BP1200" · BP1300: "BP1300" · BP1400: "BP1400" · BP1500: "BP1500" · BP1600: "BP1600" · K1400: "K1400" · K1450: "K1450" · K1500: "K1500" · K1550: "K1550" · K1650: "K1650" · K1750: "K1750" · K1850: "K1850" · K1900: "K1900" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "SP63.2018(RC)" 時] 次要鋼筋等級 · A240: "A240" · A240_sw: "A240_sw" · A400: "A400" · A400_sw: "A400_sw" · A500: "A500" · A500_sw: "A500_sw" · A600: "A600" · A800: "A800" · A1000: "A1000" · B500: "B500" · B500_sw: "B500_sw" · BP500: "BP500" · BP1200: "BP1200" · BP1300: "BP1300" · BP1400: "BP1400" · BP1500: "BP1500" · BP1600: "BP1600" · K1400: "K1400" · K1450: "K1450" · K1500: "K1500" · K1550: "K1550" · K1650: "K1650" · K1750: "K1750" · K1850: "K1850" · K1900: "K1900" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "TS(RC)" 時] 主筋等級 · B420C: "B420C" · B520C: "B520C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "TS(RC)" 時] 次要鋼筋等級 · B420C: "B420C" · B520C: "B520C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "NBR 6118(RC)" 時] 主筋等級 · CA25: "CA25" · CA50: "CA50" · CA60: "CA60" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "NBR 6118(RC)" 時] 次要鋼筋等級 · CA25: "CA25" · CA50: "CA50" · CA60: "CA60" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "TCVN2018(RC)" 時] 主筋等級 · CB300-V: "CB300-V" · CB400-V: "CB400-V" · CB500-V: "CB500-V" · CB600-V: "CB600-V" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "TCVN2018(RC)" 時] 次要鋼筋等級 · CB300-V: "CB300-V" · CB400-V: "CB400-V" · CB500-V: "CB500-V" · CB600-V: "CB600-V" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [當 CODE = "CSA-S6-25(RC)" 時] 主筋等級 · 400W: "400W" · 500W: "500W" · 600W: "600W" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [當 CODE = "CSA-S6-25(RC)" 時] 次要鋼筋等級 · 400W: "400W" · 500W: "500W" · 600W: "600W" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.4 | └ [當 CODE = "None" 時] 主筋名稱 | `"NAME_MAIN_REBAR"` | string | - | **Required** |
| 2.5 | └ [當 CODE = "None" 時] 次要鋼筋名稱 | `"NAME_SUB_REBAR"` | string | - | **Required** |
| 2.6 | └ [當 CODE = "None" 時] Fy · 最小值: 0 | `"Fy"` | number | - | **Required** |
| 2.7 | └ [當 CODE = "None" 時] Fys · 最小值: 0 | `"Fys"` | number | - | **Required** |
| 3 | [一般] 使用樓板特性 | `"SLAB_PROP"` | boolean | false | Optional |
| 4 | [SLAB_PROP = true 時] 橋面板材料類型 | `"SLAB_MATL_PROP"` | object | - | **Required** |
| 4.1 | └ [當 SLAB_PROP = true 時] 規範 · 無: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 4.2 | └ [當 CODE = "None" 時] 名稱 | `"NAME"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["ASTM19(RC)", "ASTM(RC)", "U.S.C(US)(RC)"] 之一時] 等級 · Grade C2500: "Grade C2500" · Grade C3000: "Grade C3000" · Grade C3500: "Grade C3500" · Grade C4000: "Grade C4000" · Grade C4500: "Grade C4500" · Grade C5000: "Grade C5000" · Grade C6000: "Grade C6000" · Grade C7000: "Grade C7000" · Grade C8000: "Grade C8000" · Grade C9000: "Grade C9000" · Grade C10000: "Grade C10000" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["U.S.C(SI)(RC)", "PNS49(RC)"] 之一時] 等級 · Grade C18: "Grade C18" · Grade C21: "Grade C21" · Grade C25: "Grade C25" · Grade C28: "Grade C28" · Grade C32: "Grade C32" · Grade C35: "Grade C35" · Grade C42: "Grade C42" · Grade C49: "Grade C49" · Grade C56: "Grade C56" · Grade C63: "Grade C63" · Grade C69: "Grade C69" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)"] 之一時] 等級 · 250-C1A(C): "250-C1A(C)" · 250-C1A(B): "250-C1A(B)" · 300-C1A(C): "300-C1A(C)" · 300-C1A(B): "300-C1A(B)" · 350-C1A(C): "350-C1A(C)" · 350-C1A(B): "350-C1A(B)" · 400-C1B(C): "400-C1B(C)" · 400-C1B(B): "400-C1B(B)" · 450-C1B(C): "450-C1B(C)" · 450-C1B(B): "450-C1B(B)" · 500-C1B(C): "500-C1B(C)" · 500-C1B(B): "500-C1B(B)" · 550-C1B(C): "550-C1B(C)" · 550-C1B(B): "550-C1B(B)" · 600-C1B(C): "600-C1B(C)" · 600-C1B(B): "600-C1B(B)" · 650-C1B(C): "650-C1B(C)" · 650-C1B(B): "650-C1B(B)" · 700-C1B(C): "700-C1B(C)" · 700-C1B(B): "700-C1B(B)" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 350-C2: "350-C2" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "NMX NTC-2017(RC)" 時] 等級 · 200-C1C: "200-C1C" · 250-C1C: "250-C1C" · 300-C1C: "300-C1C" · 350-C1C: "350-C1C" · 400-C1C: "400-C1C" · 450-C1C: "450-C1C" · 500-C1C: "500-C1C" · 550-C1C: "550-C1C" · 600-C1C: "600-C1C" · 650-C1C: "650-C1C" · 700-C1C: "700-C1C" · 750-C1C: "750-C1C" · 800-C1C: "800-C1C" · 200-C1B: "200-C1B" · 250-C1B: "250-C1B" · 300-C1B: "300-C1B" · 350-C1B: "350-C1B" · 400-C1B: "400-C1B" · 450-C1B: "450-C1B" · 500-C1B: "500-C1B" · 550-C1B: "550-C1B" · 600-C1B: "600-C1B" · 650-C1B: "650-C1B" · 700-C1B: "700-C1B" · 750-C1B: "750-C1B" · 800-C1B: "800-C1B" · 150-C2: "150-C2" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 400-C2: "400-C2" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "CSA(RC)" 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "BS(RC)" 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "EN(RC)" 時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 等級 · C8/10: "C8/10" · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C28/35: "C28/35" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "UNI(RC)" 時] 等級 · Rck10: "Rck10" · Rck15: "Rck15" · Rck20: "Rck20" · Rck25: "Rck25" · Rck30: "Rck30" · Rck35: "Rck35" · Rck40: "Rck40" · Rck45: "Rck45" · Rck50: "Rck50" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["GOST-SP(RC)", "GOST-SNIP(RC)"] 之一時] 等級 · B20: "B20" · B22.5: "B22.5" · B25: "B25" · B27.5: "B27.5" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "JIS(RC)" 時] 等級 · Fc18: "Fc18" · Fc21: "Fc21" · Fc24: "Fc24" · Fc27: "Fc27" · Fc30: "Fc30" · Fc33: "Fc33" · Fc36: "Fc36" · Fc39: "Fc39" · Fc42: "Fc42" · Fc45: "Fc45" · Fc48: "Fc48" · Fc51: "Fc51" · Fc54: "Fc54" · Fc57: "Fc57" · Fc60: "Fc60" · Fc18(LT1): "Fc18(LT1)" · Fc21(LT1): "Fc21(LT1)" · Fc24(LT1): "Fc24(LT1)" · Fc27(LT1): "Fc27(LT1)" · Fc30(LT1): "Fc30(LT1)" · Fc33(LT1): "Fc33(LT1)" · Fc36(LT1): "Fc36(LT1)" · Fc18(LT2): "Fc18(LT2)" · Fc21(LT2): "Fc21(LT2)" · Fc24(LT2): "Fc24(LT2)" · Fc27(LT2): "Fc27(LT2)" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "JIS-Civil(RC)" 時] 等級 · Fc21: "Fc21" · Fc24: "Fc24" · Fc27: "Fc27" · Fc30: "Fc30" · Fc36: "Fc36" · Fc40: "Fc40" · Fc50: "Fc50" · Fc60: "Fc60" · Fc70: "Fc70" · Fc80: "Fc80" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "JTJ023-85(RC)" 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C40: "C40" · C50: "C50" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "GB 50917-13(RC)" 時] 等級 · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["GB/T10(RC)", "GB(RC)", "JTG04(RC)"] 之一時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "GB-Civil(RC)" 時] 等級 · 15: "15" · 20: "20" · 25: "25" · 30: "30" · 40: "40" · 50: "50" · 60: "60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "JTG3362-18(RC)" 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "TB05(RC)" 時] 等級 · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["KS19(RC)", "KS01(RC)", "KS01-Civil(RC)"] 之一時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C49: "C49" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C270: "C270" · C300: "C300" · C350: "C350" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "KSCE-LSD15(RC)" 時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "SNI(RC)" 時] 等級 · fc17: "fc17" · fc21: "fc21" · fc25: "fc25" · fc30: "fc30" · fc35: "fc35" · fc40: "fc40" · fc45: "fc45" · fc50: "fc50" · fc55: "fc55" · fc60: "fc60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C250: "C250" · C280: "C280" · C300: "C300" · C320: "C320" · C350: "C350" · C380: "C380" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "IRC(RC)" 時] 等級 · M15: "M15" · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" · M65: "M65" · M70: "M70" · M75: "M75" · M80: "M80" · M85: "M85" · M90: "M90" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "IRS(RC)" 時] 等級 · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "IS(RC)" 時] 等級 · M10: "M10" · M15: "M15" · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" · M65: "M65" · M70: "M70" · M75: "M75" · M80: "M80" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "CNS560-18(RC)" 時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" · C490: "C490" · C560: "C560" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE 為 ["CNS560(RC)", "CNS(RC)"] 之一時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "AS17(RC)" 時] 等級 · C20: "C20" · C25: "C25" · C32: "C32" · C40: "C40" · C50: "C50" · C65: "C65" · C80: "C80" · C100: "C100" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "TMH7(RC)" 時] 等級 · Grade 20: "Grade 20" · Grade 25: "Grade 25" · Grade 30: "Grade 30" · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "SP63.2018(RC)" 時] 等級 · B3.5: "B3.5" · B5: "B5" · B7.5: "B7.5" · B10: "B10" · B12.5: "B12.5" · B15: "B15" · B20: "B20" · B25: "B25" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" · B70: "B70" · B80: "B80" · B90: "B90" · B100: "B100" · B3.5A: "B3.5A" · B5A: "B5A" · B7.5A: "B7.5A" · B10A: "B10A" · B12.5A: "B12.5A" · B15A: "B15A" · B20A: "B20A" · B25A: "B25A" · B30A: "B30A" · B35A: "B35A" · B40A: "B40A" · B15B: "B15B" · B20B: "B20B" · B25B: "B25B" · B30B: "B30B" · B35B: "B35B" · B40B: "B40B" · B45B: "B45B" · B50B: "B50B" · B55B: "B55B" · B60B: "B60B" · LB2.5D800: "LB2.5D800" · LB3.5D800: "LB3.5D800" · LB5D800: "LB5D800" · LB7.5D800: "LB7.5D800" · LB2.5D1000: "LB2.5D1000" · LB3.5D1000: "LB3.5D1000" · LB5D1000: "LB5D1000" · LB7.5D1000: "LB7.5D1000" · LB10D1000: "LB10D1000" · LB12.5D1000: "LB12.5D1000" · LB2.5D1200: "LB2.5D1200" · LB3.5D1200: "LB3.5D1200" · LB5D1200: "LB5D1200" · LB7.5D1200: "LB7.5D1200" · LB10D1200: "LB10D1200" · LB12.5D1200: "LB12.5D1200" · LB15D1200: "LB15D1200" · LB2.5D1400: "LB2.5D1400" · LB3.5D1400: "LB3.5D1400" · LB5D1400: "LB5D1400" · LB7.5D1400: "LB7.5D1400" · LB10D1400: "LB10D1400" · LB12.5D1400: "LB12.5D1400" · LB15D1400: "LB15D1400" · LB20D1400: "LB20D1400" · LB25D1400: "LB25D1400" · LB30D1400: "LB30D1400" · LB3.5D1600: "LB3.5D1600" · LB5D1600: "LB5D1600" · LB7.5D1600: "LB7.5D1600" · LB10D1600: "LB10D1600" · LB12.5D1600: "LB12.5D1600" · LB15D1600: "LB15D1600" · LB20D1600: "LB20D1600" · LB25D1600: "LB25D1600" · LB30D1600: "LB30D1600" · LB35D1600: "LB35D1600" · LB5D1800: "LB5D1800" · LB7.5D1800: "LB7.5D1800" · LB10D1800: "LB10D1800" · LB12.5D1800: "LB12.5D1800" · LB15D1800: "LB15D1800" · LB20D1800: "LB20D1800" · LB25D1800: "LB25D1800" · LB30D1800: "LB30D1800" · LB35D1800: "LB35D1800" · LB40D1800: "LB40D1800" · LB7.5D2000: "LB7.5D2000" · LB10D2000: "LB10D2000" · LB12.5D2000: "LB12.5D2000" · LB15D2000: "LB15D2000" · LB20D2000: "LB20D2000" · LB25D2000: "LB25D2000" · LB30D2000: "LB30D2000" · LB35D2000: "LB35D2000" · LB40D2000: "LB40D2000" · CB1.5D500: "CB1.5D500" · CB1.5D600: "CB1.5D600" · CB2D600: "CB2D600" · CB2.5D600: "CB2.5D600" · CB1.5D700: "CB1.5D700" · CB2D700: "CB2D700" · CB2.5D700: "CB2.5D700" · CB3.5D700: "CB3.5D700" · CB2.5D800: "CB2.5D800" · CB3.5D800: "CB3.5D800" · CB5D800: "CB5D800" · CB3.5D900: "CB3.5D900" · CB5D900: "CB5D900" · CB7.5D900: "CB7.5D900" · CB5D1000: "CB5D1000" · CB7.5D1000: "CB7.5D1000" · CB10D1000: "CB10D1000" · CB7.5D1100: "CB7.5D1100" · CB10D1100: "CB10D1100" · CB12.5D1100: "CB12.5D1100" · CB15D1100: "CB15D1100" · CB10D1200: "CB10D1200" · CB12.5D1200: "CB12.5D1200" · CB15D1200: "CB15D1200" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "TS(RC)" 時] 等級 · C16: "C16" · C18: "C18" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "NBR 6118(RC)" 時] 等級 · C20BD: "C20BD" · C20GG: "C20GG" · C20LS: "C20LS" · C20SS: "C20SS" · C25BD: "C25BD" · C25GG: "C25GG" · C25LS: "C25LS" · C25SS: "C25SS" · C30BD: "C30BD" · C30GG: "C30GG" · C30LS: "C30LS" · C30SS: "C30SS" · C35BD: "C35BD" · C35GG: "C35GG" · C35LS: "C35LS" · C35SS: "C35SS" · C40BD: "C40BD" · C40GG: "C40GG" · C40LS: "C40LS" · C40SS: "C40SS" · C45BD: "C45BD" · C45GG: "C45GG" · C45LS: "C45LS" · C45SS: "C45SS" · C50BD: "C50BD" · C50GG: "C50GG" · C50LS: "C50LS" · C50SS: "C50SS" · C55BD: "C55BD" · C55GG: "C55GG" · C55LS: "C55LS" · C55SS: "C55SS" · C60BD: "C60BD" · C60GG: "C60GG" · C60LS: "C60LS" · C60SS: "C60SS" · C65BD: "C65BD" · C65GG: "C65GG" · C65LS: "C65LS" · C65SS: "C65SS" · C70BD: "C70BD" · C70GG: "C70GG" · C70LS: "C70LS" · C70SS: "C70SS" · C75BD: "C75BD" · C75GG: "C75GG" · C75LS: "C75LS" · C75SS: "C75SS" · C80BD: "C80BD" · C80GG: "C80GG" · C80LS: "C80LS" · C80SS: "C80SS" · C85BD: "C85BD" · C85GG: "C85GG" · C85LS: "C85LS" · C85SS: "C85SS" · C90BD: "C90BD" · C90GG: "C90GG" · C90LS: "C90LS" · C90SS: "C90SS" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "TCVN2018(RC)" 時] 等級 · B3.5: "B3.5" · B5: "B5" · B7.5: "B7.5" · B10: "B10" · B12.5: "B12.5" · B15: "B15" · B20: "B20" · B25: "B25" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" · B70: "B70" · B80: "B80" · B90: "B90" · B100: "B100" | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [當 CODE = "CSA-S6-25(RC)" 時] 等級 · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" | `"GRADE"` | string | - | **Required** |
| 4.4 | └ [當 CODE = "None" 時] 混凝土抗壓強度標准值 (fc\|fck) · 最小值: 0 | `"COMP_STRENGTH"` | number | - | **Required** |
| 4.5 | └ [當 CODE = "None" 時] 輕質混凝土係數 | `"LIGHT_WEIGHT_FACTOR"` | boolean | - | Optional |
| 4.6 | └ [當 LIGHT_WEIGHT_FACTOR = true 時] 輕質係數值 · 範圍: 0.75~1 | `"FACTOR_VALUE"` | number | - | **Required** |
| 5 | 橋面板鋼筋選擇 | `"SLAB_REBAR_PROP"` | object | - | **Required** |
| 5.1 | └ 規範 · 無: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "ASTM19(RC)" 時] 主筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "ASTM19(RC)" 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "ASTM(RC)" 時] 主筋等級 · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" · Grade 75: "Grade 75" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "ASTM(RC)" 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" · Grade 75: "Grade 75" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "U.S.C(US)(RC)" 時] 主筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 75: "Grade 75" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "U.S.C(US)(RC)" 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 75: "Grade 75" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "U.S.C(SI)(RC)" 時] 主筋等級 · Grade 280: "Grade 280" · Grade 420: "Grade 420" · Grade 520: "Grade 520" · Grade 550: "Grade 550" · Grade 690: "Grade 690" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "U.S.C(SI)(RC)" 時] 次要鋼筋等級 · Grade 280: "Grade 280" · Grade 420: "Grade 420" · Grade 520: "Grade 520" · Grade 550: "Grade 550" · Grade 690: "Grade 690" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 主筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 次要鋼筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "CSA(RC)" 時] 主筋等級 · 300R: "300R" · 400R: "400R" · 500R: "500R" · 400W: "400W" · 500W: "500W" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "CSA(RC)" 時] 次要鋼筋等級 · 300R: "300R" · 400R: "400R" · 500R: "500R" · 400W: "400W" · 500W: "500W" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "BS(RC)" 時] 主筋等級 · S250: "S250" · S460: "S460" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "BS(RC)" 時] 次要鋼筋等級 · S250: "S250" · S460: "S460" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 主筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 次要鋼筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "EN(RC)" 時] 主筋等級 · S220: "S220" · S250: "S250" · S300: "S300" · S400: "S400" · S460: "S460" · S500: "S500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "EN(RC)" 時] 次要鋼筋等級 · S220: "S220" · S250: "S250" · S300: "S300" · S400: "S400" · S460: "S460" · S500: "S500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 主筋等級 · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 次要鋼筋等級 · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "UNI(RC)" 時] 主筋等級 · FeB22k: "FeB22k" · FeB32k: "FeB32k" · FeB38k: "FeB38k" · FeB44k: "FeB44k" · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "UNI(RC)" 時] 次要鋼筋等級 · FeB22k: "FeB22k" · FeB32k: "FeB32k" · FeB38k: "FeB38k" · FeB44k: "FeB44k" · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "GOST-SP(RC)" 時] 主筋等級 · A240: "A240" · A300: "A300" · A400: "A400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "GOST-SP(RC)" 時] 次要鋼筋等級 · A240: "A240" · A300: "A300" · A400: "A400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "GOST-SNIP(RC)" 時] 主筋等級 · A-I: "A-I" · A-II: "A-II" · A-III: "A-III" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "GOST-SNIP(RC)" 時] 次要鋼筋等級 · A-I: "A-I" · A-II: "A-II" · A-III: "A-III" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "JIS(RC)" 時] 主筋等級 · SR235: "SR235" · SR295: "SR295" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "JIS(RC)" 時] 次要鋼筋等級 · SR235: "SR235" · SR295: "SR295" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "JIS-Civil(RC)" 時] 主筋等級 · SR235: "SR235" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "JIS-Civil(RC)" 時] 次要鋼筋等級 · SR235: "SR235" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE in ["JTJ023-85(RC)", "GB-Civil(RC)"] 時] 主筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE in ["JTJ023-85(RC)", "GB-Civil(RC)"] 時] 次要鋼筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE in ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE in ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "GB 50917-13(RC)" 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "GB 50917-13(RC)" 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "GB/T10(RC)" 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" · RRB500: "RRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "GB/T10(RC)" 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" · RRB500: "RRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "GB(RC)" 時] 主筋等級 · HPB235: "HPB235" · HRB335: "HRB335" · HRB400: "HRB400" · RRB400: "RRB400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "GB(RC)" 時] 次要鋼筋等級 · HPB235: "HPB235" · HRB335: "HRB335" · HRB400: "HRB400" · RRB400: "RRB400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "JTG3362-18(RC)" 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "JTG3362-18(RC)" 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "JTG04(RC)" 時] 主筋等級 · R235: "R235" · HRB335: "HRB335" · HRB400: "HRB400" · KL400: "KL400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "JTG04(RC)" 時] 次要鋼筋等級 · R235: "R235" · HRB335: "HRB335" · HRB400: "HRB400" · KL400: "KL400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "TB05(RC)" 時] 主筋等級 · Q235: "Q235" · HRB335: "HRB335" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "TB05(RC)" 時] 次要鋼筋等級 · Q235: "Q235" · HRB335: "HRB335" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "KS19(RC)" 時] 主筋等級 · SD300: "SD300" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" · SD700: "SD700" · SD400S: "SD400S" · SD500S: "SD500S" · SD600S: "SD600S" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "KS19(RC)" 時] 次要鋼筋等級 · SD300: "SD300" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" · SD700: "SD700" · SD400S: "SD400S" · SD500S: "SD500S" · SD600S: "SD600S" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE in ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 時] 主筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE in ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 時] 次要鋼筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE in ["KS(RC)", "KS-Civil(RC)"] 時] 主筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE in ["KS(RC)", "KS-Civil(RC)"] 時] 次要鋼筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "PNS49(RC)" 時] 主筋等級 · 230R: "230R" · 280R: "280R" · 420R: "420R" · 520R: "520R" · 550R: "550R" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "PNS49(RC)" 時] 次要鋼筋等級 · 230R: "230R" · 280R: "280R" · 420R: "420R" · 520R: "520R" · 550R: "550R" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "SNI(RC)" 時] 主筋等級 · BjTP 280: "BjTP 280" · BjTS 280: "BjTS 280" · BjTS 420A: "BjTS 420A" · BjTS 420B: "BjTS 420B" · BjTS 520: "BjTS 520" · BjTS 550: "BjTS 550" · BjTS 700: "BjTS 700" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "SNI(RC)" 時] 次要鋼筋等級 · BjTP 280: "BjTP 280" · BjTS 280: "BjTS 280" · BjTS 420A: "BjTS 420A" · BjTS 420B: "BjTS 420B" · BjTS 520: "BjTS 520" · BjTS 550: "BjTS 550" · BjTS 700: "BjTS 700" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE in ["TIS(RC)", "TIS(MKS)(RC)"] 時] 主筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE in ["TIS(RC)", "TIS(MKS)(RC)"] 時] 次要鋼筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE in ["IRC(RC)", "IRS(RC)"] 時] 主筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE in ["IRC(RC)", "IRS(RC)"] 時] 次要鋼筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "IS(RC)" 時] 主筋等級 · Fe240: "Fe240" · Fe250: "Fe250" · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "IS(RC)" 時] 次要鋼筋等級 · Fe240: "Fe240" · Fe250: "Fe250" · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "CNS560-18(RC)" 時] 主筋等級 · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490W: "SD490W" · SD550W: "SD550W" · SD690: "SD690" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "CNS560-18(RC)" 時] 次要鋼筋等級 · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490W: "SD490W" · SD550W: "SD550W" · SD690: "SD690" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "CNS560(RC)" 時] 主筋等級 · SR240: "SR240" · SR300: "SR300" · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "CNS560(RC)" 時] 次要鋼筋等級 · SR240: "SR240" · SR300: "SR300" · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "CNS(RC)" 時] 主筋等級 · SD24: "SD24" · SD28: "SD28" · SD30: "SD30" · SD35: "SD35" · SD42: "SD42" · SD42W: "SD42W" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "CNS(RC)" 時] 次要鋼筋等級 · SD24: "SD24" · SD28: "SD28" · SD30: "SD30" · SD35: "SD35" · SD42: "SD42" · SD42W: "SD42W" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "AS17(RC)" 時] 主筋等級 · D500L: "D500L" · D500N: "D500N" · D500E: "D500E" · D500LP: "D500LP" · D600N: "D600N" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "AS17(RC)" 時] 次要鋼筋等級 · D500L: "D500L" · D500N: "D500N" · D500E: "D500E" · D500LP: "D500LP" · D600N: "D600N" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "TMH7(RC)" 時] 主筋等級 · Type A: "Type A" · Type B: "Type B" · Type C: "Type C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "TMH7(RC)" 時] 次要鋼筋等級 · Type A: "Type A" · Type B: "Type B" · Type C: "Type C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "SP63.2018(RC)" 時] 主筋等級 · A240: "A240" · A240_sw: "A240_sw" · A400: "A400" · A400_sw: "A400_sw" · A500: "A500" · A500_sw: "A500_sw" · A600: "A600" · A800: "A800" · A1000: "A1000" · B500: "B500" · B500_sw: "B500_sw" · BP500: "BP500" · BP1200: "BP1200" · BP1300: "BP1300" · BP1400: "BP1400" · BP1500: "BP1500" · BP1600: "BP1600" · K1400: "K1400" · K1450: "K1450" · K1500: "K1500" · K1550: "K1550" · K1650: "K1650" · K1750: "K1750" · K1850: "K1850" · K1900: "K1900" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "SP63.2018(RC)" 時] 次要鋼筋等級 · A240: "A240" · A240_sw: "A240_sw" · A400: "A400" · A400_sw: "A400_sw" · A500: "A500" · A500_sw: "A500_sw" · A600: "A600" · A800: "A800" · A1000: "A1000" · B500: "B500" · B500_sw: "B500_sw" · BP500: "BP500" · BP1200: "BP1200" · BP1300: "BP1300" · BP1400: "BP1400" · BP1500: "BP1500" · BP1600: "BP1600" · K1400: "K1400" · K1450: "K1450" · K1500: "K1500" · K1550: "K1550" · K1650: "K1650" · K1750: "K1750" · K1850: "K1850" · K1900: "K1900" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "TS(RC)" 時] 主筋等級 · B420C: "B420C" · B520C: "B520C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "TS(RC)" 時] 次要鋼筋等級 · B420C: "B420C" · B520C: "B520C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "NBR 6118(RC)" 時] 主筋等級 · CA25: "CA25" · CA50: "CA50" · CA60: "CA60" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "NBR 6118(RC)" 時] 次要鋼筋等級 · CA25: "CA25" · CA50: "CA50" · CA60: "CA60" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "TCVN2018(RC)" 時] 主筋等級 · CB300-V: "CB300-V" · CB400-V: "CB400-V" · CB500-V: "CB500-V" · CB600-V: "CB600-V" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "TCVN2018(RC)" 時] 次要鋼筋等級 · CB300-V: "CB300-V" · CB400-V: "CB400-V" · CB500-V: "CB500-V" · CB600-V: "CB600-V" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [當 CODE = "CSA-S6-25(RC)" 時] 主筋等級 · 400W: "400W" · 500W: "500W" · 600W: "600W" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [當 CODE = "CSA-S6-25(RC)" 時] 次要鋼筋等級 · 400W: "400W" · 500W: "500W" · 600W: "600W" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.4 | └ [當 CODE = "None" 時] 主筋名稱 | `"NAME_MAIN_REBAR"` | string | - | **Required** |
| 5.5 | └ [當 CODE = "None" 時] 次要鋼筋名稱 | `"NAME_SUB_REBAR"` | string | - | **Required** |
| 5.6 | └ [當 CODE = "None" 時] Fy · 最小值: 0 | `"Fy"` | number | - | **Required** |
| 5.7 | └ [當 CODE = "None" 時] Fys · 最小值: 0 | `"Fys"` | number | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a concrete material ID (e.g., \"1\"). Only concrete (type C) materials are serviced.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "GIRDER_MATL_PROP",
            "GIRDER_REBAR_PROP"
          ],
          "additionalProperties": false,
          "properties": {
            "GIRDER_MATL_PROP": {
              "title": "Girder Material Type",
              "description": "Girder Material Type settings reused from design-input/modify-material-concrete.",
              "type": "object",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Concrete design code. If CODE is 'None', enter a custom material NAME instead of selecting GRADE.",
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
                    "TCVN2018(RC)",
                    "CSA-S6-25(RC)"
                  ]
                },
                "NAME": {
                  "type": "string",
                  "description": "User-defined concrete material name. Used only when CODE is 'None'.",
                  "minLength": 1
                },
                "GRADE": {
                  "type": "string",
                  "description": "Concrete material grade. Required when CODE is not 'None'."
                },
                "COMP_STRENGTH": {
                  "type": "number",
                  "description": "Specified Compressive Strength (f'c). When CODE is 'None', user input is required. When CODE is a design code, this value can be auto-filled from the selected CODE and GRADE."
                },
                "LIGHT_WEIGHT_FACTOR": {
                  "type": "boolean",
                  "description": "Light Weight Concrete Factor option."
                },
                "FACTOR_VALUE": {
                  "type": "number",
                  "description": "Light Weight Factor value. Required when CODE is 'None' and LIGHT_WEIGHT_FACTOR is true.",
                  "minimum": 0.75,
                  "maximum": 1,
                  "visibleWhen": {
                    "LIGHT_WEIGHT_FACTOR": true
                  }
                }
              }
            },
            "GIRDER_REBAR_PROP": {
              "title": "Girder Rebar Selection",
              "description": "Girder Rebar Selection settings reused from design-input/modify-material-rebar.",
              "type": "object",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Rebar design code. If CODE is 'None', input custom rebar names, Fy and Fys directly instead of selecting GRADE_MAIN_REBAR and GRADE_SUB_REBAR.",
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
                    "TCVN2018(RC)",
                    "CSA-S6-25(RC)"
                  ]
                },
                "GRADE_MAIN_REBAR": {
                  "type": "string",
                  "description": "Grade of main rebar. Required when CODE is not 'None'."
                },
                "GRADE_SUB_REBAR": {
                  "type": "string",
                  "description": "Grade of sub-rebar. Required when CODE is not 'None'."
                },
                "NAME_MAIN_REBAR": {
                  "type": "string",
                  "description": "User-defined main rebar name. Required when CODE is 'None'.",
                  "minLength": 1
                },
                "NAME_SUB_REBAR": {
                  "type": "string",
                  "description": "User-defined sub-rebar name. Required when CODE is 'None'.",
                  "minLength": 1
                },
                "Fy": {
                  "type": "number",
                  "description": "Yield strength of main rebar. User input is available when CODE is 'None'.",
                  "minimum": 0
                },
                "Fys": {
                  "type": "number",
                  "description": "Yield strength of sub-rebar. User input is available when CODE is 'None'.",
                  "minimum": 0
                }
              }
            },
            "SLAB_PROP": {
              "type": "boolean",
              "description": "Whether to apply slab material and rebar properties. When true, SLAB_MATL_PROP and SLAB_REBAR_PROP are required. Applied only for PSC composite sections; ignored otherwise.",
              "default": false
            },
            "SLAB_MATL_PROP": {
              "title": "Slab Material Type",
              "description": "Slab Material Type settings reused from design-input/modify-material-concrete.",
              "type": "object",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Concrete design code. If CODE is 'None', enter a custom material NAME instead of selecting GRADE.",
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
                    "TCVN2018(RC)",
                    "CSA-S6-25(RC)"
                  ]
                },
                "NAME": {
                  "type": "string",
                  "description": "User-defined concrete material name. Used only when CODE is 'None'.",
                  "minLength": 1
                },
                "GRADE": {
                  "type": "string",
                  "description": "Concrete material grade. Required when CODE is not 'None'."
                },
                "COMP_STRENGTH": {
                  "type": "number",
                  "description": "Specified Compressive Strength (f'c). When CODE is 'None', user input is required. When CODE is a design code, this value can be auto-filled from the selected CODE and GRADE."
                },
                "LIGHT_WEIGHT_FACTOR": {
                  "type": "boolean",
                  "description": "Light Weight Concrete Factor option."
                },
                "FACTOR_VALUE": {
                  "type": "number",
                  "description": "Light Weight Factor value. Required when CODE is 'None' and LIGHT_WEIGHT_FACTOR is true.",
                  "minimum": 0.75,
                  "maximum": 1,
                  "visibleWhen": {
                    "LIGHT_WEIGHT_FACTOR": true
                  }
                }
              }
            },
            "SLAB_REBAR_PROP": {
              "title": "Slab Rebar Selection",
              "description": "Slab Rebar Selection settings reused from design-input/modify-material-rebar.",
              "type": "object",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "description": "Rebar design code. If CODE is 'None', input custom rebar names, Fy and Fys directly instead of selecting GRADE_MAIN_REBAR and GRADE_SUB_REBAR.",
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
                    "TCVN2018(RC)",
                    "CSA-S6-25(RC)"
                  ]
                },
                "GRADE_MAIN_REBAR": {
                  "type": "string",
                  "description": "Grade of main rebar. Required when CODE is not 'None'."
                },
                "GRADE_SUB_REBAR": {
                  "type": "string",
                  "description": "Grade of sub-rebar. Required when CODE is not 'None'."
                },
                "NAME_MAIN_REBAR": {
                  "type": "string",
                  "description": "User-defined main rebar name. Required when CODE is 'None'.",
                  "minLength": 1
                },
                "NAME_SUB_REBAR": {
                  "type": "string",
                  "description": "User-defined sub-rebar name. Required when CODE is 'None'.",
                  "minLength": 1
                },
                "Fy": {
                  "type": "number",
                  "description": "Yield strength of main rebar. User input is available when CODE is 'None'.",
                  "minimum": 0
                },
                "Fys": {
                  "type": "number",
                  "description": "Yield strength of sub-rebar. User input is available when CODE is 'None'.",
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

- `MATD_PSC_ITEM`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "GIRDER_MATL_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C6000",
        "LIGHT_WEIGHT_FACTOR": true,
        "FACTOR_VALUE": 0.85
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE_MAIN_REBAR": "Grade 60",
        "GRADE_SUB_REBAR": "Grade 60"
      },
      "SLAB_PROP": true,
      "SLAB_MATL_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C4000",
        "LIGHT_WEIGHT_FACTOR": false
      },
      "SLAB_REBAR_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE_MAIN_REBAR": "Grade 60",
        "GRADE_SUB_REBAR": "Grade 40"
      }
    },
    "2": {
      "GIRDER_MATL_PROP": {
        "CODE": "None",
        "NAME": "User-C4000",
        "COMP_STRENGTH": 27579038,
        "LIGHT_WEIGHT_FACTOR": false
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "None",
        "NAME_MAIN_REBAR": "User-Gr60",
        "NAME_SUB_REBAR": "User-Gr40",
        "Fy": 413685473,
        "Fys": 275790316
      },
      "SLAB_PROP": false
    }
  }
}
```

**回應**

```json
{
  "MATD_PSC_ITEM": {
    "1": {
      "GIRDER_MATL_PROP": {
        "CODE": "ASTM19(RC)",
        "LIGHT_WEIGHT_FACTOR": true,
        "GRADE": "Grade C6000",
        "FACTOR_VALUE": 0.85
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE_MAIN_REBAR": "Grade 60",
        "GRADE_SUB_REBAR": "Grade 60"
      },
      "SLAB_PROP": true,
      "SLAB_MATL_PROP": {
        "CODE": "ASTM19(RC)",
        "LIGHT_WEIGHT_FACTOR": false,
        "GRADE": "Grade C4000"
      },
      "SLAB_REBAR_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE_MAIN_REBAR": "Grade 60",
        "GRADE_SUB_REBAR": "Grade 40"
      }
    },
    "2": {
      "GIRDER_MATL_PROP": {
        "CODE": "None",
        "LIGHT_WEIGHT_FACTOR": false,
        "NAME": "User-C4000",
        "COMP_STRENGTH": 27579038.0
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "None",
        "NAME_MAIN_REBAR": "User-Gr60",
        "NAME_SUB_REBAR": "User-Gr40",
        "Fy": 413685473.0,
        "Fys": 275790316.0
      },
      "SLAB_PROP": false
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/MATD"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "GIRDER_MATL_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C6000",
        "LIGHT_WEIGHT_FACTOR": true,
        "FACTOR_VALUE": 0.85
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE_MAIN_REBAR": "Grade 60",
        "GRADE_SUB_REBAR": "Grade 60"
      },
      "SLAB_PROP": true,
      "SLAB_MATL_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE": "Grade C4000",
        "LIGHT_WEIGHT_FACTOR": false
      },
      "SLAB_REBAR_PROP": {
        "CODE": "ASTM19(RC)",
        "GRADE_MAIN_REBAR": "Grade 60",
        "GRADE_SUB_REBAR": "Grade 40"
      }
    },
    "2": {
      "GIRDER_MATL_PROP": {
        "CODE": "None",
        "NAME": "User-C4000",
        "COMP_STRENGTH": 27579038,
        "LIGHT_WEIGHT_FACTOR": false
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "None",
        "NAME_MAIN_REBAR": "User-Gr60",
        "NAME_SUB_REBAR": "User-Gr40",
        "Fy": 413685473,
        "Fys": 275790316
      },
      "SLAB_PROP": false
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 12. `DFRC` — Define Rating Case（定義評估工況）<a id="dfrc"></a>

> **功能** 定義評估工況。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/DFRC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58412610890137](https://support.midasuser.com/hc/en-us/articles/58412610890137)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是評估工況 ID（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 評估工況名稱 | `"NAME"` | string | - | **Required** |
| 2 | [General] 說明 | `"DESC"` | string |  | Optional |
| 3 | [一般] 極限狀態 · 正常使用極限狀態: 0 · 承載能力極限狀態: 1 | `"LIMIT_STATE"` | integer | 0 | **Required** |
| 4 | [一般] 主車輛 | `"PRIMARY_VEH"` | object | - | **Required** |
| 4.1 | └ [一般] 主車輛 | `"LOAD_CASE_NAME"` | string | - | **Required** |
| 4.2 | └ [一般] 主車輛係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 5 | [一般] 相鄰車輛 | `"ADJACENT_VEH"` | object | - | **Required** |
| 5.1 | └ [一般] 相鄰車輛 | `"LOAD_CASE_NAME"` | string | - | **Required** |
| 5.2 | └ [一般] 相鄰車輛係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 6 | [一般] 評估活載重模型 · 設計活載重: 0 · 法定載重: 1 · 許可載重: 2 | `"EVAL_TYPE"` | integer | 0 | Optional |
| 7 | [一般] 載重項 - 正常使用極限狀態 | `"LOAD_ITEMS_SER"` ¹⁾ | object | - | Optional |
| 8 | [一般] 載重項 - 承載能力極限狀態 | `"LOAD_ITEMS_STR"` ²⁾ | object | - | Optional |

**載重項 - 正常使用極限狀態 ¹⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | DC | `"DC"` | object | - | Optional |
| 1.1 | └ 係數 | `"FACTOR"` | object | - | Optional |
| 1.1.1 | 　　└ max · 最小值: 0 | `"MAX"` | number | 1 | Optional |
| 1.1.2 | 　　└ min · 最小值: 0 | `"MIN"` | number | 1 | Optional |
| 1.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 2 | DW | `"DW"` | object | - | Optional |
| 2.1 | └ 係數 | `"FACTOR"` | object | - | Optional |
| 2.1.1 | 　　└ max · 最小值: 0 | `"MAX"` | number | 1 | Optional |
| 2.1.2 | 　　└ min · 最小值: 0 | `"MIN"` | number | 1 | Optional |
| 2.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 3 | 溫度 | `"TEMP"` | object | - | Optional |
| 3.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 3.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 4 | 溫度梯度 (T. Gradient) | `"TGRADIENT"` | object | - | Optional |
| 4.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 4.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 5 | 次內力 (Secondary) | `"SECONDARY"` | object | - | Optional |
| 5.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 5.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 6 | 永久載重 (Permanent) | `"PERMANENT"` | object | - | Optional |
| 6.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 6.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 7 | 使用者自訂 | `"USER_DEFINED"` | object | - | Optional |
| 7.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 7.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |

**載重項 - 承載能力極限狀態 ²⁾**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | DC | `"DC"` | object | - | Optional |
| 1.1 | └ 係數 | `"FACTOR"` | object | - | Optional |
| 1.1.1 | 　　└ max · 最小值: 0 | `"MAX"` | number | 1.25 | Optional |
| 1.1.2 | 　　└ min · 最小值: 0 | `"MIN"` | number | 0.9 | Optional |
| 1.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 2 | DW | `"DW"` | object | - | Optional |
| 2.1 | └ 係數 | `"FACTOR"` | object | - | Optional |
| 2.1.1 | 　　└ max · 最小值: 0 | `"MAX"` | number | 1.5 | Optional |
| 2.1.2 | 　　└ min · 最小值: 0 | `"MIN"` | number | 0.9 | Optional |
| 2.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 3 | 溫度 | `"TEMP"` | object | - | Optional |
| 3.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 3.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 4 | 溫度梯度 (T. Gradient) | `"TGRADIENT"` | object | - | Optional |
| 4.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 4.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 5 | 次內力 (Secondary) | `"SECONDARY"` | object | - | Optional |
| 5.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1 | Optional |
| 5.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 6 | 永久載重 (Permanent) | `"PERMANENT"` | object | - | Optional |
| 6.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1.25 | Optional |
| 6.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |
| 7 | 使用者自訂 | `"USER_DEFINED"` | object | - | Optional |
| 7.1 | └ 係數 · 最小值: 0 | `"FACTOR"` | number | 1.25 | Optional |
| 7.2 | └ 載重狀況 | `"LOAD_CASES"` | array | - | Optional |

### JSON Schema

```json
{
  "type": "object",
  "description": "Define PSC rating case (DFRC) data. Supported methods: POST, GET, PUT, DELETE.",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Keyed object (dictionary). Each property name is a rating case ID (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "DFRC",
          "type": "object",
          "description": "PSC rating case definition mapped to the DFRC body. LOAD_ITEMS is split into Service and Strength variants according to LIMIT_STATE.",
          "required": [
            "NAME",
            "LIMIT_STATE",
            "PRIMARY_VEH",
            "ADJACENT_VEH"
          ],
          "additionalProperties": false,
          "properties": {
            "NAME": {
              "type": "string",
              "description": "Rating case name.",
              "minLength": 1
            },
            "DESC": {
              "type": "string",
              "description": "Description.",
              "default": ""
            },
            "LIMIT_STATE": {
              "type": "integer",
              "description": "Rating limit state.",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "PRIMARY_VEH": {
              "type": "object",
              "description": "Primary vehicle live load case and rating factor.",
              "required": [
                "LOAD_CASE_NAME"
              ],
              "additionalProperties": false,
              "properties": {
                "LOAD_CASE_NAME": {
                  "type": "string",
                  "description": "Primary vehicle moving load case name, including suffix such as (MV).",
                  "minLength": 1
                },
                "FACTOR": {
                  "type": "number",
                  "description": "Primary vehicle factor.",
                  "default": 1,
                  "minimum": 0
                }
              }
            },
            "ADJACENT_VEH": {
              "type": "object",
              "description": "Adjacent vehicle live load case and rating factor.",
              "required": [
                "LOAD_CASE_NAME"
              ],
              "additionalProperties": false,
              "properties": {
                "LOAD_CASE_NAME": {
                  "type": "string",
                  "description": "Adjacent vehicle moving load case name, including suffix such as (MV).",
                  "minLength": 1
                },
                "FACTOR": {
                  "type": "number",
                  "description": "Adjacent vehicle factor.",
                  "default": 1,
                  "minimum": 0
                }
              }
            },
            "EVAL_TYPE": {
              "type": "integer",
              "description": "Evaluation live load model. Permit Load is used by LRFR19 rating code.",
              "enum": [
                0,
                1,
                2
              ],
              "default": 0
            },
            "LOAD_ITEMS_SER": {
              "type": "object",
              "description": "Service limit state rating load items. Use only when LIMIT_STATE is 0 (LOAD_ITEMS_STR is ignored). Defaults (all 1.00) apply when a rating case is created or its LIMIT_STATE is changed; otherwise omitted items keep their stored values.",
              "additionalProperties": false,
              "properties": {
                "DC": {
                  "type": "object",
                  "description": "Dead load component rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "object",
                      "description": "DC max/min rating factors.",
                      "additionalProperties": false,
                      "properties": {
                        "MAX": {
                          "type": "number",
                          "description": "Maximum DC rating factor.",
                          "default": 1,
                          "minimum": 0
                        },
                        "MIN": {
                          "type": "number",
                          "description": "Minimum DC rating factor.",
                          "default": 1,
                          "minimum": 0
                        }
                      }
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "DW": {
                  "type": "object",
                  "description": "Wearing surface and utility load component rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "object",
                      "description": "DW max/min rating factors.",
                      "additionalProperties": false,
                      "properties": {
                        "MAX": {
                          "type": "number",
                          "description": "Maximum DW rating factor.",
                          "default": 1,
                          "minimum": 0
                        },
                        "MIN": {
                          "type": "number",
                          "description": "Minimum DW rating factor.",
                          "default": 1,
                          "minimum": 0
                        }
                      }
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "TEMP": {
                  "type": "object",
                  "description": "Temperature rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "Temperature rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "TGRADIENT": {
                  "type": "object",
                  "description": "Temperature gradient rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "T. Gradient rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "SECONDARY": {
                  "type": "object",
                  "description": "Secondary load rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "Secondary rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "PERMANENT": {
                  "type": "object",
                  "description": "Permanent load rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "Permanent rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "USER_DEFINED": {
                  "type": "object",
                  "description": "User defined load rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "User Defined rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                }
              }
            },
            "LOAD_ITEMS_STR": {
              "type": "object",
              "description": "Strength limit state rating load items. Use only when LIMIT_STATE is 1 (LOAD_ITEMS_SER is ignored). Defaults (LRFR strength factors) apply when a rating case is created or its LIMIT_STATE is changed; otherwise omitted items keep their stored values.",
              "additionalProperties": false,
              "properties": {
                "DC": {
                  "type": "object",
                  "description": "Dead load component rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "object",
                      "description": "DC max/min rating factors.",
                      "additionalProperties": false,
                      "properties": {
                        "MAX": {
                          "type": "number",
                          "description": "Maximum DC rating factor.",
                          "default": 1.25,
                          "minimum": 0
                        },
                        "MIN": {
                          "type": "number",
                          "description": "Minimum DC rating factor.",
                          "default": 0.9,
                          "minimum": 0
                        }
                      }
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "DW": {
                  "type": "object",
                  "description": "Wearing surface and utility load component rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "object",
                      "description": "DW max/min rating factors.",
                      "additionalProperties": false,
                      "properties": {
                        "MAX": {
                          "type": "number",
                          "description": "Maximum DW rating factor.",
                          "default": 1.5,
                          "minimum": 0
                        },
                        "MIN": {
                          "type": "number",
                          "description": "Minimum DW rating factor.",
                          "default": 0.9,
                          "minimum": 0
                        }
                      }
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "TEMP": {
                  "type": "object",
                  "description": "Temperature rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "Temperature rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "TGRADIENT": {
                  "type": "object",
                  "description": "Temperature gradient rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "T. Gradient rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "SECONDARY": {
                  "type": "object",
                  "description": "Secondary load rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "Secondary rating factor.",
                      "default": 1,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "PERMANENT": {
                  "type": "object",
                  "description": "Permanent load rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "Permanent rating factor.",
                      "default": 1.25,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
                      }
                    }
                  }
                },
                "USER_DEFINED": {
                  "type": "object",
                  "description": "User defined load rating item.",
                  "additionalProperties": false,
                  "properties": {
                    "FACTOR": {
                      "type": "number",
                      "description": "User Defined rating factor.",
                      "default": 1.25,
                      "minimum": 0
                    },
                    "LOAD_CASES": {
                      "type": "array",
                      "description": "Load case names assigned to this rating load item, each written as name(TYPE), e.g. \"SW(ST)\". TYPE: ST, CS, RS, TH, MV, SM, CB. The load case must exist in the model.",
                      "items": {
                        "type": "string",
                        "minLength": 1,
                        "pattern": "^.+\\((ST|CS|RS|TH|MV|SM|CB)\\)$"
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
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `DFRC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "7": {
      "NAME": "Rating case",
      "DESC": "",
      "LIMIT_STATE": 1,
      "PRIMARY_VEH": {
        "LOAD_CASE_NAME": "MV(MV)",
        "FACTOR": 1.0
      },
      "ADJACENT_VEH": {
        "LOAD_CASE_NAME": "MV(MV)",
        "FACTOR": 1.0
      },
      "EVAL_TYPE": 2,
      "LOAD_ITEMS_STR": {
        "DC": {
          "FACTOR": {
            "MAX": 1.25,
            "MIN": 0.9
          },
          "LOAD_CASES": [
            "Dead Load(CS)"
          ]
        },
        "DW": {
          "FACTOR": {
            "MAX": 1.5,
            "MIN": 0.9
          },
          "LOAD_CASES": []
        },
        "TEMP": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "TGRADIENT": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "SECONDARY": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "PERMANENT": {
          "FACTOR": 1.25,
          "LOAD_CASES": []
        },
        "USER_DEFINED": {
          "FACTOR": 1.25,
          "LOAD_CASES": []
        }
      }
    }
  }
}
```

**回應**

```json
{
  "DFRC": {
    "7": {
      "NAME": "Rating case",
      "DESC": "",
      "LIMIT_STATE": 1,
      "PRIMARY_VEH": {
        "LOAD_CASE_NAME": "MV(MV)",
        "FACTOR": 1.0
      },
      "ADJACENT_VEH": {
        "LOAD_CASE_NAME": "MV(MV)",
        "FACTOR": 1.0
      },
      "EVAL_TYPE": 2,
      "LOAD_ITEMS_STR": {
        "DC": {
          "FACTOR": {
            "MAX": 1.25,
            "MIN": 0.9
          },
          "LOAD_CASES": [
            "Dead Load(CS)"
          ]
        },
        "DW": {
          "FACTOR": {
            "MAX": 1.5,
            "MIN": 0.9
          },
          "LOAD_CASES": []
        },
        "TEMP": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "TGRADIENT": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "SECONDARY": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "PERMANENT": {
          "FACTOR": 1.25,
          "LOAD_CASES": []
        },
        "USER_DEFINED": {
          "FACTOR": 1.25,
          "LOAD_CASES": []
        }
      }
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/DFRC"

payload = json.loads(r'''
{
  "Assign": {
    "7": {
      "NAME": "Rating case",
      "DESC": "",
      "LIMIT_STATE": 1,
      "PRIMARY_VEH": {
        "LOAD_CASE_NAME": "MV(MV)",
        "FACTOR": 1.0
      },
      "ADJACENT_VEH": {
        "LOAD_CASE_NAME": "MV(MV)",
        "FACTOR": 1.0
      },
      "EVAL_TYPE": 2,
      "LOAD_ITEMS_STR": {
        "DC": {
          "FACTOR": {
            "MAX": 1.25,
            "MIN": 0.9
          },
          "LOAD_CASES": [
            "Dead Load(CS)"
          ]
        },
        "DW": {
          "FACTOR": {
            "MAX": 1.5,
            "MIN": 0.9
          },
          "LOAD_CASES": []
        },
        "TEMP": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "TGRADIENT": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "SECONDARY": {
          "FACTOR": 1.0,
          "LOAD_CASES": []
        },
        "PERMANENT": {
          "FACTOR": 1.25,
          "LOAD_CASES": []
        },
        "USER_DEFINED": {
          "FACTOR": 1.25,
          "LOAD_CASES": []
        }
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

## 13. `RTGS` — Rating Group Setting（評估組設置）<a id="rtgs"></a>

> **功能** 設置評估組。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/RTGS
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738356812057](https://support.midasuser.com/hc/en-us/articles/64738356812057)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是結構群組 ID。必須是 GROUP 中所指定組的 ID（例：ID 為 1 的組對應 "1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 所選評估組 | `"GROUP"` | string | - | **Required** |
| 2 | [一般] 檢核位置 · I 端: 0 · J 端: 1 · 全部: 2 | `"POSITION"` | integer | - | **Required** |
| 3 | [一般] 狀態係數 · 範圍: 0~1 | `"FACTOR"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a structure group ID. It must be the ID of the group named in GROUP (e.g., \"1\" for the group whose ID is 1).",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Rating Group Setting",
          "type": "object",
          "required": [
            "GROUP",
            "POSITION"
          ],
          "additionalProperties": false,
          "properties": {
            "GROUP": {
              "type": "string",
              "description": "Selected Rating Group. Name of a structure group that exists in the model; its group ID must equal the key.",
              "minLength": 1
            },
            "POSITION": {
              "type": "integer",
              "description": "Check Position",
              "enum": [
                0,
                1,
                2
              ]
            },
            "FACTOR": {
              "type": "number",
              "description": "Condition Factor",
              "default": 1,
              "exclusiveMinimum": 0,
              "maximum": 1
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

- `RTGS`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "5": {
      "GROUP": "Girder",
      "POSITION": 2,
      "FACTOR": 1.0
    },
    "12": {
      "GROUP": "10th Point Girder-1-i",
      "POSITION": 0,
      "FACTOR": 0.95
    },
    "13": {
      "GROUP": "10th Point Girder-1-j",
      "POSITION": 1,
      "FACTOR": 0.95
    }
  }
}
```

**回應**

```json
{
  "RTGS": {
    "5": {
      "GROUP": "Girder",
      "POSITION": 2,
      "FACTOR": 1.0
    },
    "12": {
      "GROUP": "10th Point Girder-1-i",
      "POSITION": 0,
      "FACTOR": 0.95
    },
    "13": {
      "GROUP": "10th Point Girder-1-j",
      "POSITION": 1,
      "FACTOR": 0.95
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/RTGS"

payload = json.loads(r'''
{
  "Assign": {
    "5": {
      "GROUP": "Girder",
      "POSITION": 2,
      "FACTOR": 1.0
    },
    "12": {
      "GROUP": "10th Point Girder-1-i",
      "POSITION": 0,
      "FACTOR": 0.95
    },
    "13": {
      "GROUP": "10th Point Girder-1-j",
      "POSITION": 1,
      "FACTOR": 0.95
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 14. `PFRO` — Position for Rating Output（評估結果輸出位置）<a id="pfro"></a>

> **功能** 指定輸出評估結果的位置。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/PFRO
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58381791502873](https://support.midasuser.com/hc/en-us/articles/58381791502873)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是單元編號（例如 "1"）。該單元必須存在于模型中。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 位置類型 · I: 0 · J: 1 · I & J: 2 | `"PART"` | integer | 0 | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is an element number (e.g., \"1\"). The element must exist in the model.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "PART"
          ],
          "additionalProperties": false,
          "properties": {
            "PART": {
              "type": "integer",
              "description": "Part Type",
              "default": 0,
              "enum": [
                0,
                1,
                2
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

- `PFRO`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "166": {
      "PART": 0
    },
    "167": {
      "PART": 1
    },
    "168": {
      "PART": 2
    },
    "169": {
      "PART": 0
    }
  }
}
```

**回應**

```json
{
  "PFRO": {
    "166": {
      "PART": 0
    },
    "167": {
      "PART": 1
    },
    "168": {
      "PART": 2
    },
    "169": {
      "PART": 0
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/PFRO"

payload = json.loads(r'''
{
  "Assign": {
    "166": {
      "PART": 0
    },
    "167": {
      "PART": 1
    },
    "168": {
      "PART": 2
    },
    "169": {
      "PART": 0
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 15. `RPSC-ANAL` — Perform Rating（執行評估）<a id="rpsc-anal"></a>

> **功能** 執行 PSC 承載力評估。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/RPSC-ANAL
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58381619465241](https://support.midasuser.com/hc/en-us/articles/58381619465241)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 執行評估 | `"TYPE"` | string | PERFORM_RATING | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Perform Rating",
          "type": "object",
          "required": [
            "TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "TYPE": {
              "type": "string",
              "description": "Perform Rating",
              "default": "PERFORM_RATING"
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

- `message`

### Request / Response JSON

**請求**

```json
{
  "Argument": {
    "1": {
      "TYPE": "PERFORM_RATING"
    }
  }
}
```

**回應**

```json
{
  "message": "success"
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/RPSC-ANAL"

payload = json.loads(r'''
{
  "Argument": {
    "1": {
      "TYPE": "PERFORM_RATING"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 16. `TABLE` · `PSC_RATING_SVC_SUM_DGN` — Service Limit State Summary (Design Live, Legal)（正常使用極限狀態彙總（設計活載重、法定載重））<a id="table-psc_rating_svc_sum_dgn"></a>

> **功能** 查詢設計活載重及法定載重的正常使用極限狀態評估彙總。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738379883033](https://support.midasuser.com/hc/en-us/articles/64738379883033)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 正常使用極限狀態彙總（設計活載重）: "PSC_RATING_SVC_SUM_DGN" · 正常使用極限狀態彙總（法定載重）: "PSC_RATING_SVC_SUM_LEG" · 正常使用極限狀態彙總（設計活載重） - 虛擬梁: "PSC_RATING_SVC_SUM_DGN_VBEAM" · 正常使用極限狀態彙總（法定載重） - 虛擬梁: "PSC_RATING_SVC_SUM_LEG_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 5 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 5.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 5.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 5.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 5.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 6 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 6.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 6.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 7 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_SVC_SUM_DGN",
            "PSC_RATING_SVC_SUM_LEG",
            "PSC_RATING_SVC_SUM_DGN_VBEAM",
            "PSC_RATING_SVC_SUM_LEG_VBEAM"
          ]
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Design Live tables list Service limit state cases with Design Live Load; Legal tables list Service limit state cases with Legal Load. If no listed case applies, the result is empty. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Factor/Stress pairs are selected together (e.g. \"DC/Factor\" also returns \"DC/Stress\"). Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "RatingCase",
              "Component",
              "MinimumRatingFactor",
              "Location",
              "RelativeLocation",
              "Capacity",
              "Demand",
              "Point",
              "DC/Factor",
              "DC/Stress",
              "DW/Factor",
              "DW/Stress",
              "Temperature/Factor",
              "Temperature/Stress",
              "T.Gradient/Factor",
              "T.Gradient/Stress",
              "Permanent/Factor",
              "Permanent/Stress",
              "Secondary/Factor",
              "Secondary/Stress",
              "UserDefined/Factor",
              "UserDefined/Stress",
              "Pri.LL/Factor",
              "Pri.LL/Stress",
              "AdjLL/Factor",
              "AdjLL/Stress"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Service Limit State Summary (Design Live, Legal)` — `Index`, `RatingCase`, `Component`, `MinimumRatingFactor`, `Location`, `RelativeLocation`, `Capacity`, `Demand`, `Point`, `DC/Factor`, `DC/Stress`, `DW/Factor`, `DW/Stress`, `Temperature/Factor`, `Temperature/Stress`, `T.Gradient/Factor`, `T.Gradient/Stress`, `Permanent/Factor`, `Permanent/Stress`, `Secondary/Factor`, `Secondary/Stress`, `UserDefined/Factor`, `UserDefined/Stress`, `Pri.LL/Factor`, `Pri.LL/Stress`, `AdjLL/Factor`, `AdjLL/Stress`

### Request / Response JSON

**請求 — PSC_RATING_SVC_SUM_DGN**

```json
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_DGN",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ]
  }
}
```

**請求 — PSC_RATING_SVC_SUM_LEG**

```json
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_LEG",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ]
  }
}
```

**請求 — PSC_RATING_SVC_SUM_DGN_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_DGN_VBEAM",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ]
  }
}
```

**請求 — PSC_RATING_SVC_SUM_LEG_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_LEG_VBEAM",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ]
  }
}
```

**回應 — PSC_RATING_SVC_SUM_DGN**

```json
{
  "Service Limit State Summary (Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ],
    "DATA": [
      [
        "1",
        "ser_DC(MAX)_A.V(Fz-Min)",
        "Slab Tens.",
        "-0.845",
        "3 - J",
        "-",
        "0.327",
        "3604.114",
        "Left Bottom",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "3604.114",
        "1.000",
        "3604.114"
      ],
      [
        "2",
        "ser_DC(MAX)_A.V(My-Max)",
        "Girder Comp.",
        "0.776",
        "5 - I",
        "-",
        "-1.135",
        "-4404.656",
        "Right Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-4404.656",
        "1.000",
        "-4404.656"
      ],
      [
        "3",
        "ser_DC(MAX)_A.V(My-Max)",
        "Girder Tens.",
        "-12.268",
        "2 - I",
        "-",
        "0.130",
        "2425.130",
        "Left Bottom",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "2425.130",
        "1.000",
        "2425.130"
      ],
      [
        "4",
        "ser_DC(MAX)_A.V(My-Min)",
        "Slab Comp.",
        "33.448",
        "2 - J",
        "-",
        "-1.560",
        "-87.973",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-87.973",
        "1.000",
        "-87.973"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_SVC_SUM_LEG**

```json
{
  "Service Limit State Summary (Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ],
    "DATA": [
      [
        "1",
        "SER_L_DC(MAX)_A.V(Fx-Max)",
        "Slab Tens.",
        "-1.000",
        "5 - J",
        "-",
        "0.000",
        "26.391",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "26.391",
        "1.000",
        "26.391"
      ],
      [
        "2",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "Girder Comp.",
        "9.426",
        "6 - J",
        "-",
        "-1.906",
        "-1260.431",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-1260.431",
        "1.000",
        "-1260.431"
      ],
      [
        "3",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "Girder Tens.",
        "4.691",
        "4 - I",
        "-",
        "2.580",
        "3125.933",
        "Left Bottom",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "3125.933",
        "1.000",
        "3125.933"
      ],
      [
        "4",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "Slab Comp.",
        "-25.341",
        "2 - J",
        "-",
        "0.021",
        "-3380.221",
        "Right Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-3380.221",
        "1.000",
        "-3380.221"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_SVC_SUM_DGN_VBEAM**

```json
{
  "Service Limit State Summary (Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ],
    "DATA": [
      [
        "1",
        "ser_DC(MAX)_A.V(Fx-Max)",
        "Slab Tens.",
        "-1.000",
        "5 - J",
        "-",
        "0.000",
        "26.391",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "26.391",
        "1.000",
        "26.391"
      ],
      [
        "2",
        "ser_DC(MAX)_A.V(My-Max)",
        "Girder Comp.",
        "17.360",
        "6 - J",
        "-",
        "-3.356",
        "-1260.431",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-1260.431",
        "1.000",
        "-1260.431"
      ],
      [
        "3",
        "ser_DC(MAX)_A.V(My-Max)",
        "Girder Tens.",
        "7.890",
        "4 - I",
        "-",
        "4.031",
        "3125.933",
        "Left Bottom",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "3125.933",
        "1.000",
        "3125.933"
      ],
      [
        "4",
        "ser_DC(MAX)_A.V(My-Max)",
        "Slab Comp.",
        "-25.341",
        "2 - J",
        "-",
        "0.021",
        "-3380.221",
        "Right Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-3380.221",
        "1.000",
        "-3380.221"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_SVC_SUM_LEG_VBEAM**

```json
{
  "Service Limit State Summary (Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ],
    "DATA": [
      [
        "1",
        "SER_L_DC(MAX)_A.V(Fx-Max)",
        "Slab Tens.",
        "-1.000",
        "5 - J",
        "-",
        "0.000",
        "26.391",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "26.391",
        "1.000",
        "26.391"
      ],
      [
        "2",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "Girder Comp.",
        "9.426",
        "6 - J",
        "-",
        "-1.906",
        "-1260.431",
        "Left Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-1260.431",
        "1.000",
        "-1260.431"
      ],
      [
        "3",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "Girder Tens.",
        "4.691",
        "4 - I",
        "-",
        "2.580",
        "3125.933",
        "Left Bottom",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "3125.933",
        "1.000",
        "3125.933"
      ],
      [
        "4",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "Slab Comp.",
        "-25.341",
        "2 - J",
        "-",
        "0.021",
        "-3380.221",
        "Right Top",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "-3380.221",
        "1.000",
        "-3380.221"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_DGN",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Component",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "Capacity",
      "Demand",
      "Point",
      "DC/Factor",
      "DC/Stress",
      "DW/Factor",
      "DW/Stress",
      "Temperature/Factor",
      "Temperature/Stress",
      "T.Gradient/Factor",
      "T.Gradient/Stress",
      "Permanent/Factor",
      "Permanent/Stress",
      "Secondary/Factor",
      "Secondary/Stress",
      "UserDefined/Factor",
      "UserDefined/Stress",
      "Pri.LL/Factor",
      "Pri.LL/Stress",
      "AdjLL/Factor",
      "AdjLL/Stress"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 17. `TABLE` · `PSC_RATING_SVC_SUM_PER` — Service Limit State Summary (Permit)（正常使用極限狀態彙總（許可載重））<a id="table-psc_rating_svc_sum_per"></a>

> **功能** 查詢許可載重的正常使用極限狀態評估彙總。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738357949721](https://support.midasuser.com/hc/en-us/articles/64738357949721)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 正常使用極限狀態彙總（許可載重）: "PSC_RATING_SVC_SUM_PER" · 正常使用極限狀態彙總（許可載重） - 虛擬梁: "PSC_RATING_SVC_SUM_PER_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 5 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 5.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 5.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 5.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 5.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 6 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 6.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 6.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 7 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_SVC_SUM_PER",
            "PSC_RATING_SVC_SUM_PER_VBEAM"
          ]
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Service limit state cases with Permit Load apply. If no listed case applies, the result is empty. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "RatingCase",
              "Tendon/Rebar",
              "MinimumStressRatio",
              "Location",
              "RelativeLocation",
              "AllowableStress",
              "AppliedStress",
              "Cracked/Uncracked",
              "M_Demand",
              "Mcr",
              "Effectivestress",
              "DeadLoadstress",
              "LiveLoadstress"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Service Limit State Summary (Permit)` — `Index`, `RatingCase`, `Tendon/Rebar`, `MinimumStressRatio`, `Location`, `RelativeLocation`, `AllowableStress`, `AppliedStress`, `Cracked/Uncracked`, `M_Demand`, `Mcr`, `Effectivestress`, `DeadLoadstress`, `LiveLoadstress`

### Request / Response JSON

**請求 — PSC_RATING_SVC_SUM_PER**

```json
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Permit)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_PER",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Tendon/Rebar",
      "MinimumStressRatio",
      "Location",
      "RelativeLocation",
      "AllowableStress",
      "AppliedStress",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Effectivestress",
      "DeadLoadstress",
      "LiveLoadstress"
    ]
  }
}
```

**請求 — PSC_RATING_SVC_SUM_PER_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Permit)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_PER_VBEAM",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Tendon/Rebar",
      "MinimumStressRatio",
      "Location",
      "RelativeLocation",
      "AllowableStress",
      "AppliedStress",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Effectivestress",
      "DeadLoadstress",
      "LiveLoadstress"
    ]
  }
}
```

**回應 — PSC_RATING_SVC_SUM_PER**

```json
{
  "Service Limit State Summary (Permit)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "Tendon/Rebar",
      "MinimumStressRatio",
      "Location",
      "RelativeLocation",
      "AllowableStress",
      "AppliedStress",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Effectivestress",
      "DeadLoadstress",
      "LiveLoadstress"
    ],
    "DATA": [
      [
        "1",
        "SER_P_DC(MAX)_A.V(Fx-Min)",
        "Tendon",
        "67.199",
        "13 - J",
        "-",
        "1675000.000",
        "24925.845",
        "Uncracked",
        "-11.656",
        "3591.140",
        "504574.606",
        "0.000",
        "1561.858"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_SVC_SUM_PER_VBEAM**

```json
{
  "Service Limit State Summary (Permit)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "Tendon/Rebar",
      "MinimumStressRatio",
      "Location",
      "RelativeLocation",
      "AllowableStress",
      "AppliedStress",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Effectivestress",
      "DeadLoadstress",
      "LiveLoadstress"
    ],
    "DATA": [
      [
        "1",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "Rebar",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "1 - I",
        "-",
        "30000.000",
        "0.000",
        "Uncracked",
        "0.000",
        "1981.168",
        "506670.503",
        "0.000",
        "0.000"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Service Limit State Summary (Permit)",
    "TABLE_TYPE": "PSC_RATING_SVC_SUM_PER",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "Tendon/Rebar",
      "MinimumStressRatio",
      "Location",
      "RelativeLocation",
      "AllowableStress",
      "AppliedStress",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Effectivestress",
      "DeadLoadstress",
      "LiveLoadstress"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 18. `TABLE` · `PSC_RATING_STR_SUM_FLEX` — Strength Limit State Summary (Flexural)（承載能力極限狀態彙總（抗彎））<a id="table-psc_rating_str_sum_flex"></a>

> **功能** 查詢抗彎承載能力極限狀態評估彙總。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738380475929](https://support.midasuser.com/hc/en-us/articles/64738380475929)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 承載能力極限狀態彙總（抗彎）: "PSC_RATING_STR_SUM_FLEX" · 承載能力極限狀態彙總（抗彎） - 虛擬梁: "PSC_RATING_STR_SUM_FLEX_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 5 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 5.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 5.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 5.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 5.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 6 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 6.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 6.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 7 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_STR_SUM_FLEX",
            "PSC_RATING_STR_SUM_FLEX_VBEAM"
          ]
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Strength limit state cases apply (Design Live, Legal and Permit). If no listed case applies, the result is empty. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Factor/Force pairs are selected together (e.g. \"DC/Factor\" also returns \"DC/Force\"). Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "RatingCase",
              "RatingLevel",
              "Positive/Negative",
              "MinimumRatingFactor",
              "Location",
              "RelativeLocation",
              "LRFDResistanceFactor",
              "Capacity",
              "Demand",
              "DC/Factor",
              "DC/Force",
              "DW/Factor",
              "DW/Force",
              "Temperature/Factor",
              "Temperature/Force",
              "T.Gradient/Factor",
              "T.Gradient/Force",
              "Permanent/Factor",
              "Permanent/Force",
              "Secondary/Factor",
              "Secondary/Force",
              "UserDefined/Factor",
              "UserDefined/Force",
              "Pri.LL/Factor",
              "Pri.LL/Force",
              "AdjLL/Factor",
              "AdjLL/Force"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Strength Limit State Summary (Flexural)` — `Index`, `RatingCase`, `RatingLevel`, `Positive/Negative`, `MinimumRatingFactor`, `Location`, `RelativeLocation`, `LRFDResistanceFactor`, `Capacity`, `Demand`, `DC/Factor`, `DC/Force`, `DW/Factor`, `DW/Force`, `Temperature/Factor`, `Temperature/Force`, `T.Gradient/Factor`, `T.Gradient/Force`, `Permanent/Factor`, `Permanent/Force`, `Secondary/Factor`, `Secondary/Force`, `UserDefined/Factor`, `UserDefined/Force`, `Pri.LL/Factor`, `Pri.LL/Force`, `AdjLL/Factor`, `AdjLL/Force`

### Request / Response JSON

**請求 — PSC_RATING_STR_SUM_FLEX**

```json
{
  "Argument": {
    "TABLE_NAME": "Strength Limit State Summary (Flexural)",
    "TABLE_TYPE": "PSC_RATING_STR_SUM_FLEX",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "Positive/Negative",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**請求 — PSC_RATING_STR_SUM_FLEX_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Strength Limit State Summary (Flexural)",
    "TABLE_TYPE": "PSC_RATING_STR_SUM_FLEX_VBEAM",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "Positive/Negative",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**回應 — PSC_RATING_STR_SUM_FLEX**

```json
{
  "Strength Limit State Summary (Flexural)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "Positive/Negative",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "Positive",
        "-1.000",
        "18 - I",
        "-",
        "0.750",
        "0.000",
        "495.305",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "495.305",
        "1.000",
        "495.305"
      ],
      [
        "2",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "Positive",
        "-1.000",
        "18 - I",
        "-",
        "0.750",
        "0.000",
        "495.305",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "495.305",
        "1.000",
        "495.305"
      ],
      [
        "3",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "Positive",
        "-1.000",
        "18 - I",
        "-",
        "0.750",
        "0.000",
        "495.305",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "495.305",
        "1.000",
        "495.305"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STR_SUM_FLEX_VBEAM**

```json
{
  "Strength Limit State Summary (Flexural)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "Positive/Negative",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "Positive",
        "-1.000",
        "18 - I",
        "-",
        "0.750",
        "0.000",
        "495.305",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "495.305",
        "1.000",
        "495.305"
      ],
      [
        "2",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "Positive",
        "-1.000",
        "18 - I",
        "-",
        "0.750",
        "0.000",
        "495.305",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "495.305",
        "1.000",
        "495.305"
      ],
      [
        "3",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "Positive",
        "-1.000",
        "18 - I",
        "-",
        "0.750",
        "0.000",
        "495.305",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "495.305",
        "1.000",
        "495.305"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Strength Limit State Summary (Flexural)",
    "TABLE_TYPE": "PSC_RATING_STR_SUM_FLEX",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "Positive/Negative",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 19. `TABLE` · `PSC_RATING_STR_SUM_SHEAR` — Strength Limit State Summary (Shear)（承載能力極限狀態彙總（抗剪））<a id="table-psc_rating_str_sum_shear"></a>

> **功能** 查詢抗剪承載能力極限狀態評估彙總。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738351943449](https://support.midasuser.com/hc/en-us/articles/64738351943449)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 承載能力極限狀態彙總（抗剪）: "PSC_RATING_STR_SUM_SHEAR" · 承載能力極限狀態彙總（抗剪） - 虛擬梁: "PSC_RATING_STR_SUM_SHEAR_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 4 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 5 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 5.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 5.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 5.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 5.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 6 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 6.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 6.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 7 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_STR_SUM_SHEAR",
            "PSC_RATING_STR_SUM_SHEAR_VBEAM"
          ]
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Strength limit state cases apply (Design Live, Legal and Permit). If no listed case applies, the result is empty. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Factor/Force pairs are selected together (e.g. \"DC/Factor\" also returns \"DC/Force\"). Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "RatingCase",
              "RatingLevel",
              "MinimumRatingFactor",
              "Location",
              "RelativeLocation",
              "LRFDResistanceFactor",
              "Capacity",
              "Demand",
              "DC/Factor",
              "DC/Force",
              "DW/Factor",
              "DW/Force",
              "Temperature/Factor",
              "Temperature/Force",
              "T.Gradient/Factor",
              "T.Gradient/Force",
              "Permanent/Factor",
              "Permanent/Force",
              "Secondary/Factor",
              "Secondary/Force",
              "UserDefined/Factor",
              "UserDefined/Force",
              "Pri.LL/Factor",
              "Pri.LL/Force",
              "AdjLL/Factor",
              "AdjLL/Force"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Strength Limit State Summary (Shear)` — `Index`, `RatingCase`, `RatingLevel`, `MinimumRatingFactor`, `Location`, `RelativeLocation`, `LRFDResistanceFactor`, `Capacity`, `Demand`, `DC/Factor`, `DC/Force`, `DW/Factor`, `DW/Force`, `Temperature/Factor`, `Temperature/Force`, `T.Gradient/Factor`, `T.Gradient/Force`, `Permanent/Factor`, `Permanent/Force`, `Secondary/Factor`, `Secondary/Force`, `UserDefined/Factor`, `UserDefined/Force`, `Pri.LL/Factor`, `Pri.LL/Force`, `AdjLL/Factor`, `AdjLL/Force`

### Request / Response JSON

**請求 — PSC_RATING_STR_SUM_SHEAR**

```json
{
  "Argument": {
    "TABLE_NAME": "Strength Limit State Summary (Shear)",
    "TABLE_TYPE": "PSC_RATING_STR_SUM_SHEAR",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**請求 — PSC_RATING_STR_SUM_SHEAR_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Strength Limit State Summary (Shear)",
    "TABLE_TYPE": "PSC_RATING_STR_SUM_SHEAR_VBEAM",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**回應 — PSC_RATING_STR_SUM_SHEAR**

```json
{
  "Strength Limit State Summary (Shear)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "-1.443",
        "2 - I",
        "-",
        "0.900",
        "325.765",
        "-318.166",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "2",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "-1.443",
        "2 - I",
        "-",
        "0.900",
        "325.765",
        "-318.166",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "3",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "-1.443",
        "2 - I",
        "-",
        "0.900",
        "325.765",
        "-318.166",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STR_SUM_SHEAR_VBEAM**

```json
{
  "Strength Limit State Summary (Shear)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "-1.550",
        "2 - I",
        "-",
        "0.900",
        "325.765",
        "-318.166",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "2",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "-1.550",
        "2 - I",
        "-",
        "0.900",
        "325.765",
        "-318.166",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "3",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "-1.550",
        "2 - I",
        "-",
        "0.900",
        "325.765",
        "-318.166",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Strength Limit State Summary (Shear)",
    "TABLE_TYPE": "PSC_RATING_STR_SUM_SHEAR",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "RatingCase",
      "RatingLevel",
      "MinimumRatingFactor",
      "Location",
      "RelativeLocation",
      "LRFDResistanceFactor",
      "Capacity",
      "Demand",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 20. `TABLE` · `PSC_RATING_STRESS_DGN` — Stress Rating Factor(Design Live, Legal)（應力評估係數（設計活載重、法定載重））<a id="table-psc_rating_stress_dgn"></a>

> **功能** 查詢設計活載重及法定載重的應力評估係數。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738372749721](https://support.midasuser.com/hc/en-us/articles/64738372749721)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 應力評估係數（設計活載重）: "PSC_RATING_STRESS_DGN" · 應力評估係數（法定載重）: "PSC_RATING_STRESS_LEG" · 應力評估係數（設計活載重） - 虛擬梁: "PSC_RATING_STRESS_DGN_VBEAM" · 應力評估係數（法定載重） - 虛擬梁: "PSC_RATING_STRESS_LEG_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 3.1 | └ [一般] 逐個指定 ID。沒有應力評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 3.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 4 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 5 | [General] 受壓/受拉 | `"COMP_TENS"` | array | - | Optional |
| 6 | [一般] 主梁/樓板 · Girder · Slab | `"GIRDER_SLAB"` | string | - | Optional |
| 7 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_STRESS_DGN",
            "PSC_RATING_STRESS_LEG",
            "PSC_RATING_STRESS_DGN_VBEAM",
            "PSC_RATING_STRESS_LEG_VBEAM"
          ]
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without stress rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "COMP_TENS": {
          "type": "array",
          "description": "Compression or Tension Stress",
          "items": {
            "type": "string",
            "enum": [
              "Compression",
              "Tension"
            ]
          }
        },
        "GIRDER_SLAB": {
          "type": "string",
          "description": "Girder or Slab",
          "enum": [
            "Girder",
            "Slab"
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "Girder/Slab",
              "RelativeLocation",
              "Comp./Tens.",
              "RatingCase",
              "RatingFactor",
              "Check"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Stress Rating Factor(Design Live, Legal)` — `Index`, `Group`, `Elem.`, `Part`, `Girder/Slab`, `RelativeLocation`, `Comp./Tens.`, `RatingCase`, `RatingFactor`, `Check`

### Request / Response JSON

**請求 — PSC_RATING_STRESS_DGN**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DGN",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_LEG**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_LEG",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_DGN_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DGN_VBEAM",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_LEG_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_LEG_VBEAM",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DGN**

```json
{
  "Stress Rating Factor(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(Fx-Min)",
        "171.232",
        "OK"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(My-Min)",
        "17.693",
        "OK"
      ],
      [
        "3",
        "Girder",
        "2",
        "J[3]",
        "Girder(PSC)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(My-Max)",
        "8.593",
        "OK"
      ],
      [
        "4",
        "Girder",
        "2",
        "J[3]",
        "Girder(PSC)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(My-Max)",
        "0.623",
        "NG"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_LEG**

```json
{
  "Stress Rating Factor(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "97.257",
        "OK"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "49.444",
        "OK"
      ],
      [
        "3",
        "Girder",
        "2",
        "J[3]",
        "Girder(PSC)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "12.010",
        "OK"
      ],
      [
        "4",
        "Girder",
        "2",
        "J[3]",
        "Girder(PSC)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "12.936",
        "OK"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DGN_VBEAM**

```json
{
  "Stress Rating Factor(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "1",
        "J[2]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(My-Min)",
        "367.801",
        "OK"
      ],
      [
        "2",
        "Girder",
        "1",
        "J[2]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(My-Max)",
        "15.960",
        "OK"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(My-Min)",
        "367.794",
        "OK"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(My-Max)",
        "15.960",
        "OK"
      ],
      [
        "5",
        "Girder",
        "2",
        "J[3]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(My-Min)",
        "448.335",
        "OK"
      ],
      [
        "6",
        "Girder",
        "2",
        "J[3]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(Fx-Min)",
        "13.531",
        "OK"
      ],
      [
        "7",
        "Girder",
        "3",
        "I[3]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(My-Max)",
        "27.417",
        "OK"
      ],
      [
        "8",
        "Girder",
        "3",
        "I[3]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(My-Max)",
        "9.278",
        "OK"
      ],
      [
        "9",
        "Girder",
        "3",
        "J[4]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "ser_DC(MAX)_A.V(My-Max)",
        "23.580",
        "OK"
      ],
      [
        "10",
        "Girder",
        "3",
        "J[4]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "ser_DC(MAX)_A.V(My-Max)",
        "7.890",
        "OK"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_LEG_VBEAM**

```json
{
  "Stress Rating Factor(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "1",
        "J[2]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "233.475",
        "OK"
      ],
      [
        "2",
        "Girder",
        "1",
        "J[2]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "9.858",
        "OK"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "233.468",
        "OK"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "9.858",
        "OK"
      ],
      [
        "5",
        "Girder",
        "2",
        "J[3]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "284.694",
        "OK"
      ],
      [
        "6",
        "Girder",
        "2",
        "J[3]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(Fx-Min)",
        "8.302",
        "OK"
      ],
      [
        "7",
        "Girder",
        "3",
        "I[3]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "14.051",
        "OK"
      ],
      [
        "8",
        "Girder",
        "3",
        "I[3]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "5.579",
        "OK"
      ],
      [
        "9",
        "Girder",
        "3",
        "J[4]",
        "Girder(Composite)",
        "-",
        "Comp.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "12.019",
        "OK"
      ],
      [
        "10",
        "Girder",
        "3",
        "J[4]",
        "Girder(Composite)",
        "-",
        "Tens.",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "4.691",
        "OK"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DGN",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "Comp./Tens.",
      "RatingCase",
      "RatingFactor",
      "Check"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 21. `TABLE` · `PSC_RATING_STRESS_PER` — Stress Rating Factor(Permit)（應力評估係數（許可載重））<a id="table-psc_rating_stress_per"></a>

> **功能** 查詢許可載重的應力評估係數。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738388181529](https://support.midasuser.com/hc/en-us/articles/64738388181529)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 應力評估係數（許可載重）: "PSC_RATING_STRESS_PER" · 應力評估係數（許可載重） - 虛擬梁: "PSC_RATING_STRESS_PER_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 3.1 | └ [一般] 逐個指定 ID。沒有應力評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 3.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 4 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 5 | [一般] 主梁/樓板 · Girder · Slab | `"GIRDER_SLAB"` | string | - | Optional |
| 6 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 7 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 7.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 7.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 7.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 7.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 8 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 8.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 8.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 9 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_STRESS_PER",
            "PSC_RATING_STRESS_PER_VBEAM"
          ]
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without stress rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "GIRDER_SLAB": {
          "type": "string",
          "description": "Girder or Slab. Accepted by the server but has no effect on the Permit stress rating table.",
          "enum": [
            "Girder",
            "Slab"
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "RelativeLocation",
              "Tendon/Rebar",
              "RatingCase",
              "StressRatio",
              "Check"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Stress Rating Factor(Permit)` — `Index`, `Group`, `Elem.`, `Part`, `RelativeLocation`, `Tendon/Rebar`, `RatingCase`, `StressRatio`, `Check`

### Request / Response JSON

**請求 — PSC_RATING_STRESS_PER**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Permit)",
    "TABLE_TYPE": "PSC_RATING_STRESS_PER",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Tendon/Rebar",
      "RatingCase",
      "StressRatio",
      "Check"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_PER_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Permit)",
    "TABLE_TYPE": "PSC_RATING_STRESS_PER_VBEAM",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Tendon/Rebar",
      "RatingCase",
      "StressRatio",
      "Check"
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_PER**

```json
{
  "Stress Rating Factor(Permit)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Tendon/Rebar",
      "RatingCase",
      "StressRatio",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Tendon",
        "SER_P_DC(MAX)_A.V(Fx-Min)",
        "Infinite",
        "OK"
      ],
      [
        "2",
        "Girder",
        "2",
        "J[3]",
        "-",
        "-",
        "-",
        "-",
        "-"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_PER_VBEAM**

```json
{
  "Stress Rating Factor(Permit)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Tendon/Rebar",
      "RatingCase",
      "StressRatio",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "1",
        "I[1]",
        "-",
        "Rebar",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "OK"
      ],
      [
        "2",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Rebar",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "OK"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Rebar",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "OK"
      ],
      [
        "4",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Rebar",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "OK"
      ],
      [
        "5",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Rebar",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "OK"
      ],
      [
        "6",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Rebar",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "OK"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Factor(Permit)",
    "TABLE_TYPE": "PSC_RATING_STRESS_PER",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Tendon/Rebar",
      "RatingCase",
      "StressRatio",
      "Check"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 22. `TABLE` · `PSC_RATING_FLEXURE` — Flexural Strength Rating Factor（抗彎承載力評估係數）<a id="table-psc_rating_flexure"></a>

> **功能** 查詢抗彎承載力評估係數。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738373247513](https://support.midasuser.com/hc/en-us/articles/64738373247513)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 抗彎承載力評估係數: "PSC_RATING_FLEXURE" · 抗彎承載力評估係數 - 虛擬梁: "PSC_RATING_FLEXURE_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 3.1 | └ [一般] 逐個指定 ID。沒有評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 3.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 4 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 5 | [General] 正/負 | `"POS_NEG"` | array | - | Optional |
| 6 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 7 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_FLEXURE",
            "PSC_RATING_FLEXURE_VBEAM"
          ]
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "POS_NEG": {
          "type": "array",
          "description": "Positive or Negative",
          "items": {
            "type": "string",
            "enum": [
              "Positive",
              "Negative"
            ]
          }
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Strength limit state cases apply. Matching ignores case and spaces. Names that do not match are ignored; if none match, all cases are returned. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "RelativeLocation",
              "Positive/Negative",
              "RatingCase",
              "RatingLevel",
              "LRFDResistanceFactor",
              "SystemFactor",
              "ConditionFactor",
              "RatingFactor",
              "Check"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Flexural Strength Rating Factor` — `Index`, `Group`, `Elem.`, `Part`, `RelativeLocation`, `Positive/Negative`, `RatingCase`, `RatingLevel`, `LRFDResistanceFactor`, `SystemFactor`, `ConditionFactor`, `RatingFactor`, `Check`

### Request / Response JSON

**請求 — PSC_RATING_FLEXURE**

```json
{
  "Argument": {
    "TABLE_NAME": "Flexural Strength Rating Factor",
    "TABLE_TYPE": "PSC_RATING_FLEXURE",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "POS_NEG": [
      "Positive",
      "Negative"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Positive/Negative",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**請求 — PSC_RATING_FLEXURE_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Flexural Strength Rating Factor",
    "TABLE_TYPE": "PSC_RATING_FLEXURE_VBEAM",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "POS_NEG": [
      "Positive",
      "Negative"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Positive/Negative",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**回應 — PSC_RATING_FLEXURE**

```json
{
  "Flexural Strength Rating Factor": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Positive/Negative",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "0.975",
        "1.000",
        "1.000",
        "63.768",
        "OK"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "0.975",
        "1.000",
        "1.000",
        "63.768",
        "OK"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "0.975",
        "1.000",
        "1.000",
        "63.768",
        "OK"
      ],
      [
        "4",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "0.976",
        "1.000",
        "1.000",
        "369.026",
        "OK"
      ],
      [
        "5",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Positive",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "0.761",
        "1.000",
        "1.000",
        "0.814",
        "NG"
      ],
      [
        "6",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "0.976",
        "1.000",
        "1.000",
        "369.026",
        "OK"
      ],
      [
        "7",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Positive",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "0.761",
        "1.000",
        "1.000",
        "0.814",
        "NG"
      ],
      [
        "8",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "0.976",
        "1.000",
        "1.000",
        "369.026",
        "OK"
      ],
      [
        "9",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Positive",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "0.761",
        "1.000",
        "1.000",
        "0.814",
        "NG"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_FLEXURE_VBEAM**

```json
{
  "Flexural Strength Rating Factor": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Positive/Negative",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Positive",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "8.676",
        "OK"
      ],
      [
        "2",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "257.665",
        "OK"
      ],
      [
        "3",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Positive",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "8.676",
        "OK"
      ],
      [
        "4",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "257.665",
        "OK"
      ],
      [
        "5",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Positive",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "8.676",
        "OK"
      ],
      [
        "6",
        "Girder",
        "1",
        "J[2]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "257.665",
        "OK"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Positive",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "8.676",
        "OK"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "257.665",
        "OK"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Positive",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "8.676",
        "OK"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "257.665",
        "OK"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Positive",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "8.676",
        "OK"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "257.665",
        "OK"
      ],
      [
        "13",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Positive",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "7.291",
        "OK"
      ],
      [
        "14",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "314.115",
        "OK"
      ],
      [
        "15",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Positive",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "7.291",
        "OK"
      ],
      [
        "16",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "314.115",
        "OK"
      ],
      [
        "17",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Positive",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "7.291",
        "OK"
      ],
      [
        "18",
        "Girder",
        "2",
        "J[3]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "314.115",
        "OK"
      ],
      [
        "19",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Positive",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "4.864",
        "OK"
      ],
      [
        "20",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "314.115",
        "OK"
      ],
      [
        "21",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Positive",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "4.864",
        "OK"
      ],
      [
        "22",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "314.115",
        "OK"
      ],
      [
        "23",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Positive",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "4.864",
        "OK"
      ],
      [
        "24",
        "Girder",
        "3",
        "I[3]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "314.115",
        "OK"
      ],
      [
        "25",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Positive",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "4.073",
        "OK"
      ],
      [
        "26",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Negative",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "1.000",
        "1.000",
        "1.000",
        "402.036",
        "OK"
      ],
      [
        "27",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Positive",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "4.073",
        "OK"
      ],
      [
        "28",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Negative",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "1.000",
        "1.000",
        "1.000",
        "402.036",
        "OK"
      ],
      [
        "29",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Positive",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "4.073",
        "OK"
      ],
      [
        "30",
        "Girder",
        "3",
        "J[4]",
        "-",
        "Negative",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "1.000",
        "1.000",
        "1.000",
        "402.036",
        "OK"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Flexural Strength Rating Factor",
    "TABLE_TYPE": "PSC_RATING_FLEXURE",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "POS_NEG": [
      "Positive",
      "Negative"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "Positive/Negative",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 23. `TABLE` · `PSC_RATING_SHEAR` — Shear Strength Rating Factor（抗剪承載力評估係數）<a id="table-psc_rating_shear"></a>

> **功能** 查詢抗剪承載力評估係數。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738373579929](https://support.midasuser.com/hc/en-us/articles/64738373579929)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 抗剪承載力評估係數: "PSC_RATING_SHEAR" · 抗剪承載力評估係數 - 虛擬梁: "PSC_RATING_SHEAR_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 3.1 | └ [一般] 逐個指定 ID。沒有評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 3.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 4 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 5 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 6 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 7 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 7.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 7.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 7.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 7.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 8 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 8.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 8.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 9 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_SHEAR",
            "PSC_RATING_SHEAR_VBEAM"
          ]
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Strength limit state cases apply. Matching ignores case and spaces. Names that do not match are ignored; if none match, all cases are returned. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "RelativeLocation",
              "RatingCase",
              "RatingLevel",
              "LRFDResistanceFactor",
              "SystemFactor",
              "ConditionFactor",
              "RatingFactor",
              "Check"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Shear Strength Rating Factor` — `Index`, `Group`, `Elem.`, `Part`, `RelativeLocation`, `RatingCase`, `RatingLevel`, `LRFDResistanceFactor`, `SystemFactor`, `ConditionFactor`, `RatingFactor`, `Check`

### Request / Response JSON

**請求 — PSC_RATING_SHEAR**

```json
{
  "Argument": {
    "TABLE_NAME": "Shear Strength Rating Factor",
    "TABLE_TYPE": "PSC_RATING_SHEAR",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**請求 — PSC_RATING_SHEAR_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Shear Strength Rating Factor",
    "TABLE_TYPE": "PSC_RATING_SHEAR_VBEAM",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ]
  }
}
```

**回應 — PSC_RATING_SHEAR**

```json
{
  "Shear Strength Rating Factor": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "0.318",
        "NG"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "0.318",
        "NG"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "0.318",
        "NG"
      ],
      [
        "4",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "-0.736",
        "NG"
      ],
      [
        "5",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "-0.736",
        "NG"
      ],
      [
        "6",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "-0.736",
        "NG"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_SHEAR_VBEAM**

```json
{
  "Shear Strength Rating Factor": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "1",
        "J[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "-0.079",
        "NG"
      ],
      [
        "2",
        "Girder",
        "1",
        "J[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "-0.079",
        "NG"
      ],
      [
        "3",
        "Girder",
        "1",
        "J[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "-0.079",
        "NG"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "-0.079",
        "NG"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "-0.079",
        "NG"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "-0.079",
        "NG"
      ],
      [
        "7",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "0.170",
        "NG"
      ],
      [
        "8",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "0.170",
        "NG"
      ],
      [
        "9",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "0.170",
        "NG"
      ],
      [
        "10",
        "Girder",
        "3",
        "I[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "0.170",
        "NG"
      ],
      [
        "11",
        "Girder",
        "3",
        "I[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "0.170",
        "NG"
      ],
      [
        "12",
        "Girder",
        "3",
        "I[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "0.170",
        "NG"
      ],
      [
        "13",
        "Girder",
        "3",
        "J[4]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.900",
        "1.000",
        "1.000",
        "0.692",
        "NG"
      ],
      [
        "14",
        "Girder",
        "3",
        "J[4]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.900",
        "1.000",
        "1.000",
        "0.692",
        "NG"
      ],
      [
        "15",
        "Girder",
        "3",
        "J[4]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.900",
        "1.000",
        "1.000",
        "0.692",
        "NG"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Shear Strength Rating Factor",
    "TABLE_TYPE": "PSC_RATING_SHEAR",
    "NODE_ELEMS": {
      "TO": "1to3"
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "LRFDResistanceFactor",
      "SystemFactor",
      "ConditionFactor",
      "RatingFactor",
      "Check"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 24. `TABLE` · `PSC_RATING_STRESS_DETAIL_DGN` — Stress Rating Detail(Design Live, Legal)（應力評估詳細結果（設計活載重、法定載重））<a id="table-psc_rating_stress_detail_dgn"></a>

> **功能** 查詢設計活載重及法定載重的應力評估詳細結果。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738521745945](https://support.midasuser.com/hc/en-us/articles/64738521745945)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 應力評估詳細結果（設計活載重）: "PSC_RATING_STRESS_DETAIL_DGN" · 應力評估詳細結果（法定載重）: "PSC_RATING_STRESS_DETAIL_LEG" · 應力評估詳細結果（設計活載重） - 虛擬梁: "PSC_RATING_STRESS_DETAIL_DGN_VBEAM" · 應力評估詳細結果（法定載重） - 虛擬梁: "PSC_RATING_STRESS_DETAIL_LEG_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 4 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 4.1 | └ [一般] 逐個指定 ID。沒有評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 4.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 5 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 6 | [一般] 主梁/樓板 · Girder · Slab | `"GIRDER_SLAB"` | string | - | Optional |
| 7 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_STRESS_DETAIL_DGN",
            "PSC_RATING_STRESS_DETAIL_LEG",
            "PSC_RATING_STRESS_DETAIL_DGN_VBEAM",
            "PSC_RATING_STRESS_DETAIL_LEG_VBEAM"
          ]
        },
        "RATING_CASE": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "Rating case name filter (names defined in Define Rating Case). Only Service limit state cases of the table evaluation apply (Design Live cases for *_DGN, Legal cases for *_LEG). Matching ignores case and spaces. Names that do not match are ignored; if none match, the result is empty. Omit (or []) for all cases."
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "GIRDER_SLAB": {
          "type": "string",
          "description": "Girder or Slab",
          "enum": [
            "Girder",
            "Slab"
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Requesting one column of a group (e.g. \"RatingFactor/CFactor\", \"DC/Factor\") returns the whole group. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "Girder/Slab",
              "RelativeLocation",
              "RatingCase",
              "RatingFactor/CFactor",
              "RatingFactor/TFactor",
              "Capacity/Comp.",
              "Capacity/Tens.",
              "DC/Factor",
              "DC/LeftTopStress",
              "DC/RightTopStress",
              "DC/RightBottomStress",
              "DC/LeftBottomStress",
              "DW/Factor",
              "DW/LeftTopStress",
              "DW/RightTopStress",
              "DW/RightBottomStress",
              "DW/LeftBottomStress",
              "Temperature/Factor",
              "Temperature/LeftTopStress",
              "Temperature/RightTopStress",
              "Temperature/RightBottomStress",
              "Temperature/LeftBottomStress",
              "T.Gradient/Factor",
              "T.Gradient/LeftTopStress",
              "T.Gradient/RightTopStress",
              "T.Gradient/RightBottomStress",
              "T.Gradient/LeftBottomStress",
              "Permanent/Factor",
              "Permanent/LeftTopStress",
              "Permanent/RightTopStress",
              "Permanent/RightBottomStress",
              "Permanent/LeftBottomStress",
              "Secondary/Factor",
              "Secondary/LeftTopStress",
              "Secondary/RightTopStress",
              "Secondary/RightBottomStress",
              "Secondary/LeftBottomStress",
              "UserDefined/Factor",
              "UserDefined/LeftTopStress",
              "UserDefined/RightTopStress",
              "UserDefined/RightBottomStress",
              "UserDefined/LeftBottomStress",
              "Pri.LL/Factor",
              "Pri.LL/LeftTopStress",
              "Pri.LL/RightTopStress",
              "Pri.LL/RightBottomStress",
              "Pri.LL/LeftBottomStress",
              "AdjLL/Factor",
              "AdjLL/LeftTopStress",
              "AdjLL/RightTopStress",
              "AdjLL/RightBottomStress",
              "AdjLL/LeftBottomStress"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Stress Rating Detail(Design Live, Legal)` — `Index`, `Group`, `Elem.`, `Part`, `Girder/Slab`, `RelativeLocation`, `RatingCase`, `RatingFactor/CFactor`, `RatingFactor/TFactor`, `Capacity/Comp.`, `Capacity/Tens.`, `DC/Factor`, `DC/LeftTopStress`, `DC/RightTopStress`, `DC/RightBottomStress`, `DC/LeftBottomStress`, `DW/Factor`, `DW/LeftTopStress`, `DW/RightTopStress`, `DW/RightBottomStress`, `DW/LeftBottomStress`, `Temperature/Factor`, `Temperature/LeftTopStress`, `Temperature/RightTopStress`, `Temperature/RightBottomStress`, `Temperature/LeftBottomStress`, `T.Gradient/Factor`, `T.Gradient/LeftTopStress`, `T.Gradient/RightTopStress`, `T.Gradient/RightBottomStress`, `T.Gradient/LeftBottomStress`, `Permanent/Factor`, `Permanent/LeftTopStress`, `Permanent/RightTopStress`, `Permanent/RightBottomStress`, `Permanent/LeftBottomStress`, `Secondary/Factor`, `Secondary/LeftTopStress`, `Secondary/RightTopStress`, `Secondary/RightBottomStress`, `Secondary/LeftBottomStress`, `UserDefined/Factor`, `UserDefined/LeftTopStress`, `UserDefined/RightTopStress`, `UserDefined/RightBottomStress`, `UserDefined/LeftBottomStress`, `Pri.LL/Factor`, `Pri.LL/LeftTopStress`, `Pri.LL/RightTopStress`, `Pri.LL/RightBottomStress`, `Pri.LL/LeftBottomStress`, `AdjLL/Factor`, `AdjLL/LeftTopStress`, `AdjLL/RightTopStress`, `AdjLL/RightBottomStress`, `AdjLL/LeftBottomStress`

### Request / Response JSON

**請求 — PSC_RATING_STRESS_DETAIL_DGN**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_DGN",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_DETAIL_LEG**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_LEG",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_DETAIL_DGN_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_DGN_VBEAM",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_DETAIL_LEG_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_LEG_VBEAM",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DETAIL_DGN**

```json
{
  "Stress Rating Detail(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Fx-Max)",
        "81.286",
        "17.708",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Fx-Min)",
        "171.232",
        "170.927",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Fy-Max)",
        "98.555",
        "21.639",
        "-2.525",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Fy-Min)",
        "166.194",
        "37.228",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Fz-Max)",
        "1418276693226939904.000",
        "185987507951446016.000",
        "-1.405",
        "0.325",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Fz-Min)",
        "121.111",
        "26.889",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Mx-Max)",
        "183.975",
        "41.028",
        "-2.525",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Mx-Min)",
        "103.794",
        "22.919",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(My-Max)",
        "1418276693226939904.000",
        "185987507951446016.000",
        "-1.405",
        "0.325",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(My-Min)",
        "80.993",
        "17.693",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Mz-Max)",
        "166.195",
        "37.228",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MAX)_A.V(Mz-Min)",
        "98.554",
        "21.639",
        "-2.525",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Fx-Max)",
        "81.286",
        "17.708",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Fx-Min)",
        "171.232",
        "170.927",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Fy-Max)",
        "98.555",
        "21.639",
        "-2.525",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Fy-Min)",
        "166.194",
        "37.228",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Fz-Max)",
        "1418276693226939904.000",
        "185987507951446016.000",
        "-1.405",
        "0.325",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Fz-Min)",
        "121.111",
        "26.889",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Mx-Max)",
        "183.975",
        "41.028",
        "-2.525",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Mx-Min)",
        "103.794",
        "22.919",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(My-Max)",
        "1418276693226939904.000",
        "185987507951446016.000",
        "-1.405",
        "0.325",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(My-Min)",
        "80.993",
        "17.693",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Mz-Max)",
        "166.195",
        "37.228",
        "-2.524",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "ser_DC(MIN)_A.V(Mz-Min)",
        "98.554",
        "21.639",
        "-2.525",
        "1.443",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DETAIL_LEG**

```json
{
  "Stress Rating Detail(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Fx-Max)",
        "97.609",
        "49.485",
        "-3.026",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Fx-Min)",
        "205.401",
        "462.958",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Fy-Max)",
        "118.298",
        "60.067",
        "-3.026",
        "3.895",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Fy-Min)",
        "199.364",
        "102.160",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Fz-Max)",
        "1923638285899940096.000",
        "1588753121899670016.000",
        "-1.906",
        "2.776",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Fz-Min)",
        "145.337",
        "74.261",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Mx-Max)",
        "220.658",
        "112.364",
        "-3.026",
        "3.895",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Mx-Min)",
        "124.584",
        "63.546",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "1923638285899940096.000",
        "1588753121899670016.000",
        "-1.906",
        "2.776",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "97.257",
        "49.444",
        "-3.026",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Mz-Max)",
        "199.365",
        "102.161",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MAX)_A.V(Mz-Min)",
        "118.297",
        "60.067",
        "-3.026",
        "3.895",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Fx-Max)",
        "97.609",
        "49.485",
        "-3.026",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567",
        "1.000",
        "531.744",
        "531.881",
        "-211.492",
        "-211.567"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Fx-Min)",
        "205.401",
        "462.958",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021",
        "1.000",
        "57.862",
        "57.820",
        "-101.044",
        "-101.021"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Fy-Max)",
        "118.298",
        "60.067",
        "-3.026",
        "3.895",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876",
        "1.000",
        "439.424",
        "439.812",
        "-174.665",
        "-174.876"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Fy-Min)",
        "199.364",
        "102.160",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917",
        "1.000",
        "260.229",
        "259.914",
        "-104.088",
        "-103.917"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Fz-Max)",
        "1923638285899940096.000",
        "1588753121899670016.000",
        "-1.906",
        "2.776",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Fz-Min)",
        "145.337",
        "74.261",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491",
        "1.000",
        "356.699",
        "356.651",
        "-142.517",
        "-142.491"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Mx-Max)",
        "220.658",
        "112.364",
        "-3.026",
        "3.895",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119",
        "1.000",
        "236.700",
        "236.917",
        "-94.001",
        "-94.119"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Mx-Min)",
        "124.584",
        "63.546",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117",
        "1.000",
        "415.911",
        "416.001",
        "-166.068",
        "-166.117"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(My-Max)",
        "1923638285899940096.000",
        "1588753121899670016.000",
        "-1.906",
        "2.776",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000",
        "1.000",
        "-0.000",
        "-0.000",
        "0.000",
        "0.000"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(My-Min)",
        "97.257",
        "49.444",
        "-3.026",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324",
        "1.000",
        "532.184",
        "532.321",
        "-212.249",
        "-212.324"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Mz-Max)",
        "199.365",
        "102.161",
        "-3.025",
        "3.894",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917",
        "1.000",
        "260.228",
        "259.912",
        "-104.087",
        "-103.917"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "Girder(PSC)",
        "-",
        "SER_L_DC(MIN)_A.V(Mz-Min)",
        "118.297",
        "60.067",
        "-3.026",
        "3.895",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876",
        "1.000",
        "439.426",
        "439.814",
        "-174.666",
        "-174.876"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DETAIL_DGN_VBEAM**

```json
{
  "Stress Rating Detail(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Fx-Max)",
        "86.647",
        "30.710",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Fx-Min)",
        "97.460",
        "34.622",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Fy-Max)",
        "63.986",
        "22.511",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Fy-Min)",
        "141.287",
        "50.478",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Fz-Max)",
        "99.227",
        "35.261",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Fz-Min)",
        "48.608",
        "16.948",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Mx-Max)",
        "48.608",
        "16.948",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Mx-Min)",
        "99.227",
        "35.261",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(My-Max)",
        "45.879",
        "15.960",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(My-Min)",
        "367.794",
        "1453.905",
        "-3.982",
        "4.347",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Mz-Max)",
        "367.794",
        "1453.905",
        "-3.982",
        "4.347",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MAX)_A.V(Mz-Min)",
        "51.866",
        "18.126",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Fx-Max)",
        "86.647",
        "30.710",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Fx-Min)",
        "97.460",
        "34.622",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Fy-Max)",
        "63.986",
        "22.511",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Fy-Min)",
        "141.287",
        "50.478",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Fz-Max)",
        "99.227",
        "35.261",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Fz-Min)",
        "48.608",
        "16.948",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Mx-Max)",
        "48.608",
        "16.948",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Mx-Min)",
        "99.227",
        "35.261",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(My-Max)",
        "45.879",
        "15.960",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(My-Min)",
        "367.794",
        "1453.905",
        "-3.982",
        "4.347",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Mz-Max)",
        "367.794",
        "1453.905",
        "-3.982",
        "4.347",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "ser_DC(MIN)_A.V(Mz-Min)",
        "51.866",
        "18.126",
        "-3.083",
        "4.031",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DETAIL_LEG_VBEAM**

```json
{
  "Stress Rating Detail(Design Live, Legal)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Fx-Max)",
        "45.413",
        "19.300",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Fx-Min)",
        "51.140",
        "21.805",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Fy-Max)",
        "33.413",
        "14.052",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Fy-Min)",
        "74.348",
        "31.956",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Fz-Max)",
        "52.075",
        "22.214",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Fz-Min)",
        "25.270",
        "10.490",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Mx-Max)",
        "25.270",
        "10.490",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Mx-Min)",
        "52.075",
        "22.214",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(My-Max)",
        "23.825",
        "9.858",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(My-Min)",
        "233.468",
        "968.454",
        "-2.532",
        "2.896",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Mz-Max)",
        "233.468",
        "968.454",
        "-2.532",
        "2.896",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MAX)_A.V(Mz-Min)",
        "26.995",
        "11.244",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Fx-Max)",
        "45.413",
        "19.300",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466",
        "1.000",
        "-242.521",
        "-242.521",
        "876.466",
        "876.466"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Fx-Min)",
        "51.140",
        "21.805",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208",
        "1.000",
        "-215.886",
        "-215.886",
        "780.208",
        "780.208"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Fy-Max)",
        "33.413",
        "14.052",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097",
        "1.000",
        "-327.090",
        "-327.090",
        "1182.097",
        "1182.097"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Fy-Min)",
        "74.348",
        "31.956",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893",
        "1.000",
        "-149.390",
        "-149.390",
        "539.893",
        "539.893"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Fz-Max)",
        "52.075",
        "22.214",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Fz-Min)",
        "25.270",
        "10.490",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Mx-Max)",
        "25.270",
        "10.490",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515",
        "1.000",
        "-428.479",
        "-428.479",
        "1548.515",
        "1548.515"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Mx-Min)",
        "52.075",
        "22.214",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455",
        "1.000",
        "-212.081",
        "-212.081",
        "766.455",
        "766.455"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(My-Max)",
        "23.825",
        "9.858",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681",
        "1.000",
        "-453.429",
        "-453.429",
        "1638.681",
        "1638.681"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(My-Min)",
        "233.468",
        "968.454",
        "-2.532",
        "2.896",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Mz-Max)",
        "233.468",
        "968.454",
        "-2.532",
        "2.896",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446",
        "1.000",
        "20.599",
        "20.599",
        "-74.446",
        "-74.446"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "Girder(Composite)",
        "-",
        "SER_L_DC(MIN)_A.V(Mz-Min)",
        "26.995",
        "11.244",
        "-1.633",
        "2.581",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "0.000",
        "0.000",
        "0.000",
        "0.000",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100",
        "1.000",
        "-402.078",
        "-402.078",
        "1453.100",
        "1453.100"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Design Live, Legal)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_DGN",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "Girder/Slab",
      "RelativeLocation",
      "RatingCase",
      "RatingFactor/CFactor",
      "RatingFactor/TFactor",
      "Capacity/Comp.",
      "Capacity/Tens.",
      "DC/Factor",
      "DC/LeftTopStress",
      "DC/RightTopStress",
      "DC/RightBottomStress",
      "DC/LeftBottomStress",
      "DW/Factor",
      "DW/LeftTopStress",
      "DW/RightTopStress",
      "DW/RightBottomStress",
      "DW/LeftBottomStress",
      "Temperature/Factor",
      "Temperature/LeftTopStress",
      "Temperature/RightTopStress",
      "Temperature/RightBottomStress",
      "Temperature/LeftBottomStress",
      "T.Gradient/Factor",
      "T.Gradient/LeftTopStress",
      "T.Gradient/RightTopStress",
      "T.Gradient/RightBottomStress",
      "T.Gradient/LeftBottomStress",
      "Permanent/Factor",
      "Permanent/LeftTopStress",
      "Permanent/RightTopStress",
      "Permanent/RightBottomStress",
      "Permanent/LeftBottomStress",
      "Secondary/Factor",
      "Secondary/LeftTopStress",
      "Secondary/RightTopStress",
      "Secondary/RightBottomStress",
      "Secondary/LeftBottomStress",
      "UserDefined/Factor",
      "UserDefined/LeftTopStress",
      "UserDefined/RightTopStress",
      "UserDefined/RightBottomStress",
      "UserDefined/LeftBottomStress",
      "Pri.LL/Factor",
      "Pri.LL/LeftTopStress",
      "Pri.LL/RightTopStress",
      "Pri.LL/RightBottomStress",
      "Pri.LL/LeftBottomStress",
      "AdjLL/Factor",
      "AdjLL/LeftTopStress",
      "AdjLL/RightTopStress",
      "AdjLL/RightBottomStress",
      "AdjLL/LeftBottomStress"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 25. `TABLE` · `PSC_RATING_STRESS_DETAIL_PER` — Stress Rating Detail(Permit)（應力評估詳細結果（許可載重））<a id="table-psc_rating_stress_detail_per"></a>

> **功能** 查詢許可載重的應力評估詳細結果。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738373950617](https://support.midasuser.com/hc/en-us/articles/64738373950617)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 應力評估詳細結果（許可載重）: "PSC_RATING_STRESS_DETAIL_PER" · 應力評估詳細結果（許可載重） - 虛擬梁: "PSC_RATING_STRESS_DETAIL_PER_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 4 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 4.1 | └ [一般] 逐個指定 ID。沒有評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 4.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 5 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 6 | [一般] 主梁/樓板 · Girder · Slab | `"GIRDER_SLAB"` | string | - | Optional |
| 7 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 8 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 8.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 8.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 8.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 8.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 9 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 9.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 9.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 10 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_STRESS_DETAIL_PER",
            "PSC_RATING_STRESS_DETAIL_PER_VBEAM"
          ]
        },
        "RATING_CASE": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "Rating case name filter (names defined in Define Rating Case). Only Service limit state Permit cases apply. Matching ignores case and spaces. Names that do not match are ignored; if none match, the result is empty. Omit (or []) for all cases."
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "GIRDER_SLAB": {
          "type": "string",
          "description": "Girder or Slab. Accepted by the server but has no effect on the Permit stress rating detail table.",
          "enum": [
            "Girder",
            "Slab"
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
          "description": "Components of Result Table. Omit (or list all 15) to get all columns. Known server issue: when only some columns are requested, the server appends empty \"TFactor\"/\"Tens.\" columns and returns \"StressRatio/TFactor\" under the label \"StressRatio/Tens.\"; request all columns to get correct headers. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "RelativeLocation",
              "RatingCase",
              "StressRatio/TFactor",
              "AllowableStress/Tens.",
              "Cracked/Uncracked",
              "M_Demand",
              "Mcr",
              "Tendon/Rebar",
              "EffectivestressofTendon",
              "DeadLoadstress",
              "LiveLoadstress"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Stress Rating Detail(Permit)` — `Index`, `Group`, `Elem.`, `Part`, `RelativeLocation`, `RatingCase`, `StressRatio/TFactor`, `AllowableStress/Tens.`, `Cracked/Uncracked`, `M_Demand`, `Mcr`, `Tendon/Rebar`, `EffectivestressofTendon`, `DeadLoadstress`, `LiveLoadstress`

### Request / Response JSON

**請求 — PSC_RATING_STRESS_DETAIL_PER**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Permit)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_PER",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "StressRatio/TFactor",
      "AllowableStress/Tens.",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Tendon/Rebar",
      "EffectivestressofTendon",
      "DeadLoadstress",
      "LiveLoadstress"
    ]
  }
}
```

**請求 — PSC_RATING_STRESS_DETAIL_PER_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Permit)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_PER_VBEAM",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "StressRatio/TFactor",
      "AllowableStress/Tens.",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Tendon/Rebar",
      "EffectivestressofTendon",
      "DeadLoadstress",
      "LiveLoadstress"
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DETAIL_PER**

```json
{
  "Stress Rating Detail(Permit)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "StressRatio/TFactor",
      "AllowableStress/Tens.",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Tendon/Rebar",
      "EffectivestressofTendon",
      "DeadLoadstress",
      "LiveLoadstress"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-231.938",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "38875.448"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-49.572",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "7239.018"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-191.702",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "31627.731"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-113.599",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "17868.133"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Max)",
        "-",
        "-",
        "-",
        "0.000",
        "931.496",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-155.754",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "25226.479"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-103.238",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "16095.973"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-181.611",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "29820.384"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Max)",
        "-",
        "-",
        "-",
        "0.000",
        "931.496",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-232.312",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "38938.050"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-113.598",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "17868.020"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-191.703",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "31627.849"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-231.938",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "38875.448"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-49.572",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "7239.018"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-191.702",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "31627.731"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-113.599",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "17868.133"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Max)",
        "-",
        "-",
        "-",
        "0.000",
        "931.496",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-155.754",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "25226.479"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-103.238",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "16095.973"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-181.611",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "29820.384"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Max)",
        "-",
        "-",
        "-",
        "0.000",
        "931.496",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-232.312",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "38938.050"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Max)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-113.598",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "17868.020"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-191.703",
        "3599.019",
        "Tendon",
        "506277.321",
        "0.000",
        "31627.849"
      ],
      [
        "25",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "-",
        "-",
        "-",
        "716.199",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "26",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-40.696",
        "3588.088",
        "Tendon",
        "503914.829",
        "0.000",
        "5856.648"
      ],
      [
        "27",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Max)",
        "-",
        "-",
        "-",
        "627.076",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "28",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Min)",
        "-",
        "-",
        "-",
        "337.037",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "29",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Max)",
        "-",
        "-",
        "-",
        "342.151",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "30",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Min)",
        "-",
        "-",
        "-",
        "728.581",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "31",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Max)",
        "-",
        "-",
        "-",
        "373.653",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "32",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Min)",
        "-",
        "-",
        "-",
        "521.951",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "33",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Max)",
        "-",
        "-",
        "-",
        "742.867",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "34",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-40.696",
        "3588.088",
        "Tendon",
        "503914.829",
        "0.000",
        "5856.648"
      ],
      [
        "35",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Max)",
        "-",
        "-",
        "-",
        "337.037",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "36",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Min)",
        "-",
        "-",
        "-",
        "627.076",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "37",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Max)",
        "-",
        "-",
        "-",
        "716.199",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "38",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-40.696",
        "3588.088",
        "Tendon",
        "503914.829",
        "0.000",
        "5856.648"
      ],
      [
        "39",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Max)",
        "-",
        "-",
        "-",
        "627.076",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "40",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Min)",
        "-",
        "-",
        "-",
        "337.037",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "41",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Max)",
        "-",
        "-",
        "-",
        "342.151",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "42",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Min)",
        "-",
        "-",
        "-",
        "728.581",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "43",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Max)",
        "-",
        "-",
        "-",
        "373.653",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "44",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Min)",
        "-",
        "-",
        "-",
        "521.951",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "45",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Max)",
        "-",
        "-",
        "-",
        "742.867",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "46",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Min)",
        "Infinite",
        "1675000.000",
        "Uncracked",
        "-40.696",
        "3588.088",
        "Tendon",
        "503914.829",
        "0.000",
        "5856.648"
      ],
      [
        "47",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Max)",
        "-",
        "-",
        "-",
        "337.037",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "48",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Min)",
        "-",
        "-",
        "-",
        "627.076",
        "932.852",
        "-",
        "-",
        "-",
        "-"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_STRESS_DETAIL_PER_VBEAM**

```json
{
  "Stress Rating Detail(Permit)": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "StressRatio/TFactor",
      "AllowableStress/Tens.",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Tendon/Rebar",
      "EffectivestressofTendon",
      "DeadLoadstress",
      "LiveLoadstress"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "798.418",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "710.732",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1076.833",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "491.816",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "698.203",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1410.622",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1410.622",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "698.203",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1492.759",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Min)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-67.817",
        "10809.377",
        "Tendon",
        "504678.794",
        "0.000",
        "12212.257"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Max)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-67.817",
        "10809.377",
        "Tendon",
        "504678.794",
        "0.000",
        "12212.257"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1323.704",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "798.418",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "710.732",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1076.833",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "491.816",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "698.203",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1410.622",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1410.622",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "698.203",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1492.759",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Min)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-67.817",
        "10809.377",
        "Tendon",
        "504678.794",
        "0.000",
        "12212.257"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Max)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-67.817",
        "10809.377",
        "Tendon",
        "504678.794",
        "0.000",
        "12212.257"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1323.704",
        "2113.840",
        "Rebar",
        "504678.794",
        "0.000",
        "0.000"
      ],
      [
        "25",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1104.686",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "26",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1742.235",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "27",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1619.707",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "28",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fy-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1035.489",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "29",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1397.943",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "30",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Fz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2140.584",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "31",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2140.584",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "32",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1397.943",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "33",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2463.213",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "34",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(My-Min)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-55.668",
        "10796.106",
        "Tendon",
        "503560.081",
        "0.000",
        "10030.269"
      ],
      [
        "35",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Max)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-55.668",
        "10796.106",
        "Tendon",
        "503560.081",
        "0.000",
        "10030.269"
      ],
      [
        "36",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MAX)_A.V(Mz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2463.213",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "37",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1104.686",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "38",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1742.235",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "39",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1619.707",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "40",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fy-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1035.489",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "41",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1397.943",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "42",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Fz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2140.584",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "43",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2140.584",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "44",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mx-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Uncracked",
        "1397.943",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "45",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Max)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2463.213",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ],
      [
        "46",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(My-Min)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-55.668",
        "10796.106",
        "Tendon",
        "503560.081",
        "0.000",
        "10030.269"
      ],
      [
        "47",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Max)",
        "Infinite",
        "30000.000",
        "Uncracked",
        "-55.668",
        "10796.106",
        "Tendon",
        "503560.081",
        "0.000",
        "10030.269"
      ],
      [
        "48",
        "Girder",
        "2",
        "J[3]",
        "-",
        "SER_P_DC(MIN)_A.V(Mz-Min)",
        "10000000000000000725314363815292351261583744096465219555182101554790400.000",
        "30000.000",
        "Cracked",
        "2463.213",
        "2114.500",
        "Rebar",
        "503560.081",
        "0.000",
        "0.000"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Stress Rating Detail(Permit)",
    "TABLE_TYPE": "PSC_RATING_STRESS_DETAIL_PER",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "GIRDER_SLAB": "Girder",
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "StressRatio/TFactor",
      "AllowableStress/Tens.",
      "Cracked/Uncracked",
      "M_Demand",
      "Mcr",
      "Tendon/Rebar",
      "EffectivestressofTendon",
      "DeadLoadstress",
      "LiveLoadstress"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 26. `TABLE` · `PSC_RATING_FLEXURE_DETAIL` — Flexural Strength Rating Detail（抗彎承載力評估詳細結果）<a id="table-psc_rating_flexure_detail"></a>

> **功能** 查詢抗彎承載力評估詳細結果。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738538376345](https://support.midasuser.com/hc/en-us/articles/64738538376345)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 抗彎承載力需求比: "PSC_RATING_FLEXURE_DETAIL" · 抗彎承載力需求比 - 虛擬梁: "PSC_RATING_FLEXURE_DETAIL_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 3.1 | └ [一般] 逐個指定 ID。沒有評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 3.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 4 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 5 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 6 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 7 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 7.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 7.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 7.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 7.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 8 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 8.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 8.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 9 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_FLEXURE_DETAIL",
            "PSC_RATING_FLEXURE_DETAIL_VBEAM"
          ]
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Strength limit state cases apply (Design Live, Legal and Permit). Matching ignores case and spaces. Names that do not match are ignored; if none match, the result is empty. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Requesting one column of a group (e.g. \"DC/Factor\", \"ReinforcementRequirement/min\") returns the whole group. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "RelativeLocation",
              "RatingCase",
              "RatingLevel",
              "RatingFactor",
              "Mn",
              "Areas/Rebar",
              "Areas/Tendon",
              "ReinforcementRequirement/min",
              "ReinforcementRequirement/max",
              "DC/Factor",
              "DC/Force",
              "DW/Factor",
              "DW/Force",
              "Temperature/Factor",
              "Temperature/Force",
              "T.Gradient/Factor",
              "T.Gradient/Force",
              "Permanent/Factor",
              "Permanent/Force",
              "Secondary/Factor",
              "Secondary/Force",
              "UserDefined/Factor",
              "UserDefined/Force",
              "Pri.LL/Factor",
              "Pri.LL/Force",
              "AdjLL/Factor",
              "AdjLL/Force"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Flexural Strength Rating Detail` — `Index`, `Group`, `Elem.`, `Part`, `RelativeLocation`, `RatingCase`, `RatingLevel`, `RatingFactor`, `Mn`, `Areas/Rebar`, `Areas/Tendon`, `ReinforcementRequirement/min`, `ReinforcementRequirement/max`, `DC/Factor`, `DC/Force`, `DW/Factor`, `DW/Force`, `Temperature/Factor`, `Temperature/Force`, `T.Gradient/Factor`, `T.Gradient/Force`, `Permanent/Factor`, `Permanent/Force`, `Secondary/Factor`, `Secondary/Force`, `UserDefined/Factor`, `UserDefined/Force`, `Pri.LL/Factor`, `Pri.LL/Force`, `AdjLL/Factor`, `AdjLL/Force`

### Request / Response JSON

**請求 — PSC_RATING_FLEXURE_DETAIL**

```json
{
  "Argument": {
    "TABLE_NAME": "Flexural Strength Rating Detail",
    "TABLE_TYPE": "PSC_RATING_FLEXURE_DETAIL",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Mn",
      "Areas/Rebar",
      "Areas/Tendon",
      "ReinforcementRequirement/min",
      "ReinforcementRequirement/max",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**請求 — PSC_RATING_FLEXURE_DETAIL_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Flexural Strength Rating Detail",
    "TABLE_TYPE": "PSC_RATING_FLEXURE_DETAIL_VBEAM",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Mn",
      "Areas/Rebar",
      "Areas/Tendon",
      "ReinforcementRequirement/min",
      "ReinforcementRequirement/max",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**回應 — PSC_RATING_FLEXURE_DETAIL**

```json
{
  "Flexural Strength Rating Detail": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Mn",
      "Areas/Rebar",
      "Areas/Tendon",
      "ReinforcementRequirement/min",
      "ReinforcementRequirement/max",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "63.872",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-115.969",
        "1.000",
        "-115.969"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "302.527",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-24.786",
        "1.000",
        "-24.786"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Max)",
        "Design Live",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Min)",
        "Design Live",
        "131.452",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Max)",
        "Design Live",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "95.603",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-77.877",
        "1.000",
        "-77.877"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Max)",
        "Design Live",
        "144.745",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-51.619",
        "1.000",
        "-51.619"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Min)",
        "Design Live",
        "81.849",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-90.806",
        "1.000",
        "-90.806"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "63.768",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-116.156",
        "1.000",
        "-116.156"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Max)",
        "Design Live",
        "131.453",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Min)",
        "Design Live",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Max)",
        "Design Live",
        "63.872",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-115.969",
        "1.000",
        "-115.969"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Min)",
        "Design Live",
        "302.527",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-24.786",
        "1.000",
        "-24.786"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Max)",
        "Design Live",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Min)",
        "Design Live",
        "131.452",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Max)",
        "Design Live",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Min)",
        "Design Live",
        "95.603",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-77.877",
        "1.000",
        "-77.877"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Max)",
        "Design Live",
        "144.745",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-51.619",
        "1.000",
        "-51.619"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Min)",
        "Design Live",
        "81.849",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-90.806",
        "1.000",
        "-90.806"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Max)",
        "Design Live",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Min)",
        "Design Live",
        "63.768",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-116.156",
        "1.000",
        "-116.156"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Max)",
        "Design Live",
        "131.453",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Min)",
        "Design Live",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "25",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "63.872",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-115.969",
        "1.000",
        "-115.969"
      ],
      [
        "26",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "302.527",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-24.786",
        "1.000",
        "-24.786"
      ],
      [
        "27",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Max)",
        "Legal",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "28",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Min)",
        "Legal",
        "131.452",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "29",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Max)",
        "Legal",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "30",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "95.603",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-77.877",
        "1.000",
        "-77.877"
      ],
      [
        "31",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Max)",
        "Legal",
        "144.745",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-51.619",
        "1.000",
        "-51.619"
      ],
      [
        "32",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Min)",
        "Legal",
        "81.849",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-90.806",
        "1.000",
        "-90.806"
      ],
      [
        "33",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "34",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "63.768",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-116.156",
        "1.000",
        "-116.156"
      ],
      [
        "35",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Max)",
        "Legal",
        "131.453",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "36",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Min)",
        "Legal",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "37",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Max)",
        "Legal",
        "63.872",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-115.969",
        "1.000",
        "-115.969"
      ],
      [
        "38",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Min)",
        "Legal",
        "302.527",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-24.786",
        "1.000",
        "-24.786"
      ],
      [
        "39",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Max)",
        "Legal",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "40",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Min)",
        "Legal",
        "131.452",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "41",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Max)",
        "Legal",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "42",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Min)",
        "Legal",
        "95.603",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-77.877",
        "1.000",
        "-77.877"
      ],
      [
        "43",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Max)",
        "Legal",
        "144.745",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-51.619",
        "1.000",
        "-51.619"
      ],
      [
        "44",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Min)",
        "Legal",
        "81.849",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-90.806",
        "1.000",
        "-90.806"
      ],
      [
        "45",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Max)",
        "Legal",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "46",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Min)",
        "Legal",
        "63.768",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-116.156",
        "1.000",
        "-116.156"
      ],
      [
        "47",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Max)",
        "Legal",
        "131.453",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "48",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Min)",
        "Legal",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "49",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "63.872",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-115.969",
        "1.000",
        "-115.969"
      ],
      [
        "50",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "302.527",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-24.786",
        "1.000",
        "-24.786"
      ],
      [
        "51",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Max)",
        "Permit",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "52",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Min)",
        "Permit",
        "131.452",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "53",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Max)",
        "Permit",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "54",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "95.603",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-77.877",
        "1.000",
        "-77.877"
      ],
      [
        "55",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Max)",
        "Permit",
        "144.745",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-51.619",
        "1.000",
        "-51.619"
      ],
      [
        "56",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Min)",
        "Permit",
        "81.849",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-90.806",
        "1.000",
        "-90.806"
      ],
      [
        "57",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "58",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "63.768",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-116.156",
        "1.000",
        "-116.156"
      ],
      [
        "59",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Max)",
        "Permit",
        "131.453",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "60",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Min)",
        "Permit",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "61",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Max)",
        "Permit",
        "63.872",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-115.969",
        "1.000",
        "-115.969"
      ],
      [
        "62",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Min)",
        "Permit",
        "302.527",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-24.786",
        "1.000",
        "-24.786"
      ],
      [
        "63",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Max)",
        "Permit",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ],
      [
        "64",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Min)",
        "Permit",
        "131.452",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "65",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Max)",
        "Permit",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "66",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Min)",
        "Permit",
        "95.603",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-77.877",
        "1.000",
        "-77.877"
      ],
      [
        "67",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Max)",
        "Permit",
        "144.745",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-51.619",
        "1.000",
        "-51.619"
      ],
      [
        "68",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Min)",
        "Permit",
        "81.849",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-90.806",
        "1.000",
        "-90.806"
      ],
      [
        "69",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Max)",
        "Permit",
        "-",
        "-",
        "0.000",
        "0.000",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "70",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Min)",
        "Permit",
        "63.768",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-116.156",
        "1.000",
        "-116.156"
      ],
      [
        "71",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Max)",
        "Permit",
        "131.453",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-56.799",
        "1.000",
        "-56.799"
      ],
      [
        "72",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Min)",
        "Permit",
        "77.488",
        "7715.874",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-95.851",
        "1.000",
        "-95.851"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_FLEXURE_DETAIL_VBEAM**

```json
{
  "Flexural Strength Rating Detail": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Mn",
      "Areas/Rebar",
      "Areas/Tendon",
      "ReinforcementRequirement/min",
      "ReinforcementRequirement/max",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "17.091",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "399.209",
        "1.000",
        "399.209"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "19.323",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "355.366",
        "1.000",
        "355.366"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Max)",
        "Design Live",
        "12.414",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "538.417",
        "1.000",
        "538.417"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Min)",
        "Design Live",
        "28.370",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "245.908",
        "1.000",
        "245.908"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Max)",
        "Design Live",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Max)",
        "Design Live",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Min)",
        "Design Live",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "8.676",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "746.380",
        "1.000",
        "746.380"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Max)",
        "Design Live",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Min)",
        "Design Live",
        "9.912",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "661.852",
        "1.000",
        "661.852"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Max)",
        "Design Live",
        "17.091",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "399.209",
        "1.000",
        "399.209"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Min)",
        "Design Live",
        "19.323",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "355.366",
        "1.000",
        "355.366"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Max)",
        "Design Live",
        "12.414",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "538.417",
        "1.000",
        "538.417"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Min)",
        "Design Live",
        "28.370",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "245.908",
        "1.000",
        "245.908"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Max)",
        "Design Live",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Min)",
        "Design Live",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Max)",
        "Design Live",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Min)",
        "Design Live",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Max)",
        "Design Live",
        "8.676",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "746.380",
        "1.000",
        "746.380"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Min)",
        "Design Live",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Max)",
        "Design Live",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Min)",
        "Design Live",
        "9.912",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "661.852",
        "1.000",
        "661.852"
      ],
      [
        "25",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "17.091",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "399.209",
        "1.000",
        "399.209"
      ],
      [
        "26",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "19.323",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "355.366",
        "1.000",
        "355.366"
      ],
      [
        "27",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Max)",
        "Legal",
        "12.414",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "538.417",
        "1.000",
        "538.417"
      ],
      [
        "28",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Min)",
        "Legal",
        "28.370",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "245.908",
        "1.000",
        "245.908"
      ],
      [
        "29",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Max)",
        "Legal",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "30",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "31",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Max)",
        "Legal",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "32",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Min)",
        "Legal",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "33",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "8.676",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "746.380",
        "1.000",
        "746.380"
      ],
      [
        "34",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "35",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Max)",
        "Legal",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "36",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Min)",
        "Legal",
        "9.912",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "661.852",
        "1.000",
        "661.852"
      ],
      [
        "37",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Max)",
        "Legal",
        "17.091",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "399.209",
        "1.000",
        "399.209"
      ],
      [
        "38",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Min)",
        "Legal",
        "19.323",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "355.366",
        "1.000",
        "355.366"
      ],
      [
        "39",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Max)",
        "Legal",
        "12.414",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "538.417",
        "1.000",
        "538.417"
      ],
      [
        "40",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Min)",
        "Legal",
        "28.370",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "245.908",
        "1.000",
        "245.908"
      ],
      [
        "41",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Max)",
        "Legal",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "42",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Min)",
        "Legal",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "43",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Max)",
        "Legal",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "44",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Min)",
        "Legal",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "45",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Max)",
        "Legal",
        "8.676",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "746.380",
        "1.000",
        "746.380"
      ],
      [
        "46",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Min)",
        "Legal",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "47",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Max)",
        "Legal",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "48",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Min)",
        "Legal",
        "9.912",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "661.852",
        "1.000",
        "661.852"
      ],
      [
        "49",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "17.091",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "399.209",
        "1.000",
        "399.209"
      ],
      [
        "50",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "19.323",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "355.366",
        "1.000",
        "355.366"
      ],
      [
        "51",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Max)",
        "Permit",
        "12.414",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "538.417",
        "1.000",
        "538.417"
      ],
      [
        "52",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Min)",
        "Permit",
        "28.370",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "245.908",
        "1.000",
        "245.908"
      ],
      [
        "53",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Max)",
        "Permit",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "54",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "55",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Max)",
        "Permit",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "56",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Min)",
        "Permit",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "57",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "8.676",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "746.380",
        "1.000",
        "746.380"
      ],
      [
        "58",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "59",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Max)",
        "Permit",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "60",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Min)",
        "Permit",
        "9.912",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "661.852",
        "1.000",
        "661.852"
      ],
      [
        "61",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Max)",
        "Permit",
        "17.091",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "399.209",
        "1.000",
        "399.209"
      ],
      [
        "62",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Min)",
        "Permit",
        "19.323",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "355.366",
        "1.000",
        "355.366"
      ],
      [
        "63",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Max)",
        "Permit",
        "12.414",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "538.417",
        "1.000",
        "538.417"
      ],
      [
        "64",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Min)",
        "Permit",
        "28.370",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "245.908",
        "1.000",
        "245.908"
      ],
      [
        "65",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Max)",
        "Permit",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "66",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Min)",
        "Permit",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "67",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Max)",
        "Permit",
        "9.240",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "705.311",
        "1.000",
        "705.311"
      ],
      [
        "68",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Min)",
        "Permit",
        "19.688",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "349.102",
        "1.000",
        "349.102"
      ],
      [
        "69",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Max)",
        "Permit",
        "8.676",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "746.380",
        "1.000",
        "746.380"
      ],
      [
        "70",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Min)",
        "Permit",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "71",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Max)",
        "Permit",
        "257.665",
        "8770.885",
        "0.000",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-33.908",
        "1.000",
        "-33.908"
      ],
      [
        "72",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Min)",
        "Permit",
        "9.912",
        "7222.265",
        "0.006",
        "0.004",
        "NG",
        "NG",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "661.852",
        "1.000",
        "661.852"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Flexural Strength Rating Detail",
    "TABLE_TYPE": "PSC_RATING_FLEXURE_DETAIL",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Mn",
      "Areas/Rebar",
      "Areas/Tendon",
      "ReinforcementRequirement/min",
      "ReinforcementRequirement/max",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 27. `TABLE` · `PSC_RATING_SHEAR_DETAIL` — Shear Strength Rating Detail（抗剪承載力評估詳細結果）<a id="table-psc_rating_shear_detail"></a>

> **功能** 查詢抗剪承載力評估詳細結果。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738404144537](https://support.midasuser.com/hc/en-us/articles/64738404144537)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string | empty | Optional |
| 2 | [一般] 表格類型 · 抗剪承載力資料: "PSC_RATING_SHEAR_DETAIL" · 抗剪承載力資料 - 虛擬梁: "PSC_RATING_SHEAR_DETAIL_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 3.1 | └ [一般] 逐個指定 ID。沒有評估結果的 ID 將被忽略；若無匹配（或列表為空），則返回所有單元。 | `"KEYS"` | array | - | Optional |
| 3.2 | └ [一般] 指定 ID 範圍（例：'1to5'） | `"TO"` | string | - | Optional |
| 4 | [General] 單元部位 | `"PARTS"` | array | - | Optional |
| 5 | [一般] 評估工況 | `"RATING_CASE"` | array | - | Optional |
| 6 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 7 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 7.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 7.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 7.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 7.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 8 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 8.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 8.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 9 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |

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
          "default": "empty"
        },
        "TABLE_TYPE": {
          "type": "string",
          "description": "PSC Rating Result Table Type",
          "enum": [
            "PSC_RATING_SHEAR_DETAIL",
            "PSC_RATING_SHEAR_DETAIL_VBEAM"
          ]
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Node/Element No. Input. Use KEYS or TO, not both (sending both returns an error).",
          "properties": {
            "KEYS": {
              "type": "array",
              "description": "Specify Each ID. IDs without rating results are ignored; if none match (or the list is empty), all elements are returned.",
              "items": {
                "type": "integer"
              }
            },
            "TO": {
              "type": "string",
              "description": "Specify ID Range (e.g., '1to5')"
            }
          },
          "additionalProperties": false
        },
        "PARTS": {
          "type": "array",
          "description": "Element Part Number",
          "items": {
            "type": "string",
            "enum": [
              "Part I",
              "Part J"
            ]
          }
        },
        "RATING_CASE": {
          "type": "array",
          "description": "Rating case name filter (names defined in Define Rating Case). Only Strength limit state cases apply (Design Live, Legal and Permit). Matching ignores case and spaces. Names that do not match are ignored; if none match, the result is empty. Omit (or []) for all cases.",
          "items": {
            "type": "string"
          }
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
          "description": "Components of Result Table. Omit to get all columns. \"Index\" is always returned and cannot be requested alone. Requesting one column of a group (e.g. \"DC/Factor\", \"Pri.LL/Factor\") returns the whole group. Unknown names are dropped.",
          "items": {
            "type": "string",
            "enum": [
              "Index",
              "Group",
              "Elem.",
              "Part",
              "RelativeLocation",
              "RatingCase",
              "RatingLevel",
              "RatingFactor",
              "Vn",
              "DC/Factor",
              "DC/Force",
              "DW/Factor",
              "DW/Force",
              "Temperature/Factor",
              "Temperature/Force",
              "T.Gradient/Factor",
              "T.Gradient/Force",
              "Permanent/Factor",
              "Permanent/Force",
              "Secondary/Factor",
              "Secondary/Force",
              "UserDefined/Factor",
              "UserDefined/Force",
              "Pri.LL/Factor",
              "Pri.LL/Force",
              "AdjLL/Factor",
              "AdjLL/Force"
            ]
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `Shear Strength Rating Detail` — `Index`, `Group`, `Elem.`, `Part`, `RelativeLocation`, `RatingCase`, `RatingLevel`, `RatingFactor`, `Vn`, `DC/Factor`, `DC/Force`, `DW/Factor`, `DW/Force`, `Temperature/Factor`, `Temperature/Force`, `T.Gradient/Factor`, `T.Gradient/Force`, `Permanent/Factor`, `Permanent/Force`, `Secondary/Factor`, `Secondary/Force`, `UserDefined/Factor`, `UserDefined/Force`, `Pri.LL/Factor`, `Pri.LL/Force`, `AdjLL/Factor`, `AdjLL/Force`

### Request / Response JSON

**請求 — PSC_RATING_SHEAR_DETAIL**

```json
{
  "Argument": {
    "TABLE_NAME": "Shear Strength Rating Detail",
    "TABLE_TYPE": "PSC_RATING_SHEAR_DETAIL",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Vn",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**請求 — PSC_RATING_SHEAR_DETAIL_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "Shear Strength Rating Detail",
    "TABLE_TYPE": "PSC_RATING_SHEAR_DETAIL_VBEAM",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Vn",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
```

**回應 — PSC_RATING_SHEAR_DETAIL**

```json
{
  "Shear Strength Rating Detail": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Vn",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "0.494",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.238",
        "1.000",
        "-352.238"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Max)",
        "Design Live",
        "0.724",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.232",
        "1.000",
        "-305.232"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Min)",
        "Design Live",
        "2.214",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Max)",
        "Design Live",
        "-",
        "-",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.318",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-399.248",
        "1.000",
        "-399.248"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Max)",
        "Design Live",
        "1.908",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-181.000",
        "1.000",
        "-181.000"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Min)",
        "Design Live",
        "1.059",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "-",
        "-",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "0.494",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.262",
        "1.000",
        "-352.262"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Max)",
        "Design Live",
        "2.214",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.748",
        "1.000",
        "-163.748"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Min)",
        "Design Live",
        "0.724",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.233",
        "1.000",
        "-305.233"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Max)",
        "Design Live",
        "0.494",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.238",
        "1.000",
        "-352.238"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Min)",
        "Design Live",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Max)",
        "Design Live",
        "0.724",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.232",
        "1.000",
        "-305.232"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Min)",
        "Design Live",
        "2.214",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Max)",
        "Design Live",
        "-",
        "-",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Min)",
        "Design Live",
        "0.318",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-399.248",
        "1.000",
        "-399.248"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Max)",
        "Design Live",
        "1.908",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-181.000",
        "1.000",
        "-181.000"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Min)",
        "Design Live",
        "1.059",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Max)",
        "Design Live",
        "-",
        "-",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Min)",
        "Design Live",
        "0.494",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.262",
        "1.000",
        "-352.262"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Max)",
        "Design Live",
        "2.214",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.748",
        "1.000",
        "-163.748"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Min)",
        "Design Live",
        "0.724",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.233",
        "1.000",
        "-305.233"
      ],
      [
        "25",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "0.494",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.238",
        "1.000",
        "-352.238"
      ],
      [
        "26",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "27",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Max)",
        "Legal",
        "0.724",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.232",
        "1.000",
        "-305.232"
      ],
      [
        "28",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Min)",
        "Legal",
        "2.214",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "29",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Max)",
        "Legal",
        "-",
        "-",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "30",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.318",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-399.248",
        "1.000",
        "-399.248"
      ],
      [
        "31",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Max)",
        "Legal",
        "1.908",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-181.000",
        "1.000",
        "-181.000"
      ],
      [
        "32",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Min)",
        "Legal",
        "1.059",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "33",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "-",
        "-",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "34",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "0.494",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.262",
        "1.000",
        "-352.262"
      ],
      [
        "35",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Max)",
        "Legal",
        "2.214",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.748",
        "1.000",
        "-163.748"
      ],
      [
        "36",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Min)",
        "Legal",
        "0.724",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.233",
        "1.000",
        "-305.233"
      ],
      [
        "37",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Max)",
        "Legal",
        "0.494",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.238",
        "1.000",
        "-352.238"
      ],
      [
        "38",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Min)",
        "Legal",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "39",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Max)",
        "Legal",
        "0.724",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.232",
        "1.000",
        "-305.232"
      ],
      [
        "40",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Min)",
        "Legal",
        "2.214",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "41",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Max)",
        "Legal",
        "-",
        "-",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "42",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Min)",
        "Legal",
        "0.318",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-399.248",
        "1.000",
        "-399.248"
      ],
      [
        "43",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Max)",
        "Legal",
        "1.908",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-181.000",
        "1.000",
        "-181.000"
      ],
      [
        "44",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Min)",
        "Legal",
        "1.059",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "45",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Max)",
        "Legal",
        "-",
        "-",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "46",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Min)",
        "Legal",
        "0.494",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.262",
        "1.000",
        "-352.262"
      ],
      [
        "47",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Max)",
        "Legal",
        "2.214",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.748",
        "1.000",
        "-163.748"
      ],
      [
        "48",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Min)",
        "Legal",
        "0.724",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.233",
        "1.000",
        "-305.233"
      ],
      [
        "49",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "0.494",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.238",
        "1.000",
        "-352.238"
      ],
      [
        "50",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "51",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Max)",
        "Permit",
        "0.724",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.232",
        "1.000",
        "-305.232"
      ],
      [
        "52",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Min)",
        "Permit",
        "2.214",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "53",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Max)",
        "Permit",
        "-",
        "-",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "54",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.318",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-399.248",
        "1.000",
        "-399.248"
      ],
      [
        "55",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Max)",
        "Permit",
        "1.908",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-181.000",
        "1.000",
        "-181.000"
      ],
      [
        "56",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Min)",
        "Permit",
        "1.059",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "57",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "-",
        "-",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "58",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "0.494",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.262",
        "1.000",
        "-352.262"
      ],
      [
        "59",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Max)",
        "Permit",
        "2.214",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.748",
        "1.000",
        "-163.748"
      ],
      [
        "60",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Min)",
        "Permit",
        "0.724",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.233",
        "1.000",
        "-305.233"
      ],
      [
        "61",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Max)",
        "Permit",
        "0.494",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.238",
        "1.000",
        "-352.238"
      ],
      [
        "62",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Min)",
        "Permit",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "63",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Max)",
        "Permit",
        "0.724",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.232",
        "1.000",
        "-305.232"
      ],
      [
        "64",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Min)",
        "Permit",
        "2.214",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "65",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Max)",
        "Permit",
        "-",
        "-",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "66",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Min)",
        "Permit",
        "0.318",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-399.248",
        "1.000",
        "-399.248"
      ],
      [
        "67",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Max)",
        "Permit",
        "1.908",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-181.000",
        "1.000",
        "-181.000"
      ],
      [
        "68",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Min)",
        "Permit",
        "1.059",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "69",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Max)",
        "Permit",
        "-",
        "-",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000"
      ],
      [
        "70",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Min)",
        "Permit",
        "0.494",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-352.262",
        "1.000",
        "-352.262"
      ],
      [
        "71",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Max)",
        "Permit",
        "2.214",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.748",
        "1.000",
        "-163.748"
      ],
      [
        "72",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Min)",
        "Permit",
        "0.724",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-305.233",
        "1.000",
        "-305.233"
      ],
      [
        "73",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "-0.728",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-336.816",
        "1.000",
        "-336.816"
      ],
      [
        "74",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "75",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Max)",
        "Design Live",
        "-0.230",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "76",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Min)",
        "Design Live",
        "-0.441",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "77",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Max)",
        "Design Live",
        "3.527",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "20.227",
        "1.000",
        "20.227"
      ],
      [
        "78",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "-0.736",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-347.162",
        "1.000",
        "-347.162"
      ],
      [
        "79",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Max)",
        "Design Live",
        "16.496",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "5.234",
        "1.000",
        "5.234"
      ],
      [
        "80",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Min)",
        "Design Live",
        "-0.642",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "81",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "-0.478",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-175.449",
        "1.000",
        "-175.449"
      ],
      [
        "82",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "83",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Max)",
        "Design Live",
        "-0.441",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "84",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Min)",
        "Design Live",
        "-0.230",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "85",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Max)",
        "Design Live",
        "-0.728",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-336.816",
        "1.000",
        "-336.816"
      ],
      [
        "86",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Min)",
        "Design Live",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "87",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Max)",
        "Design Live",
        "-0.230",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "88",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Min)",
        "Design Live",
        "-0.441",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "89",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Max)",
        "Design Live",
        "3.527",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "20.227",
        "1.000",
        "20.227"
      ],
      [
        "90",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Min)",
        "Design Live",
        "-0.736",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-347.162",
        "1.000",
        "-347.162"
      ],
      [
        "91",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Max)",
        "Design Live",
        "16.496",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "5.234",
        "1.000",
        "5.234"
      ],
      [
        "92",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Min)",
        "Design Live",
        "-0.642",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "93",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(My-Max)",
        "Design Live",
        "-0.478",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-175.449",
        "1.000",
        "-175.449"
      ],
      [
        "94",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(My-Min)",
        "Design Live",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "95",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Max)",
        "Design Live",
        "-0.441",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "96",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Min)",
        "Design Live",
        "-0.230",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "97",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "-0.728",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-336.816",
        "1.000",
        "-336.816"
      ],
      [
        "98",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "99",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Max)",
        "Legal",
        "-0.230",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "100",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Min)",
        "Legal",
        "-0.441",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "101",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Max)",
        "Legal",
        "3.527",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "20.227",
        "1.000",
        "20.227"
      ],
      [
        "102",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "-0.736",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-347.162",
        "1.000",
        "-347.162"
      ],
      [
        "103",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Max)",
        "Legal",
        "16.496",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "5.234",
        "1.000",
        "5.234"
      ],
      [
        "104",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Min)",
        "Legal",
        "-0.642",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "105",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "-0.478",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-175.449",
        "1.000",
        "-175.449"
      ],
      [
        "106",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "107",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Max)",
        "Legal",
        "-0.441",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "108",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Min)",
        "Legal",
        "-0.230",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "109",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Max)",
        "Legal",
        "-0.728",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-336.816",
        "1.000",
        "-336.816"
      ],
      [
        "110",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Min)",
        "Legal",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "111",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Max)",
        "Legal",
        "-0.230",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "112",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Min)",
        "Legal",
        "-0.441",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "113",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Max)",
        "Legal",
        "3.527",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "20.227",
        "1.000",
        "20.227"
      ],
      [
        "114",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Min)",
        "Legal",
        "-0.736",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-347.162",
        "1.000",
        "-347.162"
      ],
      [
        "115",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Max)",
        "Legal",
        "16.496",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "5.234",
        "1.000",
        "5.234"
      ],
      [
        "116",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Min)",
        "Legal",
        "-0.642",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "117",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Max)",
        "Legal",
        "-0.478",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-175.449",
        "1.000",
        "-175.449"
      ],
      [
        "118",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Min)",
        "Legal",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "119",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Max)",
        "Legal",
        "-0.441",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "120",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Min)",
        "Legal",
        "-0.230",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "121",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "-0.728",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-336.816",
        "1.000",
        "-336.816"
      ],
      [
        "122",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "123",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Max)",
        "Permit",
        "-0.230",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "124",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Min)",
        "Permit",
        "-0.441",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "125",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Max)",
        "Permit",
        "3.527",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "20.227",
        "1.000",
        "20.227"
      ],
      [
        "126",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "-0.736",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-347.162",
        "1.000",
        "-347.162"
      ],
      [
        "127",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Max)",
        "Permit",
        "16.496",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "5.234",
        "1.000",
        "5.234"
      ],
      [
        "128",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Min)",
        "Permit",
        "-0.642",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "129",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "-0.478",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-175.449",
        "1.000",
        "-175.449"
      ],
      [
        "130",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "162.182",
        "584.782",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "131",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Max)",
        "Permit",
        "-0.441",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "132",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Min)",
        "Permit",
        "-0.230",
        "101.751",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "133",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Max)",
        "Permit",
        "-0.728",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-336.816",
        "1.000",
        "-336.816"
      ],
      [
        "134",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Min)",
        "Permit",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "135",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Max)",
        "Permit",
        "-0.230",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ],
      [
        "136",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Min)",
        "Permit",
        "-0.441",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "137",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Max)",
        "Permit",
        "3.527",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "20.227",
        "1.000",
        "20.227"
      ],
      [
        "138",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Min)",
        "Permit",
        "-0.736",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-347.162",
        "1.000",
        "-347.162"
      ],
      [
        "139",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Max)",
        "Permit",
        "16.496",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "5.234",
        "1.000",
        "5.234"
      ],
      [
        "140",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Min)",
        "Permit",
        "-0.642",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-255.655",
        "1.000",
        "-255.655"
      ],
      [
        "141",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Max)",
        "Permit",
        "-0.478",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-175.449",
        "1.000",
        "-175.449"
      ],
      [
        "142",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Min)",
        "Permit",
        "162.182",
        "584.782",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-3.225",
        "1.000",
        "-3.225"
      ],
      [
        "143",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Max)",
        "Permit",
        "-0.441",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-163.749",
        "1.000",
        "-163.749"
      ],
      [
        "144",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Min)",
        "Permit",
        "-0.230",
        "101.751",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-118.998",
        "1.000",
        "-118.998"
      ]
    ]
  }
}
```

**回應 — PSC_RATING_SHEAR_DETAIL_VBEAM**

```json
{
  "Shear Strength Rating Detail": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Vn",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ],
    "DATA": [
      [
        "1",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "104.237",
        "488.880",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "4.181",
        "1.000",
        "4.181"
      ],
      [
        "2",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "1.428",
        "434.292",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-161.005",
        "1.000",
        "-161.005"
      ],
      [
        "3",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Max)",
        "Design Live",
        "1.964",
        "405.877",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-123.249",
        "1.000",
        "-123.249"
      ],
      [
        "4",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Min)",
        "Design Live",
        "2.916",
        "484.996",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "5",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Max)",
        "Design Live",
        "16.369",
        "494.179",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "6",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "-0.079",
        "325.765",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "7",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Max)",
        "Design Live",
        "-0.079",
        "325.765",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "8",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Min)",
        "Design Live",
        "16.369",
        "494.179",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "9",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "1.107",
        "358.131",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-152.981",
        "1.000",
        "-152.981"
      ],
      [
        "10",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "11",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Max)",
        "Design Live",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "12",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Min)",
        "Design Live",
        "0.069",
        "339.193",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-285.528",
        "1.000",
        "-285.528"
      ],
      [
        "13",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Max)",
        "Design Live",
        "104.237",
        "488.880",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "4.181",
        "1.000",
        "4.181"
      ],
      [
        "14",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Min)",
        "Design Live",
        "1.428",
        "434.292",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-161.005",
        "1.000",
        "-161.005"
      ],
      [
        "15",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Max)",
        "Design Live",
        "1.964",
        "405.877",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-123.249",
        "1.000",
        "-123.249"
      ],
      [
        "16",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Min)",
        "Design Live",
        "2.916",
        "484.996",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "17",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Max)",
        "Design Live",
        "16.369",
        "494.179",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "18",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Min)",
        "Design Live",
        "-0.079",
        "325.765",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "19",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Max)",
        "Design Live",
        "-0.079",
        "325.765",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "20",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Min)",
        "Design Live",
        "16.369",
        "494.179",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "21",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Max)",
        "Design Live",
        "1.107",
        "358.131",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-152.981",
        "1.000",
        "-152.981"
      ],
      [
        "22",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(My-Min)",
        "Design Live",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "23",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Max)",
        "Design Live",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "24",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Min)",
        "Design Live",
        "0.069",
        "339.193",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-285.528",
        "1.000",
        "-285.528"
      ],
      [
        "25",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "104.237",
        "488.880",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "4.181",
        "1.000",
        "4.181"
      ],
      [
        "26",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "1.428",
        "434.292",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-161.005",
        "1.000",
        "-161.005"
      ],
      [
        "27",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Max)",
        "Legal",
        "1.964",
        "405.877",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-123.249",
        "1.000",
        "-123.249"
      ],
      [
        "28",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Min)",
        "Legal",
        "2.916",
        "484.996",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "29",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Max)",
        "Legal",
        "16.369",
        "494.179",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "30",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "-0.079",
        "325.765",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "31",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Max)",
        "Legal",
        "-0.079",
        "325.765",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "32",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Min)",
        "Legal",
        "16.369",
        "494.179",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "33",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "1.107",
        "358.131",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-152.981",
        "1.000",
        "-152.981"
      ],
      [
        "34",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "35",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Max)",
        "Legal",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "36",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Min)",
        "Legal",
        "0.069",
        "339.193",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-285.528",
        "1.000",
        "-285.528"
      ],
      [
        "37",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Max)",
        "Legal",
        "104.237",
        "488.880",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "4.181",
        "1.000",
        "4.181"
      ],
      [
        "38",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Min)",
        "Legal",
        "1.428",
        "434.292",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-161.005",
        "1.000",
        "-161.005"
      ],
      [
        "39",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Max)",
        "Legal",
        "1.964",
        "405.877",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-123.249",
        "1.000",
        "-123.249"
      ],
      [
        "40",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Min)",
        "Legal",
        "2.916",
        "484.996",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "41",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Max)",
        "Legal",
        "16.369",
        "494.179",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "42",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Min)",
        "Legal",
        "-0.079",
        "325.765",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "43",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Max)",
        "Legal",
        "-0.079",
        "325.765",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "44",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Min)",
        "Legal",
        "16.369",
        "494.179",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "45",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Max)",
        "Legal",
        "1.107",
        "358.131",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-152.981",
        "1.000",
        "-152.981"
      ],
      [
        "46",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Min)",
        "Legal",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "47",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Max)",
        "Legal",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "48",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Min)",
        "Legal",
        "0.069",
        "339.193",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-285.528",
        "1.000",
        "-285.528"
      ],
      [
        "49",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "104.237",
        "488.880",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "4.181",
        "1.000",
        "4.181"
      ],
      [
        "50",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "1.428",
        "434.292",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-161.005",
        "1.000",
        "-161.005"
      ],
      [
        "51",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Max)",
        "Permit",
        "1.964",
        "405.877",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-123.249",
        "1.000",
        "-123.249"
      ],
      [
        "52",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Min)",
        "Permit",
        "2.916",
        "484.996",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "53",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Max)",
        "Permit",
        "16.369",
        "494.179",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "54",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "-0.079",
        "325.765",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "55",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Max)",
        "Permit",
        "-0.079",
        "325.765",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "56",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Min)",
        "Permit",
        "16.369",
        "494.179",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "57",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "1.107",
        "358.131",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-152.981",
        "1.000",
        "-152.981"
      ],
      [
        "58",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "59",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Max)",
        "Permit",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "60",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Min)",
        "Permit",
        "0.069",
        "339.193",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-285.528",
        "1.000",
        "-285.528"
      ],
      [
        "61",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Max)",
        "Permit",
        "104.237",
        "488.880",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "4.181",
        "1.000",
        "4.181"
      ],
      [
        "62",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Min)",
        "Permit",
        "1.428",
        "434.292",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-161.005",
        "1.000",
        "-161.005"
      ],
      [
        "63",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Max)",
        "Permit",
        "1.964",
        "405.877",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-123.249",
        "1.000",
        "-123.249"
      ],
      [
        "64",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Min)",
        "Permit",
        "2.916",
        "484.996",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "65",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Max)",
        "Permit",
        "16.369",
        "494.179",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "66",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Min)",
        "Permit",
        "-0.079",
        "325.765",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "67",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Max)",
        "Permit",
        "-0.079",
        "325.765",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-318.166",
        "1.000",
        "-318.166"
      ],
      [
        "68",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Min)",
        "Permit",
        "16.369",
        "494.179",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "25.607",
        "1.000",
        "25.607"
      ],
      [
        "69",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Max)",
        "Permit",
        "1.107",
        "358.131",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-152.981",
        "1.000",
        "-152.981"
      ],
      [
        "70",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Min)",
        "Permit",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "71",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Max)",
        "Permit",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "72",
        "Girder",
        "2",
        "I[2]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Min)",
        "Permit",
        "0.069",
        "339.193",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-285.528",
        "1.000",
        "-285.528"
      ],
      [
        "73",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Max)",
        "Design Live",
        "1.917",
        "402.613",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-124.229",
        "1.000",
        "-124.229"
      ],
      [
        "74",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fx-Min)",
        "Design Live",
        "1.409",
        "344.253",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-128.609",
        "1.000",
        "-128.609"
      ],
      [
        "75",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Max)",
        "Design Live",
        "2.465",
        "362.745",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-94.206",
        "1.000",
        "-94.206"
      ],
      [
        "76",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fy-Min)",
        "Design Live",
        "2.346",
        "414.343",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "77",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Max)",
        "Design Live",
        "4.672",
        "392.252",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "78",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Fz-Min)",
        "Design Live",
        "0.170",
        "297.380",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "79",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Max)",
        "Design Live",
        "0.170",
        "297.380",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "80",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mx-Min)",
        "Design Live",
        "4.672",
        "392.252",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "81",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(My-Max)",
        "Design Live",
        "3.289",
        "308.337",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "82",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(My-Min)",
        "Design Live",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "83",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Max)",
        "Design Live",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "84",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MAX)_A.V(Mz-Min)",
        "Design Live",
        "3.289",
        "308.337",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "85",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Max)",
        "Design Live",
        "1.917",
        "402.613",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-124.229",
        "1.000",
        "-124.229"
      ],
      [
        "86",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fx-Min)",
        "Design Live",
        "1.409",
        "344.253",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-128.609",
        "1.000",
        "-128.609"
      ],
      [
        "87",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Max)",
        "Design Live",
        "2.465",
        "362.745",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-94.206",
        "1.000",
        "-94.206"
      ],
      [
        "88",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fy-Min)",
        "Design Live",
        "2.346",
        "414.343",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "89",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Max)",
        "Design Live",
        "4.672",
        "392.252",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "90",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Fz-Min)",
        "Design Live",
        "0.170",
        "297.380",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "91",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Max)",
        "Design Live",
        "0.170",
        "297.380",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "92",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mx-Min)",
        "Design Live",
        "4.672",
        "392.252",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "93",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(My-Max)",
        "Design Live",
        "3.289",
        "308.337",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "94",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(My-Min)",
        "Design Live",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "95",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Max)",
        "Design Live",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "96",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_DC(MIN)_A.V(Mz-Min)",
        "Design Live",
        "3.289",
        "308.337",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "97",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Max)",
        "Legal",
        "1.917",
        "402.613",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-124.229",
        "1.000",
        "-124.229"
      ],
      [
        "98",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fx-Min)",
        "Legal",
        "1.409",
        "344.253",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-128.609",
        "1.000",
        "-128.609"
      ],
      [
        "99",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Max)",
        "Legal",
        "2.465",
        "362.745",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-94.206",
        "1.000",
        "-94.206"
      ],
      [
        "100",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fy-Min)",
        "Legal",
        "2.346",
        "414.343",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "101",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Max)",
        "Legal",
        "4.672",
        "392.252",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "102",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Fz-Min)",
        "Legal",
        "0.170",
        "297.380",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "103",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Max)",
        "Legal",
        "0.170",
        "297.380",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "104",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mx-Min)",
        "Legal",
        "4.672",
        "392.252",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "105",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Max)",
        "Legal",
        "3.289",
        "308.337",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "106",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(My-Min)",
        "Legal",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "107",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Max)",
        "Legal",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "108",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MAX)_A.V(Mz-Min)",
        "Legal",
        "3.289",
        "308.337",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "109",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Max)",
        "Legal",
        "1.917",
        "402.613",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-124.229",
        "1.000",
        "-124.229"
      ],
      [
        "110",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fx-Min)",
        "Legal",
        "1.409",
        "344.253",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-128.609",
        "1.000",
        "-128.609"
      ],
      [
        "111",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Max)",
        "Legal",
        "2.465",
        "362.745",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-94.206",
        "1.000",
        "-94.206"
      ],
      [
        "112",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fy-Min)",
        "Legal",
        "2.346",
        "414.343",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "113",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Max)",
        "Legal",
        "4.672",
        "392.252",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "114",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Fz-Min)",
        "Legal",
        "0.170",
        "297.380",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "115",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Max)",
        "Legal",
        "0.170",
        "297.380",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "116",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mx-Min)",
        "Legal",
        "4.672",
        "392.252",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "117",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Max)",
        "Legal",
        "3.289",
        "308.337",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "118",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(My-Min)",
        "Legal",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "119",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Max)",
        "Legal",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "120",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_L_DC(MIN)_A.V(Mz-Min)",
        "Legal",
        "3.289",
        "308.337",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "121",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Max)",
        "Permit",
        "1.917",
        "402.613",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-124.229",
        "1.000",
        "-124.229"
      ],
      [
        "122",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fx-Min)",
        "Permit",
        "1.409",
        "344.253",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-128.609",
        "1.000",
        "-128.609"
      ],
      [
        "123",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Max)",
        "Permit",
        "2.465",
        "362.745",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-94.206",
        "1.000",
        "-94.206"
      ],
      [
        "124",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fy-Min)",
        "Permit",
        "2.346",
        "414.343",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "125",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Max)",
        "Permit",
        "4.672",
        "392.252",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "126",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Fz-Min)",
        "Permit",
        "0.170",
        "297.380",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "127",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Max)",
        "Permit",
        "0.170",
        "297.380",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "128",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mx-Min)",
        "Permit",
        "4.672",
        "392.252",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "129",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Max)",
        "Permit",
        "3.289",
        "308.337",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "130",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(My-Min)",
        "Permit",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "131",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Max)",
        "Permit",
        "236.621",
        "657.551",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "132",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MAX)_A.V(Mz-Min)",
        "Permit",
        "3.289",
        "308.337",
        "1.250",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "133",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Max)",
        "Permit",
        "1.917",
        "402.613",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-124.229",
        "1.000",
        "-124.229"
      ],
      [
        "134",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fx-Min)",
        "Permit",
        "1.409",
        "344.253",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-128.609",
        "1.000",
        "-128.609"
      ],
      [
        "135",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Max)",
        "Permit",
        "2.465",
        "362.745",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-94.206",
        "1.000",
        "-94.206"
      ],
      [
        "136",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fy-Min)",
        "Permit",
        "2.346",
        "414.343",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-111.454",
        "1.000",
        "-111.454"
      ],
      [
        "137",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Max)",
        "Permit",
        "4.672",
        "392.252",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "138",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Fz-Min)",
        "Permit",
        "0.170",
        "297.380",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "139",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Max)",
        "Permit",
        "0.170",
        "297.380",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-228.685",
        "1.000",
        "-228.685"
      ],
      [
        "140",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mx-Min)",
        "Permit",
        "4.672",
        "392.252",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "62.241",
        "1.000",
        "62.241"
      ],
      [
        "141",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Max)",
        "Permit",
        "3.289",
        "308.337",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ],
      [
        "142",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(My-Min)",
        "Permit",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "143",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Max)",
        "Permit",
        "236.621",
        "657.551",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-2.491",
        "1.000",
        "-2.491"
      ],
      [
        "144",
        "Girder",
        "2",
        "J[3]",
        "-",
        "STR_P_DC(MIN)_A.V(Mz-Min)",
        "Permit",
        "3.289",
        "308.337",
        "0.900",
        "0.000",
        "1.500",
        "0.000",
        "1.000",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "0.000",
        "1.250",
        "0.000",
        "1.000",
        "-64.700",
        "1.000",
        "-64.700"
      ]
    ]
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "Shear Strength Rating Detail",
    "TABLE_TYPE": "PSC_RATING_SHEAR_DETAIL",
    "NODE_ELEMS": {
      "KEYS": [
        2
      ]
    },
    "PARTS": [
      "Part I",
      "Part J"
    ],
    "RATING_CASE": [
      "ser",
      "STR",
      "SER_L",
      "SER_P",
      "STR_L",
      "STR_P"
    ],
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M",
      "HEAT": "KCAL",
      "TEMP": "C"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "COMPONENTS": [
      "Index",
      "Group",
      "Elem.",
      "Part",
      "RelativeLocation",
      "RatingCase",
      "RatingLevel",
      "RatingFactor",
      "Vn",
      "DC/Factor",
      "DC/Force",
      "DW/Factor",
      "DW/Force",
      "Temperature/Factor",
      "Temperature/Force",
      "T.Gradient/Factor",
      "T.Gradient/Force",
      "Permanent/Factor",
      "Permanent/Force",
      "Secondary/Factor",
      "Secondary/Force",
      "UserDefined/Factor",
      "UserDefined/Force",
      "Pri.LL/Factor",
      "Pri.LL/Force",
      "AdjLL/Factor",
      "AdjLL/Force"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 28. `REPORT` — Rating Result Report（評估結果報告）<a id="report"></a>

> **功能** 將承載力評估結果導出為報告。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/REPORT
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738374621849](https://support.midasuser.com/hc/en-us/articles/64738374621849)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 生成 AASHTO-LRFR19 PSC 評估 Excel 報告。所有字段均為選填（{} 也有效）。前提條件：評估規範為 AASHTO-LRFR19、已有評估結果，且在 Position for Rating Output（/RATING/PSC/AASHTO-LRFR19/PFRO 或 PFRO-VBEAM）中至少有一個輸出位置；否則 SUCCESS 為 false 並返回 MESSAGE。 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 導出路徑 | `"EXPORT_PATH"` | string |  | Optional |
| 2 | [一般] 輸出名稱 | `"OUTPUT_NAME"` | string |  | Optional |
| 3 | [一般] 保存圖像 | `"SAVE_IMAGE_OPTION"` | boolean | false | Optional |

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
      "description": "Creates the AASHTO-LRFR19 PSC rating Excel report. All fields are optional ({} is valid). Prerequisites: rating code AASHTO-LRFR19, rating results, and at least one output position in Position for Rating Output (/RATING/PSC/AASHTO-LRFR19/PFRO or PFRO-VBEAM); otherwise SUCCESS is false with a MESSAGE.",
      "required": [],
      "additionalProperties": false,
      "properties": {
        "EXPORT_PATH": {
          "type": "string",
          "description": "Excel report export folder path. If empty, the folder of the model file is used. A trailing backslash is added when missing.",
          "default": ""
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "Excel report output file name. '.xlsx' is appended when missing. If empty, the model file name is used.",
          "default": ""
        },
        "SAVE_IMAGE_OPTION": {
          "type": "boolean",
          "description": "Whether to save images used in the Excel report.",
          "default": false
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的頂層 Key。

- `PSC_EXCEL_RESPONSE`

### Request / Response JSON

**請求**

```json
{
  "Argument": {
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PSC_Rating_Report_AASHTO-LRFR19",
    "SAVE_IMAGE_OPTION": false
  }
}
```

**回應**

```json
{
  "PSC_EXCEL_RESPONSE": {
    "SUCCESS": true,
    "FILE_PATH": "C:\\MIDAS\\Report\\PSC_Rating_Report_AASHTO-LRFR19.xlsx",
    "MESSAGE": ""
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/REPORT"

payload = json.loads(r'''
{
  "Argument": {
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PSC_Rating_Report_AASHTO-LRFR19",
    "SAVE_IMAGE_OPTION": false
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 29. `LENG-VBEAM` — Unbraced Length(L,Lb) - Virtual Beam（無支撐長度(L,Lb) - 虛擬梁）<a id="leng-vbeam"></a>

> **功能** 設置虛擬梁的無支撐長度 L 和 Lb。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/LENG-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738366579993](https://support.midasuser.com/hc/en-us/articles/64738366579993)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是虛擬梁編號（例："1"）。該虛擬梁必須存在于模型中。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 無支撐長度 Ly · 最小值: 0 | `"LY"` | number | 0 | Optional |
| 2 | [General] 無支撐長度 Lz · 最小值: 0 | `"LZ"` | number | 0 | Optional |
| 3 | [General] 側向無支撐長度。僅當 bNOTUSE 為 false 時使用。 · 最小值: 0 | `"LB"` | number | 0 | Optional |
| 4 | [General] 不考慮側向無支撐長度 | `"bNOTUSE"` | boolean | false | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a virtual beam number (e.g., \"1\"). The virtual beam must exist in the model.",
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
              "default": 0,
              "minimum": 0
            },
            "LZ": {
              "type": "number",
              "description": "Unbraced Length Lz",
              "default": 0,
              "minimum": 0
            },
            "LB": {
              "type": "number",
              "description": "Laterally Unbraced Length. Used only when bNOTUSE is false.",
              "default": 0,
              "minimum": 0
            },
            "bNOTUSE": {
              "type": "boolean",
              "description": "Do not consider of laterally unbraced length",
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

- `LENG`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "2": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "3": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "4": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "5": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "6": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    }
  }
}
```

**回應**

```json
{
  "LENG": {
    "1": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "2": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "3": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "4": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "5": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "6": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/LENG-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "2": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "3": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "4": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "5": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    },
    "6": {
      "LY": 5.0,
      "LZ": 5.0,
      "LB": 10.0,
      "bNOTUSE": false
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 30. `SPLT-VBEAM` — Span Length - Virtual Beam（跨距 - 虛擬梁）<a id="splt-vbeam"></a>

> **功能** 設置虛擬梁的跨距。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/SPLT-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738366802329](https://support.midasuser.com/hc/en-us/articles/64738366802329)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是虛擬梁編號（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 跨距 · 最小值: 0 | `"SPAN_LENGTH"` | number | 0 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a virtual beam number (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "SPAN_LENGTH": {
              "type": "number",
              "description": "Span Length",
              "default": 0,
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

- `SPLT`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SPAN_LENGTH": 30.0
    },
    "2": {
      "SPAN_LENGTH": 30.0
    },
    "3": {
      "SPAN_LENGTH": 30.0
    },
    "4": {
      "SPAN_LENGTH": 30.0
    },
    "5": {
      "SPAN_LENGTH": 30.0
    },
    "6": {
      "SPAN_LENGTH": 30.0
    }
  }
}
```

**回應**

```json
{
  "SPLT": {
    "1": {
      "SPAN_LENGTH": 30.0
    },
    "2": {
      "SPAN_LENGTH": 30.0
    },
    "3": {
      "SPAN_LENGTH": 30.0
    },
    "4": {
      "SPAN_LENGTH": 30.0
    },
    "5": {
      "SPAN_LENGTH": 30.0
    },
    "6": {
      "SPAN_LENGTH": 30.0
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/SPLT-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SPAN_LENGTH": 30.0
    },
    "2": {
      "SPAN_LENGTH": 30.0
    },
    "3": {
      "SPAN_LENGTH": 30.0
    },
    "4": {
      "SPAN_LENGTH": 30.0
    },
    "5": {
      "SPAN_LENGTH": 30.0
    },
    "6": {
      "SPAN_LENGTH": 30.0
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 31. `RPSC-VBEAM` — Reinforcement Information - Virtual Beam（配筋資訊 - 虛擬梁）<a id="rpsc-vbeam"></a>

> **功能** 輸入虛擬梁評估所用的配筋資訊。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/RPSC-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738375226521](https://support.midasuser.com/hc/en-us/articles/64738375226521)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是虛擬斷面 ID（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] I/J 端縱向鋼筋相同 | `"OPT_MBAR_J"` | boolean | - | **Required** |
| 2 | [General] I/J 端抗剪鋼筋相同 | `"OPT_SBAR_J"` | boolean | - | **Required** |
| 3 | [General] 開裂斷面 | `"OPT_CRACKED"` | boolean | - | Optional |
| 4 | [General] 抗剪鋼筋項 | `"SBAR_ITEMS"` | array [object] | - | **Required** |
| 4.1 | └ [General] 斜向鋼筋 | `"OPT_DR"` | boolean | false | Optional |
| 4.2 | └ [當 OPT_DR = true 時] [DR] 間距 · 最小值: 0 | `"DR_PITCH"` | number | - | **Required** |
| 4.3 | └ [當 OPT_DR = true 時] [DR] 角度 | `"DR_THETA"` | number | - | Optional |
| 4.4 | └ [當 OPT_DR = true 時] [DR] 面積 · 最小值: 0 | `"DR_AW"` | number | - | **Required** |
| 4.5 | └ [當 OPT_DR = true 時] 腹板用鋼筋 | `"OPT_SBW"` | boolean | false | Optional |
| 4.6 | └ [當 OPT_SBW = true 時] [SBW] 間距 · 最小值: 0 | `"SBW_PITCH"` | number | - | **Required** |
| 4.7 | └ [當 OPT_SBW = true 時] [SBW] 角度 | `"SBW_ANGLE"` | number | - | Optional |
| 4.8 | └ [當 OPT_SBW = true 時] [SBW] 面積 · 最小值: 0 | `"SBW_AP"` | number | - | **Required** |
| 4.9 | └ [當 OPT_SBW = true 時] [SBW] 預加力 · 最小值: 0 | `"SBW_PS"` | number | - | **Required** |
| 4.10 | └ [當 OPT_SBW = true 時] [SBW] 抗剪折減係數 · 最小值: 0 | `"SBW_FACTOR"` | number | - | **Required** |
| 4.11 | └ [當 OPT_SBW = true 時] 抗扭鋼筋 | `"OPT_TR"` | boolean | false | Optional |
| 4.12 | └ [當 OPT_TR = true 時] [TR] 間距 · 最小值: 0 | `"TR_PITCH"` | number | - | **Required** |
| 4.13 | └ [當 OPT_TR = true 時] [TR] 面積（腹板） · 最小值: 0 | `"TR_AWT"` | number | - | **Required** |
| 4.14 | └ [當 OPT_TR = true 時] [TR] 面積（縱向） · 最小值: 0 | `"TR_ALT"` | number | - | **Required** |
| 4.15 | └ [當 OPT_TR = true 時] 箍筋 | `"OPT_SR"` | boolean | false | Optional |
| 4.16 | └ [當 OPT_SR = true 時] [SR] 間距 · 最小值: 0 | `"SR_PITCH"` | number | - | **Required** |
| 4.17 | └ [當 OPT_SR = true 時] [SR] 面積 · 最小值: 0 | `"SR_AW"` | number | - | **Required** |
| 4.18 | └ [當 OPT_SR = true 時] 封閉箍筋 | `"OPT_LBAR_FLG"` | boolean | false | Optional |
| 4.19 | └ [當 OPT_LBAR_FLG = true 時] 保護層厚度 · 最小值: 0 | `"LBAR_THICK"` | number | - | **Required** |
| 4.20 | └ [當 OPT_LBAR_FLG = true 時] 包含翼緣/懸臂 | `"LBAR_INC_FC"` | boolean | - | Optional |
| 5 | [General] 縱向鋼筋 | `"MBARS"` | array [object] | - | **Required** |
| 5.1 | └ [General] 縱向鋼筋項 | `"MBAR_ITEMS"` | array [object] | - | Optional |
| 5.1.1 | 　　└ [General] 斷面位置 - I / J · I · J | `"IJ"` | string | - | **Required** |
| 5.1.2 | 　　└ [General] 鋼筋名稱 | `"NAME"` | string | - | **Required** |
| 5.1.3 | 　　└ [General] 參考 Y · 形心: 0 · 左: 1 | `"REF_Y"` | integer | - | **Required** |
| 5.1.4 | 　　└ [General] 距 Y 方向參考點的距離 | `"Y"` | number | 0 | Optional |
| 5.1.5 | 　　└ [General] 參考 Z · 頂部: 0 · 底部: 1 | `"REF_Z"` | integer | - | **Required** |
| 5.1.6 | 　　└ [General] 距 Z 方向參考點的距離 | `"Z"` | number | 0 | Optional |
| 5.1.7 | 　　└ [General] 鋼筋根數 · 最小值: 0 | `"NUM"` | integer | - | **Required** |
| 5.1.8 | 　　└ [General] 間距 · 最小值: 0 | `"SPACING"` | number | 0 | Optional |
| 5.1.9 | 　　└ [General] Part · 0 · 1 · 2 | `"PART"` | integer | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a virtual section ID (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "RPSC Longitudinal Rebar",
          "type": "object",
          "description": "Section Manager - Reinforcements (longitudinal and shear reinforcement).",
          "required": [
            "OPT_MBAR_J",
            "OPT_SBAR_J",
            "SBAR_ITEMS",
            "MBARS"
          ],
          "additionalProperties": false,
          "properties": {
            "OPT_MBAR_J": {
              "type": "boolean",
              "description": "Same rebar data at I-end and J-end for longitudinal reinforcement."
            },
            "OPT_SBAR_J": {
              "type": "boolean",
              "description": "Same shear rebar data at I-end and J-end."
            },
            "OPT_CRACKED": {
              "type": "boolean",
              "description": "Cracked section option. Applies only to composite sections; when omitted the stored value is kept (false for a new record). Not returned by GET."
            },
            "SBAR_ITEMS": {
              "type": "array",
              "description": "Shear reinforcement data. Index 0: I-section, index 1: J-section (when OPT_SBAR_J is false).",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "OPT_DR": {
                    "type": "boolean",
                    "description": "Diagonal reinforcement.",
                    "default": false
                  },
                  "DR_PITCH": {
                    "type": "number",
                    "description": "[DR] Pitch."
                  },
                  "DR_THETA": {
                    "type": "number",
                    "description": "[DR] Angle."
                  },
                  "DR_AW": {
                    "type": "number",
                    "description": "[DR] Area."
                  },
                  "OPT_SBW": {
                    "type": "boolean",
                    "description": "Steel bar for web.",
                    "default": false
                  },
                  "SBW_PITCH": {
                    "type": "number",
                    "description": "[SBW] Pitch."
                  },
                  "SBW_ANGLE": {
                    "type": "number",
                    "description": "[SBW] Angle."
                  },
                  "SBW_AP": {
                    "type": "number",
                    "description": "[SBW] Area."
                  },
                  "SBW_PS": {
                    "type": "number",
                    "description": "[SBW] Pre-force."
                  },
                  "SBW_FACTOR": {
                    "type": "number",
                    "description": "[SBW] Shear reduction factor."
                  },
                  "OPT_TR": {
                    "type": "boolean",
                    "description": "Torsional reinforcement.",
                    "default": false
                  },
                  "TR_PITCH": {
                    "type": "number",
                    "description": "[TR] Pitch."
                  },
                  "TR_AWT": {
                    "type": "number",
                    "description": "[TR] Area (web)."
                  },
                  "TR_ALT": {
                    "type": "number",
                    "description": "[TR] Area (longitudinal)."
                  },
                  "OPT_SR": {
                    "type": "boolean",
                    "description": "Stirrup.",
                    "default": false
                  },
                  "SR_PITCH": {
                    "type": "number",
                    "description": "[SR] Pitch."
                  },
                  "SR_AW": {
                    "type": "number",
                    "description": "[SR] Area."
                  },
                  "OPT_LBAR_FLG": {
                    "type": "boolean",
                    "description": "Enclosing stirrup.",
                    "default": false
                  },
                  "LBAR_THICK": {
                    "type": "number",
                    "description": "Cover thickness for enclosed section area."
                  },
                  "LBAR_INC_FC": {
                    "type": "boolean",
                    "description": "Include flange/cantilever."
                  }
                }
              },
              "minItems": 1,
              "maxItems": 2
            },
            "MBARS": {
              "type": "array",
              "description": "Longitudinal reinforcement. Index 0: I-section, index 1: J-section (when OPT_MBAR_J is false). On PUT, [] or a group without MBAR_ITEMS ({}, the GET form) keeps the existing rebar of that section; {\"MBAR_ITEMS\": []} deletes it. For shear reinforcement only, send any of the three.",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "MBAR_ITEMS": {
                    "type": "array",
                    "description": "Longitudinal reinforcement property details. Omit to keep the existing rebar of this section (PUT); [] deletes it.",
                    "items": {
                      "type": "object",
                      "required": [
                        "IJ",
                        "NAME",
                        "REF_Y",
                        "REF_Z",
                        "NUM",
                        "PART"
                      ],
                      "additionalProperties": false,
                      "properties": {
                        "IJ": {
                          "type": "string",
                          "description": "Section position.",
                          "enum": [
                            "I",
                            "J"
                          ]
                        },
                        "NAME": {
                          "type": "string",
                          "description": "Bar name. Must be a rebar name of the model's concrete rebar material code (e.g. D16); otherwise the request is rejected (400).",
                          "minLength": 1
                        },
                        "REF_Y": {
                          "type": "integer",
                          "description": "Reference Y. 0: centroid, 1: left.",
                          "enum": [
                            0,
                            1
                          ]
                        },
                        "Y": {
                          "type": "number",
                          "description": "Distance from reference in Y direction.",
                          "default": 0
                        },
                        "REF_Z": {
                          "type": "integer",
                          "description": "Reference Z. 0: top, 1: bottom.",
                          "enum": [
                            0,
                            1
                          ]
                        },
                        "Z": {
                          "type": "number",
                          "description": "Distance from reference in Z direction.",
                          "default": 0
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars.",
                          "minimum": 0
                        },
                        "SPACING": {
                          "type": "number",
                          "description": "Spacing between rebars.",
                          "default": 0,
                          "minimum": 0
                        },
                        "PART": {
                          "type": "integer",
                          "description": "Part. Allowed values depend on the section: non-composite 0, 1 or 2; concrete composite 1 or 2; steel composite 2.",
                          "enum": [
                            0,
                            1,
                            2
                          ]
                        }
                      }
                    },
                    "minItems": 0
                  }
                }
              },
              "minItems": 0,
              "maxItems": 2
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

- `RPSC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": true,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    },
    "2": {
      "OPT_MBAR_J": true,
      "OPT_SBAR_J": true,
      "OPT_CRACKED": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    }
  }
}
```

**回應**

```json
{
  "RPSC": {
    "1": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": true,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    },
    "2": {
      "OPT_MBAR_J": true,
      "OPT_SBAR_J": true,
      "OPT_CRACKED": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90.0,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90.0,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000.0,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/RPSC-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "OPT_MBAR_J": false,
      "OPT_SBAR_J": false,
      "OPT_CRACKED": true,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        },
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        },
        {
          "MBAR_ITEMS": [
            {
              "IJ": "J",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "J",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
      ]
    },
    "2": {
      "OPT_MBAR_J": true,
      "OPT_SBAR_J": true,
      "OPT_CRACKED": false,
      "SBAR_ITEMS": [
        {
          "OPT_DR": true,
          "DR_PITCH": 0.15,
          "DR_THETA": 90,
          "DR_AW": 0.000516,
          "OPT_SBW": true,
          "SBW_PITCH": 0.6,
          "SBW_ANGLE": 90,
          "SBW_AP": 0.00014,
          "SBW_PS": 1300000,
          "SBW_FACTOR": 0.5,
          "OPT_TR": true,
          "TR_PITCH": 0.2,
          "TR_AWT": 0.000129,
          "TR_ALT": 0.00258,
          "OPT_SR": true,
          "SR_PITCH": 0.3,
          "SR_AW": 0.000258,
          "OPT_LBAR_FLG": true,
          "LBAR_THICK": 0.25,
          "LBAR_INC_FC": true
        }
      ],
      "MBARS": [
        {
          "MBAR_ITEMS": [
            {
              "IJ": "I",
              "NAME": "#8",
              "REF_Y": 0,
              "Y": 0.0,
              "REF_Z": 1,
              "Z": 0.08,
              "NUM": 8,
              "SPACING": 0.1,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#5",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.5,
              "NUM": 4,
              "SPACING": 0.2,
              "PART": 1
            },
            {
              "IJ": "I",
              "NAME": "#6",
              "REF_Y": 1,
              "Y": 0.1,
              "REF_Z": 0,
              "Z": 0.06,
              "NUM": 15,
              "SPACING": 0.15,
              "PART": 2
            }
          ]
        }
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

## 32. `DATR-VBEAM` — Diagnostic Test Result - Virtual Beam（診斷試驗結果 - 虛擬梁）<a id="datr-vbeam"></a>

> **功能** 輸入虛擬梁評估所用的診斷試驗結果。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/DATR-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738390613657](https://support.midasuser.com/hc/en-us/articles/64738390613657)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是虛擬梁 ID（例："1"）。該虛擬梁必須存在于模型中。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 位置類型 · I: 0 · J: 1 · I & J: 2 | `"POSITION"` | integer | - | **Required** |
| 2 | [General] 載重試驗測量類型 · 自動計算: 0 · 使用者輸入: 1 | `"LTM_TYPE"` | integer | - | **Required** |
| 3 | [General] 應變(I) | `"STRAIN_I"` | number | 1e-05 | Optional |
| 4 | [General] 應變(J) | `"STRAIN_J"` | number | 1e-05 | Optional |
| 5 | [General] Kb | `"KB"` | number | 1 | Optional |
| 6 | [General] K | `"K"` | number | 1 | Optional |
| 3 | [當 LTM_TYPE = "Auto Calculation"，POSITION 為 ["I", "I & J"] 之一時] 應變(I) · 最小值: 0 | `"STRAIN_I"` | number | 1e-05 | Optional |
| 4 | [當 LTM_TYPE = "Auto Calculation"，POSITION 為 ["J", "I & J"] 之一時] 應變(J) · 最小值: 0 | `"STRAIN_J"` | number | 1e-05 | Optional |
| 5 | [當 LTM_TYPE = "Auto Calculation" 時] Kb · 最小值: 0 | `"KB"` | number | 1 | Optional |
| 6 | [當 LTM_TYPE = "User Input" 時] K · 最小值: 0 | `"K"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a virtual beam ID (e.g., \"1\"). The virtual beam must exist in the model.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Load Test Measurements",
          "type": "object",
          "required": [
            "POSITION",
            "LTM_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "POSITION": {
              "type": "integer",
              "description": "Position Type",
              "enum": [
                0,
                1,
                2
              ]
            },
            "LTM_TYPE": {
              "type": "integer",
              "description": "Load Test Measurement Type",
              "enum": [
                0,
                1
              ]
            },
            "STRAIN_I": {
              "type": "number",
              "description": "Strain at I-End. Required when LTM_TYPE is Auto Calculation(0) and POSITION is I(0) or I & J(2).",
              "default": 1e-05
            },
            "STRAIN_J": {
              "type": "number",
              "description": "Strain at J-End. Required when LTM_TYPE is Auto Calculation(0) and POSITION is J(1) or I & J(2).",
              "default": 1e-05
            },
            "KB": {
              "type": "number",
              "description": "Load Test Measurement Benefit Factor. Required when LTM_TYPE is Auto Calculation(0).",
              "default": 1
            },
            "K": {
              "type": "number",
              "description": "Adjustment Factor. Required when LTM_TYPE is User Input(1).",
              "default": 1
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

- `DATR`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "POSITION": 0,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "KB": 0.8
    },
    "2": {
      "POSITION": 1,
      "LTM_TYPE": 0,
      "STRAIN_J": 0.00011,
      "KB": 0.8
    },
    "3": {
      "POSITION": 2,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "STRAIN_J": 0.0001,
      "KB": 0.5
    },
    "4": {
      "POSITION": 2,
      "LTM_TYPE": 1,
      "K": 1.1
    }
  }
}
```

**回應**

```json
{
  "DATR": {
    "1": {
      "POSITION": 0,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "KB": 0.8
    },
    "2": {
      "POSITION": 1,
      "LTM_TYPE": 0,
      "STRAIN_J": 0.00011,
      "KB": 0.8
    },
    "3": {
      "POSITION": 2,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "STRAIN_J": 0.0001,
      "KB": 0.5
    },
    "4": {
      "POSITION": 2,
      "LTM_TYPE": 1,
      "K": 1.1
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/DATR-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "POSITION": 0,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "KB": 0.8
    },
    "2": {
      "POSITION": 1,
      "LTM_TYPE": 0,
      "STRAIN_J": 0.00011,
      "KB": 0.8
    },
    "3": {
      "POSITION": 2,
      "LTM_TYPE": 0,
      "STRAIN_I": 0.00012,
      "STRAIN_J": 0.0001,
      "KB": 0.5
    },
    "4": {
      "POSITION": 2,
      "LTM_TYPE": 1,
      "K": 1.1
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 33. `PFRO-VBEAM` — Position for Rating Output - Virtual Beam（評估結果輸出位置 - 虛擬梁）<a id="pfro-vbeam"></a>

> **功能** 指定輸出虛擬梁評估結果的位置。

### Input URI

```
{base url}/RATING/PSC/AASHTO-LRFR19/PFRO-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58381704142105](https://support.midasuser.com/hc/en-us/articles/58381704142105)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 位置類型 · I: 0 · J: 1 · I & J: 2 | `"PART"` | integer | 0 | **Required** |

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
            "PART"
          ],
          "additionalProperties": false,
          "properties": {
            "PART": {
              "type": "integer",
              "description": "Part Type",
              "default": 0,
              "enum": [
                0,
                1,
                2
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

- `PFRO`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "PART": 0
    },
    "2": {
      "PART": 1
    },
    "3": {
      "PART": 2
    }
  }
}
```

**回應**

```json
{
  "PFRO": {
    "1": {
      "PART": 0
    },
    "2": {
      "PART": 1
    },
    "3": {
      "PART": 2
    }
  }
}
```

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/RATING/PSC/AASHTO-LRFR19/PFRO-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "PART": 0
    },
    "2": {
      "PART": 1
    },
    "3": {
      "PART": 2
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```
